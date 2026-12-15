"""Three image-verified missing/extra note fixes, with before/after assertions."""
import copy
import xml.etree.ElementTree as E

def set_xml_pitch(note, step, octave, alter=0):
    for p in note.findall('pitch'): note.remove(p)
    p=E.Element('pitch'); E.SubElement(p,'step').text=step
    if alter: E.SubElement(p,'alter').text=str(alter)
    E.SubElement(p,'octave').text=str(octave)
    note.insert(1 if note.find('chord') is not None else 0,p)

def repair_xml_structure(root):
    from patch_fifth_visual_pitch import pitch_name
    log=[]
    b=root.find("part[@id='fl1']/measure[@number='234']")
    n=b.findall('note')[1]
    if n.find('rest') is not None:
        assert n.findtext('type')=='half' and n.findtext('duration')=='1680'
        n.remove(n.find('rest'));set_xml_pitch(n,'E',6)
        n.insert(list(n).index(n.find('voice')),E.Element('instrument',id='fl1-flute'))
        log.append('fl1:234:half-rest->E6')
    else: assert pitch_name(n)=='E6'
    b=root.find("part[@id='gt']/measure[@number='267']")
    ns=b.findall('note')
    assert pitch_name(ns[0])=='B4'
    if ns[1].find('chord') is None:
        n=copy.deepcopy(ns[0]);n.insert(0,E.Element('chord'));set_xml_pitch(n,'E',5)
        for e in n.findall('notations'):n.remove(e)
        b.insert(list(b).index(ns[0])+1,n);log.append('gt:267:+E5')
    else: assert pitch_name(ns[1])=='E5'
    b=root.find("part[@id='pf']/measure[@number='270']")
    ns=[n for n in b.findall('note') if n.findtext('voice')=='1']
    pitches=[pitch_name(n) for n in ns]
    if pitches==['A4','C#5','D5','A5']:
        b.remove(ns[1]);set_xml_pitch(ns[2],'D',5,1)
        a=E.Element('accidental');a.text='sharp'
        ns[2].insert(list(ns[2]).index(ns[2].find('staff')),a)
        log.append('pf:270:A4,C#5,D5,A5->A4,D#5,A5')
    else: assert pitches==['A4','D#5','A5'],pitches
    return log

def repair_native_structure(root):
    def bar(si,m):
        return [b for b in root.findall('Score/Staff')[si].findall('Measure') if b.find('multiMeasureRest') is None][m-1]
    def new_note(chord,pitch,tpc):
        n=E.SubElement(chord,'Note');E.SubElement(n,'pitch').text=str(pitch);E.SubElement(n,'tpc').text=str(tpc)
    log=[]
    b=bar(0,234);v=b.find('voice');r=v.find('Rest')
    if r is not None:
        assert r.findtext('durationType')=='half'
        r.tag='Chord';new_note(r,88,18);log.append('fl1:234:half-rest->E6')
    else: assert [int(n.findtext('pitch')) for n in v.findall('./Chord/Note')]==[81,88]
    ch=bar(26,267).find('./voice/Chord');ps=[int(n.findtext('pitch')) for n in ch.findall('Note')]
    if ps==[59]:new_note(ch,64,18);log.append('gt:267:+E5')
    else: assert ps==[59,64],ps
    ch=bar(24,270).find('./voice/Chord');ns=ch.findall('Note');ps=[int(n.findtext('pitch')) for n in ns]
    if ps==[69,73,74,81]:
        ch.remove(ns[1]);ns[2].find('pitch').text='75';ns[2].find('tpc').text='23'
        log.append('pf:270:A4,C#5,D5,A5->A4,D#5,A5')
    else: assert ps==[69,75,81],ps
    return log
