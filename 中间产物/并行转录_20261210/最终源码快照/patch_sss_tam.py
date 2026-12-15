"""Generate fresh MSCZ from MuseScore 4 SSS import; originals never modified."""
import argparse,copy,xml.etree.ElementTree as E
from pathlib import Path
from zipfile import ZipFile
a=argparse.ArgumentParser();a.add_argument('source',type=Path);a.add_argument('output',type=Path);args=a.parse_args()
assert args.source.resolve()!=args.output.resolve()
with ZipFile(args.source) as zi:
    entry=next(x for x in zi.namelist() if x.endswith('.mscx'))
    root=E.fromstring(zi.read(entry))
    score=root.find('Score')
    part,= [p for p in score.findall('Part') if p.findtext('trackName')=='Tam-tam / Tambourine / Glockenspiel']
    staffs=score.findall('Staff'); idx=0
    for p in score.findall('Part'):
        if p is part: break
        idx+=len(p.findall('Staff'))
    bars=staffs[idx].findall('Measure')
    assert len(bars)==272
    inst=part.find('Instrument')
    pitched=copy.deepcopy(inst)
    def tag(el,k,v):
        x=el.find(k)
        if x is None: x=E.SubElement(el,k)
        x.text=str(v)
    for k in ('Drum','useDrumset','percussionPanelColumns','transposeChromatic','transposeDiatonic'):
        for x in pitched.findall(k): pitched.remove(x)
    tag(pitched,'transposeChromatic',24); tag(pitched,'transposeDiatonic',14)
    tag(pitched,'trackName','Glockenspiel')
    for c in pitched.findall('Channel'):pitched.remove(c)
    E.SubElement(E.SubElement(pitched,'Channel'),'program',value='9')
    change=E.Element('InstrumentChange'); change.append(pitched);tag(change,'text','Glockenspiel')
    voice=bars[207].find('voice')
    voice.insert(0,change)
    staff=E.Element('StaffTypeChange');sub=E.SubElement(staff,'StaffType',group='pitched');tag(sub,'name','stdNormal')
    bars[207].insert(0,staff)
    for stxt in voice.findall("StaffText"):
        if stxt.findtext("text")=="Glockenspiel": voice.remove(stxt)
    inst.set('id','tam-tam');tag(inst,'instrumentId','unpitched-percussion.tam-tam');tag(inst,'trackName','Tam-tam')
    for k in ('transposeChromatic','transposeDiatonic'):
        for x in inst.findall(k):inst.remove(x)
    for m,b in enumerate(bars,1):
        for n in b.findall('.//Note'):
            p=n.find('pitch'); assert p is not None
            if m>=208: p.text=str(int(p.text)+24)
    with ZipFile(args.output,'x',compression=8) as zo:
        for key in zi.namelist():
            zo.writestr(key,E.tostring(root,encoding='UTF-8',xml_declaration=True) if key==entry else zi.read(key))
