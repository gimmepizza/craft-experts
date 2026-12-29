"""Check the library and exit 1 if anything is wrong.

Looks at file sizes, front matter, relative links, duplicate tip IDs, missing
fields and confidence labels, and whether the counts in INDEX.md are true.

Usage: python tools/check_library.py [library root]
"""
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import library

KB = 1024
LIMITS = {"index": (100, 8 * KB), "hub": (120, 10 * KB), "other": (300, 24 * KB)}
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
ROW_RE = re.compile(r"^\| \[[^\]]+\]\(([^/]+)/README\.md\) \| [0-9A-Z]{3} \| (\d+) \|", re.MULTILINE)
TOTAL_RE = re.compile(r"^([\d,]+) tips in (\d+) skillsets, drawn from ([\d,]+) sources", re.MULTILINE)
SPLIT_RE = re.compile(r"([\d,]+) verified, ([\d,]+) secondary, ([\d,]+) community and ([\d,]+) unverified sources")
# Human-facing files at the root that follow GitHub's conventions, not the library's.
PLAIN = {"README.md", "CONTRIBUTING.md", "SKILL.md"}


def limit_for(rel):
    if rel == "INDEX.md":
        return LIMITS["index"]
    parts = rel.split("/")
    return LIMITS["hub"] if len(parts) == 2 and parts[1] == "README.md" else LIMITS["other"]


def number(text):
    return int(text.replace(",", ""))


def check(root):
    problems = defaultdict(list)
    texts = dict(library.markdown_files(root))
    tips = list(library.tips(root))
    for rel, text in texts.items():
        lines, size = len(text.splitlines()), len(text.encode("utf-8"))
        max_lines, max_bytes = limit_for(rel)
        if rel not in PLAIN and (lines > max_lines or size > max_bytes):
            problems["size"].append(f"{rel}: {lines} lines, {size} bytes (max {max_lines}/{max_bytes})")
        if rel not in PLAIN and not text.startswith("---"):
            problems["front_matter"].append(rel)
        for target in LINK_RE.findall(text):
            path = target.split("#")[0]
            if path and not re.match(r"^[a-z]+:", target):
                if not os.path.exists(os.path.normpath(os.path.join(root, os.path.dirname(rel), path))):
                    problems["broken_link"].append(f"{rel} -> {target}")
    for tip_id, count in Counter(t["id"] for t in tips).items():
        if count > 1:
            problems["duplicate_tip"].append(tip_id)
    for tip in tips:
        for field in ("Rule", "Source"):
            if not tip["fields"].get(field):
                problems["missing_field"].append(f"{tip['id']} ({tip['path']}:{tip['line']}): {field}")
        if not tip["labels"]:
            problems["missing_label"].append(f"{tip['id']} ({tip['path']}:{tip['line']})")
    if "INDEX.md" in texts:
        check_counts(root, texts["INDEX.md"], tips, problems)
    return problems, tips


def check_counts(root, index, tips, problems):
    per_skillset = Counter(t["skillset"] for t in tips)
    listed = {name: int(count) for name, count in ROW_RE.findall(index)}
    for name in sorted(set(per_skillset) | set(listed)):
        if per_skillset.get(name, 0) != listed.get(name, 0):
            problems["index_count"].append(f"{name}: INDEX.md says {listed.get(name, 0)}, found {per_skillset.get(name, 0)}")
    labels = library.source_labels(root)
    total = TOTAL_RE.search(index)
    if total and [number(g) for g in total.groups()] != [len(tips), len(per_skillset), sum(labels.values())]:
        problems["index_count"].append(f"totals: found {len(tips)} tips, {len(per_skillset)} skillsets, {sum(labels.values())} sources")
    split = SPLIT_RE.search(index)
    if split and [number(g) for g in split.groups()] != list(labels.values()):
        problems["index_count"].append(f"labels: found {labels}")


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    root = args[0] if args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    problems, tips = check(root)
    print(f"{len(tips)} tips checked")
    for field in ("Why", "Apply"):
        thin = Counter(t["skillset"] for t in tips if not t["fields"].get(field))
        if thin:
            print(f"note, tips still without {field}: " + ", ".join(f"{k} {v}" for k, v in thin.most_common()))
    for kind in sorted(problems):
        print(f"{kind}: {len(problems[kind])}")
        for item in problems[kind][:40]:
            print(f"  {item}")
    print("FAILED" if problems else "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
