"""Historical intermediate patch, superseded: raw native pitch is not ppitch.

Kept only to explain the early audit trail. Use patch_fifth_ottavas.py instead.
"""
raise SystemExit('Superseded octave patch: use 最终源码快照/patch_fifth_ottavas.py and the current audit report.')
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import hashlib, json, copy, xml.etree.ElementTree as E

BASE = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
target = BASE / '成品/05_utsukushiki-hito_管弦总谱.mscz'
expected = '60c767cc988acf9fa34ae8dc42ab213e461278b4fcd3f036ce8919b0406e1caa'
assert hashlib.sha256(target.read_bytes()).hexdigest() == expected, 'Score has changed; recheck before applying.'
xml = E.parse(BASE / '中间产物/MusicXML/05_utsukushiki-hito_管弦总谱.musicxml')
with ZipFile(target) as z:
    entry = next(n for n in z.namelist() if n.endswith('.mscx'))
    root = E.fromstring(z.read(entry))
    original = E.tostring(root)
    staff = root.findall('Score/Staff')[24]
    bars = [b for b in staff.findall('Measure') if b.find('multiMeasureRest') is None]
    log = []
    for m in (79, 307):
        ns = bars[m-1].findall('.//Chord/Note/pitch')
        xb = xml.find("part[@id='pf']").findall('measure')[m-1]
        xn = [n for n in xb.findall('note') if n.findtext('staff') == '1' and n.find('pitch') is not None]
        wanted = Counter(12*(int(n.findtext('pitch/octave'))+1) + {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[n.findtext('pitch/step')] + int(n.findtext('pitch/alter','0')) for n in xn)
        assert Counter(int(n.text)+12 for n in ns) == wanted
        for n in ns:
            old = int(n.text)
            n.text = str(old+12)
            log.append({'measure':m,'staff':'piano upper','before_midi':old,'after_midi':old+12})
    # Reversing exactly these changes must reproduce every original XML element.
    restored = copy.deepcopy(root)
    rb = [b for b in restored.findall('Score/Staff')[24].findall('Measure') if b.find('multiMeasureRest') is None]
    for m in (79,307):
        for n in rb[m-1].findall('.//Chord/Note/pitch'): n.text = str(int(n.text)-12)
    assert E.tostring(restored) == original
    temporary = target.with_suffix('.audit-tmp.mscz')
    with ZipFile(temporary, 'w') as out:
        out.comment = z.comment
        for info in z.infolist():
            out.writestr(info, E.tostring(root, encoding='utf-8', xml_declaration=True) if info.filename == entry else z.read(info.filename))
with ZipFile(temporary) as z:
    assert z.testzip() is None
temporary.replace(target)
(OUT / '第五首八度修正记录.json').write_text(json.dumps({'before_sha256':expected,'after_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'changes':log,'source_checked':True,'render_after_fix':'not yet; MuseScore CLI cannot access the current graphical session'},ensure_ascii=False,indent=2))
print(f'Corrected {len(log)} native noteheads; all other score elements and archive entries preserved.')
