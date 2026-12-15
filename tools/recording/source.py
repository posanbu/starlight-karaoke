from pathlib import Path
import zipfile, xml.etree.ElementTree as E, os, re

P = Path(__file__).resolve().parents[2]
K = P / "转录工程/KTV素材_20261215"
X = P / "build/recording"
X.mkdir(parents=True, exist_ok=True)


def load(f):
    with zipfile.ZipFile(f) as z:
        n = next(i for i in z.namelist() if i.endswith(".mscx") and "/" not in i)
        return E.fromstring(z.read(n)).find("Score")


def path(i):
    return next((P / "成品").glob("%02d_*.mscz" % i))


def get(i):
    return load(path(i))


import csv


def rows(name, i):
    return [
        r
        for r in csv.DictReader(
            (K / "时间轴" / (name + ".csv")).open(encoding="utf-8-sig")
        )
        if r["曲号"] == str(i)
    ]


def times(i):
    return {
        int(r["小节"]): tuple(float(r[q] or "nan") / 1000 for q in ["起ms", "止ms"])
        for r in rows("小节", i)
    }


def pitch(p):
    return "C Db D Eb E F Gb G Ab A Bb B".split()[int(p) % 12] + str(int(p) // 12 - 1)


def bar(s, sid, mb):
    return [
        m
        for m in s.find(f'Staff[@id="{sid}"]').findall("Measure")
        if m.find("multiMeasureRest") == None
    ][mb - 1]
