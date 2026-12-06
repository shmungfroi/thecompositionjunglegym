# Lane C: Ear Lab depth, every drill and every written rung

**Model used:** Claude Opus 5.5 (audit agent; did not build the app).
**Baseline:** `audit-050` working tree (app = 0.50 release). No app file edited.

**What was run** (scripts in `/home/claude/audit_scripts/C/`, outside the repo, through the offline harness `tests/harness/cjg.py`):
- `sample.py`: called each drill's own generator in the page with a seeded random function: 3,000 items for every written rung of pulse and metre, rhythm, chord quality and melody; 1,500 for cadences and bass; 500 for blind analysis. It counted distinct items (content key below), the answer spread, the cells or syllables used, and an estimate of the full pool (Chao1) where sampling did not exhaust it.
- `checks.py`: listed every legal bar for rhythm rung 2 and grouped the bars that sound the same when clapped; called the rhythm marker (`ladRhyMark`) on one of those pairs; listed the blind-analysis pool and its answer buttons per rung; listed the cadence rung 1 models and the bass progressions; drew 4,000 Keys-room interval quiz questions at Levels 1–3 (`newQ`) and measured how well the higher note alone predicts the answer.
- `ui_rhy1.py`: drove the rhythm desk at 390 px to show the feedback a student gets on a clap-identical answer. Screenshot: `tests/reports/audit_050/shots/C/C_rhy1_clap_minim_marked_wrong.png`.
- Generator code read in `index.html` (lines quoted below). Web check: Rising Software's Auralia topic page (topic list only; it does not give the contents of each level).

**What was not run:** the existing suites (`earlab_test`, `earlab_items_test`, `earlab_r2_test`, `sound_test`). The machine is shared and this lane changes nothing they test; the last gate passed them on this app version. Nothing was listened to (no speakers). The clap finding comes from the code (`elClap` is a short noise burst of fixed length, line 8525) and the marker's own output, not from listening.

**Content key used for "distinct items":** rhythm = metre + cells + anacrusis + swing/backbeat (the app's own `id`); melody = solfa + rhythm (the app's `id`, key-free); chord quality = quality + root + register; cadences = model + key + voicing; bass = progression + key + voicing; metre = answer + accent pattern; blind = score + bar. "Content" counts drop key and register (for example, chord quality rung 1 has 48 items but only 2 answers).

Rung numbers below are **places 1–21** (what the student sees). Internal numbers are in brackets where they help.

---

## Findings

| id | finding (evidence) | rule or standard broken | proposed change | impact | regression test | M/S/C | status |
|---|---|---|---|---|---|---|---|
| C1 | **Rhythm rung 2 is clapped but contains minims and rests, so about half its questions have a second answer that sounds exactly the same, and that answer is marked wrong.** Internal rung 1 (place 2) draws crotchet, quaver pair, minim and crotchet rest in one bar of 4/4 and sets `clap=l===1` (line 7974). A clap has no length, so "minim" and "crotchet + crotchet rest" sound the same. Of the 99 legal bars, 36 fall into 17 clap-identical groups (e.g. `q q h` = `q q q qr`; `h qr qr` = `q qr qr qr`). **55.6% of generated questions** are one of these. Marking `h q q` answered as `q qr q q` gives "Not this time, 3 of 4 beats match", and the teaching line says "Listen for one sound held for two beats there: a minim". The "Hear beat 2: yours, then the answer" replay then plays two identical claps. Screenshot `shots/C/C_rhy1_clap_minim_marked_wrong.png`. The code's own comment (line 8542) says "from rung 2 a tone, because a clap can't show a held note against a note and a rest". | Table 08 (rhythm place 1 clap, crotchet/quavers/rest only; **place 2 "+ minim (tone from here)"**). Charter: a right hearing must be marked right. | Play this rung on a tone (it holds place 2 content, so it should sound as place 2 says). Build place 1 as the clapped rung without the minim (see C2). Until then, mark a clap-identical answer right ("same sound, another notation"). | A Level 1 student, the youngest user, is told they are wrong about half the time for something nobody could hear. Directly feeds Justin's "early rhythm feels light/off" impression. | Depth test: for every clapped rung, list all legal items and assert **no two have the same onset list**. `sound_test`: a place-2 item plays tones (`elRhyNote`), not `elClap`. Marker test: `ladRhyMark` of each clap-identical pair is right on any clapped rung. | **Must** | Confirmed |
| C2 | **Level 1 rhythm is one rung of one bar (Justin's complaint confirmed).** Written rhythm rungs at Level 1: place 2 only. It has 99 possible bars (sampling found all 99; only 80 are different by ear, C1), 3.5 sounds per bar on average, 4/4 only. Places 1 and 3 are "not yet". The next written rung, place 4, changes **four things at once**: 1 bar → 2 bars, 4/4 → 2/4, 3/4 and 4/4, adds semibreve and dotted minim, and clap → tone. The pool jumps from 99 to about 2,100 (1,050 distinct in 3,000 draws). There is no 2-bar rung and no 2/4 or 3/4 rung without new note values. | Table 08 rhythm L1 (places 1–3); a ladder should change one thing per rung. Benchmark (below): Kodály and Auralia use 2/4 and 3/4 and 2-bar patterns at the first stage. | Build place 1: 1 bar 4/4, crotchet, quaver pair, crotchet rest, clapped (80 patterns; floor 60). Build place 3: 2 bars in 2/4, 3/4 and 4/4 with the place 2 cells, on a tone (2/4 ≈ 100, 3/4 ≈ 900, 4/4 ≈ 10,000 two-bar patterns; floor 500 distinct). Then place 4 adds only the semibreve and dotted minim. | Level 1 students get one short exercise type; the step to Level 2 is a wall. | Ladder-depth test (below): place 1 ≥ 60, place 2 ≥ 90, place 3 ≥ 500 distinct; each written rung differs from the one below by its table's new content only (cells, metres, bars compared). | Should | Confirmed |
| C3 | **Rhythm place 6 content arrives at place 7 with four other new things.** Internal rung 4 (place 7) adds dotted crotchet–quaver, quaver–two semiquavers, two semiquavers–quaver, quaver rest–quaver and quaver–quaver rest in one rung (`LRV[4]`, line 7933). Table: place 6 = quaver rest and dotted crotchet–quaver; place 7 = the semiquaver figures. Place 6 is "not yet", so Level 2 ends at four semiquavers and Level 3 opens with five new cells. | Table 08 rhythm places 6–7. | Split: place 6 = `er`, `re`, `dq`; place 7 = `es2`, `s2e`. Floor 1,000 distinct each. | A big step at the start of Level 3. | Depth test: the new cells of each rhythm rung equal the table's list for its place. | Should | Confirmed |
| C4 | **Blind analysis rungs 2 and 3 never ask anything new: every rung is perfect or imperfect.** The answer buttons come from the cadences in the pool (`earBlindCats`, line 9370). Pools: place 7 = 11 excerpts, place 10 = 21, place 13 = 30, all only perfect or imperfect. Table: place 10 = "chorales all four cadences"; place 13 = "Phrygian and cadential 6/4". So the rungs at places 10 and 13 carry place 7 content with more excerpts. | Table 08 blind places 10 and 13; V9 rule (a rung sits in the place whose content it carries). | Add plagal and interrupted excerpts for place 10 (Bach chorales from the licensed 370 set have both) and Phrygian / cadential 6/4 excerpts for place 13. Until then, label both rungs as more place 7 practice, or move them. | The rung line promises a skill the drill never tests. | Depth test: the blind answer set per rung equals the table's set for its place. | Should | Confirmed |
| C5 | **Blind analysis pools are far below the approved floor.** 11 / 21 / 30 excerpts against "≥ 40 real excerpts per rung" (L123). Place 7 draws from 2 pieces only (chorale 6, O Haupt 5), so after a few rounds a student can recognise the excerpt and remember the answer: a tell that is not the skill. No "written for the app" SATB phrases exist yet for Levels 1–3 (L123). | L123 (table 8b). | Raise each rung to ≥ 40: about 10 more licensed chorales (3–4 cadences each) for place 7, plus app-written SATB phrases for Levels 1–3. | Thin, quickly memorised. | Depth test: blind pool ≥ 40 per written rung and ≥ 4 different pieces. | Should | Confirmed |
| C6 | **Pulse and metre place 8 has no 7/4.** Internal rung 3 asks 5/4 and 7/8 (with the six earlier metres) (`earMetreOpts`, line 7465). Table: place 7 = 5/4, place 8 = "7/8, 7/4". | Table 08 metre place 8. | Add 7/4 (4+3 and 3+4) as an answer at place 8. | Small content gap. | Depth test: answer set at place 8 includes 7/4. | Should | Confirmed |
| C7 | **Bass and numerals place 4 adds ii but not iii.** `earBassPool(2)` = I ii IV V vi (line 7787). Table place 4: "+ ii, iii". 22 progressions. | Table 08 bass place 4. | Add iii (e.g. I–iii–IV–V, I–vi–iii–IV) with its common-practice successions. | Small content gap. | Depth test: the pool at place 4 includes iii. | Should | Confirmed |
| C8 | **Sing it back marks a note in the wrong octave as right, so direction and the octave are never checked.** `singListen` folds the error into one octave (`cents -= oct*1200`, `singListen`, line 3918) and the screen says "(1 octave higher: that counts)". So: **octave up is passed by singing the starting note again**; major 6th up (C to A) is passed by singing a minor 3rd down (A below); any interval is passed by its inversion in the other direction. | Charter (a right answer marked right, a wrong one not); the drill's own task ("Sing major 6th up"). | Allow a different octave only for both notes together (a voice singing an octave down throughout), not for the target alone: require the sung note on the asked side of the starting note and within 1 semitone of the asked size (after the same octave shift as the starting note). For the octave, require a real octave from the sung starting pitch. | Students can score full marks while singing the wrong interval. | Unit test of the hit rule: for each interval and direction, the inversion in the other direction and (for P8) the unison are not hits; the right note, and the right note an octave lower with the start also lower, are. | Should | Confirmed |
| C9 | **Interval quiz and Sing it back have no rungs, and their Level 1 content is far wider than table 08 rung 1.** At Level 1 the quiz asks M2, m3, M3, P4, P5, M6 and P8, up and down, from the first question (`gymSet`, line 3884): 7 answers × 2 directions. Table: rung 1 = M2, m3 rising; rung 2 + M3, P5, P8; rung 3 + P4, M6, rising and falling. Sing it back starts with intervals; table rung 1 = "match one pitch", rung 2 = s–m, m–d, rung 3 = d–m–s. The quiz still says "Uses the intervals for your stage" (stage, not level). | Table 08 sections 8–9. | Build the rungs as the table says (rung 1: 2 answers rising, ≥ 12 starting notes each). Wording to Lane E. | Already known; the detail above is new. | Depth test: interval quiz answer set per rung equals the table. | Should | **Already logged** (STATUS "interval quiz and Sing it back have no rungs yet") |
| C10 | **Interval quiz register tell.** The start note is 52–65 and the second note is start ± interval (`newQ`, line 3886), so a very high top note means a big interval. From the higher note alone a guess is right **25% at Level 1 (chance 15.5%)**, 18% at Level 2 (chance 11%), 15% at Level 3 (chance 9%). The same interval and direction come back to back 7% of the time at Level 1. | Ear Lab rule used by the other drills: no answer guessable from register (EL-6, C3 balance work). | Draw the pair's middle note from a fixed window, then place the two notes around it, so the top and bottom notes are spread the same for every interval; avoid the same question twice in a row. | Small (a listener with good pitch memory can use it). | Tell test as in `earlab_items_test` (held-out prediction from the top note, bottom note, first note: ≤ chance + 5 points). | Could | Confirmed |
| C11 | **Sing it back tally.** "Next interval →" without singing records nothing, so the score only counts tries that succeeded or used "Hear the answer"; pressing "Hear the answer" after a success records a miss as well (one question counted twice) (lines 3958–3961). | Tally meaning (R5). | Record a skip/miss when moving on unsung; don't count "Hear the answer" after a hit. | Score looks better (or worse) than it is. | UI test: success then "Hear the answer" leaves n = 1. | Could | Confirmed |
| C12 | **Bass and numerals place 3 has only 14 progressions** (all four chords, all starting on I: e.g. I–IV–V–I, I–vi–IV–V, I–V–vi–IV). Spread over 10 keys and many voicings (384 distinct items), but the answer set is 14 and learnable by heart in a session. | Depth (Justin's "light" concern). | Add 3-chord and 8-chord (two-phrase, I … V ‖ … I) items with the same chords: about 40 progressions; floor 30 answer progressions. | Moderate. | Depth test: ≥ 30 distinct progressions at place 3. | Could | Confirmed |
| C13 | **Benchmark: the early melody order is diatonic-first, not Kodály's pentatonic-first.** Table 08 starts d r m by step (place 1), adds fa and so at place 2 (built: fa is in the first written rung, 1,613 fa in 3,000 items), and reaches la-pentatonic at place 6. A Kodály sequence goes s–m → l → d → r → do-pentatonic → low l, low s → high d' → fa, ti. The rhythm order matches Kodály well (ta, ti-ti, rest, ta-a, tika-tika …), except Kodály uses 2/4 from the start and brings syncopation (ti-ta-ti) before tam-ti (app: place 9 after place 6–7). (From knowledge, not a fetched source.) | Justin's Kodály practice; charter "movable do, la-based minor". | A choice for Justin, not a defect: keep the table, or move fa and ti after the pentatonic rungs. | Pedagogical fit. | n/a | Could | Contested (the approved table chose this order; flagged for Justin) |
| C14 | **Table 08 wording: melody place 12 says "ta and fi".** The app (and Justin's chromatic chart in the code) uses **te** for the lowered 7th; "ta" is another system's name. | Charter solfa consistency. | Change the table to "te and fi". | Wording only. | `terms_test` could flag "ta" as a solfa syllable outside time names. | Could | Confirmed |

---

## Per-rung depth table (written rungs only)

"Distinct" = different items in the sample (3,000 draws unless noted); "pool" = all possible (exact where the sample exhausted it, otherwise a Chao1 estimate). "New" = what this rung adds to the written rung below. Verdict uses the floors proposed further down.

### Rhythm dictation
| place | built content (internal) | distinct / pool | new vs rung below | step | table 08 match | verdict |
|---|---|---|---|---|---|---|
| 2 | 1 bar 4/4; crotchet, quaver pair, minim, crotchet rest; **clapped** (1) | 99 / **99 exact** (80 by ear) | first rung | – | holds place 1+2 content but is clapped (table: tone from place 2) | **thin, broken marking (C1, C2)** |
| 4 | 2 bars; 2/4, 3/4, 4/4; + semibreve, dotted minim; tone (2) | 1,050 / ≈ 2,100 | 4 changes at once | very large | holds place 3+4 content ✓ | ok depth, step too big (C2) |
| 5 | + four semiquavers (3) | 1,856 / ≈ 7,500 | 1 value | right size | ✓ | ok |
| 7 | + dq, es2, s2e, er, re (4) | 2,356 / ≈ 17,000 | 5 cells | large | holds place 6+7 ✓ (C3) | ok depth, step big |
| 8 | 6/8, six compound cells (5) | 1,856 / ≈ 4,700 | 1 metre family | right size | ✓ | ok (only 8 of 3,000 are 6/8 review items) |
| 9 | syncopation and ties (6) | 2,565 / ≈ 29,000 | 4 cells | ok | ✓ | ok |
| 11 | triplets, dotted quaver–semiquaver, anacrusis, 12/8 (7) | 2,884 / ≈ 48,000 | 4 things | large | holds 10+11 ✓ | ok |
| 13 | swing, backbeat, tresillo, Charleston; 4/4 only (8) | 2,814 / ≈ 87,000 | 4 things | large | holds 12+13 ✓ | ok |
| 15 | 5/4, 7/8, quintuplets, septuplets (9) | 3,000 / very large | 5 things | large | holds 14+15 ✓ | ok |
| 16 | two parts: drums and riff (10) | 2,999 / very large | new task | ok | ✓ | ok |

Share of each rung's items that carry its new thing: 2/3 by design (`LADSHARE`, line 7830); confirmed in the samples.

### Melodic dictation
| place | built content (internal) | distinct / pool | new vs below | table match | verdict |
|---|---|---|---|---|---|
| 2 | 5 crotchets, d r m f s, steps and triad skips (1) | 256 / **256 exact** | first rung | holds place 1+2 ✓ | ok for its place (floor 200) |
| 3 | 6 crotchets, + l, l, and s, (2) | 895 / ≈ 1,100 | 3 notes | ✓ | ok |
| 4 | 7–8 crotchets, + t, t, d' (3) | 2,500 / ≈ 11,700 | 3 notes | ✓ | ok |
| 5 | rhythm: crotchet, quaver, minim; 2 bars of 2/4 or 4/4 (4) | 2,675 / ≈ 36,000 | rhythm | ✓ | ok |
| 6 | la-pentatonic (5) | 2,863 / ≈ 47,000 | mode | ✓ | ok |
| 7 | natural minor (13) | 2,850 / ≈ 56,000 | mode | ✓ | ok |
| 9 | leaps beyond the triad; 3/4, 6/8, anacrusis; 4 bars (6) | 3,000 / very large | several | holds 8+9 ✓ | ok |
| 10 | harmonic and melodic minor (7) | 3,000 / very large | si, fi | ✓ | ok |
| 12 | Dorian, Mixolydian, te, fi (8) | 3,000 / very large | modes | holds 11+12 ✓ (C14 wording) | ok |
| 13 | modulation, Keep home do / Move do (9) | 3,000 / very large | modulation | ✓ | ok |
| 15 | chromatic passing and neighbour notes (10) | 3,000 / very large | chromatic | ✓ | ok |
| 16 | two parts, melody and bass (11) | 3,000 / very large | bass part | ✓ | ok |
| 18 | real repertoire: 40 curated excerpts from 9 scores (12) | 40 / 40 | repertoire | ✓ | ok (40 is the floor) |

### Pulse and metre
| place | answers | distinct patterns | table match | verdict |
|---|---|---|---|---|
| 2 | 2/4, 3/4, 4/4 | 1,543 (accent/subdivision patterns; tempo 60–120 and length drawn separately) | ✓ | ok |
| 5 | + 6/8, 9/8, 12/8 | 2,275 | ✓ | ok |
| 8 | + 5/4, 7/8 | 2,107 | **no 7/4 (C6)** | gap |

### Chord quality
| place | answers | distinct (12 roots × 2 registers) | table match | verdict |
|---|---|---|---|---|
| 1 | major, minor (root position, close) | 48 / 48 exact | ✓ | ok for its place |
| 7 | + diminished, augmented | 96 / 96 | ✓ (places 2–6 not yet: no inversions, sus, power chord or dom 7th before it) | ok, but the student goes from 2 answers to 4 with five unwritten rungs between |
| 13 | maj7, 7, m7, m7♭5, dim7 | 120 / 120 | table rows 13–21 are "as table" in the repo copy: **not checkable here** | ok depth |

### Cadences
| place | content | distinct (sample 1,500) | content (models) | table match | verdict |
|---|---|---|---|---|---|
| 4 | four basic cadences, major, two chords after the key chord, 12 keys, open or close | 441 / ≈ 530 | 5 models | ✓ (L78/L101) | ok |
| 5 | major-key phrases of 4–5 chords | 852 / ≈ 1,300 | 20 | ✓ | ok |
| 7 | the same in minor keys | 840 / ≈ 1,360 | 20 | ✓ | ok |
| 13 | six answers incl. Phrygian and cadential 6/4 | 687 / ≈ 1,070 | 22 | ✓ | ok (Phrygian minor only, about half as often: by design) |

### Bass and numerals
| place | chords | progressions | distinct with key and voicing | table match | verdict |
|---|---|---|---|---|---|
| 3 | I IV V vi | 14 | 384 / ≈ 430 | ✓ | thin answer set (C12) |
| 4 | + ii | 22 | 563 / ≈ 715 | **no iii (C7)** | gap |
| 10 | + V7/V, V7/vi | 30 | 661 / ≈ 900 | rows above 9 "as table": not checkable here | ok |

### Blind analysis
| place | pool | answers | table match | verdict |
|---|---|---|---|---|
| 7 | 11 excerpts (chorale, O Haupt) | perfect, imperfect | ✓ content | **thin (C5)** |
| 10 | 21 (+ Jesu, K.331 theme) | perfect, imperfect | **should add plagal, interrupted (C4)** | thin, mismatch |
| 13 | 30 (+ K.331 var., Chopin 7, 20) | perfect, imperfect | **should add Phrygian, cadential 6/4 (C4)** | thin, mismatch |

### Keys room
| tool | Level 1 set | Level 2 adds | Level 3 adds | items | verdict |
|---|---|---|---|---|---|
| Interval quiz | M2 m3 M3 P4 P5 M6 P8, up and down (together optional) | m2, m6, m7 | M7, tritone | 14 start notes × set × direction | no rungs (C9), register tell (C10) |
| Sing it back | same set, up or down, 7 start notes per voice | as quiz | as quiz | – | no rungs (C9), octave marking (C8) |

---

## Rungs that show "not yet" (expected, not defects)

| tool | written places | not yet |
|---|---|---|
| Melodic dictation | 2 3 4 5 6 7 9 10 12 13 15 16 18 | 1, 8, 11, 14, 17, 19–21 |
| Rhythm dictation | 2 4 5 7 8 9 11 13 15 16 | 1, 3, 6, 10, 12, 14, 17–21 |
| Pulse and metre | 2 5 8 | 1, 3, 4, 6, 7, 9–21 |
| Chord quality | 1 7 13 | 2–6, 8–12, 14–21 |
| Cadences | 4 5 7 13 | 1–3, 6, 8–12, 14–21 |
| Bass and numerals | 3 4 10 | 1, 2, 5–9, 11–21 |
| Blind analysis | 7 10 13 | 1–6, 8, 9, 11, 12, 14–21 |
| Interval quiz, Sing it back | none (one level-filtered set) | 1–21 |

Written rungs a **Level 1** student has (places 1–3): melody 2, rhythm 1, metre 1, chord quality 1, bass 1, cadences 0, blind 0. **Level 2** (places 4–6): melody 3, rhythm 2, metre 1, cadences 2, bass 1, chord quality 0, blind 0.

---

## Marking and feedback, drill by drill

| drill | is a right answer always right? | feedback quality |
|---|---|---|
| Pulse and metre | Yes: one label per metre; 2/4 and 12/8 in their rows from the first rung so no dead cells. | Good: names the family (simple/compound, duple/triple), says what was heard per beat (checked by existing T2). |
| Rhythm | Mostly. The same sound in other legal cells is right (`ladRhyLegal`); the tied syncopation written plain, a swung pair as a triplet and the other septuplet grouping are Nearly. **Exception C1** (clapped minim/rest). | Strong: beat-by-beat comparison, time names, "Hear beat n: yours, then the answer". Misleading only in C1. |
| Chord quality | Yes. Augmented and diminished 7th name no inversion and say why (symmetrical). | Good: "take it from the bottom" (3rd, 5th, 7th), specific pair explanations (major vs minor and so on). |
| Cadences | Yes. Imperfect accepts both I–V and IV–V; cadential 6/4 on the way to an interrupted cadence is Nearly with a reason. | Very good: chord row with function colours and bass solfa, US term in brackets, targeted replays. |
| Bass and numerals | Yes, exact numeral per chord (ii vs IV is the skill). | Good: when the function is the same it says "you heard its role" and how the bass tells them apart. |
| Melodic dictation | Yes. Solfa and octave mark must match; at the chromatic rung an enharmonic spelling (e.g. di for ra) is Nearly; at the modulation rung both Keep home do and Move do readings are accepted. | Good: shape first ("every rise and fall is right"), then the first wrong step or skip; replays of the fragment. |
| Blind analysis | Yes (two buttons). | Good: names the excerpt's own chords, tonicisations and Picardy thirds; link to the score in Analysis. |
| Interval quiz | Yes. A4 and d5 share one "Tritone" button; A2/A5/d7/A6 are not asked by ear (L117). | Adequate: interval name, direction and solfa; no replay of the pair, no song starter in the feedback (they exist on the same page). |
| Sing it back | **No (C8):** the wrong octave, the wrong direction and the inversion pass. | Minimal: "In tune: major 3rd. do → mi". |

---

## Benchmark for rungs 1–6 (Kodály, Auralia, Musition)

From knowledge unless stated; Rising Software's topic page confirms only that Auralia has rhythm dictation (2/4 to 7/8, tuplets, syncopation), metre recognition, rhythm elements, interval recognition, melodic dictation and cadence topics, without level contents.

| area | Kodály sequence (first stage) | Auralia / Musition first levels (knowledge) | app places 1–6 as built | gap |
|---|---|---|---|---|
| Rhythm | ta, ti-ti → crotchet rest → ta-a; 2/4 metre and barlines from the start; 2–4 bar patterns; then tika-tika, ti-tika/tika-ti, syncopa, tam-ti | Crotchets, quavers, minims, crotchet rests; 2/4, 3/4, 4/4; one to two bars; "rhythm elements" (pick the pattern) as a step before writing | one bar 4/4 (clapped, C1) at Level 1; 2/4, 3/4, 2 bars only from place 4 with new values | no 2-bar or 2/4/3/4 rung at Level 1 (C2); no "choose the pattern you heard" step (Could) |
| Melody | s–m, l, d, r, do-pentatonic, low l/s, high d', then fa and ti | First melodic dictation levels: 3–5 notes, stepwise, do–mi or do–so, major | d–s with fa at place 2; l and low s at 3; ti at 4; la-pentatonic at 6 | diatonic before pentatonic (C13, a choice) |
| Intervals | m3 (s–m), P4, M2, M3, P5 from songs | first level a few ascending melodic intervals (e.g. 2–4 choices) | 7 intervals up and down at once | C9 |
| Chord quality | (not a Kodály stage) | major vs minor, root position | major vs minor, 48 items | matches |
| Metre | duple vs triple by moving to the beat | metre recognition: 2/4, 3/4, 4/4 | duple/triple/quadruple | matches; "find the beat" (place 1) not yet |

---

## Proposed floors and the ladder-depth regression test

A new suite (suggested name `tests/earlab_depth_test.py`) that seeds each generator, draws 5,000 items per written rung (500 for blind), counts distinct items by the content keys above, and **fails below the floor**. It also checks the answer set and the new content of each rung against table 08, and the clap rule.

| tool / place | floor (distinct items) | other assertion |
|---|---|---|
| Rhythm 1 (to build) | 60 | clapped; cells q, e2, qr only; no two legal items with the same onsets |
| Rhythm 2 | 90 | **tone, not clap** (or zero clap-identical pairs) |
| Rhythm 3 (to build) | 500 | 2 bars; 2/4, 3/4, 4/4; no new value |
| Rhythm 4, 5, 6, 7 … 16 | 1,000 each | new cells = table list for the place |
| Melody 1 (to build) | 40 (62 possible 5-note d r m step lines) | d r m only |
| Melody 2 | 200 | – |
| Melody 3 | 800 | – |
| Melody 4 upward | 2,000 | Melody 18: ≥ 40 excerpts |
| Metre (each written rung) | 500 patterns | answer set = table (place 8 includes 7/4) |
| Chord quality 1 / 7 / 13 | 48 / 96 / 120 (every root × quality × register) | answer set = table |
| Cadences 4 / 5 / 7 / 13 | 400 / 800 / 800 / 600 | every model reachable |
| Bass 3 / 4 / 10 | 14 progressions now, **30** after C12 / 22 (with iii more) / 30 | chord pool = table |
| Blind (each rung) | 40 excerpts, ≥ 4 pieces | answer set = table |
| Interval quiz rung 1 (to build) | 2 answers × 12 start notes | rising only; tell ≤ chance + 5 points |
| Sing it back rung 1 (to build) | 12 pitches | wrong-side and unison answers are not hits (C8) |

---

## Notes for the coordinator

- Fact from STATUS (repo): "interval quiz and Sing it back have no rungs yet" is already logged; C9 adds the Level 1 content detail and the "stage" wording.
- Nothing in this lane came from user memory.
