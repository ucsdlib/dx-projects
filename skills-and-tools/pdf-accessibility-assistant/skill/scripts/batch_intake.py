#!/usr/bin/env python3
"""Create a governed batch run from a folder, file list, or manifest.

Usage:
  python3 batch_intake.py <folder|file|manifest.json|manifest.csv> \
    --mode analysis --policy analysis-only --output-dir batch-runs/example

The script is read-only with respect to source PDFs. It validates intake,
profiles each PDF, records tool availability, and writes an immutable batch
manifest plus starter reports. It never installs dependencies or modifies PDFs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None


MANIFEST_FIELDS = (
    "item_id",
    "source",
    "workflow",
    "priority",
    "expected_title",
    "expected_language",
    "source_document",
    "publisher_contact",
    "notes",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_id(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.-]+", "-", value.strip()).strip("-.")
    return cleaned or "item"


def tool_availability() -> dict[str, str | bool]:
    tools = {
        "python_pypdf": PdfReader is not None,
        "pikepdf": bool(shutil.which("python3") and _importable("pikepdf")),
        "verapdf": bool(shutil.which("verapdf")),
        "ocrmypdf": bool(shutil.which("ocrmypdf")),
        "tesseract": bool(shutil.which("tesseract")),
        "qpdf": bool(shutil.which("qpdf")),
        "opendataloader_pdf": bool(shutil.which("opendataloader-pdf")),
        "java": bool(shutil.which("java")),
        "ghostscript": bool(shutil.which("gs") or shutil.which("gswin64c")),
        "imagemagick": bool(shutil.which("magick") or shutil.which("convert")),
    }
    return tools


def _importable(module_name: str) -> bool:
    try:
        __import__(module_name)
        return True
    except Exception:
        return False


def read_manifest_rows(path: Path) -> list[dict[str, str]]:
    suffix = path.suffix.casefold()
    if suffix == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as handle:
            return [dict(row) for row in csv.DictReader(handle)]
    if suffix == ".json":
        with path.open(encoding="utf-8") as handle:
            payload = json.load(handle)
        if isinstance(payload, dict):
            payload = payload.get("items", [])
        if not isinstance(payload, list):
            raise ValueError("JSON manifest must be a list or contain an 'items' list")
        return [dict(row) for row in payload]
    if suffix == ".txt":
        rows = []
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            candidate = line.strip()
            if candidate and not candidate.startswith("#"):
                rows.append({"source": candidate, "item_id": f"line-{line_number:03d}"})
        return rows
    raise ValueError("Manifest must be .csv, .json, or .txt")


def normalize_row(row: dict[str, Any], index: int, workflow: str | None) -> dict[str, str]:
    normalized = {key: str(row.get(key) or "").strip() for key in MANIFEST_FIELDS}
    if not normalized["source"]:
        normalized["source"] = str(row.get("source") or row.get("path") or "").strip()
    if not normalized["workflow"] and workflow:
        normalized["workflow"] = workflow
    if not normalized["item_id"]:
        source_name = Path(normalized["source"]).name
        normalized["item_id"] = Path(source_name).stem or f"item-{index + 1:03d}"
    return normalized


def profile_pdf(path: Path) -> dict[str, Any]:
    profile: dict[str, Any] = {
        "valid_pdf": False,
        "encrypted": None,
        "pages": None,
        "title": None,
        "language": None,
        "producer": None,
        "creator": None,
        "extractable_chars": 0,
        "pages_with_text": 0,
        "page_text": [],
        "has_structtree": None,
        "structure_meaningful": None,
        "tag_counts": {},
    }
    try:
        with path.open("rb") as handle:
            profile["valid_pdf"] = handle.read(5) == b"%PDF-"
    except Exception:
        profile["valid_pdf"] = False
    if PdfReader is None:
        profile["blockers"] = ["pypdf is unavailable"]
        return profile
    try:
        reader = PdfReader(str(path))
        profile["encrypted"] = bool(reader.is_encrypted)
        profile["pages"] = len(reader.pages)
        metadata = reader.metadata or {}
        profile["title"] = str(metadata.get("/Title")) if metadata.get("/Title") else None
        profile["producer"] = str(metadata.get("/Producer")) if metadata.get("/Producer") else None
        profile["creator"] = str(metadata.get("/Creator")) if metadata.get("/Creator") else None
        root = reader.trailer["/Root"]
        profile["language"] = str(root.get("/Lang")) if root.get("/Lang") else None
        profile["has_structtree"] = "/StructTreeRoot" in root
        if profile["has_structtree"]:
            profile["tag_counts"] = count_structure(root["/StructTreeRoot"].get_object())
            profile["structure_meaningful"] = any(
                tag not in {"/Document", "/Part", "/Art", "/Sect", "/Div"}
                for tag in profile["tag_counts"]
            )
        total_chars = 0
        pages_with_text = 0
        page_text: list[dict[str, Any]] = []
        for page_number, page in enumerate(reader.pages, start=1):
            try:
                text = (page.extract_text() or "").strip()
            except Exception:
                text = ""
            total_chars += len(text)
            chars = len(text)
            usable = chars >= 50
            pages_with_text += usable
            page_text.append(
                {
                    "page": page_number,
                    "extractable_chars": chars,
                    "status": "usable" if usable else "needs_ocr_or_source",
                }
            )
        profile["extractable_chars"] = total_chars
        profile["pages_with_text"] = pages_with_text
        profile["page_text"] = page_text
    except Exception as exc:
        profile["blockers"] = [f"PDF inspection failed: {exc}"]
    return profile


def count_structure(node: Any, counts: dict[str, int] | None = None, depth: int = 0) -> dict[str, int]:
    if counts is None:
        counts = {}
    if depth > 24:
        return counts
    try:
        from pypdf.generic import ArrayObject
    except ImportError:
        return counts
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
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
            count_structure(obj["/K"].get_object(), counts, depth + 1)
    return counts


def classify(
    item: dict[str, str],
    profile: dict[str, Any],
    mode: str,
    tools: dict[str, Any],
) -> tuple[str, list[str]]:
    blockers: list[str] = []
    if not profile.get("valid_pdf"):
        blockers.append("File does not have a PDF header")
    if profile.get("encrypted"):
        blockers.append("Encrypted PDF")
    if profile.get("pages") is None:
        blockers.append("PDF could not be opened")
    page_rows = profile.get("page_text") or []
    usable_pages = [row["page"] for row in page_rows if row.get("status") == "usable"]
    ocr_pages = [row["page"] for row in page_rows if row.get("status") != "usable"]
    if page_rows and not usable_pages:
        blockers.append("No usable text layer; OCR or source-document review is required")
    elif ocr_pages:
        blockers.append(
            "Partial text layer: pages "
            + ", ".join(str(page) for page in ocr_pages)
            + " need OCR or source-document review"
        )
    if mode == "improve":
        if not tools.get("python_pypdf"):
            blockers.append("pypdf is unavailable")
        if profile.get("has_structtree") is False and not (
            tools.get("opendataloader_pdf") and tools.get("java")
        ):
            blockers.append("Untagged PDF and the tagging engine or JVM is unavailable")
    if profile.get("pages") is not None and not blockers:
        return "suitable", blockers
    if any("No usable text layer" in blocker for blocker in blockers):
        return "needs_ocr_or_source", blockers
    if any("Partial text layer" in blocker for blocker in blockers):
        return "partial_text", blockers
    if any("unavailable" in blocker.casefold() for blocker in blockers):
        return "needs_setup", blockers
    if blockers:
        return "quarantined", blockers
    return "suitable", blockers


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="folder, text list, JSON manifest, or CSV manifest")
    parser.add_argument("--mode", choices=("analysis", "rehearsal", "improve"), default="analysis")
    parser.add_argument(
        "--policy",
        choices=("analysis-only", "conservative", "balanced", "best-effort", "custom"),
        default="analysis-only",
    )
    parser.add_argument("--custom-policy", help="JSON file defining the custom allowlist")
    parser.add_argument("--workflow", help="workflow label, for example document-delivery or digital-collections")
    parser.add_argument("--library-contact", help="plain-language library contact for status notes")
    parser.add_argument("--output-dir")
    parser.add_argument("--max-documents", type=int)
    parser.add_argument("--time-budget-minutes", type=int)
    parser.add_argument("--continue-on-invalid", action="store_true")
    args = parser.parse_args()

    if args.mode in {"analysis", "rehearsal"} and args.policy != "analysis-only":
        parser.error("analysis and rehearsal modes must use --policy analysis-only")
    if args.mode == "improve" and args.policy == "analysis-only":
        parser.error("batch improve requires an explicit write policy")
    if args.policy == "custom" and not args.custom_policy:
        parser.error("--policy custom requires --custom-policy")

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        print(f"Input does not exist: {input_path}", file=sys.stderr)
        return 2

    if input_path.is_dir():
        rows = [
            {
                "source": str(path),
                "item_id": path.stem,
                "workflow": args.workflow or "",
            }
            for path in sorted(input_path.glob("*.pdf"))
        ]
    else:
        try:
            rows = read_manifest_rows(input_path)
        except Exception as exc:
            print(f"Could not read input: {exc}", file=sys.stderr)
            return 2

    normalized_rows = [normalize_row(row, index, args.workflow) for index, row in enumerate(rows)]
    seen_paths: set[str] = set()
    seen_ids: set[str] = set()
    accepted: list[dict[str, str]] = []
    rejected: list[dict[str, str]] = []
    for row in normalized_rows:
        source = Path(row["source"]).expanduser()
        if not source.is_absolute():
            source = input_path.parent / source
        source = source.resolve()
        row["source"] = str(source)
        row["item_id"] = safe_id(row["item_id"])
        if not source.exists():
            rejected.append({**row, "reason": "missing file"})
        elif not source.is_file():
            rejected.append({**row, "reason": "not a file"})
        elif source.suffix.casefold() != ".pdf":
            rejected.append({**row, "reason": "not a PDF"})
        elif str(source) in seen_paths:
            rejected.append({**row, "reason": "duplicate source path"})
        elif row["item_id"] in seen_ids:
            rejected.append({**row, "reason": "duplicate item ID"})
        else:
            seen_paths.add(str(source))
            seen_ids.add(row["item_id"])
            accepted.append(row)

    if args.max_documents is not None:
        accepted = accepted[: max(0, args.max_documents)]
    if rejected and not args.continue_on_invalid:
        for row in rejected:
            print(f"Rejected {row['item_id']}: {row['reason']}", file=sys.stderr)
        print("Use --continue-on-invalid to process the valid subset.", file=sys.stderr)
        return 2

    if not accepted:
        print("No valid PDFs found.", file=sys.stderr)
        return 2

    timestamp = datetime.now(timezone.utc).astimezone()
    run_id = timestamp.strftime("%Y%m%d-%H%M%S")
    output_dir = (
        Path(args.output_dir).expanduser().resolve()
        if args.output_dir
        else Path.cwd() / "batch-runs" / run_id
    )
    if output_dir.exists():
        print(f"Output directory already exists: {output_dir}", file=sys.stderr)
        return 2
    output_dir.mkdir(parents=True)

    tools = tool_availability()
    items: list[dict[str, Any]] = []
    for row in accepted:
        source = Path(row["source"])
        profile = profile_pdf(source)
        classification, blockers = classify(row, profile, args.mode, tools)
        item_dir = output_dir / "items" / row["item_id"]
        item_dir.mkdir(parents=True, exist_ok=False)
        item = {
            **row,
            "source_sha256": sha256(source),
            "source_bytes": source.stat().st_size,
            "profile": profile,
            "classification": classification,
            "blockers": blockers,
            "run_status": "planned",
            "artifacts": {
                "profile": str(item_dir / "profile.json"),
            },
        }
        with (item_dir / "profile.json").open("w", encoding="utf-8") as handle:
            json.dump(item, handle, indent=2, ensure_ascii=False)
        items.append(item)

    custom_policy = None
    if args.custom_policy:
        with Path(args.custom_policy).open(encoding="utf-8") as handle:
            custom_policy = json.load(handle)

    manifest = {
        "run_id": run_id,
        "created": timestamp.isoformat(),
        "mode": args.mode,
        "policy": args.policy,
        "custom_policy": custom_policy,
        "input": str(input_path),
        "workflow": args.workflow,
        "library_contact": args.library_contact,
        "max_documents": args.max_documents,
        "time_budget_minutes": args.time_budget_minutes,
        "continue_on_invalid": args.continue_on_invalid,
        "tools": tools,
        "rejected": rejected,
        "items": items,
    }
    manifest_path = output_dir / "batch-manifest.json"
    with manifest_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)

    queue_fields = [
        "item_id", "source", "workflow", "priority", "classification",
        "run_status", "review_reason", "improved_path", "status_note_path",
    ]
    queue_rows = [
        {
            "item_id": item["item_id"],
            "source": item["source"],
            "workflow": item.get("workflow", ""),
            "priority": item.get("priority", ""),
            "classification": item["classification"],
            "run_status": item["run_status"],
            "review_reason": "; ".join(item["blockers"]) or "assistant-improved and pending review",
            "improved_path": "",
            "status_note_path": "",
        }
        for item in items
    ]
    write_csv(output_dir / "review-queue.csv", queue_rows, queue_fields)

    counts: dict[str, int] = {}
    for item in items:
        counts[item["classification"]] = counts.get(item["classification"], 0) + 1
    summary = [
        "# Batch Intake Summary",
        "",
        f"- Run: {run_id}",
        f"- Mode: {args.mode}",
        f"- Policy: {args.policy}",
        f"- Valid documents: {len(items)}",
        "- Classification counts: " + ", ".join(f"{key}: {value}" for key, value in sorted(counts.items())),
        f"- Rejected rows: {len(rejected)}",
        "",
        "Results are always **assistant-improved and pending review**. They are not approved or compliant.",
        "",
        "## Setup and blockers",
        "",
    ]
    for item in items:
        reason = "; ".join(item["blockers"]) or "none"
        summary.append(f"- `{item['item_id']}`: {item['classification']} ({reason})")
    if rejected:
        summary.extend(["", "## Rejected", ""])
        summary.extend(f"- `{row['item_id']}`: {row['reason']}" for row in rejected)
    (output_dir / "batch-summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")

    print(f"Created {manifest_path}")
    print(f"Accepted {len(items)} documents; rejected {len(rejected)} rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
