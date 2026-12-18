#!/usr/bin/env python3
"""ISBN availability report against UC Library Search (Primo VE).

Answers, per ISBN: held at UC San Diego? elsewhere in the UC system? beyond
UC? Zone classification and the permalink pattern encode rules verified live
on 2026-12-16 (see references/primo-search-api.md).
"""

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE_URL = "https://api-na.hosted.exlibrisgroup.com/primo/v1/search"
VIEW = "01UCS_SDI:UCSD"
INST = "01UCS_SDI"
TAB = "ArticleBooksEtc"
SCOPE = "ArticlesBooksEtc"
CATALOG_TAB = "default_tab"
CATALOG_SCOPE = "default_scope"
UCSD_ORG = "01UCS_SDI"
PERMALINK_BASE = "https://search-library.ucsd.edu/permalink/01UCS_SDI/1be9fsd/"
CSV_FIELDS = [
    "isbn", "title", "found", "local_zone_ucsd", "ucsd_available_online",
    "network_zone_uc_system", "community_zone_non_uc", "holding_locations",
    "permalink", "notes",
]


def read_isbn_tokens(path):
    if path == "-":
        lines = sys.stdin.read().splitlines()
    else:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            first = handle.readline()
            handle.seek(0)
            lower = first.lower()
            if "isbn" in lower and ("," in first or "\t" in first):
                delimiter = "," if "," in first else "\t"
                rows = list(csv.DictReader(handle, delimiter=delimiter))
                key = next((k for k in rows[0] if k and "isbn" in k.lower()), None)
                if key is None:
                    raise SystemExit("CSV input has a header but no column containing 'isbn'.")
                return [row.get(key, "") for row in rows]
            lines = handle.read().splitlines()
    return lines


def normalize_isbn(raw):
    text = re.sub(r"(?i)\bISBN\b[:\s]*", "", str(raw))
    text = text.replace("-", "").replace(" ", "").strip()
    return re.sub(r"[^0-9Xx]", "", text).upper()


def isbn_check_digit_ok(isbn):
    if re.fullmatch(r"\d{9}[\dX]", isbn):
        total = sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(isbn))
        return total % 11 == 0
    if re.fullmatch(r"\d{13}", isbn):
        total = sum((1 if i % 2 == 0 else 3) * int(c) for i, c in enumerate(isbn[:12]))
        return (10 - total % 10) % 10 == int(isbn[12])
    return False


def isbn_equivalents(isbn):
    forms = {isbn}
    if re.fullmatch(r"\d{13}", isbn):
        stem = isbn[3:12]
        total = sum((10 - i) * int(c) for i, c in enumerate(stem))
        check = (11 - total % 11) % 11
        forms.add(stem + ("X" if check == 10 else str(check)))
    elif re.fullmatch(r"\d{9}[\dX]", isbn):
        stem = "978" + isbn[:9]
        total = sum((1 if i % 2 == 0 else 3) * int(c) for i, c in enumerate(stem))
        forms.add(stem + str((10 - total % 10) % 10))
    return forms


def record_isbns(doc):
    found = set()
    pnx = doc.get("pnx") or {}
    for value in (pnx.get("display") or {}).get("identifier") or []:
        text = str(value)
        # Alma records use the Primo-internal $$CISBN$$V form; community-zone
        # records use the human "ISBN: " form. accept both.
        found.update(m.upper() for m in re.findall(r"\$\$CISBN\$\$V([0-9Xx]+)", text))
        found.update(m.upper() for m in re.findall(r"ISBN[:\s]+([0-9Xx]+)", text))
    for value in ((pnx.get("addata") or {}).get("isbn") or []):
        for token in re.findall(r"[0-9Xx]+", str(value)):
            found.add(token.upper())
    return found


def search(isbn, key, limit):
    return _fetch({
        "vid": VIEW, "tab": TAB, "scope": SCOPE, "inst": INST,
        "q": f"isbn,contains,{isbn}", "offset": 0, "limit": limit,
        "lang": "eng", "sort": "rank", "pcAvailability": "true", "apikey": key,
    })


def search_online(isbn, key):
    """Catalog-tab probe for UCSD "Available online" (tlevel online_resources).

    This mirrors the web UI's own definition. Alma-E signals on network-zone
    records that only appear in the Everything tab are NOT UCSD access.
    """
    return _fetch({
        "vid": VIEW, "tab": CATALOG_TAB, "scope": CATALOG_SCOPE, "inst": INST,
        "q": f"isbn,contains,{isbn}",
        "qInclude": "facet_tlevel,exact,online_resources",
        "offset": 0, "limit": 10,
        "lang": "eng", "sort": "rank", "pcAvailability": "true", "apikey": key,
    })


def _fetch(params, timeout=120):
    url = f"{BASE_URL}?{urllib.parse.urlencode(params)}"
    last_status, last_body = None, None
    for attempt in (1, 2):
        request = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.status, json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            last_status = error.code
            last_body = error.read().decode("utf-8", errors="replace")[:300]
            if error.code == 401:
                print(
                    "The API key was rejected (HTTP 401). Confirm the key in "
                    "PRIMO_API_KEY with the ILS Manager, then rerun.",
                    file=sys.stderr,
                )
                sys.exit(2)
            if error.code not in (500, 502, 503):
                return error.code, None
            time.sleep(1.5)
        except urllib.error.URLError as error:
            last_status = "network"
            last_body = str(error.reason)[:300]
            time.sleep(1.5)
    return last_status, {"_error": last_body}


def holding_label(entry):
    location = entry.get("mainLocation") or entry.get("subLocation") or ""
    call = entry.get("callNumber") or ""
    label = f"{location}, call no. {call}" if location and call else location or call
    return label.strip()


def classify(docs):
    zones = {"local": False, "network": False, "community": False}
    alma_count = 0
    cdi_count = 0
    holdings = []
    candidates = []
    for doc in docs:
        pnx = doc.get("pnx") or {}
        control = pnx.get("control") or {}
        delivery = doc.get("delivery") or {}
        record_ids = control.get("recordid") or [""]
        record_id = str(record_ids[0])
        titles = (pnx.get("display") or {}).get("title") or []
        title = re.sub(r"\s+", " ", str(titles[0])).strip() if titles else ""
        carries_isbn = bool(record_isbns(doc))
        if record_id.startswith("cdi_"):
            cdi_count += 1
            zones["community"] = True
            candidates.append({"rank": 3, "title": title, "record_id": record_id,
                               "carries_isbn": carries_isbn})
            continue
        alma_count += 1
        owner = delivery.get("recordOwner")
        best = delivery.get("bestlocation") or {}
        holding_list = delivery.get("holding") or []
        institutions = delivery.get("almaInstitutionsList") or []
        local = (
            best.get("organization") == UCSD_ORG
            or any(h.get("organization") == UCSD_ORG for h in holding_list)
            or owner == UCSD_ORG
        )
        if local:
            zones["local"] = True
        for entry in [best] + list(holding_list):
            if entry and entry.get("organization") == UCSD_ORG:
                label = holding_label(entry)
                if label and label not in holdings:
                    holdings.append(label)
        if any(str(i.get("instCode", "")) != UCSD_ORG for i in institutions):
            zones["network"] = True
        candidates.append({
            "rank": 1 if local else 2,
            "title": title,
            "record_id": record_id,
            "carries_isbn": carries_isbn,
        })
    candidates.sort(key=lambda c: c["rank"])
    return zones, candidates, holdings, alma_count, cdi_count


def permalink_for(record_id):
    if re.fullmatch(r"alma\d+", record_id or ""):
        return PERMALINK_BASE + record_id
    return ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="ISBN list file (one per line, or CSV with an isbn column), or - for stdin")
    parser.add_argument("-o", "--output", default="isbn-availability-report.csv")
    parser.add_argument("--log", help="JSONL query log path")
    parser.add_argument("--limit", type=int, default=50, help="results per ISBN query")
    parser.add_argument("--delay", type=float, default=0.2, help="seconds between queries")
    args = parser.parse_args()

    key = os.environ.get("PRIMO_API_KEY", "")
    if not key:
        print(
            "No API key found. The connector reads the key from the harness "
            "environment variable PRIMO_API_KEY. To get a key, contact the "
            "Library's ILS Manager, then add it in the Harness as an "
            "environment variable named exactly PRIMO_API_KEY and start a new "
            "session.",
            file=sys.stderr,
        )
        sys.exit(2)

    tokens = read_isbn_tokens(args.input)
    log_handle = open(args.log, "a", encoding="utf-8") if args.log else None
    rows = []
    seen = {}
    duplicate_counts = {}
    counts = {"found": 0, "not_found": 0, "failed": 0}

    for raw in tokens:
        raw = raw.strip()
        normalized = normalize_isbn(raw)
        notes = []
        if not normalized or normalized == "0":
            rows.append({
                "isbn": raw or "", "title": "Not found", "found": "no",
                "local_zone_ucsd": "no", "ucsd_available_online": "no",
                "network_zone_uc_system": "no",
                "community_zone_non_uc": "no", "holding_locations": "",
                "permalink": "", "notes": "no usable ISBN in source row",
            })
            counts["not_found"] += 1
            continue
        if normalized in seen:
            duplicate_counts[normalized] = duplicate_counts.get(normalized, 0) + 1
            continue
        if not isbn_check_digit_ok(normalized):
            notes.append("invalid check digit")
        status, data = search(normalized, key, args.limit)
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "isbn_input": raw, "isbn_normalized": normalized,
            "http_status": status,
        }
        if status != 200 or not isinstance(data, dict) or "docs" not in data:
            notes.append(f"search failed: HTTP {status}")
            entry["notes"] = notes
            rows.append({
                "isbn": normalized, "title": "Not found", "found": "no",
                "local_zone_ucsd": "no", "ucsd_available_online": "no",
                "network_zone_uc_system": "no",
                "community_zone_non_uc": "no", "holding_locations": "",
                "permalink": "", "notes": "; ".join(notes),
            })
            counts["failed"] += 1
            if log_handle:
                log_handle.write(json.dumps(entry) + "\n")
                log_handle.flush()
            time.sleep(args.delay)
            continue

        docs = data.get("docs") or []
        equivalents = isbn_equivalents(normalized)
        verified = any(equivalents & record_isbns(doc) for doc in docs)
        zones, candidates, holdings, alma_count, cdi_count = classify(docs)
        online_status, online_data = search_online(normalized, key)
        online_docs = (online_data or {}).get("docs") or []
        online_total = int((online_data or {}).get("info", {}).get("total") or 0) \
            if isinstance(online_data, dict) else 0
        available_online = (
            online_status == 200 and online_total > 0
            and any(equivalents & record_isbns(doc) for doc in online_docs)
        )
        found = bool(candidates) and verified
        if found and not any(zones.values()) and not holdings:
            notes.append(
                "found in catalog but no zone signals; likely electronic-only "
                "or otherwise unclassified record"
            )
        entry.update({
            "total": data.get("info", {}).get("total"), "docs": len(docs),
            "zones": zones, "verified_isbn": verified,
            "available_online": available_online,
            "online_probe_status": online_status,
            "online_probe_total": online_total if online_status == 200 else None,
        })
        if docs and not verified:
            notes.append(
                "catalog returned loose matches; no record lists the searched ISBN"
            )
            zones = {"local": False, "network": False, "community": False}
            holdings = []
        if available_online:
            zones["local"] = True
        if alma_count > 1:
            notes.append(f"{alma_count} Alma records; best match used")
        if cdi_count and alma_count:
            notes.append("metadata record beyond UC also present")
        title = next((c["title"] for c in candidates if c["title"]), "")
        if found and not title:
            notes.append("records returned without a title")
        permalink = permalink_for(candidates[0]["record_id"]) if candidates else ""
        rows.append({
            "isbn": normalized,
            "title": title or ("Not found" if not found else "(untitled record)"),
            "found": "yes" if found else "no",
            "local_zone_ucsd": "yes" if zones["local"] else "no",
            "ucsd_available_online": "yes" if available_online else "no",
            "network_zone_uc_system": "yes" if zones["network"] else "no",
            "community_zone_non_uc": "yes" if zones["community"] else "no",
            "holding_locations": "; ".join(holdings),
            "permalink": permalink if found else "",
            "notes": "; ".join(notes),
        })
        seen[normalized] = len(rows) - 1
        counts["found" if found else "not_found"] += 1
        if log_handle:
            entry["notes"] = notes
            log_handle.write(json.dumps(entry) + "\n")
            log_handle.flush()
        time.sleep(args.delay)

    if log_handle:
        log_handle.close()
    for normalized, count in duplicate_counts.items():
        row = rows[seen[normalized]]
        row["notes"] = (row["notes"] + "; " if row["notes"] else "") + (
            f"duplicate input rows collapsed: {count}"
        )
    collapsed = sum(duplicate_counts.values())
    with open(args.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(
        f"Report written to {args.output}: {counts['found']} found, "
        f"{counts['not_found']} not found, {counts['failed']} failed"
        + (f", {collapsed} duplicate input rows collapsed" if collapsed else "")
        + ".",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
