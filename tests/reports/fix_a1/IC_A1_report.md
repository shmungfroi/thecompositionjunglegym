# Independent check: fix batches A1 and A2 (audit 050)

**Checker model:** Opus 5.5 (`claude-opus-5-5`). I did not build any of this work.
**Checked:** branch `fix-a1` @ 6baade0 (merge of `fix-a1-engine` and `fix-a1-ui` on `audit-050`), against `main` @ 70e5f61 (0.50) where useful.
**Spec used:** `tests/reports/audit_050/REGISTER_AUDIT_050.md` rows R1–R11, R17–R26 (R12–R16 held), decisions L137–L139 (Q1, Q10, Q11), evidence in LANE_B–F. I read the builders' reports only after forming my own view.
**Method:** Playwright through `tests/harness/cjg.py`, offline, one browser at a time, at 390×844 (touch) and 1440×900. My scripts are in `/tmp/ic/` (not in the repo). No app file was edited and nothing was committed.

## Verdict: CHANGES NEEDED

The app's behaviour passes on every row I could test, including the looper end to end at both widths. Two things block a clean pass. First, the merged `transport_test.py` crashes in its looper section, so the regression gate for R1, R2 and R21–R25 does not run. Second, R20's Known gaps entry was not written. Both fixes are small.

## Row by row

| Row | Result | Evidence (fix-a1 @ 6baade0) |
|---|---|---|
| R1 | PASS | Loop running (real tap on the dock's Play). I then changed the key with the real key menu, tapped famous loop 0 and pressed Undo. After each change, every chord scheduled matched a chord on screen (pitch classes compared with `voiceProg(P)`). This held at 390 and 1440. Card edits during the loop were heard from the next beat too. |
| R2 | PASS | Climb 1, drone on, then Esc, Space or the red Stop: each time the button reads "▶ Drone on", `C1.droneOn` is false, and one press starts the drone ("■ Stop the drone"). Checked at both widths. |
| R3 | PASS | With fresh storage, `S.level` is 1 and the level button shows "1 First steps". Nothing is written to storage until a level is chosen. |
| R4 | PASS | Fresh profile at Level 1: Library and Voicing both open on C (`S.root` C, `S.q` ''). |
| R5 | PASS | Level 1, Analysis: "Scores start at Level 3. Everything is open below, under Ahead of you." Climb 2 shows one note: "This climb starts at Level 3. …" Neither page says "you have met". |
| R6 | PASS | The cards have no buttons inside them. Selecting a card shows Shorter, Longer, Invert, Copy, ← Move left, Move right →, Remove (and "See it in the Chord Library"), all 44 px. The only ▶ in the looper is on Play. On a phone the actions wrap to two rows, since seven 44 px buttons cannot fit across 390 px. Each action worked by real tap while the loop played, and the loop kept going. |
| R7 | PASS | At 390×844 with four chords: loop cards at about 280–375 px, the seven chords of the key at about 467–520 px, and the dock (Play, tempo, Loop) at 733–777 px above the tab bar. They all stay on the first screen with a chord selected. Resizing phone → desktop → phone moves Play back into the room and then back into the dock. |
| R8 | PASS | Climb 9 key reads "T tonic / PD pre-dominant / D dominant / MD modal dominant / C colour", each item spaced, with a 20 px gap between items. `fix_a1_ui_test` R8 3/3. |
| R9 | PASS | 300 generated items from internal rung 1 (place 2): none clapped. Playing one called `elRhyNote` 3 times and `elClap` 0 times. No rung from 1 to 10 claps now. The marking fallback for clapped rungs is present, but no rung uses it today. |
| R10 | PASS | I rebuilt the playing order from `meta.json` and the Humdrum labels. In none of the 8 first endings (Maple Leaf, Entertainer) is a first-ending bar followed straight by its second-ending bar. All 8 scores with repeats play them (K. 545 A A B B, K. 331 theme and Var. III, the rags in full). The chorales' first section plays twice. This matches the score: chor001, chor080 and chor138 each have a `:|!` repeat barline at the end of section A, and their expansion list is `[A,A,B]`. In the page, `anSeq` gives the same bar counts (for example chorale 31 bars = 23 + 8). The Chopin preludes have no repeats and play straight through. `playorder.py --check` is clean. |
| R11 | PASS | Exactly 4 of the 30 blind items carry `alt:['perfect']`: Befiehl/O Haupt bar 10 (V/V – V, D major → A), Jesu bar 4 (V65/V – V, E minor → B), Jesu bar 11 (V(7)/V – V → B), Chopin 20 bar 4 (V7/V (♭5) – V, C minor → G). Imperfect and perfect are both marked correct; plagal and interrupted are wrong. The heading reads "Imperfect cadence (home key) · Perfect cadence (new key)", so the Australian terms come first. See Should S3 for a wording point. |
| R17 | PASS | "Challenge 2: in the Voicing Lab, load your Gym progression…". No "Level n" is used as a place. See Should S4. |
| R18 | PASS | "…in the Keys & Scales Lab." See Should S4. |
| R19 | PASS | The table reads "imperfect cadence (or perfect, less final), then perfect cadence". HC and PAC remain only as internal slot keys and are not shown on screen (`fix_a1_ui_test` R19 3/3). |
| R20 | PARTIAL | The data test was added to `unit_test`. Its KNOWN list names augmented 6ths and melodic-minor colours at Level 6, and also "4: modulation". But the row's action, "Add (a) and (b) to the Known gaps list", was not done: the Known gaps section of `STATUS.md` does not mention (a) augmented 6ths that cannot be picked at Level 6 or (b) melodic-minor colours. The new Level 4 "modulation" gap is not listed either. |
| R21 | PASS | Tempo slider moved from 120 to 160 mid-pass in the dock: the very next beats are 0.375 s apart. Metre change to 3/4, groove change to backbeat and mode change to minor all kept the loop going, with no errors. |
| R22 | PASS | 10 passes at 120 bpm: every scheduled beat gap, seams included, is 0.500 s (0.0 ms deviation). `stopAll` was never called between passes. The smallest look-ahead was 80 ms, and no beat was scheduled in the past. |
| R23 | PASS | Loop off during a pass: playback stops at the end of that pass and the button returns to "▶ Play". Play with Loop off, then Loop on during the pass: the loop keeps going. Checked at both widths with real taps on the dock buttons. |
| R24 | PASS | Tapping a card, Invert and a palette chord during the loop left `MAST.gain` at 0.42 and the loop playing. The auditions went through their own gain node (`TOUT`). |
| R25 (Q11) | PASS (simulated) | Hidden (faked `document.hidden` plus `visibilitychange`): the loop keeps playing and is scheduled 3.0 s ahead. `pagehide` also keeps it going. A non-looper sound stops when hidden. Esc, Space, the dock Stop and a tab change to another room all stop the loop. The dock is not shown outside the looper. |
| R26 | PASS | All 16 famous-loop `title` attributes equal their full text. |

There were no page errors and no console errors in any of my runs: looper at 390 and 1440, edge cases, Ear Lab, Analysis, climbs 1, 2 and 9. `tests/fix_a1_ui_test.py`: 75/75 pass.

## Musts

1. **`tests/transport_test.py` crashes in the merged looper section.** Line 330 clicks `#prog [data-pi="1"] [data-pa="inv"]`. The UI branch removed that button, so the action now lives in `#ptools`. `GYM_ONLY=1 python3 tests/transport_test.py .` raises `TypeError: Cannot read properties of null (reading 'click')` after 52 s. As a result the regression tests for R1, R2 and R21–R25 do not run on fix-a1, and the suite fails in `run_all`. Fix: `#ptools [data-pa="inv"]`. Line 328 already selects card 1. I ran that one-line change in a temporary copy outside the repo and the looper section gave 0 fails (R1 18 chords, R21 15 beats, R22 10 seams, R23 2, R24 3, R25 4, R2 4).
2. **R20 not closed.** Add (a) "augmented 6ths are in the data at Level 6 but cannot be picked in the Chord Library" and (b) "melodic-minor colours are not built" to the Known gaps section of `STATUS.md`. Also add the gap the builder found: Level 4 promises modulation, but the first item about it is at Level 5. This is a documentation change only.

## Shoulds

1. **`earJudge` lost its guard (index.html line 8900, from e73af1a).** The R11 line ends with `// audit R11` and then runs straight into the old code, so `if(!q||q.d!=='cad'||q.l!==3)return'wrong';` is now part of the comment. Effect: the "Nearly" rule (Phrygian → imperfect, cadential 6/4 → perfect) is no longer limited to cadence rung 3. I found no effect a student can see today: the blind pool holds only perfect and imperfect, and cadence rungs 1, 2 and 4 never have Phrygian or cadential 6/4 answers. But a probe with a Phrygian item at rung 1 or 2 returns "nearly". Fix: put a line break after the comment.
2. **The floating red Stop on phones partly covers looper controls while sound plays.** It sits at right 14 px, about 130 px above the bottom. When the page is scrolled, it covers up to about 70% of a chord-of-the-key or colour-chord button (at Level 5 with sevenths: ♭VII and V7/vi), and part of "Add", Export MIDI and some famous-loop chips. Nothing is fully blocked: every control still has tappable area and the page scrolls. On the opening screen it sits over empty space (the 8th palette slot) or the cadence note. Still, a tap aimed at a chord can hit Stop and end the loop, and while the loop plays there are two Stop buttons on screen (the dock's and the red one). Suggestion: in the looper on phones, hide `#tStop` while the loop is the only sound, since the dock's ■ Stop does that job; or dock the red Stop into the Play bar.
3. **R11 feedback repeats itself:** "In the home key (D major) it is an imperfect cadence in the home key: …". Drop the second "in the home key".
4. **R17 and R18 use the new L139 names before the rename.** The app still calls those rooms "Voices" and "Keys" (tab bar, room headings), so a student is sent to a "Voicing Lab" and a "Keys & Scales Lab" that no label shows yet. Either keep these two sentences in step with the rename batch, or use the current room names until it lands.
5. The phone layout puts the selected-chord actions in two rows, where the row text says one. This is physically required at 390 px, but Justin should know.

## What I could not check

- Real phones, iOS Safari, a locked phone and genuine background throttling. R25 was simulated by faking `document.hidden`. iOS may suspend the audio on lock whatever the page does.
- Listening by ear. Timing and pitch were checked from the scheduled audio events, not from recorded sound.
- A real touch-drag of the tempo slider. I set its value and fired `input`, which is the same handler.
- The full suite. As agreed, I did not run `run_all`. The coordinator runs it, and it will hit Must 1.
- The R11 score labels (A8) and the K. 331 Var. III vii°7/V item the engine builder raised. Neither is in this batch.
