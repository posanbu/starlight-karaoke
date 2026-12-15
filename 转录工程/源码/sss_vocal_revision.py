"""Read only the explicit fixed-pitch LilyPond subset in the user's SSS revision.

The checked-in revision is the source. Unsupported syntax, timing or lyric counts stop
conversion instead of being guessed. Notes are imported without OMR.
"""
from pathlib import Path
from fractions import Fraction
import re, json, hashlib
ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'转录工程/依据/06_SSS_vocal_用户修订.md'
LIVE=SOURCE.relative_to(ROOT)

def braced(s,start):
    pos=s.index('{',start);depth=1;i=pos+1
    while depth:
        if s[i]=='{':depth+=1
        elif s[i]=='}':depth-=1
        i+=1
    return s[pos+1:i-1],i

def definition(block,name):
    hit=re.search(r'\b'+re.escape(name)+r'\s*=\s*(?:\\fixed\s+c\x27\s*|\\lyricmode\s*)\{',block)
    if not hit:raise ValueError('Missing variable '+name)
    return braced(block,hit.start())[0]

def notes(text):
    text=re.sub(r'%[^\n]*','',text)
    text=re.sub(r'\\global[A-Z]?\b','',text)
    text=re.sub(r'\\mark\s+\\markup\s+\\box\s+"[^"]*"','',text)
    text=re.sub(r'\\set\s+Score\.tempoWholesPerMinute\s*=\s*#[0-9/]+','',text)
    text=re.sub(r'\\bar\s+"[^"]*"','',text)
    if '\\tempo' in text:
        pos=text.index('\\tempo');_,end=braced(text,pos);text=text[:pos]+text[end:]
    token=re.compile(r'\s+|\\tuplet|\d+/\d+|[a-grR](?:isis|eses|is|es)?[\x27,]*(?:\d+)?\.*(?:\*\d+)?|[{}|~]')
    toks=[];pos=0
    while pos<len(text):
        m=token.match(text,pos)
        if not m:raise ValueError('Unsupported LilyPond: '+text[pos:pos+60])
        if not m[0].isspace():toks.append(m[0])
        pos=m.end()
    events=[];dur_num=4;dur_dots=0;pending=False
    def parse(i=0,ratio=Fraction(1),tup=None):
        nonlocal dur_num,dur_dots,pending
        while i<len(toks):
            t=toks[i];i+=1
            if t=='}':return i
            if t in ('|',):continue
            if t=='{':i=parse(i,ratio,tup);continue
            if t=='\\tuplet':
                a,b=map(int,toks[i].split('/'));assert toks[i+1]=='{';begin=len(events)
                i=parse(i+2,ratio*Fraction(b,a),(a,b));events[begin]['tuplet_start']=True;events[-1]['tuplet_stop']=True;continue
            if t=='~':
                assert events and events[-1]['pitch']!='r';events[-1]['tie_start']=True;pending=True;continue
            m=re.fullmatch(r'([a-grR])((?:isis|eses|is|es)?)([\x27,]*)(\d+)?(\.*)(?:\*(\d+))?',t)
            if not m:raise ValueError(t)
            step,alter,octaves,dn,dots,mult=m.groups()
            if dn:dur_num=int(dn);dur_dots=len(dots)
            elif dots:dur_dots=len(dots)
            d=Fraction(16,dur_num)*sum((Fraction(1,2)**j for j in range(dur_dots+1)),Fraction())*ratio
            p='r' if step in 'rR' else step.upper()+{'':'','is':'#','isis':'##','es':'b','eses':'bb'}[alter]+str(4+octaves.count("'")-octaves.count(','))
            for _ in range(int(mult or 1)):
                e={'pitch':p,'type':{1:'whole',2:'half',4:'quarter',8:'eighth',16:'16th',32:'32nd'}[dur_num],'dur':d,'dot':bool(dur_dots)}
                if dur_dots>1:e['dots']=dur_dots
                if tup:e['tuplet']=tup
                if pending:
                    assert p==events[-1]['pitch'],('tie pitch',events[-1],e)
                    e['tie_stop']=True;pending=False
                events.append(e)
        return i
    parse();assert not pending,'Unclosed final tie'
    bars=[];bar=[];amount=Fraction()
    for e in events:
        amount+=e['dur'];bar.append(e)
        assert amount<=16,('measure overflow',len(bars),amount)
        if amount==16:bars.append(bar);bar=[];amount=Fraction()
    assert not bar,('incomplete final bar',amount)
    return bars

def lyric_tokens(s):
    s=re.sub(r'%[^\n]*','',s)
    return [a if a else b for a,b in re.findall(r'"([^"]*)"|([^\s]+)',s)]

# block, first bar, written key, voice: (music variable, lyric variable).
SECTIONS=[
 (1,22,2,{'vo2':('cdVoice','cdLyrics')}),
 (2,51,3,{'vo1':('fUpper','fLyrics'),'vo2':('fLower','fLyrics')}),
 (3,63,0,{'vo1':('hiVoice','hiLyrics')}),
 (4,86,3,{'vo1':('fUpper','fLyrics'),'vo2':('fLower','fLyrics')}),
 (5,96,1,{'vo1':('lmUpper','lmUpperLyrics'),'vo2':('lmLower','lmLowerLyrics')}),
 (6,109,-2,{'vo1':('lmUpper','lmUpperLyrics'),'vo2':('lmLower','lmLowerLyrics')}),
 (7,139,-2,{'vo1':('pUpper','pLyrics'),'vo2':('pLower','pLyrics')}),
 (8,151,-2,{'vo1':('rUpper','rLyricsUp'),'vo2':('rLower','rLyricsLow')}),
 (9,179,1,{'vo1':('uvUpper','uvUpperLyrics'),'vo2':('uvLower','uvLowerLyrics')}),
 (10,223,1,{'vo1':('zUpper','zLyrics'),'vo2':('zLower','zLyrics')})]

def load_revision(strict=True):
    text=SOURCE.read_text();blocks=re.findall(r'```lily\s*\n(.*?)```',text,re.S)
    data={'vo1':{},'vo2':{}};report=[]
    for bid,start,key,voices in SECTIONS:
        block=blocks[bid]
        for pid,(music,lyric) in voices.items():
            bars=notes(definition(block,music));ls=lyric_tokens(definition(block,lyric))
            sounded=[e for bar in bars for e in bar if e['pitch']!='r' and not e.get('tie_stop')]
            ok=len(sounded)==len(ls)
            report.append({'start':start,'end':start+len(bars)-1,'part':pid,'notes_for_lyrics':len(sounded),'syllables':len(ls),'lyrics_match':ok,'key':key})
            if strict:assert ok,report[-1]
            if ok:
                for e,l in zip(sounded,ls):e['lyric']=l
            for n,bar in enumerate(bars,start):
                assert n not in data[pid];data[pid][n]=bar
    return data,report

if __name__=='__main__':
    data,report=load_revision(strict=False)
    print(json.dumps(report,ensure_ascii=False,indent=2))
    out={'source':str(LIVE),'snapshot_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'sections':report,'voices':data}
    (ROOT/'转录工程/校对/06_vocal修订导入检查.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,default=str)+'\n')
