"""Apply user-approved Tier 2 drafts to a copy (state-toolonly.pdf -> working-approved.pdf).

- Grounded alt drafts for figures on pages with unambiguous same-page captions
  (p2 = Fig.1 panels, p24 = graphical summary), labeled AI draft in the logs.
- Grounded accessible names for the 63 "Annotation" link placeholders from
  visible anchor text (citation superscripts).
Every write is logged individually with revert info.
"""
import json
import pikepdf

SRC = "working-approved.pdf"
DST = "working-approved2.pdf"

FIG_DRAFTS = {
    2: "Figure 1 panel: Comprehensive characterization of histone Kpy",
    4: "Figure 2 panel: SIRT3 removes histone Kpy both in vitro and in cells",
    6: "Figure 3 panel: Identification of HAT1 and p300 as Kpy writers",
    14: "Extended Data Figure 1 panel: MS/MS spectra of histone Kpy peptides in MCF-7 cells",
    16: "Extended Data Figure 2 panel: Kpy is dynamically regulated by metabolic perturbations of pyruvate and glycolysis and is elevated in ESCC tumor tissues",
    18: "Extended Data Figure 3 panel: SIRT3 removes histone Kpy both in vitro and in cells (Related to Fig. 2)",
    20: "Extended Data Figure 4 panel: The reduction of HAT1 and p300 leads to a decrease in global Kpy levels (Related to Fig. 3)",
    21: "Extended Data Figure 5 panel: Systematic screening of candidate acetyltransferases for Kpy modification (Related to Fig. 3)",
    22: "Extended Data Figure 6 panel: RNA-seq analysis of 2-DG-treated HEK293 cells (Related to Fig. 4)",
    24: "Graphical summary panel: Kpy dynamic regulation and enzymatic control by SIRT3, HAT1, and p300",
}

def normalize_anchor(t):
    return t.replace("\u0152", "\u2013").strip()

def draft_link_name(anchor):
    a = normalize_anchor(anchor)
    if not a:
        return None
    prefix = "Citations" if ("," in a or "\u2013" in a) else "Citation"
    return f"{prefix} {a}"

ANCHORS = {}
with open("link-anchors.json") as f:
    for key, val in json.load(f).items():
        pg, num, gen = key.split(":")
        ANCHORS[(int(pg), (int(num), int(gen)))] = val

pdf = pikepdf.open(SRC)
page_index = {pg.objgen: i for i, pg in enumerate(pdf.pages)}
changes = []

def walk(node, out):
    if not isinstance(node, pikepdf.Dictionary):
        return
    s = str(node.get("/S", ""))
    pg = node.get("/Pg")
    pgnum = page_index.get(pg.objgen) + 1 if pg is not None else None
    if s == "/Figure" and pgnum in FIG_DRAFTS:
        out.append(("figure", node, pgnum))
    elif s == "/Link" and str(node.get("/Alt", "")) == "Annotation":
        out.append(("link", node, pgnum))  # none expected on re-run
    k = node.get("/K")
    if k is None:
        return
    if isinstance(k, pikepdf.Array):
        items = list(k)
    else:
        items = [k]
    for it in items:
        walk(it, out)

elems = []
st = pdf.Root.StructTreeRoot
for top in st.K:
    walk(top, elems)

n_fig = 0
n_link = 0
for kind, node, pgnum in elems:
    if kind == "figure":
        old = str(node.get("/Alt", ""))
        if not old.startswith("image "):
            continue
        new = FIG_DRAFTS[pgnum]
        node.Alt = pikepdf.String(new)
        n_fig += 1
        changes.append({"item": f"Figure alt draft (AI draft - human review required)",
                        "type": "struct /Alt", "page": pgnum,
                        "objgen": list(node.objgen), "old": old, "new": new,
                        "revert": "restore /Alt from this row or from state-toolonly.pdf"})
    else:
        anchor = None
        k = node.get("/K")
        items = list(k) if isinstance(k, pikepdf.Array) else [k]
        annot = None
        for it in items:
            if isinstance(it, pikepdf.Dictionary) and str(it.get("/Type", "")) == "/OBJR":
                annot = it.get("/Obj")
        # anchor text lives in this link's MCID blocks; recover from pypdf map
        anchor = ANCHORS.get((pgnum, tuple(node.objgen)))
        name = draft_link_name(anchor) if anchor else None
        if name is None:
            continue
        old_alt = str(node.get("/Alt", ""))
        node.Alt = pikepdf.String(name)
        entry = {"item": "Link name draft (AI draft - human review required)",
                 "type": "struct /Alt", "page": pgnum,
                 "objgen": list(node.objgen), "old": old_alt, "new": name,
                 "revert": "restore /Alt from this row or from state-toolonly.pdf"}
        if annot is not None:
            ao = annot
            old_c = str(ao.get("/Contents", ""))
            ao.Contents = pikepdf.String(name)
            entry["also"] = {"type": "annot /Contents", "objgen": list(ao.objgen),
                             "old": old_c, "new": name}
        n_link += 1
        changes.append(entry)

pdf.save(DST)
import os
os.replace(DST, "working-approved.pdf")
with open("changelog-approved-tier2.json", "w") as f:
    json.dump(changes, f, indent=1, ensure_ascii=False)
print(f"applied: {n_fig} figure alt drafts, {n_link} link name drafts")
