# Status: The Jungle Gym (formerly Composition Jungle Gym / The Composition Lab)

Register row: **P10** in the Master Project Register (Ear Lab: P11). Lead: Claude.
This file is the app's status record (Decision D008). Update it at the end of every working session.

Last updated: 2026-12-09 (0.52 built on branch `052-merge`, unpublished, paused: L141-L142)

## Where it is

- **PAUSED 9 Dec (Justin chose to finish the Shmung Machine before his next reset).** Resume from branch `052-merge` @ b3a7e24 (A5 + A7 + A8 merged, check fixes applied, footer 0.52). Live is still 0.51. To resume: (1) run `tests/run_all` once on b3a7e24 (about an hour; the slow suites are pageerrors_test ~20 min and transport_test ~14 min); level_mark_test "S2 focus after tab 2" is intermittent and predates 0.52; sound_test rung-1 clap onset is flaky and predates it; (2) Justin rules on the calls below; (3) have the checker confirm only the fixes; (4) merge to `main` and publish on his word. Reports: `tests/reports/spec052/` (REPORT_A5, A7, A8; the independent check's report was in /tmp and is not saved: its findings are in L142).
- **Calls waiting for Justin:** R64 climb 13 range now Levels 4-7 (was 2-7); R45 Thunderstruck relabelled "Australian pick"; R44 Let It Happen note "No content concerns." (lyric not checked); R42 which song notes became teacher-only; O Haupt bar 9 labelled V6/V (an earlier check preferred II6); R99 rung wording is the builder's; iii also at bass place 10; 7/4 questions may play two bars; R63 only partly done (needs the re-tag tables); R75 left `earGenMel`, `LADSTG`, `earBands` in place.
- **Next after that:** A6 (all questions now answered except Q13, Q15), then A3/A4 when he asks, then the looper's dominant extensions (size first).

- **Live:** 0.51 on GitHub Pages (published 2026-12-07, L140; was 0.50), https://shmungfroi.github.io/thecompositionjunglegym/ (footer "0.50"). Justin viewed the app on 2026-12-06 and used the Gym loop.
- **`main`:** `9a1892a` (0.50 release, published 2026-11-26). `050-levels` = `main`.
- **Other branches:** many 048/049 working branches remain from earlier builds; all their work is merged into `main` or superseded. None is waiting to merge.
- **Tests:** `tests/run_all`, 22 suites. Last full gate: 21/22 on `6746617`, the one layout failure fixed in `7d5431c` and re-run clean.

## Records in this repo

- `docs/DECISION_LOG_050.md`: decision log L112–L135 (0.50 onward). Append new decisions here.
- `docs/CORRECTION_REGISTER_0.50.md`: the 0.50 correction register (Batch 0 done; Batches 1–4 to come).
- Earlier decisions L01–L111 and the charter are still in the Claude project "the jungle gym" (`claude/cjg/CJG_DECISION_LOG.md`, `CJG_CHARTER.md`). They move here at the next docs pass; until then, read both.

## Next, in order

0. **Audit done (7 Dec, L137).** Register on branch `audit-050`. Approved: A1 (minus solfa R12–R16), A2, A5, A6, A7, A8. Held: A3, A4 (Justin wants more detail). Then the looper's dominant extensions (sizing first). Naming per L139. Remaining questions: register Q4–Q9, Q12, Q13, Q15–Q20.
1. ~~**Full detail audit**~~ (done) (decided L127): one Play/Stop toggle everywhere; Ear Lab depth per rung; Analysis deepened and added to; content accuracy; design and first use. Framework: `CJG_Full_Audit_and_Guide_Framework.md`. Ends with the user guide (in-app walkthrough + Word; student and teacher layers).
2. **Batch 1:** Levels 1–2 content (correction register 0.50).
3. **Batches 2–4:** Levels 3–4, 5–6, 7.

## Known gaps

- **Advanced chord types are not built (found again 2026-12-07).** The app has 23 chord types, topping out at 9ths, 7sus4 and the augmented 6ths. Missing: 11ths and 13ths, the altered dominants (7♭9, 7♯9, 7♯11, 7♭13, 7♭5, 7♯5, 7alt), 9sus4, 13sus4, maj7♯11, m(maj7), 6/9, add11, quartal and slash chords. They are scheduled in Batch 3 (Levels 5–6) and Batch 4 (Level 7). Meanwhile the level list promises "11ths, 13ths" at Level 6 and "altered dominants, quartal and slash chords" at Level 7, so the Chord Library and the Gym stop at 9ths at every level. Justin first flagged dominant alterations on 2026-11-22.
- **Level lines that promise more than is built** (data test in `unit_test`, audit R20): Level 4 "modulation" (first item is at Level 5); Level 6 "11ths", "13ths", "augmented 6ths" (in the data but not pickable in the Chord Lab at Level 6), "melodic-minor colours"; Level 7 "altered dominants", "slash chords". Wording kept (L133); built in Batches 3–4.
- K. 331 Var. III bar 12 (vii°7/V – V): accept both answers in blind analysis (Justin, L140); not built yet.
- Integrate the Voice Lab wing (P14) on current `main`, with a new version number.
- Seed Bank (Chord Library) layout could be more intuitive (`CJG_Future_Flags.md`).
- Climb 1 pentatonic drone (replaces the Ionian/Aeolian stand-in at Levels 1–2).
- Rung descriptions for cadences, bass and blind analysis need Justin's wording.
- Flaky check: sound_test rhythm rung 1 clap onset count under load.
- Logged, not fixed: climb 12 Chromatic mediants / Static harmony tabs from Level 5; bass-and-numerals listening keys; dead code (`earGenMel`, `LADSTG`, `earBands`); coach rule levels table 9 does not name; Keys & Scales picker half-empty card; interval quiz and Sing it back have no rungs yet.
- Charter Part B still says "RBSC Stages 4–6": update to levels at the docs step.
- Later: Forms and Analysis growth, intercultural wing, Jazz Lab content (waiting on Justin's material), avatar-lessons idea (reminder only).

## Independent checks

All checks so far were by separate Claude agents (Fable or Opus) that did not build the work. No ChatGPT check yet. Relay R010 asks ChatGPT for an independent check of musical accuracy before Batch 1.
