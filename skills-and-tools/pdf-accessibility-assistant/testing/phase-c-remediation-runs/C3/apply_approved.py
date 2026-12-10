#!/usr/bin/env python3
"""Apply user-approved string-level Tier 2 decisions (state-toolonly.pdf -> working-approved.pdf).

Only safe string writes on the existing tree (C1/C2 precedent):
- Figure p.4 /Alt: approved grounded Figure 1 draft (AI draft - human review required).

Everything structural (headings, TH retags, artifacts, captions, Figure 2
tagging) is NOT applied in-PDF; approved values live in acrobat-handoff.md.
"""
import json

import pikepdf

SRC = "state-toolonly.pdf"
DST = "working-approved.pdf"

FIG_ALTS = {
    4: "Site and structural system diagram of the Safety Assessment Center of the BJTU Xiong'an Campus, "
       "drawn with X-Y axes and a north orientation arrow; the hatched area marks the building site.",
}

pdf = pikepdf.open(SRC)
page_index = {pg.objgen: i for i, pg in enumerate(pdf.pages)}
changes = []


def walk(node):
    if not isinstance(node, pikepdf.Dictionary):
        return
    s = str(node.get("/S", ""))
    pg = node.get("/Pg")
    pgnum = page_index.get(pg.objgen) + 1 if pg is not None else None
    if s == "/Figure" and pgnum in FIG_ALTS:
        old = str(node.get("/Alt", "")) if "/Alt" in node else None
        new = FIG_ALTS[pgnum]
        node.Alt = pikepdf.String(new)
        changes.append({
            "change": f"Figure /Alt on page {pgnum}",
            "old": old,
            "new": new,
            "label": "AI draft - human review required",
            "grounding": "caption 'Figure 1: The structural system of the Safety Assessment center' (p.4) + embedded X/Y/North labels",
            "revert": "restore /Alt from state-toolonly.pdf",
        })
    k = node.get("/K")
    if k is None:
        return
    items = list(k) if isinstance(k, pikepdf.Array) else [k]
    for it in items:
        walk(it)


st = pdf.Root.StructTreeRoot
for top in st.K:
    walk(top)

pdf.save(DST)
with open("changelog-approved-tier2.json", "w") as f:
    json.dump(changes, f, indent=2)
print(json.dumps(changes, indent=2))
