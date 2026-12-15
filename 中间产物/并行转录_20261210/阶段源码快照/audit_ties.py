import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
for name in sys.argv[1:]:
    file=Path(name)
    tree=ET.parse(file)
    print(file.name)
    for part in tree.findall('part'):
        pid=part.get('id')
        if pid in ('vo1','vo2'): continue
        active=Counter(); unmatched=[]; pitched=0
        for measure in part.findall('measure'):
            for note in measure.findall('note'):
                typ={t.get('type') for t in note.findall('tie')}
                pitch=note.find('pitch')
                pitched+=pitch is not None
                if not typ: continue
                pitchval=tuple((x.tag,x.text) for x in pitch) if pitch is not None else (note.findtext('instrument'),note.findtext('unpitched/display-step'),note.findtext('unpitched/display-octave'))
                key=(note.findtext('voice','1'),note.findtext('staff','1'),pitchval)
                mark=(measure.get('number'),key)
                if 'stop' in typ:
                    if active[key]:
                        active[key]-=1
                    else:
                        unmatched.append(mark)
                if 'start' in typ:active[key]+=1
        pending=[(k,n) for k,n in active.items() if n]
        if pending or unmatched:print(pid,'pitched',pitched,'unmatched_stop',unmatched,'open_at_end',pending)
