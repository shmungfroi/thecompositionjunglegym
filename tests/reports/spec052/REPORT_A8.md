# Report: batch A8, Analysis accuracy (0.52)

**Branch:** `052-a8` (from `052-base` @ 941f6a8). **Builder:** Opus 5.5 (`claude-opus-5-5`). **Spec:** `SCOPE.md` (A8), `REGISTER_AUDIT_050.md` rows R109–R118, evidence `../audit_050/LANE_D.md` (D6, D7, D8, D12, D17–D19), L138 (Q10 option A), L140 (K. 331 Var. III bar 12).
**Commits:** e9e213f (build), 4af4759 (piano credits, see R116), 647f85e (content_lint checks), then this report.

## Rows

| row | status | what changed | checked against | regression test |
|---|---|---|---|---|
| R109 | Done | Six labels hand-corrected in `scores/meta.json` through `tests/numeral_reread.py` (new `hand`/`gen` decision keys: a hand label is kept only while the notes still give the generator's reading; each decision carries its reason). (1) O Haupt bar 9 b2 `II6` → **V6/V**; (2) Jesu bar 9 b3 `VII+6` → **V(6)/v**; (3) O Haupt bar 7 b2 `iiø42/ii` → **vii°7/ii** (moved to the bass D♯, note-L70F1); (4) O Haupt bar 10 b1 `V65/ii` → **V65/V/V**; (5) BWV 269 bar 3 b2 `IV42` → **IV** (not drawn twice: the row never repeats an unchanged chord); (6) O Haupt bar 5 b4 `vii°6` → **V43** (moved to the tenor A, note-L59F2), so the chord row and the cadence table agree. The "computed" warning is kept for the chorales, now with "(a few labels corrected by hand)". The numeral key explains the new "(6)". | Humdrum sources `chor080.krn`, `chor138.krn`, `chor001.krn` slice by slice, with music21 (the re-read script checks its slices against music21's chordify on every run): (1) G♯–B–E–E after V and V⁶₅/V; (2) F♯–A♯–F♯–D, soprano D steps up from C♯ and leaps to B, resolving to v⁶ (D–B–F♯–B); (3) bass quavers G–F♯–E–D♯ under F♯–A–C, so the E is an accented passing note and the beat is D♯–F♯–A–C going to E minor; (4) D♯–F♯–A–B → E major (V/V) → A; (5) bass C–B–A–G quaver walk under C–E–G; (6) E–G–G–C♯, then tenor A: E–A–G–C♯. | `score_ids_test` a8 (fixture `tests/fixtures/a8_analysis.json`: the six labels, old ones gone, row and table agree at O Haupt bar 5); `numeral_reread.py` (0 differences now; 6 on the old meta.json); `analysis_engrave_test` J (corrected numerals drawn, old ones not). |
| R110 | Done (Q10 A) | Every cadence ending on V after a chord of V carries both readings, imperfect in the home key first: O Haupt bar 10, Jesu bars 4 and 11, Chopin 20 bar 4 (e.g. "Imperfect cadence in E minor (ends on V), reached through its own dominant; heard alone, a perfect cadence in B major") and K. 331 Var. III bar 12 ("…reached through its own leading-note chord; heard alone, it closes like a perfect cadence in E major"). The score tag still reads "Imperfect cadence". | Each piece's key and its V; the X/V chords as already labelled (chorales verified by `numeral_reread.py`; K. 331 bar 12 by music21: D♯–A–B–C–D → E–G♯–B). | `score_ids_test` a8: any cadence whose last two chords are V-of-V or vii-of-V then V must start "Imperfect cadence in {home}" and say "heard alone … perfect cadence in {key of V}"; the set found must equal the fixture's five. |
| L140 | Done | K. 331 Var. III bar 12 (vii°7/V – V) accepts both answers in blind analysis, like the four V-of-V items. New `earLtOfV()`; the item gets `alt:['perfect']`, `vkey` (E) and `via:'lt'`. Feedback names the chord as "its own leading-note chord … the leading-note chord of E, standing in for the dominant of E" and says it "close[s] like a perfect cadence in the new key" (vii°7–I is not V–I, so it is not called a perfect cadence outright). Head as for the other four. | music21 chordify of `sonata11-1d.krn` bars 11–12. | `earlab_items_test` A1: exactly five items accept both; the leading-note item names its chord as a leading-note chord and never "its own dominant"; V-of-V items never say "leading-note". B: the new key is named as V's key. |
| R111 | Done | K. 545: **T 5–12** "modulates; ends in bar 12 on V of the new key, with a pause (the medial caesura)" and a tan **Lead-in, bar 13** "one bar of the left-hand accompaniment alone, leading into the second subject". The recapitulation had the same shape, so it now reads **T 46–57** ("…ends in bar 57 with the same pause") and **Lead-in, bar 58** (beyond the row's wording; done for consistency). | music21 chordify of `sonata15-1.krn` bars 11–14 and 57–59: bars 12 and 57 end with three crotchets on G and rests; bar 13 is the left hand alone (C♯–D, C–D), bar 58 the same a 4th up (F♯–G, F–G); S starts at 14 and 59. | `score_ids_test` a8 (sections in the fixture; "bar 13 is the pause" gone); `content_lint` analysis_text. |
| R112 | Done | K. 331 theme: bar 8 **ii6 – I64 – V7 – I**, bar 18 **IV – I64 – V7 – I**, both "Perfect cadence (cadential 6/4 – V7 – I)"; Var. III bars 8 and 18 **iv6 – i64 – V – i**. Section notes rewritten to match (Var. III's bar 8 note points to the theme's). New `see` field: each score shows a button ("Compare with Variation III: the same plan in A minor →" / "Compare with the theme it varies →") that opens the other. | music21: theme bar 7 last quaver D–F♯–B–D (ii⁶), bar 8 A–C♯–E over E (I⁶₄), E–D–G♯–B (V⁷), A; bar 17 last quaver D–F♯–A (G♯ passing) = IV. Var. III bar 7 last F–D–F (iv⁶), bar 8 i⁶₄, V (E–B–G♯, F♯ passing, no 7th), i; bars 17–18 the same. | `score_ids_test` a8 (k331_close, the `see` link both ways); `analysis_engrave_test` J (link buttons). |
| R115 | Done | O Haupt phrase 3 (V⁴₃–I with a neighbour 6/4) carries `"tag": "Weak close (see table)"`; new `anCadTagOf()` draws a cadence's own tag where it has one. | Every chorale fermata is now tagged. | `analysis_engrave_test` F: every chorale fermata tagged; a tag is a two-word NSW name or the cadence's own tag; G (no overlaps) passes at all 7 widths. |
| R116 | Done | (1) The section table writes a one-bar section as "13" (was "13–13"; the index and pinned bar already said "bar 13"). (2) The Entertainer credit now "Form layer: Composition Jungle Gym (CC BY-NC-SA 4.0)", as K. 545 and Maple Leaf. (3) The info note says "computed by the app" only under scores with computed labels (the three chorales); the piano pieces read "The cadence labels were written by hand from the score: check them against your own ears and eyes." **Also changed, beyond the three strings:** the credits of K. 331 theme, K. 331 Var. III, Chopin 7 and Chopin 20 said "Analysis layer: …, computed by the app", which contradicted (3) on the same screen; "computed by the app" is removed from those four (chorale credits keep it). SVG credits re-embedded with `scores/src/credit.py` (only those piano SVGs changed). | `meta.json`: the piano pieces have no `labels`; their cadences and sections are hand-entered. | `content_lint` analysis_text; `score_ids_test` a8 (credits, Entertainer SVGs); `analysis_engrave_test` J (no "13–13"; "computed" only where labels are computed). |
| R118 | Done (test); STATUS/register closure left to the main session | `sound_test` already timed every note of every Analysis score at three speeds (R13). Added an explicit D12 check: BWV 269 plays as many different lengths as it has written (8 / 8). | Playback events against `anSeq` written lengths. | `sound_test` section 7. STATUS.md and the register not edited (instruction). |
| R113 | Skipped | SCOPE: already logged (R-10), Batch 1. | – | – |
| R114 | Skipped | SCOPE: Batch 1. | – | – |
| R117 | Skipped | SCOPE: edition not checked. | – | – |

## Suites run

| suite | commit | result |
|---|---|---|
| content_lint | 647f85e | pass |
| score_ids_test (new a8 section, 21 checks; 29 a8 failures on the old meta.json, checked) | 647f85e | pass, 0 failures |
| tests/numeral_reread.py (not a run_all suite) | 647f85e | 135 labels, 18 cadences, 0 differences |
| unit_test | e9e213f (index.html unchanged since) | pass, 1237 checks, 0 failures |
| analysis_engrave_test (new J) | 4af4759 (code identical to 647f85e) | pass, 70 views, 0 failures (first run on e9e213f: 4 J failures on the piano credits, fixed in 4af4759) |
| earlab_items_test | 4af4759 | pass, 0 failures (first attempt ended "Target crashed" under load from parallel builders; clean re-run) |
| earlab_test | 4af4759 | pass, 0 failures |
| score_measure_test | 4af4759 | pass, 282 scores, 0 findings |
| level_mark_test | 4af4759 | pass, 590 checks, 0 failed |
| layout_test | 4af4759 | pass, 332 views, 0 findings |
| sound_test | 4af4759 | pass, 0 failures (BWV 269 lengths 8 / 8; the rung-1 clap check passed this time) |
| pageerrors_test | 647f85e | pass, 357 views, 10,023 clicks, 0 errors |

earlab_test and earlab_items_test are not in the brief's list; they were run because the blind-analysis change (L140) and the cadence texts touch them. Not run: the other run_all suites (transport, earlab_r2, earlab_ui, ladder_ui, rungs_picker, ordering, chordshape, spelling, terms, counterpoint, fix_a1_ui, cvd_sim).

## Not checked, and points for Justin

- By ear, real phones, iOS Safari. Labels were checked against the encoded sources (Humdrum, music21), not printed editions.
- R109 (1) **V6/V**: an earlier independent check (IC_R8_R9_R17, O Haupt 9.2) argued for `II6` because the chord moves on to I⁶, not to V. The approved register says V6/V, so it is built that way. Both are defensible (E major over G♯, an irregular resolution).
- R109 (2) **V(6)/v** and (3) **vii°7/ii**: the register named these labels as wrong without giving replacements; the readings are from Lane D's text and the voice-leading above. "(6)" is a new figure in the app, explained in the numeral key.
- R112: Lane D wrote ii⁶ for the theme's bar 18 too; the notes give IV there (D–F♯–A), so bar 18 reads IV – I⁶₄ – V⁷ – I.
- No independent check of this batch yet.

## For the main session

- STATUS.md: R118 closes the "playback ignores note lengths" item; the known gap "K. 331 Var. III bar 12 … not built yet" is built here.
- The Chopin 20 section A note still says "ending on V (an imperfect cadence)"; the cadence table now gives both readings. Not in a row; left.
