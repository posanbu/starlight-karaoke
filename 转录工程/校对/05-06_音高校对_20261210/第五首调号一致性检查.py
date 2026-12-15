"""Read-only all-bar written/concert key and pitch-spelling audit, song 5.

This checks file consistency, not whether the notes match the scanned source.
MuseScore 4.7.6 key semantics were checked against its tagged C++ reader/writer.
"""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import xml.etree.ElementTree as E
import json
import hashlib
import argparse

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--score', type=Path, default=BASE/'成品/05_utsukushiki-hito_管弦总谱.mscz')
ap.add_argument('--report', default='第五首调号一致性复检.json')
args = ap.parse_args()
xp = BASE/'中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml'
x = E.parse(xp)
with ZipFile(args.score) as z:
    r = E.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.mscx'))))
off = 0
bad = []
spelling_bad = []
spelling_skipped = []
count = 0
events = []
for p, np in zip(x.findall('part'), r.findall('Score/Part')):
    ss = r.findall('Score/Staff')[off:off+len(np.findall('Staff'))]
    off += len(ss)
    for si, s in enumerate(ss, 1):
        k = None
        td = tc = nk = na = 0
        unpitched = False
        bs = [b for b in s.findall('Measure') if b.find('multiMeasureRest') is None]
        for m, (xb, nb) in enumerate(zip(p.findall('measure'), bs), 1):
            for a in xb.findall('attributes'):
                for key in a.findall('key'):
                    if key.get('number') in (None, str(si)):
                        k = int(key.findtext('fifths', '0'))
                        events.append({'part': p.get('id'), 'staff': si,
                                       'measure': m, 'written_fifths': k})
                for t in a.findall('transpose'):
                    td = int(t.findtext('diatonic', '0'))
                    tc = int(t.findtext('chromatic', '0'))
                for clef in a.findall('clef'):
                    if clef.get('number') in (None, str(si)):
                        unpitched = clef.findtext('sign') == 'percussion'
            for key in nb.findall('.//KeySig'):
                nk = int(key.findtext('concertKey', '0'))
                na = int(key.findtext('actualKey', str(nk)))
            if k is not None and not unpitched:
                count += 1
                concert = k+7*tc-12*td
                if (nk, na) != (concert, k):
                    bad.append({'part': p.get('id'), 'staff': si, 'measure': m,
                                'expected_concert_written': [concert, k],
                                'native_concert_written': [nk, na]})
    # TPC2 carries written pitch spelling; omitted TPC2 means TPC1.
    native_bars = [[b for b in s.findall('Measure') if b.find('multiMeasureRest') is None] for s in ss]
    for mi, b in enumerate(p.findall('measure')):
        notes = [n for n in b.findall('note') if n.find('pitch') is not None]
        if not notes:
            continue
        if b.find('note/unpitched') is not None:
            spelling_skipped.append({'part':p.get('id'), 'measure':mi+1,
                                     'reason':'Mixed pitched and ad-lib unpitched cluster; compare separately.'})
            continue
        expected = Counter((dict(C=14,D=16,E=18,F=13,G=15,A=17,B=19)[n.findtext('pitch/step')]
                            +7*int(n.findtext('pitch/alter','0'))) for n in notes)
        actual = Counter(int(n.findtext('tpc2',n.findtext('tpc'))) for bs in native_bars
                         for n in bs[mi].findall('.//Chord/Note'))
        if actual != expected:
            spelling_bad.append({'part':p.get('id'), 'measure':mi+1,
                                 'expected_written_tpc':dict(expected),'native_written_tpc':dict(actual)})
report = {'key_staff_bars_checked':count, 'key_differences':bad,
          'written_pitch_spelling_bag_differences':spelling_bad,
          'spelling_comparison_skipped_mixed_bars':spelling_skipped,
          'xml_key_events':events,
          'score_sha256':hashlib.sha256(args.score.read_bytes()).hexdigest(),
          'xml_sha256':hashlib.sha256(xp.read_bytes()).hexdigest(),
          'limits':'File consistency only; source note positions, accidentals, rhythm and chord grouping require visual checks.'}
(OUT/args.report).write_text(json.dumps(report,ensure_ascii=False,indent=2))
print('Staff-bars:',count,'Key differences:',len(bad),'Written spelling bag differences:',len(spelling_bad))
print(json.dumps({'keys':bad[:25],'spelling':spelling_bad[:12]},ensure_ascii=False))
