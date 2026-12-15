"""Common serializer for manually transcribed scores; no recognition code."""
import re, copy, json
from pathlib import Path
from fractions import Fraction
import xml.etree.ElementTree as X
DUR={'w':16,'h':8,'q':4,'e':2,'s':1,'t':Fraction(1,2)}
TYPE={'w':'whole','h':'half','q':'quarter','e':'eighth','s':'16th','t':'32nd'}
def seq(s):
    out=[]
    for token in s.split():
        pitch,rhythm,*flags=token.split(':'); dotted=rhythm.endswith('.'); r=rhythm.rstrip('.')
        e={'pitch':pitch,'type':TYPE[r],'dur':DUR[r]*(Fraction(3,2) if dotted else 1),'dot':dotted}
        for f in flags:
            if f in ('st','ten','acc'):
                e['art']={'st':'staccato','ten':'tenuto','acc':'accent'}[f]
                e.setdefault('articulations',[]).append(e['art'])
            elif f=='tr':e['trem']=3
            elif f=='ts':e['tie_start']=True
            elif f=='te':e['tie_stop']=True
            elif f=='ls':e['let_ring']=True
            elif f=='ss':e['slur_start']=True
            elif f=='se':e['slur_stop']=True
            elif f=='stop':e['stopped']=True
            elif f=='gr':e['grace']=True
            elif f=='slash':e['slash']=True
            else:raise ValueError(f)
        out.append(e)
    return out
def put(p,m,s,st=1):data[p][m][st]=seq(s) if isinstance(s,str) else copy.deepcopy(s)
def direction(p,m,kind,value,offset=0,st=1):
    data[p][m][st].append({'direction':kind,'value':value,'offset':Fraction(offset)})
def dynamics(p,m,d,offset=0,st=1):direction(p,m,'dynamics',d,offset,st)
def words(p,m,t,offset=0,st=1):direction(p,m,'words',t,offset,st)
def wedge(p,m,kind,offset=0,st=1):direction(p,m,'wedge',kind,offset,st)

EXTRA_VOICES={}
TRANSPOSE_CHANGES={};SOUND_PROGRAM_CHANGES={};STAFF_LINES_CHANGES={};INITIAL_STAFF_LINES={};HIDDEN_RESTS=set();FINAL_BAR=None
PERCUSSION_MIDI={};PERCUSSION_MIDI_CHANGES={};PART_KEY_OFFSETS={}
def putv(p,m,voice,s,st=1):EXTRA_VOICES[p,m,st,voice]=seq(s) if isinstance(s,str) else copy.deepcopy(s)
def join(*parts):return [e for part in parts for e in part]
def tuplet(s,actual,normal):
    es=seq(s)
    for e in es:e['dur']*=Fraction(normal,actual);e['tuplet']=(actual,normal)
    es[0]['tuplet_start']=True;es[-1]['tuplet_stop']=True
    return es
def tri(s):return tuplet(s,3,2)
def quint(s):return tuplet(s,5,4)
def sext(s):return tuplet(s,6,4)
def sept(s):return tuplet(s,7,4)
def lyrics(p,m,ls,st=1):
    es=[e for e in data[p][m][st] if 'pitch' in e and e['pitch']!='r' and not e.get('grace')]
    assert len(es)==len(ls),(p,m,len(es),len(ls))
    for e,l in zip(es,ls):e['lyric']=l
def save_score(path):
    root=make_score();X.indent(root,space='  ')
    X.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)
    print(f'{path}: {len(PARTS)} parts, {sum(len(p[3]) for p in PARTS)} staves, {CHECKPOINT} measures; all durations checked.')

def E(parent,tag,content=None,**a):
    e=X.SubElement(parent,tag,{k.replace('_','-'):str(v) for k,v in a.items()})
    if content is not None:e.text=str(content)
    return e

def make_score():
    root=X.Element('score-partwise',version='4.0');w=E(root,'work');E(w,'work-title',TITLE)
    ident=E(root,'identification')
    for role,t in CREATORS:E(ident,'creator',t,type=role)
    enc=E(ident,'encoding');E(enc,'software','Manual visual transcription; MusicXML serializer')
    E(enc,'encoding-description',DESCRIPTION)
    defaults=E(root,'defaults');scale=E(defaults,'scaling');E(scale,'millimeters',4);E(scale,'tenths',40)
    page=E(defaults,'page-layout');E(page,'page-height',2970);E(page,'page-width',2100)
    mar=E(page,'page-margins',type='both')
    for t in ['left-margin','right-margin','top-margin','bottom-margin']:E(mar,t,100)
    pl=E(root,'part-list')
    group_start=GROUP_START
    group_end=GROUP_END
    for i,(pid,name,short,clefs,key,program,tr) in enumerate(PARTS):
        if i in group_start:
            label,num=group_start[i];g=E(pl,'part-group',type='start',number=num);E(g,'group-symbol','bracket');E(g,'group-barline','yes')
        sp=E(pl,'score-part',id=pid);E(sp,'part-name',name);E(sp,'part-abbreviation',short)
        si=E(sp,'score-instrument',id=pid+'-I');E(si,'instrument-name',name)
        mi=E(sp,'midi-instrument',id=pid+'-I')
        if key is None:E(mi,'midi-channel',10)
        E(mi,'midi-program',program)
        if key is None:E(mi,'midi-unpitched',PERCUSSION_MIDI.get(pid,36))
        for child in list(sp.findall('midi-instrument')):
            sp.remove(child);sp.append(child)
        if i in group_end:E(pl,'part-group',type='stop',number=group_end[i])
    for pid,name,short,clefs,key,program,tr in PARTS:
        part=E(root,'part',id=pid)
        for m in range(1,CHECKPOINT+1):
            bar=E(part,'measure',number=m)
            beats,beat_type=TIME_CHANGES[max(k for k in TIME_CHANGES if k<=m)]
            concert_key=KEY_CHANGES[max(k for k in KEY_CHANGES if k<=m)]
            measure_key=key if key is None or (pid=='ti' and not globals().get('TIMPANI_KEY_CHANGES',False)) else key+concert_key-BASE_KEY
            key_offsets={k:v for (p,k),v in PART_KEY_OFFSETS.items() if p==pid and k<=m}
            if key_offsets and key is not None:measure_key=concert_key+key_offsets[max(key_offsets)]
            bar_units=Fraction(beats*16,beat_type);bar_duration=int(bar_units*210)
            if m in SYSTEMS:
                pr=E(bar,'print',**({'new-system':'yes'} if m>1 else {}))
            if m==1:
                a=E(bar,'attributes');E(a,'divisions',840)
                if key is not None:k=E(a,'key');E(k,'fifths',key)
                tm=E(a,'time');E(tm,'beats',beats);E(tm,'beat-type',beat_type)
                if len(clefs)>1:E(a,'staves',len(clefs))
                for st,c in enumerate(clefs,1):
                    clef=E(a,'clef',**({'number':st} if len(clefs)>1 else {}));E(clef,'sign',c if c=='percussion' else c[0])
                    if c!='percussion':E(clef,'line',c[1])
                    if c=='percussion':sd=E(a,'staff-details');E(sd,'staff-lines',INITIAL_STAFF_LINES.get(pid,1))
                if tr:
                    t=E(a,'transpose');E(t,'diatonic',tr[0]);E(t,'chromatic',tr[1])
                    if tr[2]:E(t,'octave-change',tr[2])
            if m in TIME_CHANGES and m!=1:
                a=E(bar,'attributes');tm=E(a,'time');E(tm,'beats',beats);E(tm,'beat-type',beat_type)
            if (m in KEY_CHANGES or (pid,m) in PART_KEY_OFFSETS) and m!=1 and key is not None and (pid!='ti' or globals().get('TIMPANI_KEY_CHANGES',False)):
                a=E(bar,'attributes');k=E(a,'key');E(k,'fifths',measure_key)
            if (pid,m) in TRANSPOSE_CHANGES:
                trc=TRANSPOSE_CHANGES[pid,m];a=E(bar,'attributes');t=E(a,'transpose');E(t,'diatonic',trc[0]);E(t,'chromatic',trc[1]);E(t,'octave-change',trc[2])
            if (pid,m) in STAFF_LINES_CHANGES:
                a=E(bar,'attributes');sd=E(a,'staff-details');E(sd,'staff-lines',STAFF_LINES_CHANGES[pid,m])
            if (pid,m) in SOUND_PROGRAM_CHANGES:
                sound=E(bar,'sound');mi=E(sound,'midi-instrument',id=pid+'-I');E(mi,'midi-program',SOUND_PROGRAM_CHANGES[pid,m])
            if (pid,m) in PERCUSSION_MIDI_CHANGES:
                sound=E(bar,'sound');mi=E(sound,'midi-instrument',id=pid+'-I');E(mi,'midi-unpitched',PERCUSSION_MIDI_CHANGES[pid,m])
            if pid==PARTS[0][0] and m in REHEARSALS:
                d=E(bar,'direction',placement='above');E(E(d,'direction-type'),'rehearsal',REHEARSALS[m])
            if pid==PARTS[0][0] and m in TEMPOS:
                d=E(bar,'direction',placement='above');met=E(E(d,'direction-type'),'metronome');unit,dots,shown=globals().get('TEMPO_UNITS',{}).get(m,('quarter',0,TEMPOS[m]));E(met,'beat-unit',unit)
                for _ in range(dots):E(met,'beat-unit-dot')
                E(met,'per-minute',shown);E(d,'sound',tempo=TEMPOS[m])
            lanes=[]
            for st in range(1,len(clefs)+1):
                primary=data[pid][m][st]
                extra=[(st,v,events) for (p_id,bar_no,staff_no,v),events in EXTRA_VOICES.items() if (p_id,bar_no,staff_no)==(pid,m,st)]
                if extra and not any('direction' not in e for e in primary):
                    # Directions without notes belong to the first real voice;
                    # do not insert an overlapping full-measure rest.
                    es_st,es_voice,es_events=extra[0]
                    lanes.append((es_st,es_voice,primary+es_events));lanes.extend(extra[1:])
                else:
                    lanes.append((st,st,primary));lanes.extend(extra)
            for lane_index,(st,voice,es) in enumerate(lanes):
                if lane_index:bk=E(bar,'backup');E(bk,'duration',bar_duration)
                # Directions are inserted at measure start with explicit offsets.
                for ev in es:
                    if 'direction' not in ev:continue
                    kind=ev['direction'];v=ev['value'];off=ev['offset']*210
                    if kind=='harmony':
                        chord_name,*bass_name=v.split('/');d=E(bar,'harmony');rr=E(d,'root');E(rr,'root-step',chord_name[0])
                        root_acc=re.match(r'[A-G]([b#]*)',chord_name).group(1)
                        if root_acc:E(rr,'root-alter',root_acc.count('#')-root_acc.count('b'))
                        suffix=chord_name[1+len(root_acc):]
                        kval={'5':'power','7':'dominant','':'major','m':'minor','maj7':'major-seventh','m7':'minor-seventh','dim7':'diminished-seventh','dim':'diminished','7sus4':'suspended-fourth','7b9':'dominant','b9':'major','m9':'minor-ninth','m11':'minor-11th','maj9':'major-ninth','maj13':'major-13th','m6':'minor-sixth','m6add9':'minor-sixth','6add9':'major-sixth','9':'dominant-ninth','6':'major-sixth','m7b5':'half-diminished','7add11omit3':'dominant','add9':'major','7#11':'dominant','sus2':'suspended-second','sus4':'suspended-fourth'}[suffix]
                        E(d,'kind',kval,text=suffix)
                        if bass_name:
                            bass=E(d,'bass');E(bass,'bass-step',bass_name[0][0])
                            if len(bass_name[0])>1:E(bass,'bass-alter',-1 if bass_name[0][1]=='b' else 1)
                        if suffix in ('7sus4','7b9','b9'):
                            degree=E(d,'degree');E(degree,'degree-value',7 if suffix=='7sus4' else 9);E(degree,'degree-alter',0 if suffix=='7sus4' else -1);E(degree,'degree-type','add')
                        if suffix=='7#11':
                            degree=E(d,'degree');E(degree,'degree-value',11);E(degree,'degree-alter',1);E(degree,'degree-type','add')
                        if suffix in ('6add9','m6add9','add9'):
                            degree=E(d,'degree');E(degree,'degree-value',9);E(degree,'degree-alter',0);E(degree,'degree-type','add')
                        if suffix=='7add11omit3':
                            for val,typ in [(3,'subtract'),(11,'add')]:
                                degree=E(d,'degree');E(degree,'degree-value',val);E(degree,'degree-alter',0);E(degree,'degree-type',typ)
                        E(d,'offset',int(off));continue
                    d=E(bar,'direction',placement='below' if kind in ('dynamics','wedge') else 'above');dt=E(d,'direction-type')
                    if kind=='dynamics':
                        dyn=E(dt,'dynamics')
                        standard={'p','pp','ppp','pppp','ppppp','pppppp','f','ff','fff','ffff','fffff','ffffff','mp','mf','sf','sfp','sfpp','fp','rf','rfz','sfz','sffz','fz','n','pf','sfzp'}
                        E(dyn,v) if v in standard else E(dyn,'other-dynamics',v)
                    elif kind=='wedge':E(dt,'wedge',type=v,number=1)
                    elif kind=='pedal':E(dt,'pedal',type=v,line='no',sign='yes')
                    elif kind=='octave-shift':E(dt,'octave-shift',type=v,size=8,number=1)
                    elif kind=='tempo':
                        met=E(dt,'metronome');E(met,'beat-unit','quarter');E(met,'per-minute',v)
                    else:E(dt,'words',v)
                    if off:E(d,'offset',int(off))
                    if len(clefs)>1:E(d,'staff',st)
                    if kind=='tempo':E(d,'sound',tempo=v)
                    elif kind=='string-technique':E(d,'sound',pizzicato='yes' if v=='pizz.' else 'no')
                notes=[e for e in es if 'direction' not in e]
                if not notes and (pid,m,st) in HIDDEN_RESTS:
                    fw=E(bar,'forward');E(fw,'duration',bar_duration);continue
                if not notes:
                    n=E(bar,'note');E(n,'rest',measure='yes');E(n,'duration',bar_duration)
                    E(n,'voice',voice)
                    if len(clefs)>1:E(n,'staff',st)
                    continue
                total=sum((e['dur'] for e in notes if not e.get('grace') and 'dur' in e),Fraction(0))
                assert total==bar_units,(pid,m,st,total,bar_units)
                # Accidental state follows key signature, then each written pitch.
                defaults_acc={x:0 for x in 'CDEFGAB'}
                if measure_key is not None:
                    for x in ('BEADGCF'[:abs(measure_key)] if measure_key<0 else 'FCGDAEB'[:measure_key]):defaults_acc[x]=-1 if measure_key<0 else 1
                accs={}
                for ev in notes:
                    if ev.get('clef'):
                        cc=E(E(bar,'attributes'),'clef',number=st);E(cc,'sign','percussion' if ev['clef']=='percussion' else ev['clef'][0])
                        if ev['clef']!='percussion':E(cc,'line',ev['clef'][1])
                        continue
                    if ev.get('forward'):
                        fw=E(bar,'forward');E(fw,'duration',int(ev['dur']*210));E(fw,'voice',voice);E(fw,'staff',st);continue
                    pitches=ev['pitch'].split('+')
                    for j,pitch in enumerate(pitches):
                        n=E(bar,'note')
                        if ev.get('grace'):E(n,'grace',slash='yes')
                        if j:E(n,'chord')
                        if pitch=='r':E(n,'rest')
                        elif pitch in ('u','slash'):
                            u=E(n,'unpitched');display=ev.get('display','B4');E(u,'display-step',display[0]);E(u,'display-octave',display[1])
                        else:
                            step,alter,octv=re.fullmatch(r'([A-G])((?:bb|##|b|#)?)(\d)',pitch).groups();alter={'':0,'b':-1,'#':1,'bb':-2,'##':2}[alter]
                            p=E(n,'pitch');E(p,'step',step)
                            if alter:E(p,'alter',alter)
                            E(p,'octave',octv)
                        if not ev.get('grace'):E(n,'duration',int(ev['dur']*210))
                        for flag,typ in [('tie_stop','stop'),('tie_start','start')]:
                            if ev.get(flag) or pitch in ev.get(flag+'_pitches',set()):E(n,'tie',type=typ)
                        E(n,'voice',voice)
                        E(n,'type',ev['type'])
                        for _ in range(ev.get('dots',1 if ev['dot'] else 0)):E(n,'dot')
                        if pitch not in ('r','u','slash'):
                            previous=accs.get((step,octv),defaults_acc[step])
                            if alter!=previous:E(n,'accidental',{-2:'flat-flat',-1:'flat',0:'natural',1:'sharp',2:'double-sharp'}[alter])
                            accs[(step,octv)]=alter
                        if ev.get('tuplet'):
                            tm=E(n,'time-modification');E(tm,'actual-notes',ev['tuplet'][0]);E(tm,'normal-notes',ev['tuplet'][1])
                        if ev.get('notehead'):E(n,'notehead',ev['notehead'])
                        elif pitch=='slash' and not ev.get('scratch'):E(n,'notehead','slash')
                        if len(clefs)>1:E(n,'staff',ev.get('staff',st))
                        notations=[]
                        for flag,typ in [('tie_stop','stop'),('tie_start','start'),('let_ring','let-ring')]:
                            if ev.get(flag) or pitch in ev.get(flag+'_pitches',set()):notations.append(('tied',{'type':typ},None))
                        if j==0:
                            for flag,typ in [('slur_stop','stop'),('slur_start','start')]:
                                if ev.get(flag):notations.append(('slur',{'type':typ,'number':'1'},None))
                        if notations or ev.get('art') or ev.get('articulations') or ev.get('down_bow') or ev.get('fermata') or ev.get('trem') or ev.get('trill') or ev.get('turn') or ev.get('mordent') or ev.get('stopped') or ev.get('gliss_start') or ev.get('gliss_stop') or ev.get('tuplet_start') or ev.get('tuplet_stop') or ev.get('arpeggiate'):
                            nn=E(n,'notations')
                            for tag,atts,txt in notations:E(nn,tag,txt,**atts)
                            if ev.get('gliss_start'):E(nn,'glissando' if pid=='gt' else 'slide','' if pid=='gt' else 'gliss.',type='start',number=1,line_type='wavy' if pid=='gt' else 'solid')
                            if ev.get('gliss_stop'):E(nn,'glissando' if pid=='gt' else 'slide',type='stop',number=1)
                            if (ev.get('art') or ev.get('articulations')) and j==0:
                                ar=E(nn,'articulations')
                                for art in ev.get('articulations',[ev.get('art')]):E(ar,art)
                            if ev.get('trem') and j==0:E(E(nn,'ornaments'),'tremolo',ev['trem'],type=ev.get('trem_type','single'))
                            if ev.get('trill') and j==0:E(E(nn,'ornaments'),'trill-mark')
                            if ev.get('turn') and j==0:E(E(nn,'ornaments'),'turn')
                            if ev.get('mordent') and j==0:E(E(nn,'ornaments'),'inverted-mordent')
                            if ev.get('stopped') and j==0:E(E(nn,'technical'),'stopped')
                            if ev.get('down_bow') and j==0:E(E(nn,'technical'),'down-bow')
                            if ev.get('arpeggiate'):E(nn,'arpeggiate')
                            if ev.get('fermata') and j==0:E(nn,'fermata','normal',type='upright')
                            if ev.get('tuplet_start') and j==0:E(nn,'tuplet',type='start',number=1)
                            if ev.get('tuplet_stop') and j==0:E(nn,'tuplet',type='stop',number=1)
                        if ev.get('lyric') and j==0:E(E(n,'lyric',number=1),'text',ev['lyric'])
                if pid=='vo' and m==CHECKPOINT:pass
            if m==FINAL_BAR:E(E(bar,'barline',location='right'),'bar-style','light-heavy')
    from round2_instruments import refine_musicxml
    song=globals().get('SONG_ID',2 if 'ハイウェイ' in TITLE else 3 if 'MEDAL' in TITLE else 4)
    return refine_musicxml(root,song)
