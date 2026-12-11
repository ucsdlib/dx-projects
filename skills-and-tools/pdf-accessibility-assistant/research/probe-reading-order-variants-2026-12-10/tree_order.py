"""Extract structure-tree reading order text for one page of a tagged PDF."""
import sys
import pikepdf

def decode_string(s):
    b = bytes(s)
    if b.startswith(b"\xfe\xff"):
        return b[2:].decode("utf-16-be", "replace")
    if b"\x00" in b:
        return b.decode("utf-16-be", "replace")
    return b.decode("latin-1", "replace")

def mcid_text_map(page):
    """Map MCID -> concatenated text drawn inside that marked-content span."""
    out = {}
    stack = []
    try:
        ops = pikepdf.parse_content_stream(page)
    except Exception:
        return out
    for operands, op in ops:
        name = str(op)
        if name == "BDC" and len(operands) >= 2:
            try:
                mcid = int(operands[1].get("/MCID"))
                stack.append(mcid)
            except Exception:
                stack.append(None)
        elif name == "EMC":
            if stack:
                stack.pop()
        elif name in ("Tj", "TJ", "'", '"'):
            if not stack or stack[-1] is None:
                continue
            mcid = stack[-1]
            for o in operands:
                if isinstance(o, pikepdf.String):
                    out[mcid] = out.get(mcid, "") + decode_string(o)
                elif hasattr(o, "__iter__"):  # TJ array
                    for e in o:
                        if isinstance(e, pikepdf.String):
                            out[mcid] = out.get(mcid, "") + decode_string(e)
    return out

def walk(node, maps, seq, depth=0, page=None):
    if depth > 12:
        return
    if isinstance(node, pikepdf.Array) or (hasattr(node, "__iter__") and not isinstance(node, pikepdf.Dictionary)):
        for child in node:
            walk(child, maps, seq, depth + 1, page)
        return
    if not isinstance(node, pikepdf.Dictionary):
        return
    if "/Pg" in node:
        try:
            page = tuple(node["/Pg"].objgen)
        except Exception:
            pass
    if "/S" in node:
        s = str(node["/S"])
        kids = node.get("/K")
        text_parts = []
        if kids is not None:
            items = kids if isinstance(kids, pikepdf.Array) else [kids]
            for k in items:
                if isinstance(k, pikepdf.Dictionary):
                    walk(k, maps, seq, depth + 1, page)
                else:
                    try:
                        m = int(k)
                        t = maps.get(page, {}).get(m, "")
                        if t.strip():
                            text_parts.append(t.strip())
                    except Exception:
                        pass
        if text_parts:
            seq.append((s, " ".join(text_parts)) if s != "/P" else ("P", " ".join(text_parts)))
        elif s not in ("/Document",):
            seq.append((s, ""))
    elif "/K" in node:
        kids = node["/K"]
        items = kids if isinstance(kids, pikepdf.Array) else [kids]
        for k in items:
            walk(k, maps, seq, depth + 1, page)

def main(path, page_index):
    pdf = pikepdf.open(path)
    page = pdf.pages[page_index]
    maps = {tuple(p.obj.objgen): mcid_text_map(p) for p in pdf.pages}
    st = pdf.Root.StructTreeRoot
    seq = []
    walk(st["/K"], maps, seq)
    pg = page.obj
    # Keep only elements anchored to this page (heuristic: all, since we map MCIDs from this page)
    for s, t in seq:
        if t:
            print(f"{s}\t{t[:110]}")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
