#!/usr/bin/env python3
"""Extract text by marked-content ID for review of the auto-generated tag tree."""
import json
from pathlib import Path

import pikepdf

PDF = Path("state-toolonly.pdf")
OUT = Path("marked-text-by-mcid.json")


def string_text(value):
    if isinstance(value, pikepdf.String):
        return str(value)
    if isinstance(value, (list, pikepdf.Array)):
        return "".join(string_text(item) for item in value)
    return ""


def decode_page(page):
    runs = {}
    current = None
    for operands, operator in pikepdf.parse_content_stream(page):
        name = str(operator)
        if name in ("BDC", "BMC") and operands:
            dictionary = operands[1] if len(operands) > 1 else None
            if dictionary is not None:
                mcid = dictionary.get("/MCID")
                if mcid is not None:
                    current = int(mcid)
                    runs.setdefault(current, [])
        elif name == "EMC":
            current = None
        elif current is not None and name in ("Tj", "TJ", "'", '"'):
            if name == "TJ":
                runs[current].append(string_text(operands[0]))
            elif name in ("'", '"'):
                runs[current].append(string_text(operands[-1]))
            else:
                runs[current].append(string_text(operands[0]))
    return {mcid: "".join(parts).strip() for mcid, parts in runs.items()}


with pikepdf.open(PDF) as pdf:
    all_runs = {number: decode_page(page) for number, page in enumerate(pdf.pages, 1)}

OUT.write_text(json.dumps(all_runs, ensure_ascii=False, indent=2))
for page, runs in all_runs.items():
    for mcid, text in sorted(runs.items()):
        print(f"p{page} mcid={mcid:02d} {text!r}")
