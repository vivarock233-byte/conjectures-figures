#!/usr/bin/env python3
"""在本地检索公开来源与制图参数，无需联网。"""

import argparse
from collections import Counter
import json
import sys
from pathlib import Path


REFERENCES = Path(__file__).resolve().parents[1] / "references"
SCIENCE = ("main", "evidence", "result")
ROLES = (*SCIENCE, "share", "art", "paper", "all")


def verify(atlas):
    """Validate the source index, without opening external URLs."""
    items, records = atlas["items"], atlas["records"]
    counts = Counter(i["role"] for i in items)
    ok = counts == dict(main=270, evidence=766, result=6, share=270, art=20, paper=15)
    ok &= len(records) == 270 and len(atlas["chapters"]) == 8
    for i in items:
        if i["role"] in (*SCIENCE, "share"):
            record = records.get(str(i.get("n")), {})
            ok &= i["k"] == record.get("k") and i["url"] == record.get("url")
        ok &= i["url"].startswith(("https://conjectures.claude.com/", "https://www.anthropic.com/"))
    for role in ("main", "share"):
        ok &= Counter(str(i["n"]) for i in items if i["role"] == role) == Counter(records.keys())
    for ch in atlas["chapters"]:
        ok &= ch["science"] == sum(i["role"] in SCIENCE and i["k"] == ch["id"] for i in items)
    if not ok:
        print("索引不完整或关联有误。", file=sys.stderr)
        return 1
    print(f"通过。{len(records)} 条记录，{len(items)} 个来源索引。仅检查本地索引。")
    return 0


def normalize_layout(text):
    return "".join(text.casefold().split())


def search(atlas, args):
    roles = (args.role,) if args.role else SCIENCE
    keyword = args.keyword.strip().casefold()
    layout = normalize_layout(args.layout)
    chapters = {c["id"]: c["name"] for c in atlas["chapters"]}
    for item in atlas["items"]:
        if args.role != "all" and item["role"] not in roles:
            continue
        if args.id is not None and item.get("n") != args.id:
            continue
        if args.chapter is not None and item["k"] != args.chapter:
            continue
        if layout not in normalize_layout(item.get("layout", "")):
            continue
        record = atlas["records"].get(str(item.get("n")), {})
        title = record.get("h") or item["h"]
        if keyword:
            fields = [
                title, chapters.get(item["k"], ""), item["code"], item["label"],
                item["path"], item.get("desc", ""),
                record.get("status", ""),
                *record.get("topic", []), *record.get("ev", []), *record.get("org", []),
            ]
            if not any(keyword in value.casefold() for value in fields):
                continue
        yield (item["code"], title, item["label"], item.get("layout", "—"),
               item["path"], item["url"])


def main():
    parser = argparse.ArgumentParser(
        description="离线查图，默认列官网主图、证据图和结果图。列出原始文件名或论文页码及来源网址。",
        allow_abbrev=False, add_help=False,
    )
    parser.add_argument("-h", "--help", action="help", help="显示使用说明")
    parser.add_argument("--id", type=int, metavar="编号", help="官网条目编号，例如 4")
    parser.add_argument("--chapter", type=int, choices=range(1, 9), help="章节编号")
    parser.add_argument("--role", choices=ROLES, help="依次为主图、证据、结果、分享图、插画、论文、全部")
    parser.add_argument("--keyword", default="", metavar="关键词", help="搜索标题、标签和文件名等")
    parser.add_argument("--layout", default="", metavar="版式", help="版式子串，忽略空格，例如 上1下2")
    parser.add_argument("--limit", type=int, default=20, metavar="行数", help="默认显示前 20 幅，0 显示全部")
    parser.add_argument("--verify", action="store_true", help="仅校验随包索引的条目和来源关联，忽略筛选")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("--limit 需为非负整数")
    try:
        atlas = json.loads((REFERENCES / "atlas.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        parser.error("无法读取 references/atlas.json，请检查来源索引")
    if args.verify:
        return verify(atlas)
    rows = list(search(atlas, args))
    shown = rows[:args.limit] if args.limit else rows
    for row in shown:
        print(*row, sep="\t")
    print(f"共匹配 {len(rows)} 幅，显示 {len(shown)} 幅。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
