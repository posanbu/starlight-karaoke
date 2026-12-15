```lily
\version "2.26.0"

\markup {
  \column {
    \fill-line { \fontsize #4 \bold "スーパー スタァ スペクタクル" }
    \fill-line { \fontsize #1 "「ワイルドスクリーンバロック」終幕　最後のセリフ" }
    \fill-line { \fontsize #1 "歌：愛城華恋、神楽ひかり" }
    \vspace #0.5
    \fill-line { "作詞：中村彼方" "作曲・編曲：加藤達也" }
  }
}
```

## C–D · mm. 22–35

```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key d \major \time 4/4 }

cdVoice = \fixed c' {

\global

\tempo \markup { \concat { \note { 4 } #1 " = 87.5" } }
\set Score.tempoWholesPerMinute = #175/8
\mark \markup \box "C"

% m.22

r4 g8 g \tuplet 3/2 { g4 g a } g4 r4 r2 |

r4 fis8 fis \tuplet 3/2 { fis4 e g } fis1 |

% m.26

r4 e8 e \tuplet 3/2 { e4 fis g } g4 fis2 e4 |

r4 fis8 fis \tuplet 3/2 { fis4 cis' b } | b8 ais4.~ ais4 r4 |

% m.30
\mark \markup \box "D"

r4 b8 b \tuplet 3/2 { b4 b cis' } d'4 r4 r2 |

r4 b8 b \tuplet 3/2 { b4 d' cis' } b1 |

% m.34

r4 a8 a \tuplet 3/2 { a4 b b } cis'8. fis16~fis2. |
\bar "||"

}



cdLyrics = \lyricmode {

お ね が い よ "かれん"

め を さ ま し て

ふ た り の や く そ く

お も い だし て ね ーー

し ん じ て る の

こ こ で さよ なら の

う ん め い じゃ ない わ

}



\score {

<<

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } <<

\new Voice = "cd" {
  \set Score.currentBarNumber = #22
  \cdVoice
}

>>

\new Lyrics \lyricsto "cd" { \cdLyrics }

>>

\layout { }

}

```

## F · mm. 51–58

```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key a \major \time 4/4 }

fUpper = \fixed c' {

\global

\mark \markup \box "F"

% mm.51-58

cis'2 d' c' cis' |

a b gis a |

cis'2 d' c' cis' |

a b gis fis

\bar "||"

}

fLower = \fixed c' {

\global

% mm.51-58

fis2 g eis fis |

cis d eis fis |

fis2 g eis fis |

cis d eis fis |

\bar "||"


}



fLyrics = \lyricmode {

ホ シ ク バ ホ シ ツ メ ホ シ ク バ ホ シ タ レ

}



\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<

\new Voice = "fUp" {
  \set Score.currentBarNumber = #51
  \fUpper
}

>>

\new Lyrics \lyricsto "fUp" { \fLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } {

\fLower

}

>>

\layout { }

}

```

## H–I · mm. 63–81


```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key c \major \time 4/4 }



hiVoice = \fixed c' {

\global

\mark \markup \box "H"

% mm.63-66
R1*4 |

% m.67

r4 r8 e8 \tuplet 3/2 { e4 f g } |

% m.68

a2 g4 e|

% m.69

g2 \tuplet 3/2 { f4 g f } |

% m.70

f2 e2 |

% m.71

r4 r8 e8 \tuplet 3/2 { d4 d e } |

% m.72

f2 e2 |

% m.73

a2 g4. g8 |

% m.74

g2 f2 |

% m.75

r4 r8 d8 \tuplet 3/2 { d'4 d' d' } |

% m.76

d'4 cis'2 a4 |

% m.77

c'2 b fis gis |

% m.79

r4 r8 d8 a4 b4~  |

% m.79

b4 b c'4. c'8|

cis'1 \bar "||"

}



hiLyrics = \lyricmode {

あ な た は わ た し

わ たし は あ な た

か こ は み らい

み ら い は い ま

も や せ も や せ も

や しつ く して

つ ぎ の ぶ たい へ と

}



\score {

<<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<

\new Voice = "hi" {
  \set Score.currentBarNumber = #63
  \hiVoice
}

>>

\new Lyrics \lyricsto "hi" { \hiLyrics }

>>

\layout { }

}

```

## K · mm. 86–93


```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key a \major \time 4/4 }

fUpper = \fixed c' {

\global

\mark \markup \box "K"

% mm. 86–93

cis'2 d' c' cis' |

a b gis a |

cis'2 d' c' cis' |

a b gis fis

\bar "||"

}

fLower = \fixed c' {

\global

% mm. 86–93

fis2 g eis fis |

cis d eis fis |

fis2 g eis fis |

cis d eis fis |

\bar "||"


}



fLyrics = \lyricmode {

ホ シ ク バ ホ シ ツ メ ホ シ ク バ ホ シ タ レ

}



\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<

\new Voice = "fUp" {
  \set Score.currentBarNumber = #86
  \fUpper
}

>>

\new Lyrics \lyricsto "fUp" { \fLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } {

\fLower

}

>>

\layout { }

}

```

## L–M · mm. 96–122


```lily

\version "2.26.0"

globalA = { \compressEmptyMeasures \key g \major \time 4/4 }



lmUpper = \fixed c' {

\globalA

\mark \markup \box "L"

% mm.96

R1*3 | r2 \tuplet 3/2 { g4 g a } |

b1~ b2 \tuplet 3/2 { a4 a b } |

c'2.~ c'8 b16 a g2 a |

r2 \tuplet 3/2 { bes4 a g } \tuplet 3/2 { bes4 a g } \tuplet 3/2 { d'4 c' bes } |

a2.~ a8 a16 bes c'1 |

R1 \bar "||"

}



lmLower = \fixed c' {

\globalA

% mm.96

R1*4 |

r2 \tuplet 3/2 { e4 fis g } |

g2 \tuplet 3/2 { g4 fis e } |

f2.~ f8 g16 f e2 c |

r2 \tuplet 3/2 { g4 f ees } \tuplet 3/2 { g4 f ees } \tuplet 3/2 { bes4 a g } |

f2.~ f8 f16 g a1 |

R1 \bar "||"

}



lmUpperLyrics = \lyricmode {
  % 二人の スタァライト辿れば
  ふ た り の
  ス タ ア ライト
  た ど れ ば
  ア タ シは
  ア タ シ に う ま
  れ か わ る
}

lmLowerLyrics = \lyricmode {
  % 二人の スタァライト辿れば
  ふ た り の
  ス タ ア ライト
  た ど れ ば
  ア タ シは
  ア タ シ に う ま
  れ か わ る
}



\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<
	\new Voice = "lmUp" {
    \set Score.currentBarNumber = #96
    \lmUpper
  }
>>
\new Lyrics \lyricsto "lmUp" { \lmUpperLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } <<
  \new Voice = "lmLow" { \lmLower }
>>
\new Lyrics \lyricsto "lmLow" { \lmLowerLyrics }

>>

\layout { }

}

```


```lily

\version "2.26.0"

globalB = { \compressEmptyMeasures \key bes \major \time 4/4 }

lmUpper = \fixed c' {

% modulation and funky section

\globalB

\mark \markup \box "M"

r8 g g f g f g bes~ | bes a g16 f8 g16~ g8 r8 r4 |

r8 c' c' bes c' bes c' g8~ | g d' c'16 bes8 g16~ g4 r4 |

r8 g g f g f g bes~ | bes c' d' c'~ c' bes4. |

r8 c' c' d' c' bes g c'~ | c' bes bes8 g16 g16~ g4 r4 |

R1 | r4 r8. bes16~ bes8 a g16 f8 e16~ |

e4 r4 r4 r8 ees'~ | ees' ees' ees'16 ees'8 ees'16~ ees'4 r4 |

r8 g g f g f g g~ g a bes bes~ bes2 \bar "||"

}

lmLower = \fixed c' {

% modulation and funky section

\globalB

R1 | r4 r8. bes16~ bes8 a g16 f8 e16~ |

e4 r4 r4 r8 ees'~ | ees' ees' ees'16 ees'8 ees'16~ ees'4 r4 |

R1 | r4 r8 bes8~ bes8 g f e~ |

e8 e4. r4 r8 f8~ | f g d'8 c'16 bes16~ bes4 r4 |

r8 g g f g f g bes~ | bes a g16 f8 g16~ g8 r8 r4 |

r8 c' c' bes c' bes c' g8~ | g d' c'16 bes8 g16~ g4 r4 |

r8 g g f g f g bes~ bes c' d' d'~ d'2 \bar "||"

}

lmUpperLyrics = \lyricmode {
  % 高鳴る胸 何がある
  た か な る む ね な
  に が あ る

  % そして星に手を伸ばす
  そ し て ほ し に て
  を の ば す

  % まわるまわるステージで
  ま わ る ま わ る ス
  テ ー ジ で

  % 私たちは強くなる
  わ た し た ち は つ
  よ く な る

  % （星と星に）
  ほ し と ほ しに

  % （信じてる）
  し ん じ て る

  % そして約束の場所
  そ し て や く そ く
  の ば しょ
}

lmLowerLyrics = \lyricmode {
  % （導いて）
  み ち び い て

  % （何度でも）
  な ん ど で も

  % （諦めない）
  あ き ら め ない

  % （目覚めたの）
  め ざ め た の

  % 会いたかったキミにずっと
  あ い た か っ た キ
  ミ に ず っと

  % 向かい風に煽られても
  む か い か ぜ に あお ら れ て も

  % そして約束の場所
  そ し て や く そ く
  の ば しょ
}

\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<
	\new Voice = "lmUp" {
    \set Score.currentBarNumber = #109
    \lmUpper
  }
>>
\new Lyrics \lyricsto "lmUp" { \lmUpperLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } <<
  \new Voice = "lmLow" { \lmLower }
>>
\new Lyrics \lyricsto "lmLow" { \lmLowerLyrics }

>>

\layout { }

}

```

## P · mm. 139–146

```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key bes \major \time 4/4 }

pUpper = \fixed c' {

\global

% mm.139-146

b2.~ b8 bes~ bes1 |

g2.~ g8 g~ g2. r4 |

b2.~ b8 bes~ bes1 |

g2.~ g8 g~ g2. r4 \bar "||"

}

pLower = \fixed c' {

\global

\mark \markup \box "P"

% mm.139-146

d'2.~ d'8 d'~ d'1 |

c'2.~ c'8 bes~ bes2. r4 |

d'2.~ d'8 d'~ d'1 |

c'2.~ c'8 bes~ bes2. r4 \bar "||"

}

pLyrics = \lyricmode {

"スタァ  ー" "ライト  ー"

"スタァ  ー" "ライト  ー"

"スタァ  ー" "ライト  ー"

"スタァ  ー" "ライト  ー"

}



\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<

\new Voice = "pUp" {
  \set Score.currentBarNumber = #139
  \pUpper
}

>>

\new Lyrics \lyricsto "pUp" { \pLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } {

\pLower

}

>>

\layout { }

}

```

## R · mm. 151–162

```lily

\version "2.26.0"

global = { \compressEmptyMeasures \key bes \major \time 4/4 }


rUpper = \fixed c' {

\global

\mark \markup \box "R"

R1*3 |

R1 | r2 \tuplet 3/2 { d4 e fis } g2 \tuplet 3/2 { g4 fis e }|

f2.~ f8 g16 f e2 c |

r2 \tuplet 3/2 { g4 f ees } \tuplet 3/2 { g4 f ees } \tuplet 3/2 { bes4 a g } |

f2.~ f8 f16 g a1 \bar "||"

}

rLower = \fixed c' {

\global

R1*3 |

% m.154

r2 \tuplet 3/2 { fis4 g a } b1~ b2 \tuplet 3/2 { a4 a b } |
c'2.~ c'8 b16 a g2 a |

% mm.159–160

r2 \tuplet 3/2 { bes4 a g } \tuplet 3/2 { bes4 a g } \tuplet 3/2 { d'4 c' bes } |

a2.~ a8 a16 bes c'1 \bar "||"

}

rLyricsUp = \lyricmode {

そ の ほ し

と う の ちょ う じょ う で

あ な た の め を や く の は

ひ か り

}

rLyricsLow = \lyricmode {

の ぞ ん だ

と う の ちょ う じょ う で

あ な た の め を や く の は

ひ か り

}

\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<
	\new Voice = "rUp" {
    \set Score.currentBarNumber = #151
    \rUpper
  }
>>
\new Lyrics \lyricsto "rUp" { \rLyricsUp }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } <<
	\new Voice = "rLow" { \rLower }
>>
\new Lyrics \lyricsto "rLow" { \rLyricsLow }

>>

\layout { }

}

```

## U–V · mm. 179–194

```lily
\version "2.26.0"

global = {
  \compressEmptyMeasures
  \key g \major
  \time 4/4
}

uvUpper = \fixed c' {
  \global
  \mark \markup \box "U"

  % mm.179-186
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |

  % 两声部在「せつない」处合流
  \tuplet 3/2 { r4 r g }
  \tuplet 3/2 { a4 d' c' } |
  b1 |

  % mm.187-194
  R1 |
  r4 r16 d8.
  \tuplet 3/2 { d4 e fis } |
  g2 r2 |

  r4 r16 fis8.
  \tuplet 3/2 { fis4 g a } |
  g2 r2 |

  r4 r16 fis8.
  \tuplet 3/2 { fis4 g a } |
  b2 a |
  d'1 \bar "||"
}

uvLower = \fixed c' {
  \global

  % mm.179-186
  R1 |
  r4 r16 d8.
  \tuplet 3/2 { d4 e fis } |
  g2 r2 |

  r4 r16 fis8.
  \tuplet 3/2 { fis4 g a } |
  g2 r2 |

  r4 r16 fis8.
  \tuplet 3/2 { fis4 g a } |

  % 「て」之后与上声部合流唱「せつない」
  \tuplet 3/2 { b4 r d }
  \tuplet 3/2 { fis4 b a } |
  g2 fis |

  % mm.187-194
  \mark \markup \box "V"
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |
  r2 \tuplet 3/2 { fis4 g a } |
  b1 |
  b2 a |
  d'1 \bar "||"
}

uvUpperLyrics = \lyricmode {
  き れ い で
  い た く て
  う ば っ て
  せ つ な い よ

  ち か づ い て
  は な さ れ て
  む ちゅ う に
  な る の
}

uvLowerLyrics = \lyricmode {
  ま ぶ し く て
  く や し く て
  う ば わ れ て
  せ つ な い よ ー

  み ほ れ て
  ひ か れ て
  あ な た に
  な る の

}

\score {
  \new ChoirStaff <<
    \new Staff \with {
      instrumentName = "愛城華恋"
      shortInstrumentName = "華恋"
    } <<
      \new Voice = "uvUp" {
        \set Score.currentBarNumber = #179
        \uvUpper
      }
    >>
    \new Lyrics \lyricsto "uvUp" {
      \uvUpperLyrics
    }

    \new Staff \with {
      instrumentName = "神楽ひかり"
      shortInstrumentName = "ひかり"
    } <<
      \new Voice = "uvLow" { \uvLower }
    >>
    \new Lyrics \lyricsto "uvLow" {
      \uvLowerLyrics
    }
  >>

  \layout { }
}

```

## Z–DD · mm. 223–257

```lily
\version "2.26.0"

global = { \compressEmptyMeasures \key g \major \time 4/4 }

zUpper = \fixed c' {

\global


% mm.223

g4. d8~ d4 fis~

\mark \markup \box "Z"

fis1 |

fis2 g4 g~ g1 |

g2 a2 b1 | b4. a8~ a4 g~ g1 |

g4. d8~ d4 fis~

\mark \markup \box "AA"

fis1 | fis2 g4 g~ g1 |

g2 a2 b1 | b4. a8~ a4 g~ g1~ |

g2 r2 |

\mark \markup \box "BB"

 {R1*7} |

g4. d8~ d4 fis~

\mark \markup \box "CC"

fis1 | fis2 g4 g~ g1 |

g2 a2 b1 | b4. a8~ a4 g~ g1 |

g4. d8~ d4 fis~

\mark \markup \box "DD"
fis1 ~ fis1 |

}

zLower = \fixed c' {

\global

% mm.223

b4. g8~ g4 a~ a1 | a2 b4 b~ b1 |

b2 c'2 d'1 | d'4. c'8~ c'4 b~ b1 |

b4. g8~ g4 a~ a1 | a2 b4 b~ b1 |

b2 c'2 d'1 | d'4. c'8~ c'4 b~ b1~ |

b2 r2 | {R1*7} |

b4. g8~ g4 a~ a1 | a2 b4 b~ b1 |

b2 c'2 d'1 | d'4. c'8~ c'4 b~ b1 |

b4. g8~ g4 a~ a1~ |

a1 |

}

zLyrics = \lyricmode {
ほ し は
な ん ど
はじ け る
だ ろ う
よう こ そ
わ た し
ポ ジ ション
ゼ ロ へ
い つ か
い つ か
と ど き
ます よう に
そ ら へ
}

\score {

\new ChoirStaff <<

\new Staff \with { instrumentName = "愛城華恋" shortInstrumentName = "華恋" } <<

\new Voice = "zUp" {
  \set Score.currentBarNumber = #223
  \zUpper
}

>>

\new Lyrics \lyricsto "zUp" { \zLyrics }

\new Staff \with { instrumentName = "神楽ひかり" shortInstrumentName = "ひかり" } {

\zLower

}

>>

\layout { }

}

```
