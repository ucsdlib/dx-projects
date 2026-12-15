#!/usr/bin/env python3
"""Aggregate per-item results into a batch summary, review queue, and notes.

Usage:
  python3 batch_report.py batch-manifest.json [--library-contact "..."]

The script reads immutable per-item result files. It does not process PDFs. In
best-effort autonomous runs it creates one plain-language accessibility status
note per completed document for staff to send.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def count_changes(rows: list[dict[str, Any]]) -> dict[str, int]:
    return dict(Counter(str(row.get("kind") or row.get("field") or "change") for row in rows))


def plain_change_name(name: str) -> str:
    mapping = {
        "figure_alt": "figure alternative text",
        "figure_actual_text": "figure replacement text",
        "annotation_content": "link annotations",
        "/Title": "document title",
        "/Lang": "document language",
        "/MarkInfo /Marked": "tagged-structure claim",
        "/ViewerPreferences /DisplayDocTitle": "document title in the window title bar",
        "/Pages /Tabs": "annotation tab order",
        "XMP pdfuaid:part": "PDF/UA identification metadata",
    }
    return mapping.get(name, name.replace("_", " "))


def page_clause(pages: list[int], singular: str, plural: str) -> str:
    page_list = ", ".join(str(page) for page in pages)
    if len(pages) == 1:
        return f"Page {page_list} {singular}"
    return f"Pages {page_list} {plural}"


def status_note(
    item: dict[str, Any],
    result: dict[str, Any],
    library_contact: str | None,
) -> str:
    title = (
        result.get("title")
        or item.get("expected_title")
        or (item.get("profile") or {}).get("title")
        or Path(item["source"]).name
    )
    improvements = count_changes(result.get("tier1_changes", []))
    for kind, count in count_changes(result.get("class_b_changes", [])).items():
        improvements[kind] = improvements.get(kind, 0) + count
    fallbacks = [
        row
        for row in result.get("class_b_changes", [])
        if str(row.get("proposal_class")) == "caption_fallback"
    ]
    rejected = result.get("class_b_rejected", [])
    ocr_pages = result.get("ocr_required_pages") or []
    provisional = result.get("provisional_reading_order") is True
    processed_placeholders = result.get("verification", {}).get(
        "placeholders_on_processed_pages"
    )
    ocr_placeholders = result.get("verification", {}).get(
        "placeholders_on_ocr_required_pages"
    )
    lines = [
        "Accessibility status for this document",
        "",
        f"Document: {title}",
        "",
        "This PDF received automated accessibility improvements. It has not been",
        "fully remediated and has not been certified as accessible.",
        "",
        "What was improved automatically:",
    ]
    if improvements:
        for kind, count in sorted(improvements.items()):
            lines.append(f"- {plain_change_name(kind)}: {count}")
    else:
        lines.append("- Basic document settings were reviewed; no additional automatic writes were needed.")

    lines.extend(["", "What remains incomplete or uncertain:"])
    if fallbacks:
        description_count = len(fallbacks)
        description_verb = "uses" if description_count == 1 else "use"
        description_noun = "description" if description_count == 1 else "descriptions"
        lines.append(
            f"- {description_count} figure {description_noun} {description_verb} the"
            " printed caption or an honest unavailable statement because a complete"
            " description could not be confidently generated."
        )
    if rejected:
        change_count = len(rejected)
        change_noun = "change" if change_count == 1 else "changes"
        change_verb = "was" if change_count == 1 else "were"
        lines.append(
            f"- {change_count} proposed {change_noun} {change_verb} held for review and not applied."
        )
    if ocr_pages:
        lines.append(
            f"- {page_clause(ocr_pages, 'still needs', 'still need')} OCR or a"
            " source-document review before this document should be treated as fully"
            " accessible."
        )
    if ocr_placeholders:
        page_reference = "that page" if len(ocr_pages) == 1 else "those pages"
        page_verb = "needs" if len(ocr_pages) == 1 else "need"
        lines.append(
            f"- {page_clause(ocr_pages, 'has', 'have')} generated figure text that was"
            f" not reviewed because {page_reference} also {page_verb} OCR."
        )
    if processed_placeholders:
        lines.append(
            f"- {processed_placeholders} figure placeholders remain on processed pages."
        )
    if provisional:
        lines.append(
            "- The document's reading order was provisionally selected by the assistant"
            " because reading-order variants disagreed. A person must check whether the"
            " content reads in a logical order."
        )
    if not fallbacks and not rejected and not provisional:
        lines.append("- Automated checks did not identify a specific remaining item, but human review is still recommended.")

    if result.get("status") == "quarantined":
        lines.append(
            "- The automated process retained this PDF, but it did not pass every"
            " automated check. Do not deliver it without expert review."
        )

    contact = library_contact or "the library that supplied this document"
    lines.extend(
        [
            "",
            "If you need this content in another format, or if parts of the document",
            f"are still difficult to use, please contact: {contact}",
            "",
            "This document may have originated from a publisher. If you would like to",
            "report an accessibility issue to the publisher as well, use the publisher's",
            "official accessibility or support contact. This note does not decide who is",
            "legally responsible for remediation.",
        ]
    )
    publisher_contact = item.get("publisher_contact")
    if publisher_contact:
        lines.extend(["", f"Publisher contact provided by staff: {publisher_contact}"])
    return "\n".join(lines) + "\n"


def action_for(item: dict[str, Any], result: dict[str, Any] | None, policy: str) -> str:
    if result is None or result.get("status") not in {"completed", "completed_partial", "quarantined"}:
        if result and result.get("status") == "completed_partial":
            return "review before delivery"
        return "blocked or needs setup"
    if result.get("status") == "quarantined":
        return "review before delivery" if (result.get("artifacts") or {}).get("improved_pdf") else "blocked or needs setup"
    if result.get("status") == "completed_partial":
        return "review before delivery"
    if policy == "best-effort":
        if result.get("provisional_reading_order") is True:
            return "review before delivery"
        return "delivery-eligible with accessibility status note"
    return "ready for reviewer acceptance"


def readiness_tier(result: dict[str, Any] | None) -> str:
    if result is None:
        return "Blocked"
    status = str(result.get("status"))
    if result.get("provisional_reading_order") is True:
        return "Intensive review"
    if status == "completed":
        if result.get("class_b_rejected") or any(
            str(row.get("proposal_class")) == "caption_fallback"
            for row in result.get("class_b_changes", [])
        ) or result.get("ocr_required_pages"):
            return "Moderate"
        return "Light-check"
    if status == "completed_partial":
        return "Intensive review"
    if status == "quarantined" and (result.get("artifacts") or {}).get("improved_pdf"):
        return "Intensive review"
    return "Blocked"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    parser.add_argument("--library-contact")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).expanduser().resolve()
    with manifest_path.open(encoding="utf-8") as handle:
        manifest = json.load(handle)
    library_contact = args.library_contact or manifest.get("library_contact")
    policy = str(manifest.get("policy"))
    rows: list[dict[str, Any]] = []
    notes: list[str] = []
    tier_order = {"Light-check": 0, "Moderate": 1, "Intensive review": 2, "Blocked": 3}
    for item in manifest.get("items", []):
        item_dir = manifest_path.parent / "items" / item["item_id"]
        result_path = item_dir / "result.json"
        result = None
        if result_path.exists():
            with result_path.open(encoding="utf-8") as handle:
                result = json.load(handle)
        if result is None:
            result = {
                "item_id": item["item_id"],
                "status": "blocked",
                "review_reason": "; ".join(item.get("blockers", [])) or "not processed",
                "artifacts": {},
            }
        timing = result.get("timing") or {}
        process_seconds = timing.get("elapsed_seconds")
        note_path = ""
        deliverable_or_retained = result.get("status") in {"completed", "completed_partial"} or (
            result.get("status") == "quarantined"
            and (result.get("artifacts") or {}).get("improved_pdf")
        )
        if deliverable_or_retained and policy == "best-effort":
            note_path = str(item_dir / "accessibility-status-note.txt")
            (item_dir / "accessibility-status-note.txt").write_text(
                status_note(item, result, library_contact), encoding="utf-8"
            )
        action = action_for(item, result, policy)
        reason = (result or {}).get("review_reason") or "; ".join(item.get("blockers", [])) or "not processed"
        held = len((result or {}).get("class_b_rejected", []))
        tier = readiness_tier(result)
        rows.append(
            {
                "item_id": item["item_id"],
                "source": item.get("source", ""),
                "workflow": item.get("workflow", ""),
                "priority": item.get("priority", ""),
                "status": (result or {}).get("status", "not processed"),
                "readiness_tier": tier,
                "action": action,
                "process_time_seconds": process_seconds,
                "review_reason": reason,
                "held_proposals": held,
                "improved_path": ((result or {}).get("artifacts") or {}).get("improved_pdf", ""),
                "status_note_path": note_path,
            }
        )
        if note_path:
            notes.append(note_path)

    rows.sort(key=lambda row: (tier_order.get(row["readiness_tier"], 99), str(row["item_id"])))
    fields = [
        "item_id", "source", "workflow", "priority", "status", "readiness_tier", "action",
        "process_time_seconds", "review_reason", "held_proposals", "improved_path",
        "status_note_path",
    ]
    write_csv(manifest_path.parent / "review-queue.csv", rows, fields)
    report = {
        "run_id": manifest.get("run_id"),
        "mode": manifest.get("mode"),
        "policy": policy,
        "items": rows,
        "timing": {
            "total_process_seconds": sum(
                row["process_time_seconds"]
                for row in rows
                if isinstance(row.get("process_time_seconds"), (int, float))
            ),
        },
        "generated_note": "Batch outputs are assistant-improved and pending review; not approved or compliant.",
    }
    (manifest_path.parent / "batch-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    counts = Counter(row["action"] for row in rows)
    tier_counts = Counter(row["readiness_tier"] for row in rows)
    summary = [
        "# Batch Accessibility Review",
        "",
        f"- Run: {manifest.get('run_id')}",
        f"- Mode: {manifest.get('mode')}",
        f"- Policy: {policy}",
        "- All outputs are **assistant-improved and pending review**. None are approved or compliant.",
        "",
        "## Actions",
        "",
    ]
    for action, count in sorted(counts.items()):
        summary.append(f"- {action}: {count}")
    summary.extend(["", "## Readiness tiers", ""])
    for tier in ("Light-check", "Moderate", "Intensive review", "Blocked"):
        summary.append(f"- {tier}: {tier_counts.get(tier, 0)}")
    total_process_seconds = sum(
        row["process_time_seconds"]
        for row in rows
        if isinstance(row.get("process_time_seconds"), (int, float))
    )
    if total_process_seconds:
        summary.extend(["", "## Processing time", ""])
        summary.append(f"- Total item processing time: {total_process_seconds:.3f} seconds")
    summary.extend(["", "## Items", ""])
    for tier in ("Light-check", "Moderate", "Intensive review", "Blocked"):
        tier_rows = [row for row in rows if row["readiness_tier"] == tier]
        if not tier_rows:
            continue
        summary.append(f"### {tier}")
        for row in tier_rows:
            seconds = row.get("process_time_seconds")
            time_text = f"; {seconds:.3f}s" if isinstance(seconds, (int, float)) else ""
            summary.append(
                f"- `{row['item_id']}`: {row['status']}; {row['action']}; {row['review_reason']}{time_text}"
            )
    if notes:
        summary.extend(["", "## Recipient-facing notes", ""])
        summary.extend(f"- {note}" for note in notes)
    (manifest_path.parent / "batch-summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print(f"Updated {manifest_path.parent / 'batch-summary.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
    if provisional:
        lines.append(
            "- The document's reading order was provisionally selected by the assistant"
            " because reading-order variants disagreed. A person must check whether the"
            " content reads in a logical order."
        )
