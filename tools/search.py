"""Find tips from the command line.

Usage:
  python tools/search.py silhouette
  python tools/search.py hold pose --skillset animation
  python tools/search.py silence --label verified --full
  python tools/search.py ANI-TIM-06 --full
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def score(tip, words):
    """0 unless every word is in the tip. A word in the title or ID counts for more."""
    head = f"{tip['id']} {tip['title']}".lower()
    body = " ".join(tip["fields"].get(f, "") for f in ("Rule", "Why", "Apply", "Source")).lower()
    total = 0
    for word in (w.lower() for w in words):
        if word in head:
            total += 3
        elif word in body:
            total += 1
        else:
            return 0
    return total


def search(root, words, skillset=None, label=None):
    hits = []
    for tip in library.tips(root):
        if skillset and tip["skillset"] != skillset:
            continue
        if label and label not in tip["labels"]:
            continue
        points = score(tip, words)
        if points:
            hits.append((points, tip))
    return [tip for _, tip in sorted(hits, key=lambda h: (-h[0], h[1]["id"]))]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find tips in the library.")
    parser.add_argument("words", nargs="+", help="every word must appear in the tip")
    parser.add_argument("--skillset", help="folder name, such as animation")
    parser.add_argument("--label", choices=library.LABELS, help="only tips with a source of this confidence")
    parser.add_argument("--full", action="store_true", help="print the whole tip")
    parser.add_argument("--limit", type=int, default=15)
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to a legacy code page
    hits = search(ROOT, args.words, args.skillset, args.label)
    for tip in hits[:args.limit]:
        print(f"{tip['id']}  {tip['title']}\n  {tip['path']}:{tip['line']}")
        if args.full:
            for name, value in tip["fields"].items():
                print(f"  {name}: {value}")
    print(f"{len(hits)} tips found" + (f", showing {args.limit}" if len(hits) > args.limit else ""))
    return 0 if hits else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:  # output piped into head
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
