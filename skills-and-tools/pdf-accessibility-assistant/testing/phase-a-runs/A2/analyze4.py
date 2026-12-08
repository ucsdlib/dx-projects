import re
from pypdf import PdfReader

PDF = "239266096.working.pdf"
r = PdfReader(PDF)

for idx in [0, 1, 2]:
    page = r.pages[idx]
    data = page.get_contents().get_data().decode("latin-1", "replace")
    print(f"----- p{idx+1} content stream (first 1500 chars) -----")
    print(data[:1500])
    print("... render-mode ops:", sorted(set(re.findall(r"(\d)\s+Tr", data))))
    fonts = page.get("/Resources").get_object().get("/Font")
    if fonts:
        for name, ref in fonts.get_object().items():
            fo = ref.get_object()
            print(f"font {name}: BaseFont={fo.get('/BaseFont')} Subtype={fo.get('/Subtype')}")
    print()
