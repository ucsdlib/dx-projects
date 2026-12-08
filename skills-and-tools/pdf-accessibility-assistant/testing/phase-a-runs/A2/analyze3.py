from pypdf import PdfReader

PDF = "239266096.working.pdf"
r = PdfReader(PDF)

print("=== IMAGES PER PAGE ===")
for i, page in enumerate(r.pages):
    res = page.get("/Resources")
    res = res.get_object() if res else None
    xo = res.get("/XObject") if res else None
    xo = xo.get_object() if xo else None
    if not xo:
        print(f"p{i+1}: no XObjects")
        continue
    for name, ref in xo.items():
        obj = ref.get_object()
        if obj.get("/Subtype") == "/Image":
            print(f"p{i+1}: {name} image {obj.get('/Width')}x{obj.get('/Height')} filter={obj.get('/Filter')}")
        else:
            print(f"p{i+1}: {name} {obj.get('/Subtype')}")

print()
print("=== FULL TEXT PER PAGE ===")
for i, page in enumerate(r.pages):
    text = page.extract_text() or ""
    print(f"----- p{i+1} -----")
    print(text)
    print()
