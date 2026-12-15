#!/usr/bin/env python3
"""Build a read-only inventory of Figure structure nodes.

Usage:
  python3 figure_inventory.py <file.pdf> <output.json>
  python3 figure_inventory.py <file.pdf> <output.json> --layout-json <opendataloader.json>

The output records every /Figure node, its page, existing alternative text,
parent path, marked-content references, and image placement rectangles when
pikepdf is available. It also ingests optional image and text geometry from an
opendataloader JSON file. The script never modifies the PDF.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject, NumberObject

try:
    import pikepdf
except ImportError:
    pikepdf = None


CONTAINERS = {"/Document", "/Part", "/Art", "/Sect", "/Div", "/TOC", "/Index"}


def _page_index(reader: PdfReader) -> dict[int, int]:
    result: dict[int, int] = {}
    for index, page in enumerate(reader.pages, start=1):
        ref = page.indirect_reference
        if ref is not None:
            result[ref.idnum] = index
    return result


def _marked_content_refs(node: Any) -> list[dict[str, Any]]:
    refs: list[dict[str, Any]] = []
    if isinstance(node, ArrayObject) or isinstance(node, list):
        for item in node:
            refs.extend(_marked_content_refs(item))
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


def _walk_structure(
    node: Any,
    role_map: dict[str, str],
    page_lookup: dict[int, int],
    page: int | None,
    parent_path: list[str],
    records: list[dict[str, Any]],
    depth: int = 0,
) -> None:
    if depth > 24:
        return
    if isinstance(node, ArrayObject) or isinstance(node, list):
        for item in node:
            _walk_structure(
                item, role_map, page_lookup, page, parent_path, records, depth + 1
            )
        return
    try:
        obj = node.get_object()
    except Exception:
        return
    if not isinstance(obj, DictionaryObject):
        return

    role_value = obj.get("/S")
    role = str(role_value) if role_value is not None else None
    if role_value is not None and role in role_map:
        role = role_map[role]

    page_ref = obj.get("/Pg")
    if page_ref is not None:
        try:
            resolved_page = page_ref.get_object()
            if resolved_page.indirect_reference is not None:
                page = page_lookup.get(resolved_page.indirect_reference.idnum, page)
        except Exception:
            pass

    path = parent_path + [role or "/?"]
    if role == "/Figure":
        alt = obj.get("/Alt")
        actual_text = obj.get("/ActualText")
        bbox = obj.get("/BBox")
        ref = obj.indirect_reference
        refs = _marked_content_refs(obj.get("/K"))
        records.append(
            {
                "node_id": None,
                "object_id": ref.idnum if ref is not None else None,
                "generation": ref.generation if ref is not None else None,
                "page": page,
                "role": role,
                "parent_path": parent_path,
                "alt": str(alt) if alt is not None else None,
                "actual_text": str(actual_text) if actual_text is not None else None,
                "bbox": [float(v) for v in bbox] if bbox is not None else None,
                "marked_content": refs,
                "mcids": [r["mcid"] for r in refs if r["mcid"] is not None],
            }
        )

    children = obj.get("/K")
    if children is not None:
        _walk_structure(
            children, role_map, page_lookup, page, path, records, depth + 1
        )


def _matrix_multiply(
    left: tuple[float, float, float, float, float, float],
    right: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]:
    a1, b1, c1, d1, e1, f1 = left
    a2, b2, c2, d2, e2, f2 = right
    return (
        a1 * a2 + b1 * c2,
        a1 * b2 + b1 * d2,
        c1 * a2 + d1 * c2,
        c1 * b2 + d1 * d2,
        e1 * a2 + f1 * c2 + e2,
        e1 * b2 + f1 * d2 + f2,
    )


def _transform_bbox(
    matrix: tuple[float, float, float, float, float, float],
) -> list[float]:
    corners = [(0, 0), (1, 0), (0, 1), (1, 1)]
    points = []
    for x, y in corners:
        points.append(
            (
                matrix[0] * x + matrix[2] * y + matrix[4],
                matrix[1] * x + matrix[3] * y + matrix[5],
            )
        )
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return [min(xs), min(ys), max(xs), max(ys)]


def _resource_xobjects(obj: Any) -> dict[str, Any]:
    resources = obj.get("/Resources")
    if resources is None:
        return {}
    xobjects = resources.get("/XObject")
    if xobjects is None:
        return {}
    return {str(name): value for name, value in xobjects.items()}


def _parse_stream(
    pdf: Any,
    stream: Any,
    page_number: int,
    source_kind: str,
    source_id: int | None,
    ctm: tuple[float, float, float, float, float, float],
    marked_context: list[dict[str, Any]],
    placements: list[dict[str, Any]],
    visited: set[tuple[str, int | None]],
) -> None:
    key = (source_kind, source_id)
    if key in visited:
        return
    visited.add(key)

    identity = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    graphics_stack: list[tuple[tuple[float, float, float, float, float, float], list[dict[str, Any]]]] = []
    local_context = list(marked_context)
    try:
        operators = pikepdf.parse_content_stream(stream)
    except Exception:
        return

    resource_owner = stream.obj if hasattr(stream, "obj") else stream

    for operator in operators:
        name = str(operator.operator)
        operands = operator.operands
        if name == "q":
            graphics_stack.append((ctm, list(local_context)))
        elif name == "Q":
            if graphics_stack:
                ctm, local_context = graphics_stack.pop()
        elif name == "cm" and len(operands) == 6:
            values = tuple(float(v) for v in operands)
            ctm = _matrix_multiply(values, ctm)
        elif name == "BDC" and len(operands) == 2:
            tag = str(operands[0])
            payload = operands[1]
            if tag == "/Figure":
                mcid = None
                try:
                    value = payload.get("/MCID")
                    mcid = int(value) if value is not None else None
                except Exception:
                    mcid = None
                local_context.append(
                    {
                        "kind": source_kind,
                        "stream_id": source_id,
                        "mcid": mcid,
                    }
                )
        elif name == "EMC" and local_context:
            local_context.pop()
        elif name == "Do" and len(operands) == 1:
            object_name = str(operands[0])
            xobjects = _resource_xobjects(resource_owner)
            xobject = xobjects.get(object_name)
            if xobject is None:
                continue
            try:
                subtype = str(xobject.get("/Subtype"))
            except Exception:
                continue
            current = dict(local_context[-1]) if local_context else None
            if subtype == "/Image":
                bbox = _transform_bbox(ctm)
                placements.append(
                    {
                        "page": page_number,
                        "bbox": bbox,
                        "marked_content": current,
                        "source_kind": source_kind,
                        "source_id": source_id,
                        "xobject": object_name,
                        "within_figure": current is not None,
                    }
                )
            elif subtype == "/Form":
                matrix = xobject.get("/Matrix")
                if matrix is not None:
                    try:
                        form_ctm = _matrix_multiply(
                            tuple(float(v) for v in matrix), ctm
                        )
                    except Exception:
                        form_ctm = ctm
                else:
                    form_ctm = ctm
                try:
                    child_id = xobject.objgen[0]
                except Exception:
                    child_id = None
                _parse_stream(
                    pdf,
                    xobject,
                    page_number,
                    "form",
                    child_id,
                    form_ctm,
                    local_context,
                    placements,
                    visited,
                )


def _extract_image_placements(path: str, page_count: int) -> list[dict[str, Any]]:
    if pikepdf is None:
        return []

    pdf = pikepdf.open(path)
    placements: list[dict[str, Any]] = []
    identity = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    for index, page in enumerate(pdf.pages, start=1):
        if index > page_count:
            break
        contents = page.obj.get("/Contents")
        if contents is None:
            continue
        _parse_stream(
            pdf,
            page,
            index,
            "page",
            None,
            identity,
            [],
            placements,
            set(),
        )
    pdf.close()
    return placements


def _walk_layout_json(node: Any, images: list[dict[str, Any]], text: list[dict[str, Any]], parent: str | None = None) -> None:
    if isinstance(node, list):
        for item in node:
            _walk_layout_json(item, images, text, parent)
        return
    if not isinstance(node, dict):
        return
    node_type = node.get("type")
    bbox = node.get("bounding box")
    page = node.get("page number")
    if node_type == "image" and isinstance(bbox, list):
        images.append(
            {
                "layout_id": node.get("id"),
                "page": page,
                "bbox": [float(v) for v in bbox],
                "parent_type": parent,
            }
        )
    if node_type in {"caption", "paragraph", "text block", "heading"} and isinstance(bbox, list):
        content = node.get("content")
        if isinstance(content, str) and content.strip():
            text.append(
                {
                    "layout_id": node.get("id"),
                    "page": page,
                    "type": node_type,
                    "bbox": [float(v) for v in bbox],
                    "content": content.strip(),
                }
            )
    for key in ("kids", "rows", "cells", "list items"):
        if key in node:
            _walk_layout_json(node[key], images, text, node_type)


def _caption_candidates(text_nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    prefixes = (
        "figure ",
        "fig. ",
        "fig ",
        "plate ",
        "map ",
        "chart ",
        "image ",
        "table ",
        "exhibit ",
        "extended data ",
        "panel ",
    )
    candidates = []
    for item in text_nodes:
        content = item["content"]
        if content.casefold().startswith(prefixes):
            candidates.append(item)
    return candidates


def _caption_candidates_from_pdf(reader: PdfReader) -> list[dict[str, Any]]:
    prefixes = ("figure ", "fig. ", "fig ", "plate ", "map ", "chart ", "image ", "table ", "exhibit ", "extended data ", "panel ")
    candidates: list[dict[str, Any]] = []
    for page_number, page in enumerate(reader.pages, start=1):
        try:
            lines = [line.strip() for line in (page.extract_text() or "").splitlines()]
        except Exception:
            continue
        for index, line in enumerate(lines):
            if not line.casefold().startswith(prefixes):
                continue
            content_lines = [line]
            for following in lines[index + 1 :]:
                if not following or following.casefold().startswith(prefixes):
                    break
                content_lines.append(following)
            content = " ".join(content_lines)
            if content:
                candidates.append(
                    {
                        "page": page_number,
                        "type": "caption",
                        "bbox": None,
                        "content": content,
                        "source": "pdf_text_layer",
                    }
                )
    return candidates


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("output")
    parser.add_argument("--layout-json", help="opendataloader JSON output")
    args = parser.parse_args()

    reader = PdfReader(args.pdf)
    root = reader.trailer["/Root"]
    page_lookup = _page_index(reader)
    role_map: dict[str, str] = {}
    if "/RoleMap" in root:
        raw_role_map = root["/RoleMap"].get_object()
        role_map = {str(key): str(value) for key, value in raw_role_map.items()}

    figures: list[dict[str, Any]] = []
    if "/StructTreeRoot" in root:
        struct_root = root["/StructTreeRoot"].get_object()
        _walk_structure(
            struct_root.get("/K"), role_map, page_lookup, None, [], figures
        )

    for page_number in sorted({f["page"] for f in figures if f["page"] is not None}):
        sequence = 0
        for figure in figures:
            if figure["page"] == page_number:
                sequence += 1
                figure["node_id"] = f"p{page_number:03d}-fig-{sequence:03d}"

    placements = _extract_image_placements(args.pdf, len(reader.pages))
    by_key: dict[tuple[int, int | None, int | None], list[dict[str, Any]]] = {}
    for placement in placements:
        marked = placement.get("marked_content")
        if not marked:
            continue
        key = (placement["page"], marked.get("stream_id"), marked.get("mcid"))
        by_key.setdefault(key, []).append(placement)

    for figure in figures:
        matched = []
        for ref in figure["marked_content"]:
            key = (figure["page"], ref.get("stream_id"), ref.get("mcid"))
            matched.extend(by_key.get(key, []))
        figure["image_placements"] = [
            {
                "bbox": item["bbox"],
                "source_kind": item["source_kind"],
                "source_id": item["source_id"],
                "xobject": item["xobject"],
            }
            for item in matched
        ]
        figure["geometry_status"] = "placed" if matched else "unresolved"

    layout_images: list[dict[str, Any]] = []
    layout_text: list[dict[str, Any]] = []
    if args.layout_json:
        with open(args.layout_json, encoding="utf-8") as handle:
            layout = json.load(handle)
        _walk_layout_json(layout.get("kids"), layout_images, layout_text)

    result = {
        "file": args.pdf,
        "pages": len(reader.pages),
        "figure_count": len(figures),
        "placement_count": len(placements),
        "unresolved_geometry_count": sum(
            f["geometry_status"] == "unresolved" for f in figures
        ),
        "caption_candidates": _caption_candidates(layout_text) + _caption_candidates_from_pdf(reader),
        "layout_images": layout_images,
        "layout_text": layout_text,
        "figures": figures,
    }
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, ensure_ascii=False, default=str)
    print(
        f"wrote {args.output}: {len(figures)} figures, "
        f"{len(placements)} image placements, "
        f"{result['unresolved_geometry_count']} unresolved geometry"
    )


if __name__ == "__main__":
    main()
