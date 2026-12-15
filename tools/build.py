"""Build the static player from the six editable sing-along scores."""

import argparse
import hashlib
from score import ROOT, SONGS, compact, filename, read, render


def outputs():
    for name in ["index.html", "player.js", "player.css", "score.js"]:
        path = name if name == "index.html" else "assets/" + name
        yield path, (ROOT / "player" / name).read_bytes()
    songs = []
    for i in SONGS:
        song = render(read(ROOT / "scores" / filename(i)))
        if song["id"] != i:
            raise ValueError(f"Wrong score ID in {filename(i)}")
        songs.append(song)
    js = "const data=" + compact(songs).replace("</", "<\\/") + ";\n"
    yield "assets/songs.js", js.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    check = parser.parse_args().check
    site = ROOT / "docs"
    audio = read(ROOT / "config/audio.json")
    for name, digest in audio.items():
        path = site / "audio" / name
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Check the published recording at docs/audio/{name}")
    files = dict(outputs())
    required = (
        set(files) | {".nojekyll", "assets/vendor/vexflow-bravura.js"} | {"audio/" + k for k in audio}
    )
    if not check:
        for name, content in files.items():
            path = site / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    actual = {
        p.relative_to(site).as_posix() for p in site.rglob("*") if p.is_file() and p.name != ".DS_Store"
    }
    if actual != required:
        raise SystemExit(f"Unexpected or missing published paths: {sorted(actual ^ required)}")
    for name, content in files.items():
        if (site / name).read_bytes() != content:
            raise SystemExit(f"Stale docs/{name}. Run python3 tools/build.py")
    print(f"OK · {len(SONGS)} scores · {len(audio)} recordings · {len(required)} public files")


if __name__ == "__main__":
    main()
