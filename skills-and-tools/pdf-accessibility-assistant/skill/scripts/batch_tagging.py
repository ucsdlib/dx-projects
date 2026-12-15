#!/usr/bin/env python3
"""Generate and select a tagged-PDF candidate using reading-order evidence.

Usage:
  python3 batch_tagging.py <source.pdf> --output-dir /path/to/tagging
  [--allow-provisional]

The script runs the external tagging engine twice: once with its default
reading order and once with `--reading-order off`. It compares the ordered JSON
text blocks. It selects the default when variants agree. If they differ only on
multi-column pages, it selects `off`, matching the layout evidence from earlier
probes. Any disagreement on a single-column or unknown-layout page is held for
review. In provisional mode, that ambiguity selects `off`, marks the result as
provisional, and returns success so the caller can disclose the uncertainty.
The script never changes the source PDF.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


NESTED_KEYS = ("kids", "rows", "cells", "list items", "list_items", "children")


def normalized_text(value: Any) -> str:
    if isinstance(value, list):
        value = " ".join(str(item) for item in value)
    return re.sub(r"[^a-z0-9]+", " ", str(value or "").casefold()).strip()


def flatten_nodes(node: Any, parent: str | None = None) -> list[dict[str, Any]]:
    if isinstance(node, list):
        result: list[dict[str, Any]] = []
        for item in node:
            result.extend(flatten_nodes(item, parent))
        return result
    if not isinstance(node, dict):
        return []
    node_type = str(node.get("type") or parent or "")
    result = []
    content = node.get("content")
    if content and node.get("page number") is not None and node.get("bounding box"):
        result.append(
            {
                "page": int(node["page number"]),
                "type": node_type,
                "bbox": [float(value) for value in node["bounding box"]],
                "content": content,
            }
        )
    for key in NESTED_KEYS:
        if key in node:
            result.extend(flatten_nodes(node[key], node_type))
    return result


def page_sequences(nodes: list[dict[str, Any]]) -> dict[int, list[dict[str, Any]]]:
    pages: dict[int, list[dict[str, Any]]] = {}
    for node in nodes:
        pages.setdefault(node["page"], []).append(node)
    return pages


def has_multiple_columns(boxes: list[dict[str, Any]]) -> bool:
    candidates = [
        box
        for box in boxes
        if box["bbox"][2] - box["bbox"][0] >= 40
        and box["bbox"][3] - box["bbox"][1] >= 4
    ]
    for index, left in enumerate(candidates):
        for right in candidates[index + 1 :]:
            left_x0, left_y0, left_x1, left_y1 = left["bbox"]
            right_x0, right_y0, right_x1, right_y1 = right["bbox"]
            vertical_overlap = min(left_y1, right_y1) - max(left_y0, right_y0)
            shortest_height = min(left_y1 - left_y0, right_y1 - right_y0)
            horizontal_gap = max(left_x0, right_x0) - min(left_x1, right_x1)
            if (
                vertical_overlap > shortest_height * 0.2
                and horizontal_gap > 5
                and (left_x1 <= right_x0 + 2 or right_x1 <= left_x0 + 2)
            ):
                return True
    return False


def find_output(directory: Path, suffix: str) -> Path | None:
    matches = sorted(directory.glob(suffix))
    return matches[0] if matches else None


def run_variant(
    source: Path,
    output_root: Path,
    variant: str,
) -> tuple[Path | None, Path | None, str]:
    directory = output_root / variant
    directory.mkdir(parents=True, exist_ok=True)
    command = [
        shutil.which("opendataloader-pdf") or "opendataloader-pdf",
        "-o", str(directory),
        "-f", "json,tagged-pdf",
        "-q",
        "--image-output", "off",
        "--reading-order", variant,
        str(source),
    ]
    completed = subprocess.run(command, capture_output=True, text=True)
    if completed.returncode != 0:
        return None, None, completed.stderr.strip() or f"engine exited {completed.returncode}"
    json_path = find_output(directory, "*.json")
    tagged_path = find_output(directory, "*tagged*.pdf")
    if tagged_path is None:
        tagged_paths = [path for path in directory.glob("*.pdf") if path.suffix == ".pdf"]
        tagged_path = tagged_paths[0] if tagged_paths else None
    if json_path is None or tagged_path is None:
        return None, None, "engine did not produce both JSON and tagged-PDF outputs"
    return json_path, tagged_path, ""


def load_sequences(json_path: Path) -> dict[int, list[dict[str, Any]]]:
    with json_path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    return page_sequences(flatten_nodes(payload.get("kids", [])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--allow-provisional", action="store_true")
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    output_root = Path(args.output_dir).expanduser().resolve()
    if not source.is_file():
        print(f"Source is not a file: {source}", file=sys.stderr)
        return 2
    if not shutil.which("opendataloader-pdf"):
        print(json.dumps({"status": "blocked", "reason": "opendataloader-pdf is unavailable"}, indent=2))
        return 1

    output_root.mkdir(parents=True, exist_ok=True)
    variants: dict[str, dict[int, list[dict[str, Any]]]] = {}
    tagged_candidates: dict[str, Path] = {}
    layout_candidates: dict[str, Path] = {}
    errors: list[str] = []
    for variant in ("xycut", "off"):
        json_path, tagged_path, error = run_variant(source, output_root, variant)
        if error or json_path is None or tagged_path is None:
            errors.append(f"{variant}: {error or 'missing output'}")
            continue
        variants[variant] = load_sequences(json_path)
        tagged_candidates[variant] = tagged_path
        layout_candidates[variant] = json_path

    if len(variants) != 2:
        result = {"status": "blocked", "reason": "could not generate both variants", "errors": errors}
        (output_root / "tagging-selection.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 1

    default_pages = variants["xycut"]
    off_pages = variants["off"]
    page_numbers = sorted(set(default_pages) | set(off_pages))
    differing_pages: list[int] = []
    layout: dict[int, str] = {}
    for page in page_numbers:
        default_text = " ".join(normalized_text(node.get("content")) for node in default_pages.get(page, []))
        off_text = " ".join(normalized_text(node.get("content")) for node in off_pages.get(page, []))
        if default_text != off_text:
            differing_pages.append(page)
            layout[str(page)] = (
                "multi-column"
                if has_multiple_columns(default_pages.get(page, []) + off_pages.get(page, []))
                else "single-column-or-unknown"
            )

    selected_variant: str | None = None
    status = "ambiguous"
    reason = ""
    if not differing_pages:
        selected_variant = "xycut"
        status = "selected"
        reason = "both reading-order variants produced the same ordered text"
    elif all(layout.get(str(page)) == "multi-column" for page in differing_pages):
        selected_variant = "off"
        status = "selected"
        reason = (
            "variants differ only on multi-column pages; off preserves column flow "
            "as validated in the 2026-12-10 reading-order probe"
        )
    else:
        reason = "reading-order variants disagree on one or more single-column or unknown-layout pages"
        if args.allow_provisional:
            selected_variant = "off"
            status = "provisional"
            reason = (
                "reading-order variants disagree on one or more single-column or "
                "unknown-layout pages; provisional off candidate selected and disclosed"
            )

    selected_path: str | None = None
    selected_layout_path: str | None = None
    if selected_variant:
        selected_path = str(output_root / "tagged-candidate.pdf")
        selected_layout_path = str(output_root / "selected-layout.json")
        shutil.copy2(tagged_candidates[selected_variant], selected_path)
        shutil.copy2(layout_candidates[selected_variant], selected_layout_path)

    result = {
        "status": status,
        "selected_variant": selected_variant,
        "selected_candidate": selected_path,
        "selected_layout_json": selected_layout_path,
        "reason": reason,
        "differing_pages": differing_pages,
        "page_layout": layout,
        "engine_errors": errors,
        "source": str(source),
    }
    (output_root / "tagging-selection.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if status in {"selected", "provisional"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
