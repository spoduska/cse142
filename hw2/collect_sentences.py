"""
collect_sentences.py -- pulls sentences from Wikipedia and writes the four
dev/test files for HW2. Standard library only (no pip installs).

Run from your hw2 folder:   python collect_sentences.py
It OVERWRITES dev_en.txt, dev_nl.txt, test_en.txt, test_nl.txt.

Wikipedia text is licensed CC BY-SA 4.0: cite Wikipedia and the article titles
below in your README/report.
"""
import json
import random
import re
import urllib.parse
import urllib.request

# Wikipedia asks API users to identify themselves.
USER_AGENT = "CSE142-HW2/1.0 (student homework; your_email@ucsc.edu)"  # TODO: your email
SEED = 0          # same seed -> same sentences every run
PER_SPLIT = 20    # sentences per language, per split

# Article titles to sample from. Missing pages are skipped automatically.
ARTICLES = {
    "en": ["Photosynthesis", "Coffee", "Honey bee", "Telescope",
           "Sleep", "Bread", "Mount Everest", "Rainforest"],
    "nl": ["Fotosynthese", "Koffie", "Honingbij", "Telescoop",
           "Slaap", "Brood", "Mount Everest", "Regenwoud"],
}


def fetch_text(lang, title):
    """Return the plain-text body of one Wikipedia article."""
    params = urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": 1,
        "redirects": 1, "titles": title, "format": "json",
    })
    url = f"https://{lang}.wikipedia.org/w/api.php?{params}"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.load(response)
    pages = data["query"]["pages"]
    return "".join(page.get("extract", "") for page in pages.values())


def clean(s):
    """Replace fancy punctuation with plain ASCII."""
    for old, new in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'),
                     ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-")):
        s = s.replace(old, new)
    return s.strip()


def good(s):
    """Keep medium-length, plain sentences. Skipping parentheses drops
    pronunciation guides; the ord < 256 test matches letter_counts()."""
    words = s.split()
    return (8 <= len(words) <= 30
            and all(ord(c) < 256 for c in s)
            and not any(c in s for c in "()[]=;")
            and s[-1] in ".!?")


def split_sentences(text):
    found = []
    for line in text.split("\n"):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", line):
            s = clean(s)
            if good(s):
                found.append(s)
    return found


def collect(lang):
    """Return (dev_sentences, test_sentences) for one language."""
    pool = []
    for title in ARTICLES[lang]:
        try:
            found = split_sentences(fetch_text(lang, title))
        except Exception as error:  # network problem, missing page, ...
            print(f"skipped {lang}: {title} ({error})")
            continue
        print(f"{lang}: {title}: {len(found)} usable sentences")
        pool += found

    pool = sorted(set(pool))                 # drop duplicates, fixed order
    random.Random(SEED).shuffle(pool)        # then shuffle reproducibly
    need = 2 * PER_SPLIT
    if len(pool) < need:
        raise SystemExit(f"only {len(pool)} sentences for {lang}; add articles")
    return pool[:PER_SPLIT], pool[PER_SPLIT:need]


def write_lines(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    for lang in ("en", "nl"):
        dev, test = collect(lang)
        write_lines(f"dev_{lang}.txt", dev)
        write_lines(f"test_{lang}.txt", test)
        print(f"wrote dev_{lang}.txt and test_{lang}.txt")