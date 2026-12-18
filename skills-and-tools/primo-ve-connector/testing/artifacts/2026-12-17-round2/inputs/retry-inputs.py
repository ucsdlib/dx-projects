#!/usr/bin/env python3
"""Retry Open Library lookups with shortened queries and validate ISBNs."""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent

# (json_file, requested_title, requested_author, [query variations])
RETRIES = [
    ("s01-vendor.json", "The Gene: An Intimate History", "Siddhartha Mukherjee",
     [("The Gene", "Siddhartha Mukherjee"), ("The Gene An Intimate History", "Mukherjee")]),
    ("s01-vendor.json", "The Omnivore's Dilemma", "Michael Pollan",
     [("Omnivore's Dilemma", "Michael Pollan"), ("The Omnivores Dilemma", "Pollan")]),
    ("s01-vendor.json", "Programmed Inequality", "Marie Hicks",
     [("Programmed Inequality", "Marie Hicks"), ("Programmed Inequality", "Hicks")]),
    ("s01-vendor.json", "Debt: The First 5,000 Years", "David Graeber",
     [("Debt", "David Graeber"), ("Debt The First 5000 Years", "Graeber")]),
    ("s03-seminar.json", "Down to Earth: Politics in the New Climatic Regime", "Bruno Latour",
     [("Down to Earth", "Bruno Latour"), ("Down to Earth Politics in the New Climatic Regime", "Latour")]),
    ("s06-purchase.json", "The Purpose of Power", "Alicia Garza",
     [("The Purpose of Power", "Alicia Garza"), ("Purpose of Power", "Garza")]),
    ("s08-nba.json", "South to America: A Journey Below the Mason-Dixon to Understand the Soul of a Nation", "Imani Perry",
     [("South to America", "Imani Perry"), ("South to America", "Perry")]),
    ("s08-nba.json", "The Invisible Kingdom: Reimagining Chronic Illness", "Meghan O'Rourke",
     [("The Invisible Kingdom", "Meghan O'Rourke"), ("Invisible Kingdom", "O'Rourke")]),
    ("s08-nba.json", "Breathless: The Scientific Race to Defeat a Deadly Virus", "David Quammen",
     [("Breathless", "David Quammen"), ("Breathless", "Quammen")]),
    ("s08-nba.json", "The Man Who Could Move Clouds", "Ingrid Rojas Contreras",
     [("The Man Who Could Move Clouds", "Ingrid Rojas Contreras"), ("Man Who Could Move Clouds", "Rojas")]),
    ("s08-nba.json", "The Rediscovery of America", "Ned Blackhawk",
     [("The Rediscovery of America", "Ned Blackhawk"), ("Rediscovery of America", "Blackhawk")]),
    ("s08-nba.json", "Knife: Meditations After an Attempted Murder", "Salman Rushdie",
     [("Knife", "Salman Rushdie"), ("Knife Meditations After an Attempted Murder", "Rushdie")]),
    ("s08-nba.json", "Whiskey Tender", "Deborah Jackson Taffa",
     [("Whiskey Tender", "Deborah Taffa"), ("Whiskey Tender", "Taffa")]),
]


def ol_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "library-test/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def resolve_once(title, author):
    params = {
        "title": title,
        "author": author,
        "fields": "key,title,author_name,isbn,publisher,first_publish_year,number_of_pages_median",
        "limit": 5,
    }
    docs = ol_get("https://openlibrary.org/search.json?" + urllib.parse.urlencode(params)).get("docs", [])
    for doc in docs:
        isbns = sorted({i for i in doc.get("isbn", []) if len(i) == 13 and i.isdigit()})
        if isbns:
            return doc, isbns
    return None, []


def retry():
    for fname, title, author, variants in RETRIES:
        path = HERE / fname
        data = json.load(open(path))
        rec = next(r for r in data if r["requested_title"] == title and r.get("requested_author") == author)
        if rec.get("isbn13"):
            continue
        doc, isbns = [], []
        for vt, va in variants:
            try:
                doc, isbns = resolve_once(vt, va)
            except Exception as e:  # noqa: BLE001
                rec["error"] = str(e)
            if isbns:
                break
            time.sleep(1.1)
        if not isbns:
            rec["error"] = rec.get("error") or "still no ISBN"
        else:
            rec.pop("error", None)
            rec.update({
                "resolved_title": doc.get("title", ""),
                "resolved_author": ", ".join(doc.get("author_name", [])),
                "isbn13": isbns[0],
                "publisher": ", ".join(doc.get("publisher", [])[:2]),
                "published": doc.get("first_publish_year", ""),
                "pages": doc.get("number_of_pages_median", ""),
                "all_isbn13": isbns,
            })
        print(f"  {rec.get('isbn13') or 'MISS'}  {title[:50]}")
        json.dump(data, open(path, "w"), indent=2, ensure_ascii=True)
        time.sleep(1.1)


def key_words(title):
    stop = {"the", "a", "an", "of", "and", "in", "to", "for", "on", "is"}
    return [w.strip("':,.") for w in title.lower().split() if w.strip("':,.") not in stop]


def validate():
    """Confirm each chosen ISBN resolves back to the same book."""
    seen = {}
    for fname in ("s01-vendor.json", "s03-seminar.json", "s06-purchase.json", "s08-nba.json"):
        for rec in json.load(open(HERE / fname)):
            if rec.get("isbn13"):
                seen.setdefault(rec["isbn13"], []).append((fname, rec["requested_title"]))
    bad = []
    checked = 0
    for isbn, uses in sorted(seen.items()):
        try:
            docs = ol_get("https://openlibrary.org/search.json?" + urllib.parse.urlencode({"q": f"isbn:{isbn}", "fields": "title", "limit": 1})).get("docs", [])
        except Exception as e:  # noqa: BLE001
            bad.append((isbn, uses[0], f"lookup error: {e}"))
            continue
        if not docs:
            bad.append((isbn, uses[0], "no work found"))
            continue
        got = docs[0].get("title", "").lower()
        want = key_words(uses[0][1])
        if not any(w in got for w in want):
            bad.append((isbn, uses[0], f"title mismatch: {got!r}"))
        checked += 1
        time.sleep(1.05)
    print(f"validated {checked} ISBNs, {len(bad)} problems")
    for isbn, (fname, title), msg in bad:
        print(f"  {isbn}  [{fname}] {title[:40]} -> {msg}")
    json.dump(bad, open(HERE / "isbn-validation-problems.json", "w"), indent=2)


if __name__ == "__main__":
    retry()
    validate()
