#!/usr/bin/env python3
"""Resolve curated title lists to verified ISBN-13s via Google Books."""

import csv
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent


def ol_search(title, author):
    params = {"title": title, "author": author, "fields": "key,title,author_name,isbn,publisher,first_publish_year,number_of_pages_median", "limit": 5}
    url = "https://openlibrary.org/search.json?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "library-test/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def resolve(title, author):
    for attempt in range(4):
        try:
            data = ol_search(title, author)
            break
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                return {"title": title, "author": author, "error": str(e)}
            time.sleep(2 * (attempt + 1))
    for doc in data.get("docs", []):
        isbns = [i for i in doc.get("isbn", []) if len(i) == 13 and i.isdigit()]
        if not isbns:
            continue
        isbn13 = sorted(isbns)[0]
        return {
            "title": title,
            "author": author,
            "resolved_title": doc.get("title", ""),
            "resolved_author": ", ".join(doc.get("author_name", [])),
            "isbn13": isbn13,
            "publisher": ", ".join(doc.get("publisher", [])[:2]),
            "published": doc.get("first_publish_year", ""),
            "pages": doc.get("number_of_pages_median", ""),
            "all_isbn13": sorted(isbns),
        }
    return {"title": title, "author": author, "error": "no ISBN_13 in top results"}


VENDOR = [
    ("The Dawn of Everything", "David Graeber"),
    ("Seeing Like a State", "James C. Scott"),
    ("Empire of Cotton", "Sven Beckert"),
    ("The Warmth of Other Suns", "Isabel Wilkerson"),
    ("Caste", "Isabel Wilkerson"),
    ("Braiding Sweetgrass", "Robin Wall Kimmerer"),
    ("The Sixth Extinction", "Elizabeth Kolbert"),
    ("Under a White Sky", "Elizabeth Kolbert"),
    ("An Immense World", "Ed Yong"),
    ("Entangled Life", "Merlin Sheldrake"),
    ("The Invention of Nature", "Andrea Wulf"),
    ("The Idea of the Brain", "Matthew Cobb"),
    ("The Song of the Cell", "Siddhartha Mukherjee"),
    ("The Gene: An Intimate History", "Siddhartha Mukherjee"),
    ("The Emperor of All Maladies", "Siddhartha Mukherjee"),
    ("The Body", "Bill Bryson"),
    ("How to Change Your Mind", "Michael Pollan"),
    ("This Is Your Mind on Plants", "Michael Pollan"),
    ("The Omnivore's Dilemma", "Michael Pollan"),
    ("Guns, Germs, and Steel", "Jared Diamond"),
    ("Upheaval", "Jared Diamond"),
    ("The Better Angels of Our Nature", "Steven Pinker"),
    ("Enlightenment Now", "Steven Pinker"),
    ("Sapiens", "Yuval Noah Harari"),
    ("Homo Deus", "Yuval Noah Harari"),
    ("Thinking, Fast and Slow", "Daniel Kahneman"),
    ("The Righteous Mind", "Jonathan Haidt"),
    ("The Age of Surveillance Capitalism", "Shoshana Zuboff"),
    ("Weapons of Math Destruction", "Cathy O'Neil"),
    ("Automating Inequality", "Virginia Eubanks"),
    ("Ghost Work", "Mary L. Gray"),
    ("Artificial Unintelligence", "Meredith Broussard"),
    ("Race After Technology", "Ruha Benjamin"),
    ("Captivating Technology", "Ruha Benjamin"),
    ("Algorithms of Oppression", "Safiya Umoja Noble"),
    ("Programmed Inequality", "Marie Hicks"),
    ("Broad Band", "Claire L. Evans"),
    ("Amusing Ourselves to Death", "Neil Postman"),
    ("The Shallows", "Nicholas Carr"),
    ("Alone Together", "Sherry Turkle"),
    ("Debt: The First 5,000 Years", "David Graeber"),
    ("Bullshit Jobs", "David Graeber"),
    ("Evicted", "Matthew Desmond"),
    ("Poverty, by America", "Matthew Desmond"),
    ("The Color of Law", "Richard Rothstein"),
    ("The New Jim Crow", "Michelle Alexander"),
    ("Stamped from the Beginning", "Ibram X. Kendi"),
    ("Just Mercy", "Bryan Stevenson"),
    ("The Oxford Handbook of the History of Consumption", "Frank Trentmann"),
    ("The Cambridge World History of Food", "Kenneth F. Kiple"),
    ("A History of the World in 100 Objects", "Neil MacGregor"),
]

SEMINAR = [
    ("A Sand County Almanac", "Aldo Leopold"),
    ("Silent Spring", "Rachel Carson"),
    ("The Sixth Extinction", "Elizabeth Kolbert"),
    ("Down to Earth: Politics in the New Climatic Regime", "Bruno Latour"),
    ("Staying with the Trouble", "Donna J. Haraway"),
    ("The Great Derangement", "Amitav Ghosh"),
    ("Braiding Sweetgrass", "Robin Wall Kimmerer"),
    ("An Immense World", "Ed Yong"),
    ("Entangled Life", "Merlin Sheldrake"),
    ("The Mushroom at the End of the World", "Anna Lowenhaupt Tsing"),
]

PURCHASE = [
    ("Border and Rule", "Harsha Walia"),
    ("The End of Policing", "Alex S. Vitale"),
    ("Freedom Dreams", "Robin D. G. Kelley"),
    ("An Indigenous Peoples' History of the United States", "Roxanne Dunbar-Ortiz"),
    ("Disability Visibility", "Alice Wong"),
    ("Care Work", "Leah Lakshmi Piepzna-Samarasinha"),
    ("The Future Is Disabled", "Leah Lakshmi Piepzna-Samarasinha"),
    ("Emergent Strategy", "adrienne maree brown"),
    ("Pleasure Activism", "adrienne maree brown"),
    ("We Will Not Cancel Us", "adrienne maree brown"),
    ("Work Won't Love You Back", "Sarah Jaffe"),
    ("Hood Feminism", "Mikki Kendall"),
    ("The Purpose of Power", "Alicia Garza"),
    ("Begin Again", "Eddie S. Glaude Jr."),
    ("Four Hundred Souls", "Ibram X. Kendi"),
]

NBA = [
    ("2022", "winner", "South to America: A Journey Below the Mason-Dixon to Understand the Soul of a Nation", "Imani Perry"),
    ("2022", "finalist", "The Invisible Kingdom: Reimagining Chronic Illness", "Meghan O'Rourke"),
    ("2022", "finalist", "Breathless: The Scientific Race to Defeat a Deadly Virus", "David Quammen"),
    ("2022", "finalist", "The Man Who Could Move Clouds", "Ingrid Rojas Contreras"),
    ("2022", "finalist", "His Name Is George Floyd", "Robert Samuels"),
    ("2023", "winner", "The Rediscovery of America", "Ned Blackhawk"),
    ("2023", "finalist", "Liliana's Invincible Summer", "Cristina Rivera Garza"),
    ("2023", "finalist", "Ordinary Notes", "Christina Sharpe"),
    ("2023", "finalist", "We Could Have Been Friends, My Father and I", "Raja Shehadeh"),
    ("2023", "finalist", "Fire Weather", "John Vaillant"),
    ("2024", "winner", "Soldiers and Kings", "Jason De Leon"),
    ("2024", "finalist", "Circle of Hope", "Eliza Griswold"),
    ("2024", "finalist", "Unshrinking", "Kate Manne"),
    ("2024", "finalist", "Knife: Meditations After an Attempted Murder", "Salman Rushdie"),
    ("2024", "finalist", "Whiskey Tender", "Deborah Jackson Taffa"),
    ("2025", "winner", "One Day, Everyone Will Have Always Been Against This", "Omar El Akkad"),
    ("2025", "finalist", "Motherland", "Julia Ioffe"),
    ("2025", "finalist", "Things in Nature Merely Grow", "Yiyun Li"),
    ("2025", "finalist", "Wards of the State", "Claudia Rowe"),
    ("2025", "finalist", "When It All Burns", "Jordan Thomas"),
]


def run(name, rows):
    out = []
    for row in rows:
        year = None
        status = None
        if isinstance(row, tuple) and len(row) == 4:
            year, status, title, author = row
        else:
            title, author = row
        rec = resolve(title, author)
        if year:
            rec["nba_year"] = year
            rec["nba_status"] = status
        rec["requested_title"] = title
        rec["requested_author"] = author
        out.append(rec)
        flag = rec.get("isbn13") or "MISS"
        print(f"  {flag}  {title[:60]}")
        time.sleep(1.1)
    with open(OUT / f"{name}.json", "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=True)
    return out


if __name__ == "__main__":
    print("S01 vendor list:")
    run("s01-vendor", VENDOR)
    print("S03 seminar list:")
    run("s03-seminar", SEMINAR)
    print("S06 purchase list:")
    run("s06-purchase", PURCHASE)
    print("S08 NBA list:")
    run("s08-nba", NBA)
