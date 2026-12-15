import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from score import ROOT, read, filename, render, degree, midi


class Score(unittest.TestCase):
    def test_spelling(self):
        self.assertEqual(midi("C♭5"), midi("B4"))
        self.assertEqual(degree("G3", "A4"), ("2", 1))
        self.assertEqual(degree("B♭3", "A4"), ("7", 0))
        self.assertEqual(degree("G3", "B♭4"), ("♭3", 1))
        self.assertEqual(degree("B♭3", "B♭4"), ("1", 1))
        self.assertEqual(degree("E♭4", "D♭3"), ("♭7", -2))
        self.assertEqual(degree("G♭4", "D♭3"), ("5", -2))

    def test_vocal_edit(self):
        score = read(ROOT / "scores" / filename(6))
        n = next(n for n in score["notes"] if n["staff"] == 23 and n["bar"] == 51)
        n["pitch"] = "D5"
        n["display"] = "テ"
        result = render(score)
        note = next(e for e in result["notes"] if e["id"] == n["id"])
        self.assertEqual((note["midi"], note["degree"]), (74, "4"))
        self.assertEqual(result["harmony"][0]["semitones"], 8)
        self.assertTrue(
            next(p for p in result["phrases"] if n["id"] in p["notes"])["text"].startswith("テ")
        )

    def test_instrument_edit(self):
        score = read(ROOT / "scores" / filename(6))
        score["staffMusic"][0]["parts"][0]["notes"][0][2] = "G5"
        self.assertEqual(render(score)["staffMusic"][0]["notes"][0][3], 79)


if __name__ == "__main__":
    unittest.main()
