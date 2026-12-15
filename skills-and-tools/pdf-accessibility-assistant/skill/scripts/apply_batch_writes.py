#!/usr/bin/env python3
"""Apply verified Class B string writes to a PDF working copy.

Usage:
  python3 apply_batch_writes.py <source.pdf> <output.pdf> \
    --changes proposals.json --policy conservative [--change-log log.json]

Supported write kinds are `figure_alt`, `figure_actual_text`, and
`annotation_content`. The script never adds, removes, moves, or retypes
structure elements. It refuses any proposal without a grounding statement and
policy-eligible category. It writes to a temporary output and verifies page text
before replacing the destination.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (
    ArrayObject,
    DictionaryObject,
    NameObject,
    NumberObject,
    TextStringObject,
)


POLICY_CATEGORIES = {
    "conservative": {"caption_sufficient", "link_direct"},
    "balanced": {"caption_sufficient", "grounded_supplement", "link_direct"},
    "best-effort": {
        "caption_sufficient",
        "grounded_supplement",
        "link_direct",
        "caption_fallback",
    },
}
FALLBACK_CATEGORY = "caption_fallback"


def page_lookup(reader: PdfReader) -> dict[int, int]:
    result: dict[int, int] = {}
    for index, page in enumerate(reader.pages, start=1):
        ref = page.indirect_reference
        if ref is not None:
            result[ref.idnum] = index
    return result


def marked_content_refs(node: Any) -> list[dict[str, Any]]:
    refs: list[dict[str, Any]] = []
    if isinstance(node, ArrayObject) or isinstance(node, list):
        for item in node:
            refs.extend(marked_content_refs(item))
        return refs
    try:
        obj = node.get_object()
    except Exception:
        return refs
    if not isinstance(obj, DictionaryObject):
        if isinstance(obj, NumberObject):
            return [{"kind": "page", "mcid": int(obj), "stream_id": None}]
        return refs
    if obj.get("/Type") == "/MCR" or "/MCID" in obj:
        mcid = obj.get("/MCID")
        stream = obj.get("/Stm")
        stream_id = None
        if stream is not None:
            try:
                stream_id = stream.get_object().indirect_reference.idnum
            except Exception:
                stream_id = None
        refs.append(
            {
                "kind": "form" if stream_id is not None else "page",
                "mcid": int(mcid) if mcid is not None else None,
                "stream_id": stream_id,
            }
        )
    return refs


def collect_figures(root: Any, pages: dict[int, int]) -> dict[str, dict[str, Any]]:
    if "/StructTreeRoot" not in root:
        return {}
    figures: list[dict[str, Any]] = []
    sequence: dict[int, int] = {}

    def walk(node: Any, current_page: int | None = None) -> None:
        if isinstance(node, ArrayObject) or isinstance(node, list):
            for item in node:
                walk(item, current_page)
            return
        try:
            obj = node.get_object()
        except Exception:
            return
        if not isinstance(obj, DictionaryObject):
            return
        page_ref = obj.get("/Pg")
        if page_ref is not None:
            try:
                resolved = page_ref.get_object()
                if resolved.indirect_reference is not None:
                    current_page = pages.get(resolved.indirect_reference.idnum, current_page)
            except Exception:
                pass
        role = str(obj.get("/S", ""))
        if role == "/Figure" and current_page is not None:
            sequence[current_page] = sequence.get(current_page, 0) + 1
            figures.append(
                {
                    "node_id": f"p{current_page:03d}-fig-{sequence[current_page]:03d}",
                    "object_id": obj.indirect_reference.idnum
                    if obj.indirect_reference is not None
                    else None,
                    "generation": obj.indirect_reference.generation
                    if obj.indirect_reference is not None
                    else None,
                    "page": current_page,
                    "object": obj,
                    "marked_content": marked_content_refs(obj.get("/K")),
                }
            )
        children = obj.get("/K")
        if children is not None:
            walk(children.get_object(), current_page)

    walk(root["/StructTreeRoot"].get_object().get("/K"))
    return {figure["node_id"]: figure for figure in figures}


def policy_allows(policy: str, proposal: dict[str, Any], custom_policy: dict[str, Any] | None) -> tuple[bool, str]:
    category = str(proposal.get("proposal_class") or "").strip()
    if not category:
        return False, "missing proposal_class"
    confidence = proposal.get("confidence")
    if not isinstance(confidence, (int, float)) or not 0.8 <= float(confidence) <= 1.0:
        return False, "confidence must be between 0.8 and 1.0"
    if not str(proposal.get("grounding") or "").strip():
        return False, "missing grounding"
    if policy == "custom":
        allowed = set(custom_policy.get("allowed_categories", [])) if custom_policy else set()
        if category not in allowed:
            return False, f"category {category!r} is not allowed by custom policy"
        if category == FALLBACK_CATEGORY and not custom_policy.get("allow_caption_fallback", False):
            return False, "custom policy does not allow caption fallback"
    elif category not in POLICY_CATEGORIES[policy]:
        return False, f"category {category!r} is not allowed by {policy} policy"
    if category == FALLBACK_CATEGORY:
        if policy not in {"best-effort", "custom"}:
            return False, f"{policy} policy does not allow caption fallback"
        if not str(proposal.get("fallback_reason") or "").strip():
            return False, "caption fallback requires fallback_reason"
    return True, "eligible"


def page_texts(path: Path) -> list[str]:
    reader = PdfReader(str(path))
    texts = []
    for page in reader.pages:
        try:
            texts.append(page.extract_text() or "")
        except Exception:
            texts.append("")
    return texts


def validate_proposal(raw: Any, index: int) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []
    if not isinstance(raw, dict):
        return {}, [f"proposal {index + 1} is not an object"]
    proposal = dict(raw)
    if not str(proposal.get("id") or "").strip():
        errors.append("id is empty")
    kind = str(proposal.get("kind") or "")
    if kind not in {"figure_alt", "figure_actual_text", "annotation_content"}:
        errors.append("kind must be figure_alt, figure_actual_text, or annotation_content")
    value_key = "new_alt" if kind in {"figure_alt", "figure_actual_text"} else "new_content"
    if not str(proposal.get(value_key) or "").strip():
        errors.append(f"{value_key} is empty")
    if kind.startswith("figure"):
        if not str(proposal.get("node_id") or "").strip():
            errors.append("figure proposal requires node_id")
    else:
        if not isinstance(proposal.get("page"), int):
            errors.append("annotation proposal requires integer page")
        if not isinstance(proposal.get("annotation_index"), int):
            errors.append("annotation proposal requires integer annotation_index")
    return proposal, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--changes", required=True)
    parser.add_argument(
        "--policy",
        choices=("conservative", "balanced", "best-effort", "custom"),
        required=True,
    )
    parser.add_argument("--custom-policy")
    parser.add_argument("--change-log")
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    output = Path(args.output).expanduser().resolve()
    if not source.is_file():
        print(f"Source is not a file: {source}", file=sys.stderr)
        return 2
    if output.exists() and output.resolve() == source.resolve():
        print("Refusing to write the source in place.", file=sys.stderr)
        return 2

    with Path(args.changes).open(encoding="utf-8") as handle:
        payload = json.load(handle)
    raw_proposals = payload.get("proposals", payload) if isinstance(payload, dict) else payload
    if not isinstance(raw_proposals, list):
        print("Changes file must contain a list or a 'proposals' list.", file=sys.stderr)
        return 2

    custom_policy = None
    if args.custom_policy:
        with Path(args.custom_policy).open(encoding="utf-8") as handle:
            custom_policy = json.load(handle)

    accepted: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for index, raw in enumerate(raw_proposals):
        proposal, errors = validate_proposal(raw, index)
        if errors:
            rejected.append({"proposal": raw, "errors": errors})
            continue
        allowed, reason = policy_allows(args.policy, proposal, custom_policy)
        if not allowed:
            rejected.append({"proposal": proposal, "errors": [reason]})
            continue
        accepted.append(proposal)

    if not accepted:
        result = {"accepted": [], "rejected": rejected, "output": None}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if rejected:
            return 1
        return 0

    reader = PdfReader(str(source))
    writer = PdfWriter(clone_from=str(source))
    figures = collect_figures(writer._root_object, page_lookup(writer))
    change_rows: list[dict[str, Any]] = []

    for proposal in accepted:
        kind = proposal["kind"]
        if kind.startswith("figure"):
            figure = figures.get(str(proposal["node_id"]))
            if figure is None:
                rejected.append(
                    {
                        "proposal": proposal,
                        "errors": [f"figure node {proposal['node_id']!r} was not found"],
                    }
                )
                continue
            if not figure["marked_content"]:
                rejected.append(
                    {
                        "proposal": proposal,
                        "errors": ["figure has no reachable marked content"],
                    }
                )
                continue
            field = NameObject("/Alt") if kind == "figure_alt" else NameObject("/ActualText")
            value_key = "new_alt" if kind == "figure_alt" else "new_actual_text"
            old_value = str(figure["object"].get(field)) if field in figure["object"] else None
            new_value = str(proposal[value_key])
            figure["object"][field] = TextStringObject(new_value)
            change_rows.append(
                {
                    **proposal,
                    "old_value": old_value,
                    "new_value": new_value,
                    "target": figure["node_id"],
                    "source_object_id": proposal.get("object_id"),
                    "writer_object_id": figure["object_id"],
                    "marked_content": figure["marked_content"],
                }
            )
        else:
            page_number = int(proposal["page"])
            annotation_index = int(proposal["annotation_index"])
            if not 1 <= page_number <= len(writer.pages):
                rejected.append(
                    {"proposal": proposal, "errors": [f"page {page_number} is out of range"]}
                )
                continue
            annotations = writer.pages[page_number - 1].get("/Annots")
            if annotations is None:
                rejected.append(
                    {"proposal": proposal, "errors": [f"page {page_number} has no annotations"]}
                )
                continue
            try:
                annotation_list = annotations.get_object()
                annotation = annotation_list[annotation_index].get_object()
            except Exception as exc:
                rejected.append(
                    {
                        "proposal": proposal,
                        "errors": [f"could not resolve annotation: {exc}"],
                    }
                )
                continue
            if str(annotation.get("/Subtype")) != "/Link":
                rejected.append(
                    {
                        "proposal": proposal,
                        "errors": ["annotation_content is limited to /Link annotations"],
                    }
                )
                continue
            old_value = str(annotation.get("/Contents")) if "/Contents" in annotation else None
            if proposal.get("expected_old") is not None and old_value != str(proposal["expected_old"]):
                rejected.append(
                    {
                        "proposal": proposal,
                        "errors": [f"expected_old mismatch; current value is {old_value!r}"],
                    }
                )
                continue
            new_value = str(proposal["new_content"])
            annotation[NameObject("/Contents")] = TextStringObject(new_value)
            change_rows.append(
                {
                    **proposal,
                    "old_value": old_value,
                    "new_value": new_value,
                    "target": f"page-{page_number}-annotation-{annotation_index}",
                }
            )

    accepted_ids = {str(proposal.get("id")) for proposal in accepted}
    applied_ids = {str(row.get("id")) for row in change_rows}
    missing = [proposal for proposal in accepted if str(proposal.get("id")) not in applied_ids]
    if missing:
        result = {"accepted": change_rows, "rejected": rejected, "output": None}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1

    before_text = page_texts(source)
    output.parent.mkdir(parents=True, exist_ok=True)
    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            prefix="batch-writes-", suffix=".pdf", dir=output.parent, delete=False
        ) as temp:
            temp_path = Path(temp.name)
            writer.write(temp)
        after_text = page_texts(temp_path)
        if before_text != after_text:
            raise ValueError("page text changed during string writes")
        check = PdfReader(str(temp_path))
        if len(check.pages) != len(reader.pages):
            raise ValueError("page count changed")
        if "/StructTreeRoot" not in check.trailer["/Root"]:
            raise ValueError("structure tree was lost")
        os.replace(temp_path, output)
        temp_path = None
    except Exception as exc:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink()
        print(json.dumps({"error": str(exc), "output": None}, indent=2), file=sys.stderr)
        return 1

    result = {
        "policy": args.policy,
        "source": str(source),
        "output": str(output),
        "applied": change_rows,
        "rejected": rejected,
        "verification": {
            "page_text_unchanged": True,
            "page_count": len(reader.pages),
            "structure_tree_present": True,
        },
    }
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.change_log:
        Path(args.change_log).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
