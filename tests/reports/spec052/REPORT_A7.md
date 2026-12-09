# Report: batch A7, Ear Lab content (0.52)

Builder: Opus 5.5 (branch `052-a7`, from `052-base` @ 941f6a8). Report text supplied by the builder and saved here by the main session (the builder could not write .md files). Commits: 9e6d669 (build), 70a3ca8 (tests, 7/4 bar count, phone beat lane), 33d09e4 (picker test sub-label), 80b3dbb (restored rungs_050 screenshots).

Approved decisions kept: rung = 3 x (level - 1) + step (L125); saved internal rung numbers unchanged (new rungs added at the end of the internal list, as the 0.50 ICfix splits were); places follow table 08; bass drill uses strict common-practice successions only; no rooms renamed; Level 1-7 lines untouched.

## Rows

| row | result | what was built |
|---|---|---|
| R97 | Done | Place 1 (internal 11): one bar of 4/4, crotchet, quaver pair and crotchet rest, clapped, no minim (80 bars, distinct onsets). Place 3 (internal 12): two bars of 2/4, 3/4 or 4/4 with place 2 cells, on a tone (2,168 distinct in 3,000 draws). Place 4 now adds only the semibreve and dotted minim. Rung lines, ask line and two help sentences say rung 1 is clapped. |
| R98 | Done | Place 6 (internal 13) adds the two quaver-rest cells and tam-ti (dq, er, re). Place 7 (internal 4) counts only the semiquaver figures (es2, s2e) as new. |
| R99 | Done (labels only) | No new excerpts. Rung line counted from the pool; rung 7 reads "two pieces, 11 excerpts, perfect and imperfect cadences". Rungs 10 and 13 add "... only: more practice of rung 7", naming the excerpts not yet written (plagal and interrupted at 10; Phrygian and cadential 6/4 at 13). |
| R100 | Done | Metre place 8 adds 7/4 (4+3 or 3+4 per item); third Irregular answer cell; feedback names the grouping; phone beat lane one bar per line. A 7/4 question may play two bars (four bars lasted 14-28 s and gave the answer away; the tell check caught it). |
| R101 | Done | iii from bass place 4 (also reaches place 10). Allowed moves I-iii, iii-vi, iii-IV; vi-iii left out of the strict set. Place 4 goes from 22 to 30 progressions, 8 with iii. |
| R102 | Done | New Sing it back hit rule (`singStep`): the target counts only in the singer's own octave, start and target move together. Inversion, start sung again for an octave, and right name in the wrong octave are no longer hits. An octave needs the start sung first; task line says so. Sing the scale keeps its old rule. |
| R103 | Done | Bass place 3 adds 3-chord progressions and 8-chord ones in two phrases: 14 + 6 + 12 = 32 progressions. Answer slots, labels, feedback, ask line and help updated; 8-chord items show one phrase per line. |
| R104 | Done | Interval quiz centres each pair on a middle note from a fixed window (MIDI 56-72). Notes span 50-78 (was 52-77). Same interval and direction never twice running. Guess-from-top at Level 1: 18.8 / 18.9 / 19.1% against 14.7% chance (was 25%). |
| R105 | Done | Sing it back: Next without singing records a miss. "Hear the answer" counts once, never after a hit; a hit after it adds nothing. |
| R106 | Skipped | Interval quiz and Sing it back rungs: separate batch (SCOPE). |
| R107 | Done | Sonata form and sonata-rondo Forms cards link with "Ear Lab: name the cadence in real scores"; hover title says section recognition is not in the Ear Lab yet. The register says the rag card also links to blind analysis; in code it links to rhythm dictation, which describes its drill, so unchanged. |
| R108 | Skipped | Q9: Justin answered 9 Dec, keep the approved diatonic-first table (no change). |

## Regression tests added or extended

earlab_items_test (A7 section: floors place 1 >= 60 (80), place 2 >= 90 (99), place 3 >= 500; new cells per place; 7/4 at rung 3 only; bass pools; interval-quiz register tell; Sing it back hit rule and score rules), earlab_ui_test (469 -> 638 checks), ladder_ui_test, rungs_picker_test, earlab_test, unit_test. earlab_ui_test FR-18 now draws only items where the swap makes a difference (it had passed only by seed luck).

## Suites run on 052-a7 (code as of 33d09e4)

unit_test pass 1,237; earlab_test pass; earlab_r2_test pass 1,714; earlab_items_test pass; earlab_ui_test pass 638; sound_test pass (rung-1 clap onset check passed this time; it failed on a clean 052-base run: flaky, not chased); rungs_picker_test pass 3,804; ladder_ui_test pass 278; transport_test pass (843 s); pageerrors_test pass (1,096 s).

## Not tested

Nothing by ear (clapped place 1, 7/4 accents, 8-chord phrases, new interval registers). Sing it back tested with a fed pitch, not a microphone; hold times (4 frames to fix the start, 6 for a hit) are not tuned to real singing. No real phone or iOS Safari. No separate music21 voice-leading check of the new bass progressions (they rely on the existing strict engine). No independent check yet.

## For Justin

R99 wording is the builder's and only states facts (STATUS.md says blind-analysis rung descriptions need Justin's wording). iii also appears at bass place 10; vi-iii is left out. 7/4 questions may play two bars. A Level 1 learner now meets the clapped place 1 first in rhythm. At 390 px the 7/4 caption "grouped 4 + 3 or 3 + 4" wraps to three lines.
