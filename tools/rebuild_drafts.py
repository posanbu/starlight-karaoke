"""Run the historical entry and merge steps in isolation. Outputs are drafts."""

from pathlib import Path
from shutil import copytree
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "build/drafts"
FINAL = Path("中间产物/并行转录_20261210/最终源码快照")


def run(folder, script, *args):
    print(script, *args, flush=True)
    subprocess.run(
        [sys.executable, "-B", "-X", "utf8", script, *args],
        cwd=WORK / folder,
        check=True,
    )


if __name__ == "__main__":
    source = Path("转录工程/源码")
    for folder in (
        source,
        Path("转录工程/依据"),
        Path("转录工程/校对/05-06_音高校对_20261210"),
        FINAL,
    ):
        copytree(ROOT / folder, WORK / folder, dirs_exist_ok=True)
    (WORK / "转录工程/校对").mkdir(exist_ok=True)
    run(source, "sss_vocal_revision.py")
    for name in ("wild_screen", "wagamama", "medal", "pen", "utsukushiki", "sss"):
        run(source, f"build_{name}.py")
    run(FINAL, "merge_fifth.py", "328")
    run(FINAL, "merge_preview.py", "272")
    for song, draft, key in [
        ("5", "05_第1至328小节_并行转录预览.musicxml", "fifth"),
        ("6", "06_SSS_full_m272_preview.musicxml", "sss"),
    ]:
        run(
            FINAL,
            "refine_checkpoint.py",
            song,
            draft,
            key + "_instruments_verified.json",
            f"0{song}_full_musicxml.musicxml",
        )
    print("Historical MusicXML drafts:", WORK / "中间产物")
