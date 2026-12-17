#!/usr/bin/env python3
"""Small exploratory pull of UCSD holdings in a local call-number range.

This is a Mode B helper, not a registered report. It deliberately caps the
output so a broad call-number request cannot turn into a silent production job.
"""

import argparse
import csv
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


BASE_URL = "https://api-na.hosted.exlibrisgroup.com/primo/v1/search"
VIEW = "01UCS_SDI:UCSD"
TAB = "default_tab"
SCOPE = "default_scope"
INST = "01UCS_SDI"
UCSD_ORG = "01UCS_SDI"
PERMALINK_BASE = "https://search-library.ucsd.edu/permalink/01UCS_SDI/1be9fsd/"
PAGINATION_CAP = 500

FIELDS = [
    "title", "creator", "publication_year", "material_type", "location",
    "library_code", "call_number", "call_number_type",
    "availability_snapshot", "record_id", "holding_key", "permalink",
    "page_offset", "notes",
]
LOG_FIELDS = [
    "timestamp", "query", "prefix", "offset", "limit", "http_status",
    "info_total", "docs_returned", "q_include", "notes",
]


class PrimoClient:
    def __init__(self, api_key, log_path):
        self.api_key = api_key
        self.log_path = log_path

    def search(self, query, offset=0, limit=1, prefix="", q_include=None):
        params = {
            "vid": VIEW, "tab": TAB, "scope": SCOPE, "inst": INST,
            "q": query, "offset": offset, "limit": limit,
            "lang": "eng", "sort": "title", "apikey": self.api_key,
        }
        if q_include:
            params["qInclude"] = q_include
        url = f"{BASE_URL}?{urllib.parse.urlencode(params)}"
        started = datetime.now(timezone.utc).isoformat()
        try:
            request = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(request, timeout=120) as response:
                body = response.read().decode("utf-8")
            data = json.loads(body)
            status = response.status
            total = data.get("info", {}).get("total")
            docs = len(data.get("docs", []))
            notes = "success"
        except urllib.error.HTTPError as error:
            status = error.code
            body = error.read().decode("utf-8", errors="replace")
            data = None
            total = None
            docs = 0
            notes = f"HTTP {status}; {body[:180]}"
            if status == 401:
                raise RuntimeError(
                    "The catalog key was rejected (HTTP 401). Confirm PRIMO_API_KEY "
                    "with the ILS Manager, then rerun."
                ) from error
        except urllib.error.URLError as error:
            status = None
            data = None
            total = None
            docs = 0
            notes = f"network error: {error.reason}"

        self._log(started, query, prefix, offset, limit, status, total, docs,
                  q_include, notes)
        if status != 200 or data is None:
            raise RuntimeError(notes)
        return int(total or 0), data

    def _log(self, timestamp, query, prefix, offset, limit, status, total,
             docs, q_include, notes):
        row = {
            "timestamp": timestamp,
            "query": query,
            "prefix": prefix,
            "offset": offset,
            "limit": limit,
            "http_status": status,
            "info_total": total,
            "docs_returned": docs,
            "q_include": q_include or "",
            "notes": notes,
        }
        with self.log_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def first(values):
    if not values:
        return ""
    return re.sub(r"\s+", " ", str(values[0])).strip()


def location_label(entry):
    main = (entry.get("mainLocation") or "").strip()
    sub = (entry.get("subLocation") or "").strip()
    if main and sub and main.lower() != sub.lower():
        return f"{main} / {sub}"
    return main or sub


def holding_rows_from_doc(doc, prefix, page_offset):
    pnx = doc.get("pnx") or {}
    display = pnx.get("display") or {}
    control = pnx.get("control") or {}
    delivery = doc.get("delivery") or {}
    record_ids = control.get("recordid") or []
    record_id = str(record_ids[0]) if record_ids else ""
    permalink = PERMALINK_BASE + record_id if re.fullmatch(r"alma[0-9]+", record_id) else ""

    entries = []
    best = delivery.get("bestlocation") or {}
    if best.get("organization") == UCSD_ORG:
        entries.append(best)
    for entry in delivery.get("holding") or []:
        if entry.get("organization") == UCSD_ORG:
            entries.append(entry)

    rows = []
    seen = set()
    for entry in entries:
        call_number = (entry.get("callNumber") or "").strip()
        if not call_number.lower().startswith(prefix.lower()):
            continue
        key = entry.get("holKey") or f"{record_id}:{call_number}"
        if key in seen:
            continue
        seen.add(key)
        availability = (entry.get("availabilityStatus") or "").strip()
        if not availability:
            availability = first(delivery.get("availability"))
        rows.append({
            "title": first(display.get("title")),
            "creator": first(display.get("creator")) or first(display.get("contributor")),
            "publication_year": first(display.get("creationdate")) or first((pnx.get("addata") or {}).get("date")),
            "material_type": first(display.get("type")) or first(display.get("format")),
            "location": location_label(entry),
            "library_code": entry.get("libraryCode") or "",
            "call_number": call_number,
            "call_number_type": entry.get("callNumberType") or "",
            "availability_snapshot": availability,
            "record_id": record_id,
            "holding_key": key,
            "permalink": permalink,
            "page_offset": page_offset,
            "notes": "",
        })
    return rows


def read_existing_rows(csv_path):
    if not csv_path.exists():
        return []
    with csv_path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def append_rows(csv_path, rows):
    needs_header = not csv_path.exists() or csv_path.stat().st_size == 0
    with csv_path.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerows(rows)


def write_status(path, status):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    temporary.replace(path)


def slugify(value):
    return re.sub(r"[^a-z0-9_-]+", "-", value.lower()).strip("-") or "call-number"


def count_only(client, args, root, status_path):
    query = f"holding_call_number,begins_with,{args.prefix}"
    total, _ = client.search(query, 0, 1, args.prefix)
    now = datetime.now(timezone.utc).isoformat()
    status = {
        "run_id": f"holdings-pilot-{slugify(args.prefix)}-{now}",
        "status": "complete",
        "mode": "count_only",
        "scope": "UCSD local holdings in UC Library Search",
        "query": query,
        "root_result_count": total,
        "max_holdings": args.max_holdings,
        "chunks_completed": 0,
        "catalog_records_retrieved": 0,
        "holdings_written": 0,
        "failures": 0,
        "skips": 0,
        "started_at": now,
        "updated_at": now,
        "outputs": {"query_log": str(client.log_path)},
    }
    write_status(status_path, status)
    return total, status


def run_pilot(client, args, root, status_path, csv_path, raw_dir, resume):
    query = f"holding_call_number,begins_with,{args.prefix}"
    total, probe = client.search(query, 0, 1, args.prefix)
    now = datetime.now(timezone.utc).isoformat()
    if resume and status_path.exists():
        status = json.loads(status_path.read_text(encoding="utf-8"))
        status["status"] = "running"
        status["max_holdings"] = args.max_holdings
        status["page_size"] = args.page_size
        status["updated_at"] = now
        status["root_result_count"] = total
    else:
        status = {
            "run_id": f"holdings-pilot-{slugify(args.prefix)}-{now}",
            "status": "running",
            "mode": "pilot",
            "scope": "UCSD local holdings in UC Library Search",
            "query": query,
            "root_result_count": total,
            "max_holdings": args.max_holdings,
            "page_size": args.page_size,
            "chunks_completed": 0,
            "chunks_planned": 0,
            "catalog_records_retrieved": 0,
            "holdings_written": 0,
            "failures": 0,
            "skips": 0,
            "next_offset": 0,
            "started_at": now,
            "updated_at": now,
            "resumable": True,
            "outputs": {
                "csv": str(csv_path),
                "query_log": str(client.log_path),
                "raw_directory": str(raw_dir),
            },
        }

    rows = read_existing_rows(csv_path)
    seen_keys = {row.get("holding_key") for row in rows if row.get("holding_key")}
    status["holdings_written"] = len(rows)
    status["next_offset"] = int(status.get("next_offset") or 0)
    status["catalog_records_retrieved"] = int(status.get("catalog_records_retrieved") or 0)
    status["chunks_completed"] = int(status.get("chunks_completed") or 0)

    estimated_pages = min(
        (total + args.page_size - 1) // args.page_size,
        (args.max_holdings + args.page_size - 1) // args.page_size,
    )
    status["chunks_planned"] = estimated_pages
    write_status(status_path, status)

    while len(rows) < args.max_holdings and status["next_offset"] < total:
        offset = status["next_offset"]
        if offset + args.page_size > PAGINATION_CAP:
            status["status"] = "stopped_pagination_cap"
            status["notes"] = (
                f"Reached offset {offset}; the catalog rejects offset+limit over {PAGINATION_CAP}. "
                "Use a narrower prefix or a new approved run."
            )
            write_status(status_path, status)
            break

        _, page = client.search(query, offset, args.page_size, args.prefix)
        raw_path = raw_dir / f"page-{offset:04d}.json"
        raw_path.write_text(json.dumps(page, ensure_ascii=False, indent=2), encoding="utf-8")
        docs = page.get("docs", [])
        page_rows = []
        for doc in docs:
            page_rows.extend(holding_rows_from_doc(doc, args.prefix, offset))

        new_rows = []
        for row in page_rows:
            key = row.get("holding_key") or f"{row.get('record_id')}:{row.get('call_number')}:{row.get('location')}"
            if key in seen_keys:
                continue
            seen_keys.add(key)
            new_rows.append(row)
        room = args.max_holdings - len(rows)
        new_rows = new_rows[:room]
        rows.extend(new_rows)
        append_rows(csv_path, new_rows)

        status["chunks_completed"] += 1
        status["catalog_records_retrieved"] += len(docs)
        status["holdings_written"] = len(rows)
        status["next_offset"] = offset + args.page_size
        status["updated_at"] = datetime.now(timezone.utc).isoformat()
        status["last_chunk"] = f"offset {offset}; {len(new_rows)} new holding rows"
        write_status(status_path, status)
        print(f"Completed page {status['chunks_completed']} of about {status['chunks_planned']}: "
              f"{len(rows)} holdings written; {status['failures']} failures.", flush=True)

        if len(rows) >= args.max_holdings:
            break
        time.sleep(0.2)

    if len(rows) >= args.max_holdings:
        status["status"] = "complete"
        status["coverage"] = (
            f"Pilot stopped at the requested {args.max_holdings}-holding cap. "
            f"The prefix had {total} catalog results, so this is not a complete sweep."
        )
    elif status["next_offset"] >= total:
        status["status"] = "complete"
        status["coverage"] = (
            f"Retrieved all {total} catalog results available for this prefix; "
            f"{len(rows)} unique holding rows."
        )
    status["updated_at"] = datetime.now(timezone.utc).isoformat()
    write_status(status_path, status)

    notes_path = root / "method-notes.md"
    notes_path.write_text(
        "# Call-number holdings pilot\n\n"
        f"- Retrieval started: {status['started_at']}\n"
        f"- Scope: UCSD local holdings in UC Library Search.\n"
        f"- Query family: `holding_call_number,begins_with,{args.prefix}...`\n"
        f"- Root result count: {total}\n"
        f"- Pilot cap: {args.max_holdings} unique holding rows.\n"
        f"- Chunks completed: {status['chunks_completed']}.\n"
        f"- Holdings written: {len(rows)}.\n"
        f"- Coverage: {status.get('coverage', 'incomplete run; see status.json')}\n"
        "- These are catalog-sourced fields only. Circulation history and last "
        "checked-out dates are not in catalog search results.\n"
        "- Availability is a search-time snapshot, not live circulation status.\n"
        f"- Query log: {client.log_path.name}; raw responses: {raw_dir.name}/; "
        f"status: {status_path.name}.\n",
        encoding="utf-8",
    )
    return status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", required=True,
                        help="Local call-number prefix, for example PT1021")
    parser.add_argument("--max-holdings", type=int, default=100,
                        help="Maximum unique holding rows to write (default 100)")
    parser.add_argument("--page-size", type=int, default=50,
                        help="Catalog records to retrieve per page (default 50)")
    parser.add_argument("--output-dir", type=Path,
                        help="Directory for output files; defaults to a new folder")
    parser.add_argument("--count-only", action="store_true",
                        help="Run the scope/count probe without retrieving records")
    parser.add_argument("--resume", action="store_true",
                        help="Resume from the next uncompleted page in an existing run")
    args = parser.parse_args()

    if args.max_holdings < 1 or args.max_holdings > PAGINATION_CAP:
        parser.error(f"--max-holdings must be between 1 and {PAGINATION_CAP}.")
    if args.page_size < 1 or args.page_size > 100:
        parser.error("--page-size must be between 1 and 100.")

    api_key = os.environ.get("PRIMO_API_KEY", "")
    if not api_key:
        raise SystemExit("Missing PRIMO_API_KEY; contact the ILS Manager.")

    if args.output_dir:
        root = args.output_dir
    else:
        root = Path(f"call-number-holdings-pilot-{slugify(args.prefix)}")
    if root.exists() and not args.resume and not args.count_only:
        raise SystemExit(
            f"Output directory already exists: {root}. Use --resume or a new "
            "--output-dir."
        )

    (root / "raw").mkdir(parents=True, exist_ok=True)
    csv_path = root / "holdings.csv"
    log_path = root / "query-log.jsonl"
    status_path = root / "status.json"
    raw_dir = root / "raw"
    client = PrimoClient(api_key, log_path)

    try:
        if args.count_only:
            total, status = count_only(client, args, root, status_path)
            print(f"Count probe complete: {total} catalog results for {args.prefix}.")
            return
        status = run_pilot(client, args, root, status_path, csv_path, raw_dir,
                           args.resume)
    except KeyboardInterrupt:
        if status_path.exists():
            current = json.loads(status_path.read_text(encoding="utf-8"))
            current["status"] = "interrupted"
            current["updated_at"] = datetime.now(timezone.utc).isoformat()
            current["notes"] = "Interrupted by user; use --resume to continue from next_offset."
            write_status(status_path, current)
        raise
    except Exception:
        if status_path.exists():
            current = json.loads(status_path.read_text(encoding="utf-8"))
            current["status"] = "failed"
            current["failures"] = int(current.get("failures") or 0) + 1
            current["updated_at"] = datetime.now(timezone.utc).isoformat()
            write_status(status_path, current)
        raise

    print(f"Wrote {csv_path} with {status.get('holdings_written', 0)} holdings.")
    print(f"Wrote {log_path} and {status_path}.")


if __name__ == "__main__":
    main()
