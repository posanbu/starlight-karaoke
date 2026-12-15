import importlib.util
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
staging = Path(__file__).resolve().parent
base = Path(__file__).resolve().parents[3]
src = base/'转录工程/源码'
sys.path.insert(0,str(src))
spec=importlib.util.spec_from_file_location('fifth_parallel',src/'build_utsukushiki.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
notes=[e for e in m.data['fl1'][228][1] if e.get('pitch') not in (None,'r')]
assert notes[-1]['pitch']=='E5' and notes[-1].pop('tie_start',None)
file=staging/'05_第1至238小节_长笛延音修订预览.musicxml'
m.save_score(file)
orig=ET.parse(base/'中间产物/录入中/05_utsukushiki-hito_录入中.musicxml')
prev=ET.parse(file)
note=orig.find('./part[@id="fl1"]/measure[@number="228"]').findall('note')[-1]
for mark in note.findall('tie'):
    if mark.get('type')=='start': note.remove(mark)
for notations in note.findall('notations'):
    for mark in notations.findall('tied'):
        if mark.get('type')=='start': notations.remove(mark)
    if len(notations)==0: note.remove(notations)
def canon(root):
    return ET.canonicalize(ET.tostring(root,encoding='unicode'),strip_text=True)
assert canon(orig.getroot())==canon(prev.getroot()), 'unexpected difference from baseline'
print('Only Flute 1 m228 E5 tie-start and matching notation changed; originals untouched.')
