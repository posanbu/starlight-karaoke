"""Reassemble the production timeline and subtitles from the alignment snapshot."""

import argparse
from pathlib import Path
from shutil import copyfile, copytree
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
src = root / "转录工程/KTV素材_20261215"
dest = root / "build/ktv"
tools = dest / "工具"


def assemble():
    copytree(src / "原始对齐", dest / "原始对齐", dirs_exist_ok=True)
    for path in ("时间轴", "字幕", "工具/vexflow-4.2.5"):
        (dest / path).mkdir(parents=True, exist_ok=True)
    for pattern in ("*.csv", "分行.txt"):
        for f in (root / "config").glob(pattern):
            copyfile(f, tools / f.name)
    for name, target in [
        ("index.html", "试听模板.html"),
        ("player.js", "播放器.js"),
        ("player.css", "播放器.css"),
        ("score.js", "旋律谱.js"),
    ]:
        copyfile(root / "player" / name, tools / target)
    lib = "vexflow-bravura.js"
    copyfile(root / "docs/assets/vendor" / lib, tools / "vexflow-4.2.5" / lib)
    for script in ("导出.py", "检查.py"):
        copyfile(src / "工具" / script, tools / script)
        subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(tools / script)], check=True
        )


def check():
    changed = []
    for sub in ("时间轴", "字幕"):
        for path in (src / sub).iterdir():
            if path.suffix not in (".json", ".csv", ".ass"):
                continue
            actual = dest / sub / path.name
            if path.read_text(encoding="utf-8-sig") != actual.read_text(
                encoding="utf-8-sig"
            ):
                changed.append(path.name)
    if changed:
        raise SystemExit(
            "Different from the production snapshot: " + ", ".join(changed)
        )
    print("Timeline and ASS match the production snapshot.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Compare against the saved snapshot"
    )
    args = parser.parse_args()
    assemble()
    if args.check:
        check()
