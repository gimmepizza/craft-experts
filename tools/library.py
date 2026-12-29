"""Read the library's tips and sources. Standard library only."""
import os
import re

LABELS = ("verified", "secondary", "community", "unverified")
TIP_RE = re.compile(r"^###\s+([0-9A-Z]{3}-[A-Z0-9]+-\d+)\s+·\s+(.+?)\s*$")
SOURCE_RE = re.compile(r"^- \[[0-9A-Z]{3}-S\d+\]")
FIELD_RE = re.compile(r"^\*\*(Rule|Why|Apply|Source|See also):\*\*\s*(.*)$")
LABEL_RE = re.compile(r"·\s*(%s)\b" % "|".join(LABELS))
SKIP_DIRS = {".git", ".github", ".claude-plugin", "tools", "tests", "examples", "__pycache__"}


def markdown_files(root):
    """Yield (relative path, text) for every library file, in a stable order."""
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(".md"):
                path = os.path.join(dirpath, name)
                rel = os.path.relpath(path, root).replace(os.sep, "/")
                with open(path, encoding="utf-8") as fh:
                    yield rel, fh.read()


def tips(root):
    """Yield one dict per tip: id, title, path, line, skillset, fields and labels."""
    for rel, text in markdown_files(root):
        if "/" not in rel:
            continue  # CONVENTIONS.md shows a sample tip
        tip = None
        for number, line in enumerate(text.splitlines(), 1):
            heading = TIP_RE.match(line)
            if heading or line.startswith("#"):
                if tip:
                    yield tip
                tip = None
            if heading:
                tip = {"id": heading.group(1), "title": heading.group(2), "path": rel, "line": number,
                       "skillset": rel.split("/")[0], "fields": {}, "labels": []}
            elif tip:
                field = FIELD_RE.match(line)
                if field:
                    tip["fields"][field.group(1)] = field.group(2)
                    if field.group(1) == "Source":
                        tip["labels"] = LABEL_RE.findall(field.group(2))
        if tip:
            yield tip


def source_labels(root):
    """Count the entries in the sources files by confidence label."""
    counts = dict.fromkeys(LABELS, 0)
    for _, text in markdown_files(root):
        for line in text.splitlines():
            if SOURCE_RE.match(line):
                found = LABEL_RE.findall(line)
                if found:
                    counts[found[-1]] += 1
    return counts
