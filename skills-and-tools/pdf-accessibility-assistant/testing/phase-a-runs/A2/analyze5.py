from pypdf import PdfReader

r = PdfReader("239266096.working.pdf")
for i, page in enumerate(r.pages):
    annots = page.get("/Annots")
    if annots:
        for a in annots.get_object():
            ao = a.get_object()
            print(f"p{i+1}: {ao.get('/Subtype')} rect={ao.get('/Rect')} contents={ao.get('/Contents')!r}")
    else:
        print(f"p{i+1}: no annotations")
