"""Validate the public page index and optionally compare locally held originals."""

import argparse
import csv
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "原始资料"
PDF = "原始资料/少女歌剧剧场版总谱-插入歌.pdf"
PHOTO = "原始资料/p102.heic"
SPANS = [
    (5, 29, 149),
    (31, 56, 223),
    (59, 81, 322),
    (83, 110, 247),
    (113, 149, 328),
    (151, 198, 272),
]


def rows(filename):
    with (INDEX / filename).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))[1:]


def validate():
    originals = rows("原件清单.csv")
    images = rows("校对图清单.csv")
    if [row[0] for row in originals] != [PDF, PHOTO] or len(images) != 90:
        raise ValueError("Unexpected source inventory")
    seen = set()
    for row in originals + images:
        name, size, sha, *_ = row
        if (
            name in seen
            or int(size) <= 0
            or len(row) != 7
            or not all(row)
            or not re.fullmatch(r"[0-9a-f]{64}", sha)
        ):
            raise ValueError(name)
        seen.add(name)
    pages = rows("小节页码.csv")
    bars = {}
    for song, (first, last, count) in enumerate(SPANS, 1):
        group = [r for r in pages if int(r[0]) == song]
        if [int(r[4]) for r in group] != list(range(first, last + 1)):
            raise ValueError(f"Missing pages for song {song}")
        next_bar = 1
        for row in group:
            start, stop, pdf, printed = map(int, row[2:6])
            if (
                start != next_bar
                or stop < start
                or printed != pdf - 1
                or row[6] != (PHOTO if pdf == 103 else PDF)
            ):
                raise ValueError(row)
            for n in range(start, stop + 1):
                bars[song, n] = row
            next_bar = stop + 1
        if next_bar != count + 1:
            raise ValueError(f"Unexpected last bar for song {song}")
    if len(pages) != sum(b - a + 1 for a, b, _ in SPANS):
        raise ValueError("Unexpected page count")
    print(
        f"索引通过，{len(originals)} 件原件，{len(images)} 张校对图，"
        f"{len(pages)} 页乐谱，{len(bars)} 小节。"
    )
    return originals, bars


def compare(root, inventory):
    ok = True
    for name, size, sha, *_ in inventory:
        f = root / name
        if not f.is_file():
            print("未找到", name)
            ok = False
            continue
        digest = hashlib.sha256()
        with f.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        match = f.stat().st_size == int(size) and digest.hexdigest() == sha
        print("一致" if match else "与记录副本不同", name)
        ok = ok and match
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--files", action="store_true", help="核对两个本地原件的大小及 SHA-256")
    parser.add_argument("--root", type=Path, help="包含原始资料目录的项目根路径，同时启用文件校验")
    parser.add_argument(
        "--bar", type=int, nargs=2, metavar=("SONG", "BAR"), help="按曲号和小节查页"
    )
    args = parser.parse_args()
    originals, bars = validate()
    if args.bar:
        row = bars.get(tuple(args.bar))
        if not row:
            parser.error("曲号或小节超出六首的范围")
        print(f"{row[1]} 第 {row[2]}–{row[3]} 小节 · PDF 第 {row[4]} 页 · 印刷第 {row[5]} 页")
        print(row[6])
    if (args.files or args.root) and not compare(args.root or ROOT, originals):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
