#!/usr/bin/env python3
"""Apply user-approved Tier 2 decisions to a copy (state-toolonly.pdf -> working-approved.pdf).

- Proposal 6: cover alt draft as written (AI draft - human review required).
- Proposals 7-8: empty /Alt on the decorative blank-page and title-page scans.
Structural edits (headings, artifacts, p1 reading order) are NOT applied in-PDF;
they are recorded as approved values in acrobat-handoff.md.
"""
import json
import pikepdf

SRC = "state-toolonly.pdf"
DST = "working-approved.pdf"

FIG_ALTS = {
    1: "Book cover: Principles of Bioseparations Engineering, by Raja Ghosh, published by World Scientific, 2006.",
    2: "",
    3: "",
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
            "new": new if new else "(empty - decorative, approved)",
            "label": "AI draft - human review required" if pgnum == 1 else "decorative - approved empty",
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
