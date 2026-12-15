"""Preserve sounding pitches while fixing imported piano octave-line endpoints.

MuseScore Note.pitch excludes staff ottava playback offsets (Note::ppitch).
MusicXML pitch already specifies the sounding octave. Never compare the raw
numbers without accounting for the octave line and exact note onset.
"""
from fractions import Fraction as F
from collections import defaultdict, Counter
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as E
import argparse

DT = {'long':F(4),'breve':F(2),'whole':F(1),'half':F(1,2),'quarter':F(1,4),
      'eighth':F(1,8),'16th':F(1,16),'32nd':F(1,32),'64th':F(1,64),
      '128th':F(1,128),'256th':F(1,256),'512th':F(1,512),'1024th':F(1,1024)}
RANGES = [(79,F(1,2),80,F(2,3),12),(82,F(0),82,F(1,4),12),
          (307,F(1,2),308,F(1,4),12)]

def voice_events(voice, bar_duration=F(1)):
    pos=F(0); factors=[]
    for el in voice:
        yield el,pos
        if el.tag=='location': pos+=F(el.findtext('fractions','0'))
        elif el.tag=='Tuplet': factors.append(F(int(el.findtext('normalNotes')),int(el.findtext('actualNotes'))))
        elif el.tag=='endTuplet': factors.pop()
        elif el.tag in ('Chord','Rest'):
            if el.find('acciaccatura') is not None or el.find('appoggiatura') is not None:continue
            typ=el.findtext('durationType')
            dur=F(el.findtext('duration',str(bar_duration))) if typ=='measure' else DT[typ]
            dur*=sum((F(1,2**i) for i in range(int(el.findtext('dots','0'))+1)),F(0))
            for factor in factors: dur*=factor
            pos+=dur

def native_ranges(staff):
    bars=[b for b in staff.findall('Measure') if b.find('multiMeasureRest') is None]
    result=[]
    for m,bar in enumerate(bars,1):
        for voice in bar.findall('voice'):
            for el,pos in voice_events(voice):
                if el.tag=='Spanner' and el.get('type')=='Ottava' and el.find('Ottava') is not None:
                    kind=el.findtext('Ottava/subtype');shift={'8va':12,'8vb':-12,'15ma':24,'15mb':-24}[kind]
                    loc=el.find('next/location');result.append((m,pos,m+int(loc.findtext('measures','0')),pos+F(loc.findtext('fractions','0')),shift))
    return result

def offset_at(ranges,m,pos):
    return sum(shift for a,x,b,y,shift in ranges if (a,x)<=(m,pos)<(b,y))

def xml_events(bar, staff='1'):
    div=int(bar.findtext('attributes/divisions','840'));pos=F(0);last=F(0)
    for el in bar:
        if el.tag=='backup':pos-=F(int(el.findtext('duration')),4*div)
        elif el.tag=='forward':pos+=F(int(el.findtext('duration')),4*div)
        elif el.tag=='note':
            chord=el.find('chord') is not None
            onset=last if chord else pos
            if el.findtext('staff','1')==staff and el.find('pitch') is not None:
                p=el.find('pitch');pitch=12*(int(p.findtext('octave'))+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[p.findtext('step')]+int(p.findtext('alter','0'))
                yield el,onset,pitch
            if not chord:
                last=pos
                if el.find('grace') is None:pos+=F(int(el.findtext('duration','0')),4*div)

def relocate_musicxml_octaves(root):
    part=root.find("part[@id='pf']");count=0
    for bar in part.findall('measure'):
        div=int(bar.findtext('attributes/divisions','840'))
        for direction in list(bar.findall('direction')):
            if direction.find('direction-type/octave-shift') is None:continue
            # Existing project emits these directions at bar start with offsets.
            off=direction.find('offset')
            if off is None:continue
            target=F(int(off.text),4*div)
            bar.remove(direction);direction.remove(off)
            pos=F(0);anchor=None
            for el in bar:
                if el.tag=='backup':pos-=F(int(el.findtext('duration')),4*div)
                elif el.tag=='forward':pos+=F(int(el.findtext('duration')),4*div)
                elif el.tag=='note' and el.find('chord') is None:
                    if pos==target and el.findtext('staff','1')==direction.findtext('staff','1'):
                        anchor=el;break
                    if el.find('grace') is None:pos+=F(int(el.findtext('duration','0')),4*div)
            assert anchor is not None,(bar.get('number'),target)
            bar.insert(list(bar).index(anchor),direction);count+=1
    return count

def repair_native(root, xmlroot):
    staff=root.findall('Score/Staff')[24]
    bars=[b for b in staff.findall('Measure') if b.find('multiMeasureRest') is None]
    lower=root.findall('Score/Staff')[25]
    lower_bars=[b for b in lower.findall('Measure') if b.find('multiMeasureRest') is None]
    part=xmlroot.find("part[@id='pf']")
    changes=[]
    # The m80 accompaniment belongs visually on the upper staff but must not
    # follow its melody's 8va. Put that voice on the lower staff internally,
    # cross-staff it upward, and retain its original sounding/written octave.
    upper_voices=bars[79].findall('voice')
    if len(upper_voices)==2:
        accompaniment=upper_voices[1]
        assert len(lower_bars[79].findall('voice'))==1
        assert len(accompaniment.findall('Chord'))==1
        assert len(accompaniment.findall('Chord/Note'))==4
        for event in accompaniment:
            assert event.tag in ('Chord','Rest')
            assert event.find('staffMove') is None
            move=E.Element('staffMove');move.text='-1';event.insert(1,move)
        bars[79].remove(accompaniment);lower_bars[79].append(accompaniment)
    else:
        assert len(upper_voices)==1 and len(lower_bars[79].findall('voice'))==2
        assert lower_bars[79].findall('voice')[1].findtext('Chord/staffMove')=='-1'
    for a,x,b,y,shift in RANGES:
        start=next(s for s in bars[a-1].findall(".//Spanner[@type='Ottava']") if s.find('Ottava') is not None)
        end=next(s for s in bars[b-1].findall(".//Spanner[@type='Ottava']") if s.find('prev') is not None)
        for spanner,branch,dm,df in [(start,'next',b-a,y-x),(end,'prev',a-b,x-y)]:
            loc=spanner.find(branch+'/location')
            for child in list(loc):loc.remove(child)
            if dm:E.SubElement(loc,'measures').text=str(dm)
            if df:E.SubElement(loc,'fractions').text=str(df)
        voice=next(v for v in bars[b-1].findall('voice') if end in list(v))
        voice.remove(end)
        anchor=next(el for el,pos in voice_events(voice) if pos==y and el.tag in ('Chord','Rest'))
        voice.insert(list(voice).index(anchor),end)
    assert native_ranges(staff)==RANGES
    for m in sorted({n for a,x,b,y,shift in RANGES for n in range(a,b+1)}):
        expected=defaultdict(list);actual=defaultdict(list)
        for note,pos,pitch in xml_events(part.find(f"measure[@number='{m}']")):
            expected[pos].append(pitch)
        home_offsets={}
        for home,bar in enumerate((bars[m-1],lower_bars[m-1])):
            for voice in bar.findall('voice'):
                for chord,pos in voice_events(voice):
                    if chord.tag=='Chord' and home+int(chord.findtext('staffMove','0'))==0:
                        actual[pos].extend(chord.findall('Note'))
                        for note in chord.findall('Note'):
                            home_offsets[id(note)]=offset_at(RANGES,m,pos) if home==0 else 0
        assert set(expected)==set(actual),(m,expected.keys(),actual.keys())
        for pos,pitches in expected.items():
            notes=sorted(actual[pos],key=lambda n:int(n.findtext('pitch')))
            assert len(notes)==len(pitches)
            for note,sounding in zip(notes,sorted(pitches)):
                value=sounding-home_offsets[id(note)]
                previous=int(note.findtext('pitch'))
                assert previous%12==value%12
                if previous!=value:
                    changes.append({'measure':m,'onset_whole':str(pos),'old_stored':previous,'new_stored':value,'sounding':sounding})
                    note.find('pitch').text=str(value)
        check=Counter((pos,int(n.findtext('pitch'))+home_offsets[id(n)]) for pos,ns in actual.items() for n in ns)
        assert check==Counter((pos,p) for pos,ps in expected.items() for p in ps)
    return changes

def main():
    ap=argparse.ArgumentParser();ap.add_argument('source',type=Path);ap.add_argument('musicxml',type=Path);ap.add_argument('output',type=Path);args=ap.parse_args()
    assert args.source.resolve()!=args.output.resolve()
    with ZipFile(args.source) as z:entries=[(i,z.read(i.filename)) for i in z.infolist()];comment=z.comment
    name=next(i.filename for i,d in entries if i.filename.endswith('.mscx'))
    root=E.fromstring(next(d for i,d in entries if i.filename==name))
    changes=repair_native(root,E.parse(args.musicxml).getroot())
    with ZipFile(args.output,'w') as z:
        z.comment=comment
        for i,d in entries:z.writestr(i,E.tostring(root,encoding='utf-8',xml_declaration=True) if i.filename==name else d)
    print('Octave endpoints repaired; stored pitches adjusted:',len(changes))

if __name__=='__main__':main()
