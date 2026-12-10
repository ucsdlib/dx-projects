"""Ad-hoc provenance script: dump tag-tree details for the tag-review manifest."""
import json
from pypdf import PdfReader
from pypdf.generic import DictionaryObject, ArrayObject

SRC = "state-toolonly.pdf"
r = PdfReader(SRC)
root = r.trailer["/Root"]
st = root["/StructTreeRoot"].get_object()
rolemap = st.get("/RoleMap")
rolemap_out = {}
if rolemap:
    rolemap_out = {str(k): str(v) for k, v in rolemap.get_object().items()}

page_ids = {}
for i, p in enumerate(r.pages):
    try:
        page_ids[p.indirect_reference.idnum] = i + 1
    except Exception:
        pass

def page_of(node):
    pg = node.get("/Pg")
    if pg is None:
        return None
    try:
        return page_ids.get(pg.idnum)
    except Exception:
        return None

def kids(node):
    k = node.get("/K")
    if k is None:
        return []
    k = k.get_object()
    if isinstance(k, ArrayObject):
        return [x.get_object() for x in k]
    return [k.get_object()]

def element_text(node):
    # resolve marked-content refs to find text via page content is heavy;
    # instead use ActualText/Alt if present, else accumulate children
    parts = []
    def rec(n, depth=0):
        if depth > 12 or not isinstance(n, DictionaryObject):
            return
        at = n.get("/ActualText")
        if at:
            parts.append(str(at))
            return
        for c in kids(n):
            if isinstance(c, DictionaryObject) and "/S" in c:
                rec(c, depth + 1)
            elif isinstance(c, DictionaryObject) and "/StmF" not in c:
                # MCRef dict: /Type /MCR with /Stm /MCID
                mcid = c.get("/MCID")
                if mcid is not None and c.get("/Stm") is None:
                    pg = c.get("/Pg")
                    try:
                        pgid = pg.idnum if pg is not None else None
                    except Exception:
                        pgid = None
                    if pgid is not None and pgid in page_ids:
                        try:
                            # find text of MCID via page content parse is expensive;
                            # fallback: pypdf visitor extraction by mcid is not direct.
                            pass
                        except Exception:
                            pass
    rec(node)
    return " ".join(parts)

headings, figures, links, unknown = [], [], [], {}
seen_unknown = {}

def walk(node, path=""):
    if not isinstance(node, DictionaryObject):
        return
    s = node.get("/S")
    s = str(s) if s is not None else "/?"
    resolved = rolemap_out.get(s, s)
    pg = page_of(node)
    alt = node.get("/Alt")
    if resolved in ("/H1", "/H2", "/H3", "/H4", "/H5", "/H6"):
        headings.append({"tag": s, "resolved": resolved, "page": pg, "actual": element_text(node)[:200]})
    elif resolved == "/Figure":
        figures.append({"page": pg, "alt": str(alt) if alt else None})
    elif resolved == "/Link":
        links.append({"page": pg, "alt": str(alt) if alt else None})
    if s not in rolemap_out and s not in ("/Document", "/P", "/H1", "/H2", "/H3", "/H4", "/H5", "/H6",
                                          "/L", "/LI", "/Lbl", "/LBody", "/Figure", "/Link", "/Table",
                                          "/TR", "/TH", "/TD", "/Caption", "/Sect", "/Art", "/NonStruct"):
        unknown[s] = unknown.get(s, 0) + 1
    for c in kids(node):
        walk(c, path + "/" + resolved)

for top in kids(st):
    walk(top, "")

out = {"rolemap": rolemap_out, "unknown_tags": unknown,
       "headings": headings, "figures": figures, "links_sample": links[:30], "links_total": len(links)}
with open("tagtree-details.json", "w") as f:
    json.dump(out, f, indent=1, default=str)
print("headings:", len(headings), "figures:", len(figures), "links:", len(links))
print("rolemap:", rolemap_out)
print("unknown:", unknown)
alt_counts = {}
for fig in figures:
    alt_counts[fig["alt"]] = alt_counts.get(fig["alt"], 0) + 1
print("figure alt value counts:", alt_counts)
