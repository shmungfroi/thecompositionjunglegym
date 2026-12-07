# Status: The Jungle Gym (formerly Composition Jungle Gym / The Composition Lab)

Register row: **P10** in the Master Project Register (Ear Lab: P11). Lead: Claude.
This file is the app's status record (Decision D008). Update it at the end of every working session.

Last updated: 2026-12-07 (audit approvals and naming: L137–L139)

## Where it is

- **Live:** 0.50 on GitHub Pages, https://shmungfroi.github.io/thecompositionjunglegym/ (footer "0.50"). Justin viewed the app on 2026-12-06 and used the Gym loop.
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
- Question for Justin: K. 331 Var. III bar 12 (vii°7/V – V) still accepts only "Imperfect" in blind analysis; include it with the four V-of-V items (L138 Q10)?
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
