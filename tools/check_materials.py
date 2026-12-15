"""Inventory curated material and verify file integrity on a fresh checkout."""

import argparse
import csv
import hashlib
import io
from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "guide/资料清单.csv"
FOLDERS = ("成品", "转录工程", "阶段谱", "中间产物")
TYPES = set(
    ".mscz .mxl .musicxml .xml .pdf .py .md .csv .tsv .gz .npz .ass .json .html .png .js".split()
)
BARS = [149, 223, 322, 247, 328, 272]


def inspect(path):
    if (
        path.is_symlink()
        or path.suffix not in TYPES
        or path.stat().st_size >= 100 * 1024**2
    ):
        raise ValueError(f"Review file before adding it: {path}")
    if path.suffix in {".mscz", ".npz", ".mxl"}:
        with zipfile.ZipFile(path) as z:
            if z.testzip():
                raise ValueError(f"Corrupt archive: {path}")
            if path.suffix == ".mscz":
                [source] = [
                    n for n in z.namelist() if "/" not in n and n.endswith(".mscx")
                ]
                with z.open(source) as f:
                    staff = ET.parse(f).find("./Score/Staff")
                bars = sum(
                    m.find("multiMeasureRest") is None for m in staff.findall("Measure")
                )
                if not bars:
                    raise ValueError(f"No measures in {path}")
                if path.parent == ROOT / "成品" or "据原录音补录" in path.name:
                    if bars != BARS[int(path.name[:2]) - 1]:
                        raise ValueError(f"Unexpected bar count in {path}: {bars}")
                return bars
    if path.suffix == ".pdf":
        with path.open("rb") as f:
            if f.read(5) != b"%PDF-":
                raise ValueError(f"Unexpected PDF header in {path}")
    return ""


def inventory():
    files = sorted(
        p
        for folder in FOLDERS
        for p in (ROOT / folder).rglob("*")
        if p.is_file()
        and not any(
            part.startswith(".") or part == "__pycache__"
            for part in p.relative_to(ROOT).parts
        )
    )
    if len(list((ROOT / "成品").glob("*.mscz"))) != 6:
        raise ValueError("Expected the six main scores in 成品/")
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["仓库相对路径", "字节", "SHA-256", "首谱表小节数"])
    for path in files:
        bars = inspect(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        writer.writerow(
            [path.relative_to(ROOT).as_posix(), path.stat().st_size, digest, bars]
        )
    print(f"{len(files)} files, {sum(p.stat().st_size for p in files) / 2**20:.2f} MiB")
    return stream.getvalue().encode("utf-8-sig")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--update", action="store_true", help="Refresh after an intentional change"
    )
    opts = parser.parse_args()
    actual = inventory()
    if opts.update:
        MANIFEST.write_bytes(actual)
    elif MANIFEST.read_bytes() != actual:
        raise SystemExit(
            "Material differs from guide/资料清单.csv. Inspect the diff before using --update."
        )
    else:
        print("All material matches guide/资料清单.csv.")
