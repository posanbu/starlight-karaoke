"""Reopen the two committed variants via MuseScore and audit durations and transposition."""

from add import *
import subprocess

variants = P / "转录工程/校对/器乐补录_20261215"
MSCORE = os.environ.get("MSCORE", "mscore")

import csv, hashlib, unicodedata


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def mms(s):
    return [m for m in s.findall("Measure") if m.find("multiMeasureRest") is None]


def content(e):
    return (e.tag, e.attrib, (e.text or "").strip(), [content(el) for el in e])


def name(n):
    return (
        n.findtext("pitch/step")
        + {"0": "", "-1": "♭", "1": "♯"}[n.findtext("pitch/alter", "0")]
        + n.findtext("pitch/octave")
    )


def midi(n):
    return (
        (int(n.findtext("pitch/octave")) + 1) * 12
        + "C.D.EF.G.A.B".index(n.findtext("pitch/step"))
        + int(n.findtext("pitch/alter", "0"))
    )


rows = []
receipt = {}
for i in range(1, 7):
    assert sha(path(i)) == json.load((K / "原始对齐/谱面" / f"{i}.json").open())["sha"]
    receipt[path(i).name] = dict(sha256=sha(path(i)))
for i in [2, 3]:
    original = path(i)
    updated = next(variants.glob(f"0{i}_*.mscz"))
    src = get(i)
    dst = load(updated)
    for suffix in ("-reopen.mscz", "-check.musicxml"):
        subprocess.run(
            [MSCORE, "-o", str(X / f"0{i}{suffix}"), str(updated)], check=True
        )
    again = load(X / f"0{i}-reopen.mscz")
    with zipfile.ZipFile(original) as a, zipfile.ZipFile(updated) as b:
        assert a.namelist() == b.namelist() and b.testzip() is None
        for n in a.namelist():
            if not n.endswith(".mscx"):
                assert a.read(n) == b.read(n)
    assert all(
        content(e) == content(f)
        for e, f in zip(src.findall("Part"), dst.findall("Part"))
    )
    diff = []
    for si, (a, b) in enumerate(zip(src.findall("Staff"), dst.findall("Staff")), 1):
        assert len(mms(a)) == len(mms(b))
        for j, (x, y) in enumerate(zip(mms(a), mms(b)), 1):
            if content(x) != content(y):
                diff.append([si, j])
            for tag in (
                "Harmony",
                "InstrumentChange",
                "KeySig",
                "Tempo",
                "Dynamic",
                "TimeSig",
            ):
                assert [content(e) for e in x.iter(tag)] == [
                    content(e) for e in y.iter(tag)
                ]
    assert diff == (
        [[20, 94], [20, 95]] if i == 2 else [[19, j] for j in range(239, 245)]
    )
    assert all(len(mms(s)) == len(times(i)) for s in again.findall("Staff"))
    xx = E.parse(X / f"0{i}-check.musicxml").getroot()
    preserved = [
        e.text for e in xx.findall(".//words") if e.text and "据原录音补录" in e.text
    ]
    assert len(preserved) == i - 1
    print(i, preserved)
    data = dict(
        sha256=sha(updated),
        bars=len(times(i)),
        existingStaffEdits=diff,
        addedStaffs=len(again.findall("Staff")) - len(src.findall("Staff")),
        verifiedBars=[],
        sourceText=preserved,
        museScore=xx.findtext("identification/encoding/software"),
    )
    receipt[updated.name] = data
    for index, bars, staff in (
        [(18, [94, 95], 20)]
        if i == 2
        else [(17, range(239, 245), 19), (-1, range(252, 262), 29)]
    ):
        part = xx.findall("part")[index]
        if index == -1:
            assert (
                part.findtext(".//transpose/diatonic") == "-5"
                and part.findtext(".//transpose/chromatic") == "-9"
            )
        for b, m in enumerate(part.findall("measure"), 1):
            if m.find("attributes/divisions") is not None:
                div = int(m.findtext("attributes/divisions"))
            if b not in bars:
                continue
            ns = [n for n in m.findall("note") if n.findtext("staff", "1") == "1"]
            total = 0
            positions = []
            pitches = []
            for n in ns:
                dur = int(n.findtext("duration", "0"))
                is_chord = n.find("chord") is not None
                if not is_chord:
                    at = total
                    total += dur
                if n.find("pitch") is None or b == 94 and at < div * 3:
                    continue
                p = midi(n) - (9 if index == -1 else 0)
                note = pitch(p).replace("b", "♭") if index == -1 else name(n)
                pitches.append(p)
                rows.append(
                    [
                        i,
                        staff,
                        b,
                        str(1 + F(at, div)),
                        str(F(dur, div)),
                        note,
                        name(n),
                        p,
                        ",".join(e.attrib["type"] for e in n.findall("tie"))
                        or ("倚音" if not dur else ""),
                    ]
                )
            assert total == 4 * div, (i, staff, b, total, div)
            actual = [
                int(n.findtext("pitch"))
                for n in bar(again, staff, b).findall("voice/Chord/Note")
                if n.findtext("head") != "slash"
            ]
            assert sorted(pitches) == sorted(actual), (i, b, pitches, actual)
            if index == -1:
                assert pitches == [p[0] for p in sax[b] if p[0] is not None]
                if b in [255, 256]:
                    assert m.find(".//tie").attrib["type"] == (
                        "start" if b == 255 else "stop"
                    )
            data["verifiedBars"].append([staff, b, total // div, len(pitches)])
with open(Q / "重开逐音.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "曲号",
            "谱表",
            "小节",
            "起拍（1 起）",
            "时值（四分音符）",
            "实音",
            "记谱音",
            "实音 MIDI",
            "延音或倚音",
        ]
    )
    w.writerows(rows)
(Q / "重开核验.json").write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
)
print(
    "Verified",
    len(rows),
    "pitched notes",
    sum(1 for r in rows if r[1] == 29),
    "sax heads incl. tie",
)
