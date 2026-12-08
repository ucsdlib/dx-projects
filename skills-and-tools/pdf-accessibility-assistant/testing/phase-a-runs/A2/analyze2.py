from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, NumberObject

PDF = "239266096.working.pdf"
r = PdfReader(PDF)
root = r.trailer["/Root"]

print("=== XMP FULL ===")
try:
    xmp = r.xmp_metadata
    if xmp is not None:
        print(xmp.stream.get_data().decode("utf-8", "replace")[:4000])
    else:
        print("none")
except Exception as e:
    print("error", e)

print()
print("=== ACROFORM ===")
if "/AcroForm" in root:
    af = root["/AcroForm"].get_object()
    print("keys:", list(af.keys()))
    fields = af.get("/Fields")
    if fields:
        for f in fields:
            fo = f.get_object()
            print("field:", fo.get("/T"), "| type:", fo.get("/FT"), "| TU tooltip:", fo.get("/TU"))
    else:
        print("no /Fields")
else:
    print("none")

print()
print("=== LEAF K ENTRIES (MCID check) ===")
st = root["/StructTreeRoot"].get_object()

def walk(node, depth=0):
    if depth > 40:
        return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for it in items:
        if isinstance(it, NumberObject) or isinstance(it, int):
            print("  " * depth + f"MCID {it}")
            continue
        try:
            ko = it.get_object()
        except Exception:
            continue
        if not isinstance(ko, DictionaryObject):
            continue
        s = str(ko.get("/S", "/?"))
        pg = ko.get("/Pg")
        pgnum = pg.idnum if pg else None
        kids = ko.get("/K")
        if kids is None:
            print("  " * depth + f"{s} pg#{pgnum} (no K)")
        else:
            print("  " * depth + f"{s} pg#{pgnum}")
            walk(kids.get_object(), depth + 1)

walk(st["/K"].get_object())

print()
print("=== MCR / K IDS on struct elems ===")
for name in ["/ParentTree", "/IDTree", "/ClassMap"]:
    print(name, "present:" , name in st)

print()
print("=== PAGE CONTENT STREAM ORDER (first 2 lines per page, raw) ===")
for i, page in enumerate(r.pages):
    try:
        contents = page.get_contents()
        data = contents.get_data().decode("latin-1", "replace")
        tj_count = data.count("Tj") + data.count("TJ")
        print(f"p{i+1}: {len(data)} bytes, ~{tj_count} text-show ops")
    except Exception as e:
        print(f"p{i+1}: error {e}")
