#!/usr/bin/env python3
"""Process one item from a governed batch manifest.

Usage:
  python3 batch_process.py batch-manifest.json --item-id ITEM \
    [--proposals proposals.json] [--tagged-candidate candidate.pdf]
    [--no-auto-tagging]

The caller is responsible for visual grounding and drafting. For an untagged
PDF, the script can generate and select a tagged candidate when reading-order
evidence is clear. It applies the selected policy, refuses ineligible writes,
handles hybrid text layers at the page level, verifies page text and structure,
and writes a durable per-item result. It never modifies the source PDF or a
tagged candidate.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pypdf import PdfReader


SCRIPT_DIR = Path(__file__).resolve().parent


def timing_payload(started_at: str, started_counter: float) -> dict[str, Any]:
    return {
        "started_at": started_at,
        "completed_at": datetime.now(timezone.utc).astimezone().isoformat(),
        "elapsed_seconds": round(time.perf_counter() - started_counter, 3),
    }


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def page_texts(path: Path) -> list[str]:
    reader = PdfReader(str(path))
    texts = []
    for page in reader.pages:
        try:
            texts.append(page.extract_text() or "")
        except Exception:
            texts.append("")
    return texts


def structure_profile(path: Path) -> dict[str, Any]:
    reader = PdfReader(str(path))
    root = reader.trailer["/Root"]
    metadata = reader.metadata or {}
    marked = None
    if "/MarkInfo" in root:
        info = root["/MarkInfo"].get_object()
        marked = bool(info.get("/Marked")) if "/Marked" in info else None
    counts: dict[str, int] = {}

    def walk(node: Any, depth: int = 0) -> None:
        if depth > 24:
            return
        if isinstance(node, list):
            items = node
        else:
            items = [node]
        for item in items:
            try:
                obj = item.get_object()
            except Exception:
                continue
            if not hasattr(obj, "get"):
                continue
            tag = str(obj.get("/S", "/?"))
            counts[tag] = counts.get(tag, 0) + 1
            if "/K" in obj:
                walk(obj["/K"].get_object(), depth + 1)

    has_tree = "/StructTreeRoot" in root
    if has_tree and "/K" in root["/StructTreeRoot"].get_object():
        walk(root["/StructTreeRoot"].get_object()["/K"].get_object())
    meaningful = has_tree and any(tag not in {"/Document", "/Part", "/Art", "/Sect", "/Div"} for tag in counts)
    return {
        "pages": len(reader.pages),
        "title": str(metadata.get("/Title")) if metadata.get("/Title") else None,
        "language": str(root.get("/Lang")) if root.get("/Lang") else None,
        "marked": marked,
        "has_structtree": has_tree,
        "structure_meaningful": meaningful,
        "tag_counts": counts,
    }


def run_json_script(script: Path, args: list[str], output: Path | None = None) -> tuple[int, dict[str, Any] | None, str]:
    command = [sys.executable, str(script), *args]
    completed = subprocess.run(command, capture_output=True, text=True)
    parsed = None
    try:
        parsed = json.loads(completed.stdout)
    except Exception:
        pass
    if output is not None and parsed is not None:
        output.write_text(json.dumps(parsed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return completed.returncode, parsed, completed.stderr


def center(bbox: list[float] | None) -> tuple[float, float] | None:
    if not bbox or len(bbox) != 4:
        return None
    return ((bbox[0] + bbox[2]) / 2, (bbox[1] + bbox[3]) / 2)


def caption_for_figure(figure: dict[str, Any], captions: list[dict[str, Any]]) -> tuple[str, str]:
    page = figure.get("page")
    candidates = [caption for caption in captions if caption.get("page") == page]
    if not candidates:
        return "Visual description unavailable.", "no printed caption or reliable grounding on this page"
    figure_center = None
    placements = figure.get("image_placements") or []
    if figure.get("bbox"):
        figure_center = center(figure["bbox"])
    elif placements:
        boxes = [placement.get("bbox") for placement in placements if placement.get("bbox")]
        if boxes:
            xs = [value for box in boxes for value in (box[0], box[2])]
            ys = [value for box in boxes for value in (box[1], box[3])]
            figure_center = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    if figure_center and figure.get("bbox"):
        def distance(caption: dict[str, Any]) -> float:
            caption_center = center(caption.get("bbox"))
            if not caption_center:
                return float("inf")
            return math.hypot(caption_center[0] - figure_center[0], caption_center[1] - figure_center[1])

        candidates.sort(key=lambda candidate: (distance(candidate), -len(candidate.get("content", ""))))
    else:
        candidates.sort(key=lambda candidate: -len(candidate.get("content", "")))
    caption = candidates[0].get("content", "").strip()
    if not caption:
        return "Visual description unavailable.", "nearby caption was empty"
    return caption, "no confident full description was generated; using the printed caption as an honest fallback"


def caption_fallback_proposals(
    inventory: dict[str, Any], processed_pages: set[int] | None = None
) -> list[dict[str, Any]]:
    proposals: list[dict[str, Any]] = []
    captions = inventory.get("caption_candidates") or []
    for figure in inventory.get("figures", []):
        page = figure.get("page")
        if processed_pages is not None and page not in processed_pages:
            continue
        alt = str(figure.get("alt") or "").strip()
        if alt.casefold() in {"", "image 1", "image 2", "image 3", "annotation", "figure"}:
            value, reason = caption_for_figure(figure, captions)
            proposals.append(
                {
                    "id": f"fallback-{figure['node_id']}",
                    "kind": "figure_alt",
                    "node_id": figure["node_id"],
                    "object_id": figure.get("object_id"),
                    "page": figure.get("page"),
                    "new_alt": value,
                    "proposal_class": "caption_fallback",
                    "confidence": 0.8,
                    "grounding": f"printed caption on page {figure.get('page')}" if value != "Visual description unavailable." else "no grounding available",
                    "fallback": True,
                    "fallback_reason": reason,
                }
            )
    return proposals


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    parser.add_argument("--item-id", required=True)
    parser.add_argument("--policy", choices=("conservative", "balanced", "best-effort", "custom"))
    parser.add_argument("--custom-policy")
    parser.add_argument("--proposals")
    parser.add_argument("--tagged-candidate")
    parser.add_argument("--no-auto-tagging", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).expanduser().resolve()
    with manifest_path.open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    items = manifest.get("items", [])
    item = next((candidate for candidate in items if candidate.get("item_id") == args.item_id), None)
    if item is None:
        print(f"Item not found: {args.item_id}", file=sys.stderr)
        return 2
    policy = args.policy or manifest.get("policy")
    if policy not in {"conservative", "balanced", "best-effort", "custom"}:
        print(f"Batch policy is not writable: {policy}", file=sys.stderr)
        return 2
    if manifest.get("policy") not in {None, policy}:
        print("Refusing to process with a policy different from the batch manifest.", file=sys.stderr)
        return 2
    if item.get("classification") not in {"suitable", "partial_text"}:
        print(f"Item is not classified suitable: {item.get('classification')}", file=sys.stderr)
        return 2

    started_at = datetime.now(timezone.utc).astimezone().isoformat()
    started_counter = time.perf_counter()

    item_dir = manifest_path.parent / "items" / item["item_id"]
    result_path = item_dir / "result.json"
    source = Path(item["source"])
    source_hash = sha256(source)
    if result_path.exists() and not args.force:
        try:
            with result_path.open(encoding="utf-8") as handle:
                prior = json.load(handle)
            if prior.get("source_sha256") == source_hash:
                print(json.dumps({"status": "skipped", "reason": "already completed", "result": prior}, indent=2))
                return 0
        except Exception:
            pass

    candidate = Path(args.tagged_candidate).expanduser().resolve() if args.tagged_candidate else None
    if candidate is not None and not candidate.is_file():
        print(f"Tagged candidate does not exist: {candidate}", file=sys.stderr)
        return 2
    source_page_rows = (item.get("profile") or {}).get("page_text") or []
    ocr_required_pages = {
        int(row["page"])
        for row in source_page_rows
        if row.get("status") != "usable"
    }
    text_usable_pages = {
        int(row["page"])
        for row in source_page_rows
        if row.get("status") == "usable"
    }
    processed_pages = set(text_usable_pages)

    selection_path: Path | None = None
    layout_json_path: Path | None = None
    tagging_selection_status = "explicit candidate" if candidate is not None else "not needed"
    tagging_selection_reason = ""
    provisional_reading_order = False
    if candidate is None and not args.no_auto_tagging:
        initial = structure_profile(source)
        if not initial["structure_meaningful"]:
            selection_dir = item_dir / "tagging-selection"
            selection_path = selection_dir / "tagging-selection.json"
            tag_return, tag_result, tag_stderr = run_json_script(
                SCRIPT_DIR / "batch_tagging.py",
                [str(source), "--output-dir", str(selection_dir)]
                + (["--allow-provisional"] if policy == "best-effort" else []),
                selection_path,
            )
            if tag_return == 0 and tag_result and tag_result.get("status") in {"selected", "provisional"}:
                candidate = Path(tag_result["selected_candidate"])
                if tag_result.get("selected_layout_json"):
                    layout_json_path = Path(tag_result["selected_layout_json"])
                tagging_selection_status = str(tag_result.get("status"))
                tagging_selection_reason = str(tag_result.get("reason") or "")
                provisional_reading_order = tagging_selection_status == "provisional"
            else:
                reason = (tag_result or {}).get("reason") or tag_stderr.strip() or "tagged-candidate selection failed"
                tagging_selection_status = "blocked"
                tagging_selection_reason = reason
                result = {
                    "item_id": item["item_id"],
                    "status": "blocked",
                    "source_sha256": source_hash,
                    "policy": policy,
                    "timing": timing_payload(started_at, started_counter),
                    "review_reason": f"tagged-candidate selection needs review: {reason}",
                    "tagging_selection_status": tagging_selection_status,
                    "tagging_selection_reason": tagging_selection_reason,
                    "provisional_reading_order": provisional_reading_order,
                    "ocr_required_pages": sorted(ocr_required_pages),
                    "processed_pages": sorted(processed_pages),
                    "artifacts": {"tagging_selection": str(selection_path) if selection_path else ""},
                }
                result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                print(json.dumps(result, indent=2, ensure_ascii=False))
                return 1
    if candidate is None:
        initial = structure_profile(source)
        if not initial["structure_meaningful"]:
            result = {
                "item_id": item["item_id"],
                "status": "blocked",
                "source_sha256": source_hash,
                "policy": policy,
                "timing": timing_payload(started_at, started_counter),
                "review_reason": "untagged source requires a reviewed tagged candidate; no candidate was supplied",
                "tagging_selection_status": "blocked",
                "tagging_selection_reason": "no candidate was supplied",
                "provisional_reading_order": provisional_reading_order,
                "artifacts": {},
            }
            result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 1

    base = candidate or source
    tier1_output = item_dir / "working-tier1.pdf"
    tier1_log = item_dir / "tier1-log.json"
    tier1_args = [str(base), str(tier1_output)]
    if item.get("expected_title"):
        tier1_args.extend(["--title", item["expected_title"]])
    if item.get("expected_language"):
        tier1_args.extend(["--lang", item["expected_language"]])
    base_profile = structure_profile(base)
    if base_profile["structure_meaningful"] and base_profile["marked"] is not True:
        tier1_args.append("--marked")
    returncode, tier1_result, stderr = run_json_script(SCRIPT_DIR / "apply_tier1.py", tier1_args, tier1_log)
    if returncode != 0:
        result = {
            "item_id": item["item_id"],
            "status": "quarantined",
            "source_sha256": source_hash,
            "policy": policy,
            "timing": timing_payload(started_at, started_counter),
            "review_reason": f"Tier 1 application failed: {stderr.strip() or returncode}",
            "artifacts": {"tier1_log": str(tier1_log)},
        }
        result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1
    if not tier1_output.exists():
        shutil.copy2(base, tier1_output)

    inventory_path = item_dir / "figure-inventory.json"
    inventory_args = [str(tier1_output), str(inventory_path)]
    if layout_json_path is not None and layout_json_path.is_file():
        inventory_args.extend(["--layout-json", str(layout_json_path)])
    inventory_return, _, inventory_stderr = run_json_script(
        SCRIPT_DIR / "figure_inventory.py",
        inventory_args,
    )
    if inventory_return != 0:
        result = {
            "item_id": item["item_id"],
            "status": "quarantined",
            "source_sha256": source_hash,
            "policy": policy,
            "timing": timing_payload(started_at, started_counter),
            "review_reason": f"figure inventory failed: {inventory_stderr.strip() or inventory_return}",
            "artifacts": {"tier1_log": str(tier1_log)},
        }
        result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1

    proposals: list[dict[str, Any]] = []
    proposal_source = "none"
    if args.proposals:
        proposals_path = Path(args.proposals).expanduser().resolve()
        with proposals_path.open(encoding="utf-8") as handle:
            payload = json.load(handle)
        proposals = payload.get("proposals", payload) if isinstance(payload, dict) else payload
        proposal_source = str(proposals_path)
    eligible_proposals: list[dict[str, Any]] = []
    ocr_held_proposals: list[dict[str, Any]] = []
    for proposal in proposals:
        page_value = proposal.get("page")
        page = int(page_value) if isinstance(page_value, (int, float)) else None
        ocr_independent = (
            proposal.get("ocr_independent") is True
            and isinstance(proposal.get("confidence"), (int, float))
            and float(proposal["confidence"]) >= 0.9
            and str(proposal.get("grounding") or "").strip()
        )
        if page is not None and page in ocr_required_pages and not ocr_independent:
            ocr_held_proposals.append({**proposal, "hold_reason": "page needs OCR or source-document review"})
        else:
            if page is not None and page in ocr_required_pages and ocr_independent:
                processed_pages.add(page)
            eligible_proposals.append(proposal)
    proposals = eligible_proposals
    if policy == "best-effort" and inventory_path.exists():
        with inventory_path.open(encoding="utf-8") as handle:
            inventory = json.load(handle)
        existing_ids = {str(proposal.get("node_id")) for proposal in proposals}
        generated = caption_fallback_proposals(inventory, processed_pages)
        proposals.extend(proposal for proposal in generated if proposal["node_id"] not in existing_ids)
        if generated:
            proposal_source = proposal_source if proposal_source != "none" else "caption fallback from inventory"
            fallback_path = item_dir / "caption-fallback-proposals.json"
            fallback_path.write_text(
                json.dumps({"proposals": generated}, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )

    final_output = item_dir / "improved.pdf"
    class_b_log = item_dir / "class-b-log.json"
    changes_path = item_dir / "submitted-proposals.json"
    changes_path.write_text(
        json.dumps({"proposals": proposals}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    write_args = [
        str(tier1_output),
        str(final_output),
        "--changes",
        str(changes_path),
        "--policy",
        policy,
        "--change-log",
        str(class_b_log),
    ]
    if policy == "custom":
        custom_policy_path = Path(args.custom_policy or manifest.get("custom_policy") or "")
        if not custom_policy_path.is_file() and isinstance(manifest.get("custom_policy"), dict):
            custom_policy_path = item_dir / "custom-policy.json"
            custom_policy_path.write_text(
                json.dumps(manifest["custom_policy"], indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
        if not custom_policy_path.is_file():
            print("Custom policy requires --custom-policy or a valid manifest path.", file=sys.stderr)
            return 2
        write_args.extend(["--custom-policy", str(custom_policy_path)])
    returncode, class_b_result, stderr = run_json_script(
        SCRIPT_DIR / "apply_batch_writes.py", write_args, class_b_log
    )
    if returncode != 0 or not final_output.exists():
        result = {
            "item_id": item["item_id"],
            "status": "quarantined",
            "source_sha256": source_hash,
            "candidate_sha256": sha256(base),
            "policy": policy,
            "timing": timing_payload(started_at, started_counter),
            "review_reason": f"Class B writes were not verified: {stderr.strip() or returncode}",
            "proposal_source": proposal_source,
            "ocr_held_proposals": ocr_held_proposals,
            "artifacts": {
                "tier1_log": str(tier1_log),
                "figure_inventory": str(inventory_path),
                "class_b_log": str(class_b_log),
                "submitted_proposals": str(changes_path),
            },
        }
        result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1

    before_text = page_texts(base)
    after_text = page_texts(final_output)
    final_inventory_path = item_dir / "figure-inventory-final.json"
    final_inventory_return, _, final_inventory_stderr = run_json_script(
        SCRIPT_DIR / "figure_inventory.py",
        [str(final_output), str(final_inventory_path)],
    )
    processed_placeholders = 0
    ocr_placeholders = 0
    unexpected_placeholders = 0
    if final_inventory_path.exists():
        with final_inventory_path.open(encoding="utf-8") as handle:
            final_inventory = json.load(handle)
        applied_pages = {
            int(row["page"])
            for row in (class_b_result or {}).get("applied", [])
            if isinstance(row.get("page"), (int, float))
        }
        for figure in final_inventory.get("figures", []):
            placeholder = (
                str(figure.get("alt") or "").strip().casefold()
                in {"", "image 1", "image 2", "image 3", "annotation", "figure"}
            )
            if not placeholder:
                continue
            page = figure.get("page")
            if isinstance(page, (int, float)):
                page = int(page)
                if page in processed_pages:
                    processed_placeholders += 1
                elif page in ocr_required_pages:
                    ocr_placeholders += 1
                else:
                    unexpected_placeholders += 1
            else:
                unexpected_placeholders += 1

    placeholder_count = processed_placeholders + unexpected_placeholders

    verified = before_text == after_text and final_inventory_return == 0 and placeholder_count == 0
    if not verified:
        status = "quarantined"
    elif ocr_required_pages:
        status = "completed_partial"
    else:
        status = "completed"
    result = {
        "item_id": item["item_id"],
        "status": status,
        "title": item.get("expected_title") or structure_profile(final_output).get("title"),
        "source_sha256": source_hash,
        "candidate_sha256": sha256(base),
        "policy": policy,
        "timing": timing_payload(started_at, started_counter),
        "proposal_source": proposal_source,
        "tagging_selection_status": tagging_selection_status,
        "tagging_selection_reason": tagging_selection_reason,
        "provisional_reading_order": provisional_reading_order,
        "ocr_required_pages": sorted(ocr_required_pages),
        "processed_pages": sorted(processed_pages),
        "review_reason": "assistant-improved with provisional reading order; intensive review required"
        if provisional_reading_order and status in {"completed", "completed_partial"}
        else "assistant-improved under policy and pending review; some pages need OCR"
        if status == "completed_partial"
        else "assistant-improved under policy and pending review"
        if verified
        else "verification failed; do not deliver",
        "verification": {
            "page_text_unchanged": before_text == after_text,
            "figure_inventory_succeeded": final_inventory_return == 0,
            "figure_inventory_error": final_inventory_stderr.strip(),
            "placeholders_on_processed_pages": processed_placeholders,
            "placeholders_on_ocr_required_pages": ocr_placeholders,
            "placeholders_on_unexpected_pages": unexpected_placeholders,
            "remaining_placeholders": placeholder_count,
        },
        "tier1_changes": (tier1_result or {}).get("changes", []),
        "class_b_changes": (class_b_result or {}).get("applied", []),
        "class_b_rejected": (class_b_result or {}).get("rejected", []),
        "artifacts": {
            "tagging_selection": str(selection_path) if selection_path else "",
            "tier1_log": str(tier1_log),
            "figure_inventory": str(inventory_path),
            "class_b_log": str(class_b_log),
            "submitted_proposals": str(changes_path),
            "improved_pdf": str(final_output),
            "figure_inventory_final": str(final_inventory_path),
        },
    }
    result_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if verified else 1


if __name__ == "__main__":
    raise SystemExit(main())
