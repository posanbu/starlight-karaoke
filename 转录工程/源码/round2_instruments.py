"""Explicit instrument identities and verified changes for the first four scores.

Native instrument definitions are copied from MuseScore's official instruments.xml.
This module fixes playback/identity only; written pitched MusicXML notes stay intact.
"""
from pathlib import Path
import copy, json, zipfile, collections
import xml.etree.ElementTree as E

ROOT=Path(__file__).resolve().parents[1]
TEMPLATES={i.get('id'):i for i in E.parse(Path(__file__).parent/'templates/instruments.xml').getroot().findall('Instrument')}
BASE={'pic':'piccolo','fl':'flute','ob':'oboe','cl':'bb-clarinet','bs':'bassoon',
      'hn12':'horn','hn34':'horn','tr1':'bb-trumpet','tr23':'bb-trumpet',
      'tb':'trombone','bt':'bass-trombone','tu':'tuba','ti':'timpani',
      'bd':'bass-drum','cy':'cymbal','sn':'snare-drum','hp':'harp','pf':'piano',
      'gt':'electric-guitar','vo':'voice','vo1':'voice','vo2':'voice',
      'v1':'violins','v2':'violins','va':'violas','vc':'violoncellos','cb':'contrabasses',
      'bells':'tubular-bells','glock':'glockenspiel'}
BASE.update({'fl1':'flute','fl2':'flute','ob1':'oboe','ob2':'oboe',
             'cl1':'bb-clarinet','cl2':'bb-clarinet','bs1':'bassoon','bs2':'bassoon',
             'tr2':'bb-trumpet','tr3':'bb-trumpet','tb1':'trombone','tb2':'trombone'})
CHANGES={
 1:{'xy':{1:'tubular-bells',9:'xylophone'},
    'cy':{1:'cymbal',38:'crash-cymbal',48:'cymbal',55:'crash-cymbal',63:'cymbal',97:'tam-tam',136:'cymbal'},
    'tam':{1:'tam-tam',75:'snare-drum',102:'congas',142:'tam-tam'}},
 2:{'xy':{1:'glockenspiel',85:'vibraphone',165:'glockenspiel'},
    'tam':{1:'vibraslap'},'cy':{1:'cymbal',101:'crash-cymbal',120:'cymbal'},
    'tr1':{1:'bb-trumpet',73:'flugelhorn',108:'bb-trumpet'}},
 3:{'xy':{1:'glockenspiel',302:'tubular-bells'},
    'sn':{1:'snare-drum',76:'metal-wind-chimes',294:'snare-drum'},
    'cy':{1:'cymbal',269:'crash-cymbal'},
    'tr1':{1:'bb-trumpet',294:'bb-piccolo-trumpet'},
    'pf':{1:'piano',239:'electric-piano',245:'piano'}},
 4:{},
 5:{'xy':{1:'glockenspiel',88:'tam-tam',100:'xylophone',115:'glockenspiel',121:'tam-tam',167:'glockenspiel',189:'tam-tam'},'bells':{1:'tubular-bells',93:'snare-drum',121:'tubular-bells'},'cy':{1:'crash-cymbal',117:'tambourine',124:'crash-cymbal'},'cl2':{1:'bb-clarinet',14:'bass-clarinet',32:'bb-clarinet',152:'bass-clarinet',160:'bb-clarinet'},'ob2':{1:'oboe',144:'english-horn',163:'oboe'},'fl2':{1:'flute',32:'piccolo',70:'flute',76:'piccolo',126:'flute',166:'piccolo',227:'flute'},'bd':{1:'bass-drum',76:'cymbal',92:'bass-drum',167:'cymbal'}},
 6:{}
}
DRUM_PITCH={'bass-drum':36,'cymbal':57,'crash-cymbal':57,'tam-tam':52,
            'snare-drum':38,'tambourine':54,'vibraslap':58,'metal-wind-chimes':84}

def timeline(song,pid):return CHANGES.get(song,{}).get(pid,{1:BASE.get(pid)})
def current(song,pid,m):
    t=timeline(song,pid);return t[max(k for k in t if k<=m)]
def child(parent,tag,text=None,**attrs):
    el=E.SubElement(parent,tag,attrs)
    if text is not None:el.text=str(text)
    return el
def settext(parent,tag,value):
    el=parent.find(tag)
    if el is None:el=E.SubElement(parent,tag)
    el.text=str(value)
    return el
def midi_pitch(iid,display='B4'):
    return (63 if display=='D5' else 64) if iid=='congas' else DRUM_PITCH[iid]
def xml_sound(iid):
    # MusicXML's instrument-sound distinguishes section instruments by family.
    return {'violins':'strings.violin','violas':'strings.viola','violoncellos':'strings.cello',
            'contrabasses':'strings.contrabass'}.get(iid,TEMPLATES[iid].findtext('musicXMLid'))

def add_guitar_dead_strokes(root):
    """Realize song 03 mm24-26 muted cutting, retaining the printed slashes.

    Invisible, simultaneous X-head notes trigger Muse Guitars dead strokes.
    B4 is only a sample-trigger key (sounding B3), not a transcribed pitch.
    The original visible slash notes remain unpitched and non-playing.
    """
    part=root.find('part[@id="gt"]')
    assert part is not None
    count=0
    for m in (24,25,26):
        bar=part.find(f'measure[@number="{m}"]')
        assert bar is not None
        existing=[n for n in bar.findall('note') if n.get('id','').startswith('playback-dead-gt-')]
        if existing:
            assert len(existing)==12
            continue
        slashes=[n for n in bar.findall('note') if n.findtext('notehead')=='slash']
        assert len(slashes)==12
        for i,n in enumerate(slashes,1):
            hidden=E.Element('note',{'id':f'playback-dead-gt-{m}-{i}',
                                    'print-object':'no','print-spacing':'no'})
            child(hidden,'chord')
            pitch=child(hidden,'pitch');child(pitch,'step','B');child(pitch,'octave',4)
            for tag in ('duration','instrument','voice','type','dot','time-modification','stem'):
                for el in n.findall(tag):hidden.append(copy.deepcopy(el))
            child(hidden,'notehead','x')
            for el in n.findall('staff'):hidden.append(copy.deepcopy(el))
            hidden.tail=n.tail
            bar.insert(list(bar).index(n)+1,hidden)
            count+=1
    return count

def refine_musicxml(root,song):
    for sp in root.findall('./part-list/score-part'):
        pid=sp.get('id');tl=timeline(song,pid);part=root.find(f'part[@id="{pid}"]')
        for tag in ('score-instrument','midi-instrument'):
            for el in sp.findall(tag):sp.remove(el)
        defs=[]
        for iid in dict.fromkeys(tl.values()):
            tpl=TEMPLATES[iid]
            pitches=[63,64] if iid=='congas' else [DRUM_PITCH.get(iid)]
            for dp in pitches:
                ref=f'{pid}-{iid}'+(f'-{dp}' if dp is not None else '')
                si=child(sp,'score-instrument',id=ref)
                child(si,'instrument-name',tpl.findtext('trackName'))
                child(si,'instrument-abbreviation',tpl.findtext('shortName'))
                child(si,'instrument-sound',xml_sound(iid))
                if iid in ['violins','violas','violoncellos','contrabasses']:child(si,'ensemble')
                mi=E.Element('midi-instrument',id=ref)
                if dp is not None:child(mi,'midi-channel',10)
                child(mi,'midi-program',int(tpl.find('Channel/program').get('value'))+1)
                if dp is not None:child(mi,'midi-unpitched',dp+1)
                defs.append(mi)
        sp.extend(defs)
        for bar in part.findall('measure'):
            m=int(bar.get('number'));iid=current(song,pid,m)
            for note in bar.findall('note'):
                if note.find('rest') is not None:continue
                for el in note.findall('instrument'):note.remove(el)
                un=note.find('unpitched');suffix=''
                if un is not None and iid not in DRUM_PITCH and iid!='congas':
                    note.set('dynamics','0')
                if iid in DRUM_PITCH or iid=='congas':
                    display=un.findtext('display-step','B')+un.findtext('display-octave','4') if un is not None else 'B4'
                    suffix='-'+str(midi_pitch(iid,display))
                ref=E.Element('instrument',id=f'{pid}-{iid}{suffix}')
                # MusicXML order: duration, tie, instrument, voice, type...
                pos=next((j for j,x in enumerate(note) if x.tag in ['voice','type','dot','accidental','time-modification','stem','notehead','staff','beam','notations','lyric']),len(note))
                note.insert(pos,ref)
            # Keep the existing mute/unmute program events, but point them to the declared ID.
            for mi in bar.findall('./sound/midi-instrument'):
                mi.set('id',f'{pid}-{iid}'+('-'+str(DRUM_PITCH[iid]) if iid in DRUM_PITCH else ''))
    if song==3:add_guitar_dead_strokes(root)
    return root
