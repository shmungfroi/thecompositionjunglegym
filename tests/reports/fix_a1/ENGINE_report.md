# Fix A1/A2: engine rows (audit 050)

**Branch:** `fix-a1-engine` (from `audit-050` @ 2b72228). **Model:** Opus 5.5 (`claude-opus-5-5`), engine builder (routing L129: engines, data logic and theory computation).
**Spec:** `tests/reports/audit_050/REGISTER_AUDIT_050.md` rows R1, R2, R3, R4, R9, R10, R11, R20 (A1) and R21–R25 (A2), approved in L138; Q1, Q10, Q11 rulings.
**Not touched:** Fable's rows (R5–R8, R17–R19, R26), the looper card/page markup and CSS, solfa rows R12–R16 (held), all UI naming (L139 is a later batch).

## Rows

| row | status | what changed (index.html unless named) | regression test |
|---|---|---|---|
| R1 | Done | The Gym loop no longer replays the list it started with. A new scheduler (`GYM`, `gymPlay`, `gymTick`) reads `P` at every beat, so a key change, a famous loop, Undo/Redo and any edit are heard from the next beat. | `transport_test` gym section R1: for key change, famous loop and Undo, every chord scheduled after the change has the displayed chord's pitch classes, and the tones started at that time match (18 chords). |
| R21 | Done | Look-ahead scheduler on the audio clock: one beat at a time, 0.12 s ahead, a 25 ms timer. `sched()` takes two new optional arguments (`from`, `to`) so one beat of a chord can be scheduled. Tempo, groove and metre are read at each beat. | R21: tempo 90→150 mid-pass: 0.4 s spacing within one bar and steady after; groove block→pulse: off-chord-start hits within one bar; metre 4/4→3/4: chords change every 3 beats from the next chord. |
| R22 | Done | The next pass starts exactly at the end of the last one, with no `stopAll` between passes, so the last chord rings over the seam. | R22: 10 passes at 200 bpm: every beat gap (all seams included) is 0.300 s ±5 ms; `stopAll` runs only once (the start); no note is cut short (< 0.25 s). |
| R23 | Done | `G.loop` is read at each pass end. | R23: Loop off while playing → stops at the end of the pass (4 chords scheduled, not 5); Loop on during a single pass → keeps going. |
| R24 | Done | While the Gym loop plays, `play()` sends the audition through its own gain node (`TOUT`), which `tone()`/`smpTone()` connect to; the master level is not touched. Outside the loop `play()` behaves as before. | R24: card tap and `inv` during the loop leave `MAST.gain` unchanged and the loop playing. |
| R25 | Done (Q11) | `visibilitychange` (hidden) and `pagehide`: `bgHide()` stops all sound unless the Gym loop is playing; then the loop keeps going and its scheduler at once looks `GYMLA.hid` = 3 s ahead (hidden pages get timers about once a second). | R25: hidden and pagehide with the loop on → still playing, scheduled ≥ 2.5 s ahead; Library ▶ Hear it and the Oracle hand → silence when hidden. |
| R2 | Done | `stopAll()` redraws every `[data-c1d]` button to "▶ Drone on" whenever it runs (Esc, Space, top-bar Stop, room change all come through it). | R2: for Esc, Space, top-bar Stop and room change: buttons read "▶ Drone on", one press starts the drone with sound. |
| R3 | Done (Q1) | `S.level` defaults to 1 (was 5). A stored level is still used. | `unit_test`: fresh profile → `S.level` 1, nothing else stored. |
| R4 | Done | After `lvLoad()`, at Levels 1–2 the default chord (Bm7, never saved) becomes C major. Library and Voicing both read `S`. | `unit_test`: fresh profile → Library symbol, crumb and Voicing all "C"; stored Level 2 → C; stored Levels 3 and 5 → Bm7 as before. |
| R9 | Done | Ear Lab rhythm internal rung 1 (place 2) plays on a tone (`it.clap=false`), as table 08 says. `ladRhyMark`: on a clapped rung, an answer with the same onsets is right ("same sound when clapped"). Three help sentences that said rung 1 is clapped now say the rhythm plays on one note (`earRhyAsk`, `EARHOW.rhy`, the rhythm notation help). | `earlab_items_test` section A1: a place 2 item schedules tones and no claps; on a clapped rung `q q h` answered `q q q (rest)` is right, on a tone it is wrong, `q q q q` stays wrong; every clapped rung has no two items with the same onsets (vacuous today: no rung is clapped; it bites when place 1 is built). `unit_test` help-text check updated. |
| R10 | Done (repeats played) | New `scores/src/playorder.py` reads each Humdrum source's own expansion list (`*>[I,A,A1,A,A2,…]`) and section labels and writes `"order"` (spans of the events time line in playing order) into `scores/meta.json`. New `anSeq()`; `anPlay()` plays and highlights bars in that order. A note at the end of a span that jumps elsewhere is cut at the span's end. Eight scores play their written repeats (the rags, K. 545, K. 331 theme and Var. III, and the three chorales); the Chopin preludes have none. No "Repeats are not played" note is needed. | `score_ids_test` section order: meta.json's order equals what `playorder.py` builds; repeats are played; no first-ending bar is followed straight by its second-ending bar (8 first endings, 8 scores). Fails on the old meta.json (checked). `analysis_engrave_test` I and `sound_test` Analysis now time the notes in playing order. |
| R11 | Done (Q10) | Blind items whose last two chords are a dominant-type V of V then V (`earVofV`) carry `alt:['perfect']` and the key of V (`vkey`). `earJudge` accepts both; both options show a tick; the head reads "Imperfect cadence (home key) · Perfect cadence (new key)"; the feedback gives both readings, Australian terms first ("imperfect cadence in the home key … perfect cadence in the new key: F♯ is the dominant of B …"). Exactly the four items: O Haupt bar 10, Jesu bars 4 and 11, Chopin 20 bar 4. | `earlab_items_test` A1: those four accept imperfect and perfect, feedback has both readings in that order and names the new key; no other item accepts two; section B updated so the new key is required, not refused, for these four. |
| R20 | Done (test only) | No wording change (L133). | `unit_test` R20: every phrase of each level line against level-tagged items (chord types, the Chord Library picker, scales, cadences, forms, voicings, intervals, every climb example list, Ear Lab rungs). Words with no item at or below their level (the test's KNOWN list): **4: modulation**, 6: 11ths, 6: 13ths, 6: augmented 6ths (not in the Chord Library picker), 6: melodic-minor colours, 7: altered dominants, 7: slash chords. |

## Tests run

All on **3fb3ce9** (code identical to the final commit; the commit after it adds only this report), one browser at a time:

| suite | result |
|---|---|
| transport_test | pass: 201/201 trials silent, nav 6/6, Ear Lab 42 items / 112 state checks / 256 stop events, gym engine 0 fails (R1 18 chords, R21 15 beats, R22 10 seams, R23 2, R24 3, R25 4, R2 4) (full run on ddc40cb; gym section re-run on 3fb3ce9 after adding the groove and metre checks) |
| unit_test | pass, 1237 checks, 0 failures |
| earlab_items_test | pass, 0 failures (A1: 5,700 rhythm items, 30 blind items) (ddc40cb; no Ear Lab change since) |
| earlab_test | pass, 0 failures |
| earlab_r2_test | pass, 1714 checks, 0 failed |
| earlab_ui_test | pass, 469 checks, 0 failed |
| analysis_engrave_test | pass, 0 failures, 10,890 notes timed in playing order (ddc40cb; no Analysis change since) |
| score_ids_test | pass: 1836 note ids, 31 anchors, 8 scores with a play order, 8 first endings (ddc40cb) |
| sound_test | pass, 0 failures (32,670 Analysis notes timed at 3 speeds) |
| pageerrors_test | pass: 357 views, 10,142 clicks, 0 errors; P2-5 881 clicks (took about 25 min under load; a first run cut off at my own 20-min limit) |
| layout_test | pass: 332 views, 0 findings |

Baseline check: the new gym section run against the unfixed app (audit-050 index.html) fails R1, R21–R25 and R2 (three of the four stop routes); the new order check fails on the old meta.json.

## Gaps and honest notes

- **R25 on real devices: not testable here.** Headless Chrome never really hides a page; the test fakes `document.hidden` and fires the events. Background timer throttling, a locked phone and Bluetooth were not tried. Chrome does not apply its heaviest throttling to a tab that is playing sound, and the 3 s window covers the ordinary one-second throttle. iOS Safari may suspend the audio itself when the phone locks; page code cannot prevent that, so on an iPhone the loop may still stop on lock. Needs Justin's phone.
- After the page comes back into view, up to 3 s of loop already scheduled plays out before an edit is heard (once).
- With Loop off, the end of the last pass still stops with the 40 ms fade at the end of the last chord's beats, as before (R22 is about the seam; the natural end was not in the row).
- R10 also changes the chorales: their first section (Stollen) now plays twice, as written. Blind analysis and listening excerpts still use the score time line and are unchanged.
- R11: K. 331 Var. III bar 12 (vii°7/V – V) also ends on V after a chord of V, but it is a leading-note chord, not a V of V, and the register names four items; it still accepts only "Imperfect". Question for Justin if he wants it in too. The score labels (R110, A8) are not in this batch.
- R9: no Ear Lab rung is clapped now, so the clap-identical marking and the "no two clapped items with the same onsets" check only protect a future place 1 (C2, A7). The old 0.48 desk path (`earSchedRhy`, rung 1 clapped) is untouched; ladder items do not use it.
- R20 found one gap not in STATUS: **Level 4 says "modes and modulation", but the first item about modulation is the Ear Lab melody rung at place 13 (Level 5).** "Quartal" is not flagged at Level 7, because climb 12 has quartal shapes at Level 7 (the Library and the Gym still have none).
- R3: the test checks `S.level` and storage; every view renders from `S.level`, so it was not checked screen by screen.
- R4: the condition is "the default chord" because the chord is never saved (B17). If A5/A6 adds chord saving, change the condition to "nothing saved".

## For the merge with the UI branch

Code changed in the looper and shared audio (index.html):
- `sched()`: two new optional arguments `from`, `to`; the block-groove hit only when `from===0`. Every old caller behaves as before.
- New, inserted just before `setPlayBtns()`: `GYM`, `GYMLA`, `gymPlay(once)`, `gymTick()`.
- `$('gPlay').onclick` and `$('gRot').onclick`: call `gymPlay(false)` / `gymPlay(true)` instead of `playList(P,'gym',…)`. **Any new Play control for the Gym (for example a sticky transport, R7) must call `gymPlay(false)` and stop with `stopAll()`.** `playList` is unchanged and still serves the Oracle and the climbs.
- `play()` rewritten, with `let TOUT` before it; `tone()` and `smpTone()` connect to `TOUT||MAST` (three places).
- `stopAll()`: two lines added after the drone reset (redraws `[data-c1d]`).
- `bgHide()` and its two listeners, inserted before the comment "remember the level between visits".
- `let S=` default level 1; one line after `lvLoad();` (R4).
- Not touched: `renderGym()`, the Gym markup, the card tools and their click handler, the famous-loop chips.
- Ear Lab: `ladGenRhy` (clap), `ladRhyMark`, `earRhyAsk`, `EARHOW.rhy`, the rhythm notation help sentence; `earLoadBlind`, new `earVofV`/`earFifthUp`, `earJudge`, `earBlindTxt`, `earOptCls`, `earBadge`, `earTeachCad` (blind head).
- Analysis: new `anSeq()`, `anPlay()`; `scores/meta.json` gains `"order"`; new `scores/src/playorder.py` (re-run it if meta.json is rebuilt by `engrave.py`).
- Tests changed: `transport_test.py` (new `gym_engine` section, `GYM_ONLY=1` runs it alone), `unit_test.py`, `earlab_items_test.py`, `score_ids_test.py`, `analysis_engrave_test.py`, `sound_test.py`. `tests/run_all` is unchanged (no new suite).
- Copy touched because the sound changed (R9) or the answer changed (R11): three rhythm help sentences and the blind-analysis feedback and head. Fable may want to check the wording.
