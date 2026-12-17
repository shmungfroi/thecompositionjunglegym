# Status: The Jungle Gym (formerly Composition Jungle Gym / The Composition Lab)

Register row: **P10** in the Master Project Register (Ear Lab: P11). Lead: Claude.
This file is the app's status record (Decision D008). Update it at the end of every working session.

Last updated: 2026-12-17 (0.57: inversion note and stave, Gym all 12, phone order; awaiting final independent check)

## Where it is

- **Live:** 0.55 on GitHub Pages (published 2026-12-14 from `main`), https://shmungfroi.github.io/thecompositionjunglegym/ (footer "0.55"). Before it: 0.54 and 0.53.
- **`main`:** 0.55 (14 Dec 2026). Branch `052-text` (0.52 wording batch A5) is pushed but NOT merged: it was cut before 0.53, needs `main` merged in, a version bump (next free number) and test reruns, and the independent check R014 first (deferred to Justin's relay).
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

## 0.57 (15 Dec 2026): one name per interval, Intervals & Aural Gym (branch `057-interval-names`, not on `main`)

- What changed: the picker has 12 sounds, one name each (P8 = perfect octave); A4 shows "(d5)" and the pill "Learn why the same interval is called different things"; a "Same sound, other spelling" strip; a three-step fold-out (letters, semitones, spelling); a closed "Where this leads" trail (L143); Up / Down / Together; the lean design pilot (L144). Footer now reads 0.57.
- Independent check IC_057 (`tests/reports/spec0.57/IC_057_INDEPENDENT_CHECK.md`): CHANGES NEEDED, 1 Must / 6 Should / 14 Could. Fix pass done 15 Dec (`tests/reports/spec0.57/FIX_REPORT.md`): M1, S1-S6 and C1-C8, C10, C12-C14 fixed. Step 2 now says why each quality is what it is (normal size for the number; one more is stretched, augmented; one fewer is squeezed, diminished). The explainer wording is now pinned by a hash in `interval_names_test` (C13).
- Tests run on the fix commit (one at a time, not `run_all`): interval_names_test, interval_ui_test, content_lint, unit_test, ordering_test, layout_test, level_mark_test, spelling_test. Counts are in FIX_REPORT.md.
- Re-check of the fixes (independent, `IC_057_INDEPENDENT_CHECK.md` addendum, commit d6f3747): PASS, no Musts. One new Should (N1: the rare-spelling text said music "almost never" needs a double sign; G-sharp minor's leading note is F double sharp) fixed: it now says a key signature never contains one.
- After the re-check, Justin (17 Dec) asked for and approved: a short inversion explanation under "Inverts to" plus the inverted pair on the stave (L145 addition); the Gym using all 12 intervals at every level (L145); on a phone and tablet the order See it, Gym, Song starters, then the spelling explainer (L146). Self-checked only: interval_names_test, interval_ui_test (with a new order check, m), content_lint, layout_test, level_mark_test, unit_test, ordering_test.
- Later independent re-checks (all in `IC_057_INDEPENDENT_CHECK.md`): R1 (page source now in reading order so Tab and screen readers match the phone order), D1 (grid gaps on desktop), N5 (phone and tablet sideways scroll in the step-1 letter rows) and the full-gate fixes all PASS; no Must or Should open. Coulds left: Q6 (8-letter runs break mid-run on a phone), Q7 (check n only tries Up with the fold closed), Q8 (at 1001-1004 px the See-it stave is a few px too wide).
- Full gate `tests/run_all` on 6b18e55: 25 of 26 suites passed; score_measure_test failed (the approved 1.5/1.2 stave zoom against the 6 px standard) and exposed a 60 px stave scroll at 1001-1180 px. Both fixed in d53dd5c (self-check plus independent re-check); score_measure_test, interval_ui_test, interval_names_test, content_lint, layout_test and pageerrors_test re-run clean on it. A second full run on the final commit has not been done.
- Not run by anyone: real audio, Firefox, Safari, a screen reader, a real phone.
- Decided: rename "Composition Jungle Gym" to "The Jungle Gym" in the app after 0.57, as its own change (L139; storage keys and repo name stay).
- Still open: OQ-IV1 (ladder rung 5 and climb 13 still use the old names, for when we reach ladders and climbs). The Shmungfroi design skill was updated (name, L143 principle, lean pilot) and sent to Justin as a file; not confirmed saved.
- Next: Justin sees the working page, then merge to `main` and publish only on his say-so.

## 0.56 (14 Dec 2026): the song row, lower panel order, tab labels (branch `056-songs-and-order`, not on `main`)

- Hear it in a song now runs full width under On your instrument, its examples side by side (no more tall empty column). Below it: On the stave | Where it lives, then Climb further. Phones and tablets keep the stacked order.
- Empty state: "No confirmed example of the ... yet", no gap.
- Five new SONGS entries from `claude/cjg/CJG_Chord_Songs_Research_14Dec.md`: 7#9 Purple Haze (E7#9, three sources); 7b9 Stella by Starlight (A7b9, bar 2); 7#5 Stella by Starlight (G7#5, start of the bridge); 7b5 and 7#11 Take the A Train (D7b5 / D7#11, bars 3-4). Not added (weak or single source, left as "no confirmed example"): 7alt, 9#11, 13b9; not found: 13, 9sus4, 13#11, 7b13, 7b9b13, 7#9#5. The new entries have NOT had the independent check (R015 is deferred to Justin's relay).
- Level tab labels fit at 1100 px ("Intermediate" no longer cut off).
- Fixed a 0.53 wording slip: the 13b9 description said "half-whole diminished scale" with no UK name beside it (terms_test caught it); now "semitone-tone diminished scale".

## 0.55 (14 Dec 2026): chord-type level tabs; The Seed keeps one size

- Desktop (1100 px and wider): the chord-type picker is a row of seven level tabs (1 to 7, your level marked, later levels dashed but open: nothing is locked) and, under it, that level's chords in two columns. It opens on the selected chord's level and follows the chord when it changes (search, climbs, links). The banded list (`qualList`, with Earlier levels / Ahead of you) is unchanged and still used by phones, tablets and the sheet; on desktop it stays in the page but hidden. (`qualTabs()`, S.qtab / S.qtabQ.)
- The picker and The Seed no longer change size. The tab list reserves the tallest level (four rows); `seedFix()` reserves the longest teaching paragraph at the current width; the seed's note tiles stay on one row. Checked for all 34 chord types, two inversions, at 1100, 1280, 1440 and 1920 px: one height each.
- `tests/level_mark_test.py` M2 checks: seven open tabs, every tab shows chords, heights never change, no sideways scroll.

## 0.54 (14 Dec 2026): Chord Library desktop layout

- Desktop (1100 px and wider): row 1 is the picker and The Seed at equal width and height; row 2 is On your instrument, full width. Phones and tablets are unchanged.
- The chord-type list runs in two columns, Level 1 at the top down to the newest (`lvBands` option `asc`); Earlier levels starts shut (`metClosed`, so the picker is about as tall as the seed) and opens itself when the selected chord is in it. Other `lvBands` lists keep their order.
- The separate Notes line is hidden on desktop (the tiles and the keys show the notes).
- `tests/level_mark_test.py` M2 now checks this layout (equal widths, full-width instrument, two columns, no scrolling list, no sideways scroll).
- Next with Justin, one section at a time: the rest of the chord section (song panel and the six types with no confirmed song, order of the lower panels). Song research: project doc `claude/cjg/CJG_Chord_Songs_Research_14Dec.md`.

## 0.53 (13 Dec 2026): the dominant chord types

- 14 altered and extended dominant types added to the Chord Library: 7♭9, 7♯9, 7♯5, 7♭5, 13, 9sus4, 9♯11, 7alt (Level 6) and 13♭9, 13♯11, 7♯11, 7♭13, 7♭9♭13, 7♯9♯5 (Level 7). Justin's decisions 13 Dec: all included; no guitar-shape review step; live as soon as the tests pass.
- Voicing rule: the 5th (and the 9th in 13ths) may be left out on piano, guitar, ukulele and bass, never the bass note; the screen says what is left out. Ukulele sounds the four notes that name the chord.
- The Gym accepts the new symbols (V7♭9, V13, V7alt ...) and reads a V of these types as the dominant (function D).
- Tests: `tests/dominants_test.py` (music21 spelling and pitch for 14 types x 17 roots x inversions, voicing rules, symbol aliases, Gym parsing). `chordshape_test` and `level_mark_test` updated for the new types.
- Known gap (DOM-K1/K2, reported by the tests, said on screen): a few hard roots and inversions of the new types have no comfortable guitar or ukulele shape or bass pattern. Shapes were not hand-written; they come from the automatic search.
- No song examples yet for the new types (none confirmed from a source).
- Branch `052-text` (wording batch A5) is separate: pushed, not merged, waits on the independent check R014.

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
