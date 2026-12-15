"""Prepare/verify full score native exports. No automatic overwrite of originals."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ap=argparse.ArgumentParser()
ap.add_argument('operation',choices=('job','check'))
ap.add_argument('song',type=int,choices=(5,6))
ap.add_argument('source',type=Path)
ap.add_argument('--work',type=Path,default=Path(__file__).resolve().parent)
args=ap.parse_args()
w=args.work
target=w/f'{args.song:02d}_full_candidate.mscz'
pdf=w/f'{args.song:02d}_full_candidate.pdf'
mid=w/f'{args.song:02d}_full_candidate.mid'
raw=ET.parse(args.source)
parts=raw.findall('part'); bars={len(p.findall('measure')) for p in parts}
expected_bars={5:328,6:272}[args.song]; expected_staves={5:34,6:29}[args.song]
assert len(parts)=={5:32,6:27}[args.song] and bars=={expected_bars},(len(parts),bars)
if args.operation=='job':
    (w/f'{args.song:02d}_full_job.json').write_text(json.dumps([{'in':str(args.source),'out':[str(target),str(pdf),str(mid)]}],ensure_ascii=False))
else:
    with ZipFile(target) as z:
        assert z.testzip() is None
        m=ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.mscx'))))
    staffs=m.findall('Score/Staff')
    assert len(staffs)==expected_staves and {len(x.findall('Measure')) for x in staffs}=={expected_bars}
    assert mid.read_bytes()[:4]==b'MThd' and pdf.read_bytes()[:4]==b'%PDF'
    print(target.name,f'{len(staffs)} staves × {expected_bars} measures; PDF and MIDI file structures valid')
