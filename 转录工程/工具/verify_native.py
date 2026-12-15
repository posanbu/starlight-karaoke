import os
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as E
import zipfile,json,hashlib,sqlite3,ast,argparse

def measures(staff):
    # MuseScore inserts synthetic display measures for multimeasure rests.
    # These are caches, not extra musical bars, and must not shift indexing.
    return [m for m in staff.findall('Measure') if m.find('multiMeasureRest') is None]

parser=argparse.ArgumentParser(description='Verify current native scores against MusicXML and local sound sources.')
parser.add_argument('--score',action='append',choices=['01','02','03','04'],help='Limit verification to this score; repeat for several scores.')
args=parser.parse_args()

root=Path(__file__).resolve().parents[2];catalog=Path(os.environ.get("MUSE_INSTRUMENTS", Path(__file__).resolve().parents[2]/"private"/"instruments"))
# Prevent the copy-loop omission that overwrote upper staves with lower staves.
for source in (root/'转录工程'/'源码').glob('build_*.py'):
    for call in ast.walk(ast.parse(source.read_text())):
        if not isinstance(call,ast.Call) or not isinstance(call.func,ast.Name) or call.func.id!='put' or len(call.args)<3:continue
        lane=call.args[2]
        if isinstance(lane,ast.Call) and isinstance(lane.func,ast.Attribute) and lane.func.attr=='deepcopy':lane=lane.args[0]
        if isinstance(lane,ast.Subscript) and isinstance(lane.slice,ast.Name) and lane.slice.id=='st':
            assert len(call.args)>=4 or any(k.arg=='st' for k in call.keywords),(source.name,call.lineno,'missing destination staff')
db=sqlite3.connect('file:'+str(catalog/'.instruments')+'?mode=ro',uri=True)
registry={str(i):(catalog/p,name,state,pack) for i,p,name,state,pack in db.execute('select i.id,i.path,i.name,i.state,p.name from instruments i join packages p on p.key=i.package_key')}
reports=[];pitch_reports=[];audio_reports=[]
for xp in sorted((root/'中间产物'/'MusicXML').glob('*.musicxml')):
    if args.score and xp.name[:2] not in args.score:continue
    xr=E.parse(xp);p=root/'成品'/xp.with_suffix('.mscz').name
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        nr=E.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.mscx'))))
        audio=json.loads(z.read('audiosettings.json'))
    staves=nr.findall('./Score/Staff');off=0;bad=[];compared=0;count_mismatches=[];staff_mismatches=[];staff_compared=0;rhythm_muted=0;percussion_tpcs=0;playback_only=0
    for xp1,np in zip(xr.findall('part'),nr.findall('./Score/Part')):
        sts=staves[off:off+len(np.findall('Staff'))];off+=len(sts);tr=0
        for config,staff in zip(np.findall('Staff'),sts):
            if config.find('StaffType').get('group')=='percussion':
                for note in staff.findall('.//Note'):
                    pitch=int(note.findtext('pitch'));tpc=int(note.findtext('tpc'))
                    assert ((tpc-14)*7)%12==pitch%12,(p.name,np.findtext('trackName'),pitch,tpc)
                    percussion_tpcs+=1
        assert np.find('Instrument').get('id') not in ['hichiriki','tubaphone','bb-cornet','soprano-trombone','f-tuba','percussion-synthesizer','strings']
        for mi,xm in enumerate(xp1.findall('measure')):
            native=[n for st in sts for n in measures(st)[mi].findall('.//Note')]
            xn=[n for n in xm.findall('note') if n.find('rest') is None]
            if len(xn)!=len(native):count_mismatches.append([xp1.get('id'),mi+1,len(xn),len(native)])
            for t in xm.findall('./attributes/transpose'):
                tr=int(t.findtext('chromatic','0'))+12*int(t.findtext('octave-change','0'))
            # Compare grand-staff lanes separately: a part-level pitch bag cannot
            # detect notes put on the wrong hand/staff.
            if len(sts)>1:
                native_lanes={i:[] for i in range(1,len(sts)+1)}
                for origin,staff in enumerate(sts,1):
                    for chord in measures(staff)[mi].findall('.//Chord'):
                        destination=origin+int(chord.findtext('staffMove','0'))
                        assert destination in native_lanes
                        native_lanes[destination].extend(chord.findall('Note'))
                for si,staff in enumerate(sts,1):
                    xs=[n for n in xn if int(n.findtext('staff','1'))==si]
                    ns=native_lanes[si]
                    if len(xs)!=len(ns):staff_mismatches.append([xp1.get('id'),mi+1,si,'count',len(xs),len(ns)])
                    if all(n.find('pitch') is not None for n in xs):
                        expected_staff=Counter()
                        for n in xs:
                            q=n.find('pitch')
                            pitch=12*(int(q.findtext('octave'))+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[q.findtext('step')]+int(q.findtext('alter','0'))+tr
                            expected_staff[pitch]+=1
                        actual_staff=Counter(int(n.findtext('pitch')) for n in ns)
                        if expected_staff!=actual_staff:staff_mismatches.append([xp1.get('id'),mi+1,si,'pitch',dict(expected_staff),dict(actual_staff)])
                    staff_compared+=1
            # Independent source-based check for the 32-bar piano copy bug.
            if xp.name.startswith('03_') and xp1.get('id')=='pf' and 140<=mi+1<=171:
                cycle=(mi+1-136)%4
                expected_rh=([53,57,60,64],[54,58,61,65],[55,59,62,66],[56,60,63,67])[cycle]
                expected_lh=([31,43],[32,44],[33,45],[34,46])[cycle]
                assert sorted(int(n.findtext('pitch')) for n in measures(sts[0])[mi].findall('.//Note'))==expected_rh
                assert sorted(int(n.findtext('pitch')) for n in measures(sts[1])[mi].findall('.//Note'))==expected_lh
                assert len(measures(sts[0])[mi].findall('.//Harmony'))==1
            playback_xml=[n for n in xn if n.get('id','').startswith('playback-dead-gt-')]
            musical_native=native
            if playback_xml:
                assert xp.name.startswith('03_') and xp1.get('id')=='gt' and mi+1 in (24,25,26)
                assert len(playback_xml)==12
                playback_native=[n for n in native if n.findtext('visible')=='0' and n.findtext('head')=='cross']
                assert len(playback_native)==12
                assert all(n.findtext('play','1')=='1' and n.findtext('pitch')=='59' and n.findtext('tpc')=='19' for n in playback_native)
                assert all(n.get('print-object')=='no' and n.find('chord') is not None and n.findtext('notehead')=='x' for n in playback_xml)
                assert all(n.findtext('pitch/step')=='B' and n.findtext('pitch/octave')=='4' for n in playback_xml)
                musical_native=[n for n in native if n not in playback_native]
                playback_only+=len(playback_native)
            un=[n for n in xn if n.find('unpitched') is not None]
            if un:
                if np.find('Instrument/useDrumset') is None:
                    selected=musical_native if len(musical_native)==len(un) else [n for n in musical_native if n.findtext('head') in ['slash','cross']]
                    assert len(selected)==len(un)
                    assert all(n.findtext('play')=='0' for n in selected),(p.name,xp1.get('id'),mi+1)
                    rhythm_muted+=len(selected)
                continue
            expected=Counter()
            for n in xn:
                q=n.find('pitch')
                pitch=12*(int(q.findtext('octave'))+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[q.findtext('step')]+int(q.findtext('alter','0'))+tr
                expected[pitch]+=1;compared+=1
            actual=Counter(int(n.findtext('pitch')) for n in native)
            if expected!=actual:bad.append({'part':xp1.get('id'),'measure':mi+1,'expected':dict(expected),'actual':dict(actual)})
    assert not count_mismatches,count_mismatches
    assert not staff_mismatches,staff_mismatches
    assert not bad,bad
    assert playback_only==(36 if xp.name.startswith('03_') else 0)
    tracks=[]
    for t in audio['tracks']:
        m=t['in']['resourceMeta'];d={'part':t['partId'],'instrument':t['instrumentId'],'type':m['type'],'id':m['id'],'name':m.get('attributes',{}).get('museName','MS Basic')}
        if m['type']=='muse_sampler_sound_pack':
            loc,name,state,pack=registry[m['id']]
            assert state==1,(m['id'],state)
            assert loc.is_dir(),loc
            samples=[f for f in loc.iterdir() if f.suffix.lower()=='.spx' and not f.name.startswith('._')]
            assert samples and all(f.stat().st_size>0 for f in samples),loc
            d['registered_files_present']=True
        tracks.append(d)
    gaps=sum('待补录' in (x.text or '') for x in nr.findall('.//text'))
    report={'file':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
            'parts':len(nr.findall('./Score/Part')),'staves':len(staves),'measures':len(measures(staves[0])),
            'notes':len(nr.findall('.//Note')),'per_part_per_measure_note_counts_match':True,'source_gap_markers':gaps,
            'playback_only_notes':playback_only,'source_noteheads':len(nr.findall('.//Note'))-playback_only,
            'archive_integrity':'pass','unpitched_rhythm_symbols_muted':rhythm_muted,
            'pure_pitched_measure_notes_compared':compared,'pitch_mismatches':0,
            'grand_staff_measure_lanes_checked':staff_compared,'grand_staff_mismatches':0,
            'percussion_pitch_tpc_pairs_checked':percussion_tpcs,'percussion_tpc_mismatches':0,
            'musesounds_tracks':sum(t['type']=='muse_sampler_sound_pack' for t in tracks),
            'fallback_tracks':[t['instrument'] for t in tracks if t['type']!='muse_sampler_sound_pack']}
    reports.append(report);pitch_reports.append({'file':xp.name,'pitched_notes_compared':compared,'mismatches':bad})
    audio_reports.append({'file':p.name,'native_notes':report['notes'],'source_gap_markers':gaps,'instrument_changes':len(nr.findall('.//InstrumentChange')),'tracks':tracks})
    print(p.name,report['notes'],'notes;',compared,'pitches; sources',report['musesounds_tracks'],'MuseSounds;',rhythm_muted,'rhythm symbols muted; PASS')
record=root/'转录工程'/'校对'/'检查结果.json'
data=json.loads(record.read_text())
def merge_reports(previous,updated):
    by_file={r['file']:r for r in previous}
    by_file.update({r['file']:r for r in updated})
    return [by_file[k] for k in sorted(by_file)]
data['native_validation']={'created':'2026-12-03','application':'MuseScore Studio 4.7.6',
    'last_checked_scores':args.score or ['01','02','03','04'],
    'files':merge_reports(data.get('native_validation',{}).get('files',[]),reports)}
data['native_audio']=merge_reports(data.get('native_audio',[]),audio_reports)
record.write_text(json.dumps(data,ensure_ascii=False,indent=2))
