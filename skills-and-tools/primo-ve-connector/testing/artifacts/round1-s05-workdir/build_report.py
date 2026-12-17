import csv
import json
import re
from collections import defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


DATA = json.load(open("raw_records.json"))["docs"]

WATER = re.compile(
    r"\bwater\b|\bdrought\b|\briparian\b|\birrigation\b|\baqueduct\b|prior appropriation"
    r"|hydropolitics|\brivers?\b|\bsnowmelt\b|\bhydrolog", re.I)
POLICY = re.compile(
    r"\bpolicy\b|\bpolicies\b|\blaws?\b|\blegal\b|\brights?\b|\bpolitics\b|\bpolitical\b"
    r"|\bmanagement\b|\bgovernance\b|\bregulat|\blegislat|\bcongress\b|\btreaties?\b"
    r"|\bcompact\b|\bsettlements?\b|\badjudicat|\ballocation\b|\bjurisdiction\b|\blitigation\b"
    r"|\bcourts?\b|\bappropriation\b|\bpublic trust\b|\bnegotiat", re.I)
WEST = re.compile(
    r"american west|western united states|western u\.s\.|west \(u\.s\.\)|southwestern states"
    r"|colorado river|rio grande|\bcalifornia\b|\barizona\b|\bnevada\b|\butah\b|new mexico"
    r"|\boregon\b|\bidaho\b|\bmontana\b|\bwyoming\b|\btexas\b|great basin|pacific northwest"
    r"|columbia river|\bklamath\b|sierra nevada|los angeles|las vegas|\bsacramento\b"
    r"|san joaquin|\bsonoran\b|\bmojave\b", re.I)

CONGRESSIONAL = re.compile(
    r"united states\. congress|\bcongress\b.*\bsenate\b|\bhouse of representatives\b"
    r"|government publishing office|u\.s\. g\.p\.o\.|hearing before|report \(to accompany"
    r"|together with dissenting views|report together with additional views|analysis of s\. "
    r"|^\s*h\.r\. \d|^\s*s\. \d|a bill to|an act to|to amend |to approve the settlement"
    r"|legislative hearing|oversight hearing|field hearing", re.I)
CONGRESSIONAL_PUB = re.compile(
    r"congressional research service|government publishing office|u\.s\. g\.p\.o\."
    r"|united states\. congress", re.I)
AGENCY = re.compile(
    r"geological survey \(u\.s\.\)|u\.s\. geological survey|bureau of land management"
    r"|bureau of reclamation|forest service|department of the interior|department of agriculture"
    r"|department of water resources|energy commission|public utilities commission"
    r"|natural resources agency|state water resources control board|office of inspector general"
    r"|department of fish and wildlife|coastal commission|environmental protection agency"
    r"|department of ecology|international boundary and water commission|water education foundation"
    r"|lawrence berkeley|state auditor|california water commission|legislative analyst"
    r"|senate office of research|native american heritage commission|\bnoaa\b|delta stewardship"
    r"|delta conservancy|california water boards|department of transportation"
    r"|department of food and agriculture|department of corrections|department of state"
    r"|upper colorado basin|lower colorado basin|field research corporation"
    r"|sustainable agriculture research|department of resources recycling|central valley office"
    r"|national forest|legislative's analyst|senate publications"
    r"|intersection films|bullfrog films", re.I)
NGO = re.compile(
    r"environmental defense fund|pacific institute|public policy institute|water education foundation"
    r"|water for food|sustainable agriculture research", re.I)
SCHOLARLY = re.compile(
    r"\bpress\b|university|routledge|springer|cambridge|oxford|\bwiley\b|\bmit\b|princeton"
    r"|\byale\b|harvard|duke|cornell|johns hopkins|chicago|stanford|columbia university"
    r"|islam and muslim|berghahn|ipr|rowman|palgrave|macmillan|taylor & francis|elsevier"
    r"|crc press|iwa publishing|taylor and francis|mcfarland|national academies"
    r"|national bureau of economic research|project muse|american chemical society"
    r"|\basce\b", re.I)
MAPISH = re.compile(r"topographic map|recreation map|transportation maintenance map|river maps", re.I)
VIDEOISH = re.compile(r"documentary|\[videorecording\]|dvd", re.I)


def get_first(d, section, key, default=""):
    vals = d.get("pnx", {}).get(section, {}).get(key, [])
    return vals[0] if vals else default


def get_list(d, section, key):
    return d.get("pnx", {}).get(section, {}).get(key, [])


def classify(d):
    disp = d["pnx"]["display"]
    title = " ".join(disp.get("title", []))
    subjects = " ".join(disp.get("subject", []))
    ts = title + " || " + subjects
    water = bool(WATER.search(ts))
    policy = bool(POLICY.search(ts))
    west = bool(WEST.search(ts))
    if water and policy and west:
        relevance = "Water policy - American West (on target)"
    elif water and west:
        relevance = "Water - West, no explicit policy term (adjacent)"
    else:
        relevance = "Excluded by screening"
    return relevance


def genre(d):
    disp = d["pnx"]["display"]
    title = " ".join(disp.get("title", []))
    publisher = " ".join(disp.get("publisher", []))
    if MAPISH.search(title):
        return "Map"
    if VIDEOISH.search(title):
        return "Media/other"
    if CONGRESSIONAL.search(title) or CONGRESSIONAL_PUB.search(publisher):
        return "Congressional/legislative document"
    if NGO.search(publisher):
        return "NGO/research-institute report"
    if AGENCY.search(publisher) or AGENCY.search(title):
        return "Government/agency or technical report"
    if SCHOLARLY.search(publisher):
        return "Scholarly monograph/collection"
    return "Other"


GENRE_ORDER = {
    "Scholarly monograph/collection": 0,
    "Congressional/legislative document": 1,
    "Government/agency or technical report": 2,
    "Media/other": 3,
    "Other": 4,
    "Map": 5,
}


def norm_title(t):
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"[^a-z0-9 ]", "", t.lower())
    return t.strip()


def clean_marc(s):
    return re.sub(r"\$\$[A-Z]", " ", s).strip()


records = []
for d in DATA:
    disp = d["pnx"]["display"]
    control = d["pnx"]["control"]
    deliv = d.get("delivery", {})
    cats = deliv.get("deliveryCategory") or []
    records.append({
        "record_id": control["recordid"][0],
        "title": get_first(d, "display", "title"),
        "authors": clean_marc(" ; ".join(disp.get("creator", []))) or clean_marc(" ; ".join(disp.get("contributor", []))),
        "year": get_first(d, "display", "creationdate"),
        "publisher": get_first(d, "display", "publisher"),
        "type": get_first(d, "display", "type"),
        "isbns": ", ".join(re.findall(r"ISBN\$\$V(\d+X?)", " ".join(disp.get("identifier", [])))),
        "electronic": "Alma-E" in cats,
        "ucsd_print": bool(deliv.get("bestlocation")),
        "ucsd_location": get_first(d, "delivery", "bestlocation", default={}).get("mainLocation", ""),
        "avail_markers": ", ".join(deliv.get("availability") or []),
        "uc_campuses": ", ".join(sorted({i.get("instName", "") for i in (deliv.get("almaInstitutionsList") or [])})),
        "elec_collection": get_first(d, "display", "lds05") if "Alma-E" in cats else "",
        "subjects": clean_marc(" ; ".join(disp.get("subject", [])[:6])),
        "relevance": classify(d),
        "genre": genre(d),
        "permalink": (
            "https://ucsd.primo.exlibrisgroup.com/discovery/fulldisplay"
            "?vid=01UCS_SDI:UCSD&docid=" + control["recordid"][0] + "&context=L"
        ),
    })


groups = defaultdict(list)
def seat_signal(collections):
    c = collections.lower()
    if "open access" in c:
        return "Yes - open access (from record)"
    if "government documents" in c:
        return "Yes - U.S. government document online (from record)"
    if collections:
        return "Not stated - verify in Alma or vendor platform"
    return "Not stated - no collection info in record"

for r in records:
    if r["relevance"] == "Excluded by screening":
        continue
    groups[(norm_title(r["title"]), r["year"])].append(r)

merged_rows = []
for key, rs in sorted(groups.items()):
    preferred = sorted(rs, key=lambda r: (not r["electronic"], r["record_id"]))[0]
    row = dict(preferred)
    row["record_ids"] = ", ".join(r["record_id"] for r in rs)
    row["electronic_any"] = any(r["electronic"] for r in rs)
    row["duplicate_bib_count"] = len(rs)
    row["elec_collection_any"] = "; ".join(sorted({r["elec_collection"] for r in rs if r["elec_collection"]}))
    row["seats_from_record"] = seat_signal(row["elec_collection_any"])
    merged_rows.append(row)


on_target = [r for r in merged_rows if r["relevance"].startswith("Water policy")]
adjacent = [r for r in merged_rows if r["relevance"].startswith("Water -")]


def write_sheet(ws, rows, include_electronic_columns=True):
    headers = ["Title", "Authors", "Year", "Publisher", "Record type", "Genre",
               "ISBNs", "Electronic (Alma-E)", "UCSD print holding",
               "Catalog availability markers", "Other UC campuses with holdings",
               "Subjects", "Electronic collection (from record)",
               "Unlimited seats (from record)", "Catalog permalink",
               "Record ID(s)", "Duplicate bib records"]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E79")
        cell.alignment = Alignment(vertical="center")
    for r in rows:
        ws.append([
            r["title"], r["authors"], r["year"], r["publisher"], r["type"], r["genre"],
            r["isbns"], "Yes" if r["electronic_any"] else "No",
            "Yes" if r["ucsd_print"] else "No",
            r["avail_markers"], r["uc_campuses"], r["subjects"],
            r["elec_collection_any"], r["seats_from_record"],
            r["permalink"], r["record_ids"], r["duplicate_bib_count"],
        ])
    widths = [55, 30, 8, 32, 18, 28, 24, 12, 12, 24, 40, 45, 42, 34, 60, 26, 10]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


wb = Workbook()

ws = wb.active
ws.title = "On-target e-books"
elec_on_target = sorted(
    [r for r in on_target if r["electronic_any"]],
    key=lambda r: (GENRE_ORDER.get(r["genre"], 9), r["title"].lower()))
write_sheet(ws, elec_on_target)

ws2 = wb.create_sheet("On-target print-only")
print_on_target = sorted(
    [r for r in on_target if not r["electronic_any"]],
    key=lambda r: (GENRE_ORDER.get(r["genre"], 9), r["title"].lower()))
write_sheet(ws2, print_on_target)

ws3 = wb.create_sheet("Adjacent candidates")
elec_adjacent = sorted(
    [r for r in adjacent if r["electronic_any"]],
    key=lambda r: (GENRE_ORDER.get(r["genre"], 9), r["title"].lower()))
write_sheet(ws3, elec_adjacent)

ws4 = wb.create_sheet("Notes and limitations")
seat_counts = {}
for r in elec_on_target:
    seat_counts[r["seats_from_record"]] = seat_counts.get(r["seats_from_record"], 0) + 1
notes = [
    ["Water policy in the American West - e-book catalog report"],
    ["Generated", "2026-12-16, UC Library Search (Primo VE) Search API, UCSD view"],
    [""],
    ["What was searched"],
    ["Catalog tab (Library Catalog)", "Alma records only; community-zone metadata was not searched."],
    ["Date filter", "2015-2025"],
    ["Candidate queries", "See 'Query log' sheet. Water terms crossed with western-region subjects, plus a policy-phrase variant."],
    ["Screening rule", "A record is on target when water terms, a policy/legal/rights dimension, and a western-region term all appear in title or subject. Adjacent = water + West without an explicit policy term."],
    [""],
    ["Counts"],
    ["Unique merged records", len(merged_rows)],
    ["On-target groups (deduped)", len(on_target)],
    ["On-target with electronic copy", len(elec_on_target)],
    ["On-target print-only", len(print_on_target)],
    ["Adjacent with electronic copy (optional review)", len(elec_adjacent)],
    [""],
    ["Unlimited seats: what the catalog can and cannot tell us"],
    ["Method", "Derived only from the electronic collection name carried in each catalog record. No Alma electronic-collection data or vendor platform data was consulted."],
    ["Yes - open access (from record)", "Count: " + str(seat_counts.get("Yes - open access (from record)", 0)) + ". Collection name states an open access resource; open access permits unlimited simultaneous use by nature of open licensing."],
    ["Yes - U.S. government document online (from record)", "Count: " + str(seat_counts.get("Yes - U.S. government document online (from record)", 0)) + ". Collection name identifies a U.S. government documents online collection; federal works are public domain and access is expected to be unrestricted. A spot-check of a sample is recommended before high-stakes adoption."],
    ["Not stated (verify)", "Count: " + str(sum(v for k, v in seat_counts.items() if k.startswith("Not stated"))) + ". The record carries no access-model statement. Verify in Alma electronic collection records or on the vendor platform; the ISBN column in this workbook supports that check."],
    ["Fastest next step for 'Not stated' titles", "Send the ISBNs to Library IT/ILS staff for an Alma electronic-collection seat check, or check each title's vendor page. Do not rely on the 'Catalog availability markers' column for seats; it preserves raw availability codes whose seat meaning is unverified."],
    [""],
    ["Limitations"],
    ["Seat limits", "The catalog search layer does not publish vendor seat limits directly. The 'Unlimited seats (from record)' column reports only what the catalog's own electronic collection name supports; all other titles are marked for verification."],
    ["Pagination cap", "The API rejected offsets at 500 and above as 'guest restricted' even with the API key, contrary to earlier documented behavior; queries were split into publication-year chunks to keep each result set under the cap."],
    ["Recall", "Records whose regional context appears only in notes or full text, and not in title/subject fields as searched, may be missing. Community-zone (CDI) e-books outside Alma were out of scope."],
    ["Duplicates", "Duplicate network bib records were grouped by normalized title and year; the 'Duplicate bib records' column shows how many bib records were combined."],
    ["Screening", "Genre labels are heuristic. Congressional hearings and agency reports about water management are retained with a genre label rather than silently removed; filter the 'Genre' column to scholarly monographs for course-adoption shortlisting."],
    [""],
    ["Unmet report need (for the connector's report registry)"],
    ["New report type", "Topical e-book report with electronic-collection seat verification. This run used a one-off documented search; a registered report spec would formalize query variants, screening rules, and an Alma portfolio seat-lookup step."],
]
for row in notes:
    ws4.append(row)
ws4.column_dimensions["A"].width = 42
ws4.column_dimensions["B"].width = 110
for r in ws4.iter_rows():
    for c in r:
        c.alignment = Alignment(wrap_text=True, vertical="top")

ws5 = wb.create_sheet("Query log")
with open("query_log.csv") as f:
    for i, row in enumerate(csv.reader(f)):
        ws5.append(row)
        if i == 0:
            for cell in ws5[1]:
                cell.font = Font(bold=True)
ws5.column_dimensions["A"].width = 30
ws5.column_dimensions["B"].width = 120
ws5.column_dimensions["C"].width = 10
ws5.column_dimensions["D"].width = 10

wb.save("water_policy_american_west_ebooks_2015-2025.xlsx")
with open("classified_rows.json", "w") as f:
    json.dump({"merged_rows": merged_rows}, f, indent=1)


def write_csv(path, rows):
    cols = ["title", "authors", "year", "publisher", "type", "genre", "isbns",
            "electronic_any", "ucsd_print", "avail_markers", "uc_campuses", "subjects",
            "elec_collection_any", "seats_from_record",
            "record_ids", "duplicate_bib_count", "permalink", "relevance"]
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in cols})


write_csv("on_target_ebooks.csv", elec_on_target)
write_csv("on_target_print_only.csv", print_on_target)
write_csv("adjacent_candidates.csv", elec_adjacent)

print("on-target groups:", len(on_target))
print("on-target electronic:", len(elec_on_target))
print("on-target print-only:", len(print_on_target))
print("adjacent electronic:", len(elec_adjacent))
print("by genre (on-target e-books):")
from collections import Counter
for g, n in Counter(r["genre"] for r in elec_on_target).most_common():
    print(f"  {g}: {n}")
