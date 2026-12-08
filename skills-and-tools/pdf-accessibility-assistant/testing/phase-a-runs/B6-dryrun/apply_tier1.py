from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, DictionaryObject, NameObject, TextStringObject


SRC = "239266096_working.pdf"
OUT = "239266096_fixed.pdf"
TITLE = "Principles of Bioseparations Engineering"
LANG = "en"

w = PdfWriter(clone_from=SRC)

old_title = None
r = PdfReader(SRC)
if r.metadata and r.metadata.get("/Title") is not None:
    old_title = str(r.metadata.get("/Title"))

w.add_metadata({"/Title": TITLE})
w._root_object[NameObject("/Lang")] = TextStringObject(LANG)
markinfo = w._root_object.get(NameObject("/MarkInfo"))
if markinfo is None:
    markinfo = DictionaryObject()
    w._root_object[NameObject("/MarkInfo")] = markinfo
markinfo[NameObject("/Marked")] = BooleanObject(True)

with open(OUT, "wb") as f:
    w.write(f)

# verify
r2 = PdfReader(OUT)
root2 = r2.trailer["/Root"].get_object()
print("title:", r2.metadata.get("/Title"))
print("lang:", root2.get("/Lang"))
print("markinfo:", root2.get("/MarkInfo"))
print("struct_tree_root present:", "/StructTreeRoot" in root2)
print("pages:", len(r2.pages))
print("old title was:", old_title)
