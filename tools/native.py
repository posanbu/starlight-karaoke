"""Read MuseScore 4 concert pitch, ties, lyrics and score time in quarter-note ticks."""

import xml.etree.ElementTree as E
from fractions import Fraction as F
from zipfile import ZipFile

DT = {
    "long": F(4),
    "breve": F(2),
    "whole": F(1),
    "half": F(1, 2),
    "quarter": F(1, 4),
    "eighth": F(1, 8),
    "16th": F(1, 16),
    "32nd": F(1, 32),
    "64th": F(1, 64),
    "128th": F(1, 128),
    "256th": F(1, 256),
    "512th": F(1, 512),
    "1024th": F(1, 1024),
}


def voice_events(voice, bar_duration=F(1)):
    pos = F(0)
    factors = []
    for el in voice:
        yield el, pos
        if el.tag == "location":
            pos += F(el.findtext("fractions", "0"))
        elif el.tag == "Tuplet":
            factors.append(F(int(el.findtext("normalNotes")), int(el.findtext("actualNotes"))))
        elif el.tag == "endTuplet":
            factors.pop()
        elif el.tag in ("Chord", "Rest"):
            if el.find("acciaccatura") is not None or el.find("appoggiatura") is not None:
                continue
            typ = el.findtext("durationType")
            dur = (
                F(el.findtext("duration", str(bar_duration)))
                if typ == "measure" or el.find("duration") is not None
                else DT[typ]
            )
            if el.find("duration") is None:
                dur *= sum((F(1, 2**i) for i in range(int(el.findtext("dots", "0")) + 1)), F(0))
            for factor in factors:
                dur *= factor
            pos += dur

    yield None, pos


def extract(path, lengths):
    with ZipFile(path) as z:
        member = next(n for n in z.namelist() if n.endswith(".mscx") and "/" not in n)
        score = E.fromstring(z.read(member)).find("Score")
    out = []
    # The saved Note/pitch and tpc agree with the calibrated player exports.
    # Do not apply a written transposition or octave marking a second time.
    for si, staff in enumerate(score.findall("Staff"), 1):
        bars = [m for m in staff.findall("Measure") if m.find("multiMeasureRest") is None]
        if len(bars) != len(lengths):
            raise ValueError(f"{path.name} staff {si}: unexpected measure count")
        for m, measure in enumerate(bars, 1):
            for j, voice in enumerate(measure.findall("voice")):
                events = list(voice_events(voice, F(lengths[m - 1], 1920)))
                for index, (chord, start) in enumerate(events):
                    if chord is None or chord.tag != "Chord":
                        continue
                    end = events[index + 1][1]
                    if chord.find("acciaccatura") is not None or chord.find("appoggiatura") is not None:
                        end = start
                    tick = round(start * 1920)
                    duration = round((end - start) * 1920)
                    lyric = chord.findtext("Lyrics/text", "")
                    for n in chord.findall("Note"):
                        tie = int(n.find('Spanner[@type="Tie"]/prev') is not None)
                        tie += 2 * int(n.find('Spanner[@type="Tie"]/next') is not None)
                        out.append(
                            [
                                si,
                                m,
                                tick,
                                duration,
                                int(n.findtext("pitch")),
                                lyric,
                                j,
                                tie,
                                int(n.findtext("tpc", "14")),
                                n.findtext("head", ""),
                                int(n.findtext("play", "1")),
                            ]
                        )
    return out
