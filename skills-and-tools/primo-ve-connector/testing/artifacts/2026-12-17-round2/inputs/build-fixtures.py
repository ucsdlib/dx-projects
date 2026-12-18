#!/usr/bin/env python3
"""Turn resolved lookups into the test fixture CSVs."""

import csv
import json
import random
from pathlib import Path

HERE = Path(__file__).parent

# English hardcover edition confirmed via the Open Library work record.
MAN_MOVE_CLOUDS = "9780385546669"


def load(name):
    data = json.load(open(HERE / name))
    for rec in data:
        if rec["requested_title"].startswith("The Man Who Could Move Clouds"):
            rec["isbn13"] = MAN_MOVE_CLOUDS
            rec["resolved_title"] = "The Man Who Could Move Clouds"
            rec["resolved_author"] = "Ingrid Rojas Contreras"
            rec["published"] = "2022"
            rec.pop("error", None)
    return data


def hyphenate(isbn):
    return f"{isbn[:3]}-{isbn[3:5]}-{isbn[5:9]}-{isbn[9:12]}-{isbn[12]}"


VENDOR_KEEP = [
    "The Dawn of Everything", "Seeing Like a State", "Empire of Cotton",
    "The Warmth of Other Suns", "Caste", "Braiding Sweetgrass",
    "The Sixth Extinction", "Under a White Sky", "An Immense World",
    "Entangled Life", "The Invention of Nature", "The Idea of the Brain",
    "The Gene: An Intimate History", "The Emperor of All Maladies",
    "The Body", "How to Change Your Mind", "This Is Your Mind on Plants",
    "The Omnivore's Dilemma", "Guns, Germs, and Steel",
    "The Better Angels of Our Nature", "Sapiens",
    "Thinking, Fast and Slow", "The Righteous Mind",
    "The Age of Surveillance Capitalism", "Weapons of Math Destruction",
    "Automating Inequality", "Ghost Work", "Artificial Unintelligence",
    "Race After Technology", "Captivating Technology",
    "Algorithms of Oppression", "Programmed Inequality", "Broad Band",
    "Amusing Ourselves to Death", "The Shallows", "Alone Together",
    "Debt: The First 5,000 Years", "Bullshit Jobs", "Evicted",
    "Poverty, by America", "The Color of Law", "The New Jim Crow",
    "Just Mercy",
]

PRICE_OVERRIDES = {
    "The Oxford Handbook of the History of Consumption": 150.00,
    "The Cambridge World History of Food": 250.00,
}


def est_price(title, year):
    if title in PRICE_OVERRIDES:
        return PRICE_OVERRIDES[title]
    try:
        y = int(year)
    except (TypeError, ValueError):
        return 20.00
    return 32.00 if y >= 2015 else 20.00


def isbn_fmt(isbn, i):
    return hyphenate(isbn) if i % 3 == 1 else isbn


def write_s01():
    data = load("s01-vendor.json")
    by_title = {r["requested_title"]: r for r in data}
    rows = []
    for i, title in enumerate(VENDOR_KEEP):
        r = by_title[title]
        rows.append({
            "isbn": isbn_fmt(r["isbn13"], i),
            "title": r["requested_title"],
            "author": r["requested_author"],
            "publisher": r.get("publisher", ""),
            "list_price_usd": f"{est_price(title, r.get('published')):.2f}",
            "price_note": "fixture estimate - confirm with vendor",
        })
    rows.append(dict(rows[21]))   # realistic duplicate: Sapiens
    rows.append(dict(rows[10]))   # realistic duplicate: The Invention of Nature
    with open(HERE / "s01-vendor-offer.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"s01: {len(rows)} rows (includes 2 duplicates)")


def write_simple(name, source, extra=None):
    data = load(source)
    rows = []
    for r in data:
        row = {"isbn": r["isbn13"], "title": r["requested_title"], "author": r["requested_author"]}
        if extra:
            row.update(extra(r))
        rows.append(row)
    with open(HERE / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


if __name__ == "__main__":
    write_s01()
    write_simple("s03-seminar-titles.csv", "s03-seminar.json")
    write_simple("s06-candidate-purchases.csv", "s06-purchase.json")
    write_simple(
        "s08-nba-finalists-2022-2025.csv", "s08-nba.json",
        extra=lambda r: {"award_year": r["nba_year"], "award_status": r["nba_status"]},
    )
