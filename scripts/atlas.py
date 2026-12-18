#!/usr/bin/env python3
"""Find a figure or its design notes in the offline index. No network access."""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

REFERENCES = Path(__file__).resolve().parents[1] / "references"
SCIENCE = ("main", "evidence", "result")
ROLES = (*SCIENCE, "share", "art", "paper", "all")


def verify(atlas):
    """Check coverage and relationships between figures, entries and chapters."""
    items, records, chapters = atlas["items"], atlas["records"], atlas["chapters"]
    expected = dict(main=270, evidence=766, result=6, share=270, art=20, paper=15)
    ok = Counter(i["role"] for i in items) == expected
    ok &= len(records) == 270 and [c["id"] for c in chapters] == list(range(1, 9))
    ok &= len({r["design"].strip() for r in records.values() if r.get("design", "").strip()}) == 270
    for i in items:
        if i["role"] in (*SCIENCE, "share"):
            record = records.get(str(i.get("n")), {})
            ok &= i["k"] == record.get("k") and i["url"] == record.get("url")
        ok &= i["url"].startswith(("https://conjectures.claude.com/", "https://www.anthropic.com/"))
    for role in ("main", "share"):
        ok &= Counter(str(i["n"]) for i in items if i["role"] == role) == Counter(records.keys())
    for ch in chapters:
        rows = [i for i in items if i["role"] in SCIENCE and i["k"] == ch["id"]]
        ok &= ch["science"] == len(rows)
        ok &= ch["count"] == sum(i["role"] == "main" for i in rows)
        ok &= ch["evidence"] == sum(i["role"] == "evidence" for i in rows)
        ok &= ch["result"] == sum(i["role"] == "result" for i in rows)
    if not ok:
        print("The index has missing or mismatched records.", file=sys.stderr)
        return 1
    print(f"Verified {len(records)} design guides and {len(items):,} local source records.")
    return 0


def normalize(text):
    return "".join(c for c in text.casefold() if c.isalnum())


def search(atlas, args):
    roles = (args.role,) if args.role else SCIENCE
    keyword = args.keyword.strip().casefold()
    layout = normalize(args.layout)
    chapters = {c["id"]: c["name"] for c in atlas["chapters"]}
    for item in atlas["items"]:
        if args.role != "all" and item["role"] not in roles:
            continue
        if args.id is not None and item.get("n") != args.id:
            continue
        if args.chapter is not None and item["k"] != args.chapter:
            continue
        if layout not in normalize(item.get("layout", "")):
            continue
        record = atlas["records"].get(str(item.get("n")), {})
        title = record.get("h") or item["h"]
        if keyword:
            fields = [
                title, chapters.get(item["k"], ""), item["code"], item["label"],
                item["path"], item.get("desc", ""), record.get("status", ""),
                record.get("design", ""), *record.get("topic", []),
                *record.get("ev", []), *record.get("org", []),
            ]
            if not any(keyword in value.casefold() for value in fields):
                continue
        yield item, title


def describe(rows, atlas):
    last = None
    for item, title in rows:
        code = item["code"]
        if last != code or code == "ART":
            record = atlas["records"].get(str(item.get("n")), {})
            print(f"\n{code}  {title}")
            print(item["url"])
            print(record.get("design") or item.get("desc", ""))
            last = code
        size = " × ".join(map(str, item["size"]))
        print("  " + " · ".join(filter(None, [item["label"], item.get("layout"), size, item["path"]])))
        if "colors" in item:
            print("    " + " · ".join(filter(None, [
                "Colors " + " ".join(item["colors"]) if item["colors"] else "",
                "Type " + "/".join(item["sizes"]) if item["sizes"] else "",
                "Strokes " + "/".join(item["lines"]) if item["lines"] else "",
            ])))


def main():
    parser = argparse.ArgumentParser(
        description="Search the local figure index. The default selection is all scientific figures.",
        allow_abbrev=False,
    )
    parser.add_argument("--id", type=int, metavar="ID", help="Catalog entry number, e.g. 4")
    parser.add_argument("--chapter", type=int, choices=range(1, 9), help="Chapter number")
    parser.add_argument("--role", choices=ROLES, help="Filter by figure role")
    parser.add_argument("--keyword", default="", help="Match titles, visual notes, tags or filenames")
    parser.add_argument("--layout", default="", help="Match a layout, e.g. side-by-side or stacked")
    parser.add_argument("--guide", action="store_true", help="Include design notes and measured parameters")
    parser.add_argument("--limit", type=int, default=20, help="Show up to 20 matches by default, or 0 for all")
    parser.add_argument("--verify", action="store_true", help="Verify the full index and ignore search filters")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit must be zero or a positive integer")
    try:
        atlas = json.loads((REFERENCES / "atlas.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        parser.error("Cannot read references/atlas.json. Check the installation.")
    if args.verify:
        return verify(atlas)
    rows = list(search(atlas, args))
    shown = rows[:args.limit] if args.limit else rows
    if args.guide:
        describe(shown, atlas)
    else:
        for item, title in shown:
            print(item["code"], title, item["label"], item.get("layout", "—"),
                  item["path"], item["url"], sep="\t")
    print(f"Showing {len(shown)} of {len(rows)} matches.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
