#!/usr/bin/env python3
"""Apply reviewer-approved structure-element attribute changes for C4."""

import json
from pathlib import Path

import pikepdf


SOURCE = Path("state-toolonly.pdf")
CANDIDATE = Path("state-approved-candidate.pdf")
ALT = (
    "Scanned page of a typed one-page letter from Lamont Geological Observatory "
    "to Dr. H. W. Menard at Scripps Institution of Oceanography, dated "
    "October 7, 1966, about planned oceanographic expeditions."
)
RETAGS = {8: "/P", 12: "/P", 13: "/P"}


def main() -> None:
    with pikepdf.open(SOURCE) as pdf:
        doc = pdf.Root.StructTreeRoot.K[0]
        if str(doc.get("/S")) != "/Document":
            raise RuntimeError("Expected /Document at the root of the structure tree")
        changes = []
        figure = doc.K[0]
        if str(figure.get("/S")) != "/Figure":
            raise RuntimeError("Expected /Figure as the first document child")
        old_alt = str(figure.get("/Alt", ""))
        figure.Alt = ALT
        changes.append(
            {"field": "Figure /Alt", "mcid": 0, "old": old_alt, "new": ALT}
        )
        for index, new_type in RETAGS.items():
            element = doc.K[index]
            old_type = str(element.get("/S"))
            mcids = [int(v) for v in element.get("/K", [])]
            if mcids != [index]:
                raise RuntimeError(f"Unexpected children at tree index {index}: {mcids}")
            element.S = pikepdf.Name(new_type)
            changes.append(
                {
                    "field": "Structure element /S",
                    "mcid": index,
                    "old": old_type,
                    "new": new_type,
                }
            )
        pdf.save(CANDIDATE)
    Path("changelog-approved-tags.json").write_text(
        json.dumps(changes, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
