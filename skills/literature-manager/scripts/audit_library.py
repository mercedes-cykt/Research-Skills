"""Read-only structural checks for a Markdown research library."""

import argparse
import json
import re
import stat
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import unquote

TOTAL = re.compile(r"当前总量\s*[:：]\s*(\d+)\s*篇(?:文献)?笔记\s*[+＋]\s*(\d+)\s*篇(?:专题)?综述")
LINK = re.compile(r"(?<!!)\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+['\"][^)]*['\"])?\s*\)")
DOI = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)
DAY = re.compile(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)")


def check_path(path, directory=False):
    """Do not follow symlinks, junctions or special files under the chosen root."""
    info = path.lstat()
    kind = stat.S_ISDIR if directory else stat.S_ISREG
    if not kind(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Expected an ordinary {'directory' if directory else 'file'}: {path.name}")


def active_lines(text):
    """Skip fenced code so examples do not count as live entries."""
    fence = None
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        mark = re.match(r"^(`{3,}|~{3,})", line)
        if not fence and mark:
            fence = mark[1]
        elif fence:
            if line.startswith(fence) and not line.strip(fence[0]):
                fence = None
        elif line:
            yield n, line


def primary_doi(field):
    if not re.match(r"^(?:论文\s*)?DOI\b|^期刊.*?\bDOI\b", field, re.I):
        return None
    match = DOI.search(field)
    if not match:
        return None
    value = match[0].rstrip(".,;").casefold()
    while value.endswith(")") and value.count(")") > value.count("("):
        value = value[:-1]
    return value


def metadata(path):
    """Read paper identifiers from the bibliographic block only."""
    block = False
    doi = day = None
    for _, line in active_lines(path.read_text(encoding="utf-8-sig")):
        if line.startswith("## "):
            if block:
                break
            block = "基本信息" in line
        if not block:
            continue
        field = line.replace("*", "").strip("- |")
        if not doi:
            doi = primary_doi(field)
        if field.startswith("阅读日期") and (m := DAY.search(field)):
            day = m[0]
    return doi, day


def local_docs(line):
    for match in LINK.finditer(line):
        target = unquote((match[1] or match[2]).split("#")[0].split("?")[0])
        target = target.replace("\\", "/").removeprefix("./")
        if target.casefold().endswith(".md") and not re.match(r"^[a-z]+:|^//", target, re.I):
            yield target


def audit(root):
    check_path(root, directory=True)
    for name in ("index.md", "README.md", "template.md"):
        check_path(root / name)
    docs = set()
    counts = {}
    by_doi = defaultdict(list)
    read_days = {}
    issues, review = [], []
    for folder in ("notes", "reviews"):
        check_path(root / folder, directory=True)
        paths = sorted(p for p in (root / folder).iterdir() if p.suffix.lower() == ".md")
        counts[folder] = len(paths)
        for path in paths:
            check_path(path)
            key = path.relative_to(root).as_posix()
            docs.add(key)
            if folder == "notes":
                doi, day = metadata(path)
                if doi:
                    by_doi[doi].append(key)
                else:
                    review.append(f"Check primary DOI manually: {key}")
                read_days[key] = day
    for doi, matches in by_doi.items():
        if len(matches) > 1:
            review.append(f"Same paper DOI candidate {doi}: {', '.join(matches)}")

    section = topic = None
    sections = set()
    indexed, pairs, dated, plain_dates = set(), set(), set(), set()
    totals = []
    previous = None
    topic_links = rows = plain_rows = 0
    for n, line in active_lines((root / "index.md").read_text(encoding="utf-8-sig")):
        if m := TOTAL.search(line):
            totals.append(tuple(map(int, m.groups())))
        if line.startswith("## "):
            section = None
            if re.search("按研究方向|按主题", line):
                section = "topics"
            elif re.search("按时间|按阅读日期", line):
                section = "time"
            if section:
                sections.add(section)
            topic = None
            continue
        if line.startswith("### "):
            topic = line[4:].strip()
            continue
        targets = list(local_docs(line))
        for key in targets:
            if key.startswith(("notes/", "reviews/")) and key not in docs:
                issues.append(f"index.md:{n} missing or nonstandard target: {key}")
        if section == "topics":
            for key in targets:
                if key not in docs:
                    continue
                topic_links += 1
                indexed.add(key)
                if (topic, key) in pairs:
                    review.append(f"index.md:{n} repeated link in the same topic: {key}")
                pairs.add((topic, key))
        elif section == "time" and re.match(r"^(?:\d+[.)、]|[-+*])\s+", line):
            rows += 1
            match = DAY.search(line)
            day = match[0] if match else None
            if day:
                try:
                    stamp = date.fromisoformat(day)
                except ValueError:
                    issues.append(f"index.md:{n} invalid reading date")
                else:
                    if previous and stamp > previous:
                        issues.append(f"index.md:{n} reading dates out of order")
                    previous = stamp
            else:
                review.append(f"index.md:{n} reading date unclear")
            note_links = [k for k in targets if k.startswith("notes/") and k in docs]
            if not note_links:
                plain_rows += 1
                plain_dates.add(day)
            for key in note_links:
                if key in dated:
                    review.append(f"index.md:{n} repeated reading link: {key}")
                if read_days.get(key) and day and read_days[key] != day:
                    review.append(f"index.md:{n} check reading date or reread: {key}")
                dated.add(key)

    if len(totals) != 1:
        review.append("Check index totals manually: missing, ambiguous or nonstandard header")
    elif totals[0] != (counts["notes"], counts["reviews"]):
        issues.append(f"Index declares {totals[0]} but found {counts['notes']} notes, {counts['reviews']} reviews")
    if "topics" in sections:
        for key in sorted(docs - indexed):
            issues.append(f"Missing topic entry: {key}")
    else:
        review.append("No recognized topic section")
    if "time" in sections:
        # Dates shared by several papers do not establish a one-to-one match.
        for key in sorted(set(read_days) - dated):
            if not read_days[key] or read_days[key] not in plain_dates:
                review.append(f"Check reading record manually: {key}")
        if plain_rows:
            review.append("Check unlinked or grouped rows by date, author and title; dates alone are inconclusive")
    else:
        review.append("No recognized reading timeline")
    return {
        "inventory": counts,
        "declared": totals[0] if len(totals) == 1 else None,
        "topics": {"links": topic_links, "unique_targets": len(indexed)},
        "timeline": {
            "rows": rows,
            "rows_without_note_link": plain_rows,
            "unique_linked_notes": len(dated),
            "notes_without_direct_link": sorted(set(read_days) - dated),
        },
        "distinct_primary_dois": len(by_doi),
        "issues": issues,
        "manual_review": review,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Explicit root of the Markdown library")
    args = parser.parse_args()
    try:
        report = audit(args.library.absolute())
    except (OSError, ValueError) as exc:
        print(f"Audit incomplete: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    sys.exit(main())
