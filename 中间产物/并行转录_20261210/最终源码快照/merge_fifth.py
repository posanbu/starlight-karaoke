from pathlib import Path
import importlib.util,sys
tmp=Path(__file__).resolve().parent
end=int(sys.argv[1]) if len(sys.argv)>1 else 254
assert 246<=end<=328

src=Path(__file__).resolve().parents[3]/'转录工程/源码'
sys.path.insert(0,str(src))
spec=importlib.util.spec_from_file_location('fifth',src/'build_utsukushiki.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ns=vars(m)
def bars(pid,start,source,staff=1):
    for offset,sequence in enumerate(source.split(chr(124))):
        if sequence.strip(): m.put(pid,start+offset,sequence.strip(),staff)
ns[chr(98)+chr(97)+chr(114)+chr(115)]=bars
notes=[e for e in m.data['fl1'][228][1] if e.get('pitch') not in (None,'r')]
assert notes[-1]['pitch']=='E5' and notes[-1].pop('tie_start',None)
files=['fifth_winds.py','fifth_piano_strings_vocal.py','fifth_guitar_percussion_harp.py']
if end>=247:files.append('fifth_lower_p141.py')
if end>=255:files+=['fifth_global_after254.py','fifth_own_p142.py','fifth_lower_perc_harp_guitar.py']
if end>=264:files+=['fifth_piano_after263.py','fifth_strings_p143.py','fifth_vocal_after263.py']
if end>=272:files.append('fifth_strings_after263.py')
if end>=303:files.append('fifth_strings_from303.py')
for name in files:
 f=tmp/name
 exec(compile(f.read_text(),str(f),'exec'),ns)
m.TRANSPOSE_CHANGES['fl2',243]=(0,0,1)
m.SOUND_PROGRAM_CHANGES['fl2',243]=73
m.SYSTEMS.update({239,247,255});m.REHEARSALS[247]='C';m.CHECKPOINT=end;m.FINAL_BAR=328 if end==328 else None
m.DESCRIPTION=f'Independent visual draft to measure {end} of 328. Harp free glissandi not yet verified in playback.'
m.save_score(tmp/f'05_第1至{end}小节_并行转录预览.musicxml')
