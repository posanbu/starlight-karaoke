"""Validate isolated, contiguous SSS draft segments, writing previews only."""
import argparse
import copy
import importlib.util
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

parser = argparse.ArgumentParser()
parser.add_argument('end', type=int, help='last measure visually covered by every group')
parser.add_argument('--check-one', choices=['woodwinds','brass','strings','piano','percussion_harp_guitar'])
args = parser.parse_args()
if not 33 <= args.end <= 272: parser.error('end must be in 33..272')
staging = Path(__file__).resolve().parent
base = Path(__file__).resolve().parents[3]
src = base/'转录工程/源码'
sys.path.insert(0,str(src))
spec = importlib.util.spec_from_file_location('sss_parallel_base',src/'build_sss.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ns = vars(mod)
baseparts = copy.deepcopy(ns['data'])
groups = {'woodwinds':'pic fl ob cl bs','brass':'hn12 hn34 tr1 tr23 tb bt tu','strings':'v1 v2 va vc cb','piano':'pf','percussion_harp_guitar':'ti bd cy tam bells hp gt'}
touched = {}
for group, allowed in groups.items():
    if args.check_one and args.check_one != group: continue
    path = staging / (group+'.py')
    before = copy.deepcopy(ns['data'])
    before_extra = copy.deepcopy(ns['EXTRA_VOICES'])
    changes = ['TRANSPOSE_CHANGES','SOUND_PROGRAM_CHANGES','STAFF_LINES_CHANGES','PERCUSSION_MIDI_CHANGES','PART_KEY_OFFSETS']
    before_changes = {key:copy.deepcopy(ns[key]) for key in changes}
    structure = {key:copy.deepcopy(ns[key]) for key in ('PARTS','ORCHESTRA','N','TIME_CHANGES','KEY_CHANGES','TEMPOS','REHEARSALS','SYSTEMS','GROUP_START','GROUP_END')}
    exec(compile(path.read_text(),str(path),'exec'),ns)
    if group == 'strings' and args.end >= 218:
        tail = staging / 'strings_tail_from218.py'
        exec(compile(tail.read_text(),str(tail),'exec'),ns)
    assert all(ns[key] == value for key,value in structure.items()), f'{group}: score structure modified'
    allowed = set(allowed.split())
    def verify(pid,m,kind):
        assert pid in allowed and 33 <= m <= 272,(group,pid,m,kind)
    count = 0
    for pid in before:
        for m, entries in before[pid].items():
            if entries != ns['data'][pid][m]:
                verify(pid,m,'staff data')
                count += (m <= args.end)
    for key in set(before_extra) | set(ns['EXTRA_VOICES']):
        if before_extra.get(key) != ns['EXTRA_VOICES'].get(key): verify(*key[:2],'extra voice')
    for name in changes:
        current = ns[name]
        for key in set(before_changes[name]) | set(current):
            if before_changes[name].get(key) != current.get(key):
                verify(*key[:2],name)
    touched[group] = count
    print(f'{group}: {count} touched part-measures through m{args.end} (not a visual coverage count)')
# The printed hn12 upper voice changes B4 to C#5 at the page turn.
# Preserve both pitches and only tie the shared lower F#4.
if args.check_one in (None,'brass'):
    hn32 = [event for event in ns['data']['hn12'][32][1] if event.get('pitch') not in (None,'r')][-1]
    assert set(hn32['pitch'].split('+')) == {'F#4','B4'}
    assert hn32.pop('tie_start',None)
    hn32['tie_start_pitches'] = {'F#4'}
    hn33 = next(event for event in ns['data']['hn12'][33][1] if event.get('pitch') not in (None,'r'))
    assert set(hn33['pitch'].split('+')) == {'F#4','C#5'}
    hn33.pop('tie_stop',None)
    hn33['tie_stop_pitches'] = {'F#4'}
assert all(ns['data'][p] == baseparts[p] for p in ('vo1','vo2'))
# Cymbal m21 curved continuation has no matching note on the following system;
# the cymbal staff is omitted until a new p roll at m29. Preserve as let vibrate.
if args.check_one in (None,'percussion_harp_guitar'):
    cy21 = next(event for event in ns['data']['cy'][21][1] if event.get('pitch') == 'u')
    assert cy21.pop('tie_start',None)
    cy21['let_ring'] = True
ns.update(CHECKPOINT=args.end, FINAL_BAR=args.end if args.end == 272 and not args.check_one else None,
          DESCRIPTION=f'SSS parallel visual transcription preview through m{args.end}'+(f'; only {args.check_one} has been extended.' if args.check_one else '.'))
if args.check_one:
    # Keep the real instrument order, but emit only the group's own parts.
    ns['PARTS'] = [p for p in ns['PARTS'] if p[0] in groups[args.check_one].split()]
    ns['GROUP_START'] = ns['GROUP_END'] = {}
out = staging / (f'06_SSS_{args.check_one or "full"}_m{args.end}_preview.musicxml')
ns['save_score'](out)
tree = ET.parse(out)
parts = tree.findall('part')
assert all(len(p.findall('measure')) == args.end for p in parts)
print(f'{len(parts)} parts structurally validated; existing score files unchanged')
