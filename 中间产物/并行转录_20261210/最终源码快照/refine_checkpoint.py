"""Apply explicitly verified instrument identities, without editing the base project."""
import argparse
import copy
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ap=argparse.ArgumentParser()
ap.add_argument('song',type=int,choices=(5,6))
ap.add_argument('source',type=Path)
ap.add_argument('timeline',type=Path)
ap.add_argument('output',type=Path)
args=ap.parse_args()
assert args.source.resolve()!=args.output.resolve()
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'转录工程/源码'))
import round2_instruments as ins
# Triangle's open strike is General MIDI percussion note 81; add a temporary
# template because this project's trimmed template set does not include it.
if 'triangle' not in ins.TEMPLATES:
    tpl=copy.deepcopy(ins.TEMPLATES['tambourine'])
    for field,value in (('trackName','Triangle'),('shortName','Trgl.'),('musicXMLid','drum.triangle')):
        el=tpl.find(field)
        if el is None:el=ET.SubElement(tpl,field)
        el.text=value
    ins.TEMPLATES['triangle']=tpl
ins.DRUM_PITCH['triangle']=81
for pid,changes in json.loads(args.timeline.read_text()).items():
    line=ins.CHANGES[args.song].setdefault(pid,{1:ins.BASE.get(pid)})
    line.update({int(k):v for k,v in changes.items()})
    assert line.get(1) is not None,(pid,line)
tree=ET.parse(args.source)
root=tree.getroot()
def signature(root):
    return [
        (part.get('id'), tuple((m.get('number'),tuple((ET.tostring(n.find('pitch'),encoding='unicode').strip() if n.find('pitch') is not None else None,
                 n.findtext('duration'),n.findtext('voice'),n.findtext('staff'),n.findtext('lyric/text')) for n in m.findall('note'))) for m in part.findall('measure')))
        for part in root.findall('part')]
# Glock table starts on this exact source measure, on pitched treble staff.
if args.song==6:
    bar=root.find('./part[@id="tam"]/measure[@number="208"]')
    if bar is not None:
        attr=bar.find('attributes')
        if attr is None:
            attr=ET.Element('attributes');bar.insert(0,attr)
        if attr.find('key') is None:
            k=ET.Element('key');ET.SubElement(k,'fifths').text='1'
            at=next((i for i,x in enumerate(attr) if x.tag not in ('footnote','level','divisions')),len(attr))
            attr.insert(at,k)
before=signature(root)
ins.refine_musicxml(root,args.song)
if args.song==5:
    from patch_fifth_ottavas import relocate_musicxml_octaves
    relocate_musicxml_octaves(root)
assert signature(root)==before
pitch_corrections=[]
if args.song==5:
    from patch_fifth_visual_pitch import repair_xml
    pitch_corrections=repair_xml(root)
for part in root.findall('part'):
    pid=part.get('id')
    score_part=root.find(f'./part-list/score-part[@id="{pid}"]')
    declared={a.get('id') for a in score_part.findall('score-instrument')}
    for a in part.findall('.//note/instrument'):
        assert a.get('id') in declared,(pid,a.get('id'))
ET.indent(tree,space='  ')
tree.write(args.output,encoding='utf-8',xml_declaration=True)
print(f'{args.output}: instrument references valid; {len(pitch_corrections)} source-verified pitch corrections; rhythm and lyrics unchanged')
