from pathlib import Path
from zipfile import ZipFile
import re, json
from xml.etree import ElementTree as E
import sys

here=Path(__file__).resolve().parent
root=Path(__file__).resolve().parents[3]
songs=[int(x) for x in sys.argv[1:]]
assert songs and set(songs)<={5,6}
files=[f'{s:02d}_full_musicxml.musicxml' for s in songs]
ref=root/'转录工程/工具/validate_xml.py'
core=ref.read_text().split('record=ROOT',1)[0]
core=re.sub(r'^ROOT=.*$',f'ROOT=Path({str(here)!r})',core,flags=re.M)
core=re.sub(r'^FILES=.*$',f'FILES={files!r}',core,flags=re.M)
core=core.replace("ROOT/'中间产物'/'MusicXML'/filename","ROOT/filename")
space={}
exec(core,space)
for s,r in zip(songs,space['results']):
    assert r['measures']=={5:328,6:272}[s]
    assert r['parts']=={5:32,6:27}[s]
    assert r['all_parts_same_length'] and not r['structure_issues'] and not r['tie_audit_flags'],r
    f=here/f'{s:02d}_full_musicxml.musicxml'
    xr=E.parse(f)
    for p in xr.findall('part'):
        ms=p.findall('measure')
        assert [int(m.get('number')) for m in ms]==list(range(1,r['measures']+1)),p.get('id')
    if s==6:
        vocal=root/'中间产物/MusicXML/06_super-star-spectacle_双人声.musicxml'
        vx=E.parse(vocal)
        def canonical_bar(m):
            return [(n.findtext('pitch/step'),n.findtext('pitch/alter','0'),n.findtext('pitch/octave'),n.findtext('duration'),n.findtext('type'),
                    n.findtext('lyric/text'),n.findtext('lyric/syllabic'),tuple(t.get('type') for t in n.findall('tie')),len(n.findall('dot'))) for n in m.findall('note')]
        vstats={}
        for pid in ('vo1','vo2'):
            a=xr.findall(f"part[@id='{pid}']/measure")
            b=vx.findall(f"part[@id='{pid}']/measure")
            assert len(a)==len(b)==272 and all(canonical_bar(m)==canonical_bar(n) for m,n in zip(a,b)),pid
            vstats[pid]={'matched_measures':272,'lyrics':sum(len(m.findall('note/lyric/text')) for m in a)}
        r['standalone_vocal_comparison']=vstats
    stem='06_full_tam_fixed' if s==6 and (here/'06_full_tam_fixed.mscz').exists() else f'{s:02d}_full_candidate'
    with ZipFile(here/(stem+'.mscz')) as z:
        assert z.testzip() is None
        nr=E.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.mscx'))))
    st=nr.findall('./Score/Staff')
    assert len(st)=={5:34,6:29}[s] and {len(x.findall('Measure')) for x in st}=={r['measures']}
    r['native_staves']=len(st)
    r['native_measures']=r['measures']
    r['verification_limits']='Bar extents, voice overlap, and pitched ties are structural checks; not independent pitch-by-pitch, articulation, engraving, or audio verification.'
    (here/f'{s:02d}_full_verified.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print(s,'VALIDATION PASSED',r.get('standalone_vocal_comparison',''))
