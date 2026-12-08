import json

from pypdf import PdfReader
from pypdf.generic import DictionaryObject


def info_dict(reader):
    out = {}
    for k, v in (reader.metadata or {}).items():
        try:
            out[str(k)] = str(v)
        except Exception:
            out[str(k)] = "<unprintable>"
    return out


reader = PdfReader("239266096_working.pdf")
root = reader.trailer["/Root"].get_object()
report = {
    "pages": len(reader.pages),
    "encrypted": reader.is_encrypted,
    "info": info_dict(reader),
    "catalog_keys": sorted(str(k) for k in root.keys()),
}

markinfo = root.get("/MarkInfo")
if isinstance(markinfo, DictionaryObject):
    markinfo = markinfo.get_object()
report["marked"] = bool(markinfo.get("/Marked")) if markinfo else False
report["has_struct_tree_root"] = "/StructTreeRoot" in root

acro = root.get("/AcroForm")
if acro is not None:
    acro = acro.get_object()
    fields = acro.get("/Fields")
    n = len(fields.get_object()) if fields is not None else 0
    report["acroform_fields"] = n

outline = reader.outline
report["outline_entries"] = len(outline) if outline else 0

report["per_page_text_chars"] = []
for i, page in enumerate(reader.pages):
    try:
        text = page.extract_text() or ""
    except Exception as e:
        text = ""
        report.setdefault("extract_errors", []).append({"page": i + 1, "error": str(e)})
    report["per_page_text_chars"].append(len(text.strip()))

with open("analysis_doc_level.json", "w") as f:
    json.dump(report, f, indent=2, default=str)
print(json.dumps(report, indent=2, default=str))
