# IC 0.57: independent check, Intervals & Aural Gym (one name per interval)

- **Commit checked:** `31c83d4` on `057-interval-names` (baseline `main` at `6d9aa95`, 0.56). Checked 15 Dec 2026.
- **Checker:** independent check (did not build 0.57). Read only the spec, the register (with the L143 amendment) and decision-log rows L141-L144 before writing the findings below. The builders' reports were not read before this report was written.
- **Nothing in `index.html` or the tests was edited.** Fault injections were made on copies in `/tmp/fi1..fi4`.

## Verdict: CHANGES NEEDED

1 Must, 6 Shoulds, 14 Coulds. The theory engine is correct: every spelling from every start note checks out against music21. The Must is a teaching gap. Step 2 of the fold-out names the quality without saying why, so it teaches nothing. That breaks the approved mock-up (L144).

## Findings (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| M1 | Must | **Step 2 asserts the quality but never explains it.** On screen it says: "from C to F♯ is 6. 6 semitones on a 4th makes it an augmented 4th." A beginner is not told that a 4th is normally 5 semitones (perfect), so 6 is one more: augmented. The approved mock-up (`mockup/after_A4.png`, step 2) did teach this: "A 4th is normally 5 semitones, so one of 6 is stretched: augmented. A 5th is normally 7, so one of 6 is squeezed: diminished." The register calls step 2 "the quality counts semitones", but the step gives no rule. That holds for all 12 sounds (for example, "4 semitones on a 3rd makes it a major 3rd"). A theory teacher would object, and it fails the L143 beginner test. | `ivSpellInfo` t2 (index.html, intervals block) | Add the reference size and a plain comparison for each number: 2nds/3rds/6ths/7ths "a minor 3rd has 3, a major 3rd has 4"; 4ths/5ths/octaves "a perfect 4th has 5; one more is augmented, one fewer is diminished". Do it for the page's spelling and each alternative (the mock-up's two-sentence pattern). Also fix "is 6. 6 semitones" and "on a 4th". |
| S1 | Should | **The rare reason always talks about C, whatever the start note.** At F, M2, Up, the strip shows "diminished 3rd, F to A double flat, Very rare". The reason under it says: "Written from C, this spelling needs a double flat (E double flat) ..." The student sees one example on the stave and a different one in the text. This happens in 63 of the 612 views (start × interval × direction) that show "Very rare". | `IVRARE` / `IVALT` d3, d6, AA4 `reason`; strip render | Build the sentence from the note actually drawn (`ivSay(x.notes[1])`): "From F, this spelling needs A double flat ...". |
| S2 | Should | **The double sign appears with no explanation in 183 of 612 views.** The explanation ("a double sharp or double flat moves a note two semitones") is shown only for 'rare' spellings. Elsewhere 𝄫 or 𝄪 appears unexplained: d7 from C (C to B double flat), d4 from E♭ (E♭ to A double flat), A2/A3/A6/A7 going down from C, A5/A1/d8 from some starts. The d7 `reason` in IVALT is never shown (the strip filters on `how==='rare'`), so it is dead data. Register IV7 lists M6 = d7 among the spellings that need an explicit reason. | strip render (`rare=ok.filter(x=>x.dbl&&x.how==='rare')`) | When `dbl` is true and the spelling is not rare, show one quiet neutral line with no "rare" wording: "𝄫 (double flat) lowers a note two semitones." Use it for d7 too, and either use the d7 `reason` or delete it. |
| S3 | Should | **Collateral CSS change: a stray `}`.** Retiring the C5-5 phone block removed its `@media (max-width:760px){` opener but kept its closing brace (index.html line 1169). By the CSS parsing rules the `}` becomes part of the next rule's selector, so the browser drops `.search{min-width:0}`. CSSOM proof: on `main`, `document.styleSheets` has 3 `.search` rules; on the branch it has 2, and `.search { min-width: 0px; }` is missing. There is no visible effect today, because the later `.search{flex:1 1 260px;min-width:200px}` (line 1484) wins anyway; pixels match. Any rule placed after that brace in future will be silently dropped. | index.html l.1168-1169 | Delete the orphan `}` (keep the comment). |
| S4 | Should | **The A4/d5 `when` line overclaims.** It says "... so the name depends on which note is at the bottom and where the two notes move next." In C major, F to B is an augmented 4th whatever happens next. Where the notes go explains why a writer chooses a spelling. It does not decide the name of a spelling already written. A theory teacher would object to "the name depends on ... where the two notes move next". | `IVALT.A4[0].when` | "... so the name follows the letters. Composers choose the spelling that shows where the notes go next: F♯ rising to G, G♭ falling to F." This is also closer to the approved mock-up's captions. |
| S5 | Should | **The open strip carries jargon that L143 keeps out of the steps, and departs from the approved captions.** The strip shows on every interval, closed or not. Its `when` lines say "harmonic minor scale", "augmented 6th chords", "diminished 7th chord", "in C major", "(in A minor)". The rare reason says "a key signature almost never contains one", but key signatures are trail step 3. The A4 caption runs to 8 lines in a narrow column (1280 px). The mock-up had one short line per spelling ("Written this way when the top note is about to rise: F♯ climbing to G"). | `IVALT[*].when`, `IVRARE` | Keep the facts, but lead each with a plain short line, the mock-up style. Move chord and scale context into a second, quieter clause, or into the fold-out. Replace "a key signature almost never contains one" with "music almost never needs one" (key signature comes later on the trail). |
| S6 | Should | **"Exotic" in the A2 line** ("gives that scale its strained, exotic sound"). The word others the music where this interval is native (maqam, klezmer, flamenco, Hindustani). Wikipedia's "Augmented second" page, the cited source, does not use it. | `IVALT.m3[0].when` | "... which gives the scale its tense, stretched sound." |
| C1 | Could | "(US: half steps)" appears 3 times in the first screen of the fold-out for A4: in the facts, in the step 2 heading and in the step 2 text, a line apart. This follows the app-wide L63 rule, but it is clutter on a "low clutter" tab. | termPass on `#kp-intervals` | Mark the step 2 heading `data-notm`, so the bracket comes only at the first mention in the text. |
| C2 | Could | Step 2's nickname says "spans three whole tones", but "whole tone" is never defined. | `IVEXPL.nick.A4` | "three whole tones (six semitones)". |
| C3 | Could | Step 3's A4 line ("An augmented 4th usually opens out to a 6th; a diminished 5th usually closes in to a 3rd") assumes the reader knows about resolution. The mock-up's concrete version (F♯ rises to G, G♭ falls to F) was clearer for a 14-year-old. | `IVEXPL.a4move` | Use the start-note-specific notes: "C to F♯ usually opens out to B to G ...". |
| C4 | Could | "would need three or more sharps or flats" can be read as a key signature. | `IVEXPL.unavailable` | "would need three sharps or flats on one note". |
| C5 | Could | Two mild overclaims. d3 "turns up mainly inside augmented 6th chords": Wikipedia also gives melodic and scale contexts. d6 is "Needed only when the letters of a chromatic line are forced apart", where "forced apart" is vague. | `IVALT.M2`, `IVALT.P5` | "Most often met when an augmented 6th chord is turned upside down". For d6: "Met only in very chromatic writing, such as A♯ up to F". |
| C6 | Could | For P8 the sub-line reads "C and C together" (or "C up to C") and the strip reads "C to C", with no octave cue. | `ivSub`, strip captions | Say "C up to the C above" (or add octave numbers) for P8. |
| C7 | Could | The trace numerals are clipped at the pane's left edge (x ≈ 90 px at 1280), so fragments of a "3" read as stray ")" marks beside the content (see `/tmp/icw/c1.png`, `c2.png`, rows near 800 and 1230). | `#kp-intervals::before` background-position | Nudge the background position, or clip the pseudo-element to start a gutter inside the pane. |
| C8 | Could | The picker is a `role=listbox` in which all 12 options are tab stops (`tabIndex` 0 on every cell) and also respond to arrow keys. This is nonstandard: a listbox should have one tab stop. At 768 px (tablet touch) the black-key start pads are 22 px tall (two per 44 px column). | `#ivList`, `.rk` at 761-1000 px | Use a roving tabindex. Give split pads 44 px each up to 1024 px. |
| C9 | Could | On the phone (390 px) the Aural gym comes after the whole explainer and the trail, about 3,400 px below the picker. | `.ivcols` at ≤760 px | Consider putting the gym before the two fold-outs on the phone. |
| C10 | Could | Gym feedback is missing an article: "It was augmented 4th", "Sing minor 2nd up". This was already on `main`. | `renderGymUI` | "It was an augmented 4th". |
| C11 | Could | The Gym shows 7 chips at Level 1, 10 at Level 2 and 12 from Level 3 (filter `x.l<=S.level`, as on `main`). The brief for this check expected "12 at every level". The chips are unique and none says Tritone at any level. | `gymSet` | Confirm with Justin that the level filter is intended (IV3 says "by level only"). |
| C12 | Could | Test robustness. With a planted fault (gym label back to "Tritone"), `interval_ui_test.py` crashes with a traceback instead of reporting a named failure. It still exits non-zero, but gives no diagnosis. | `tests/interval_ui_test.py` | Wrap the Gym driver in try/except and record `ck(False, ...)`. |
| C13 | Could | Prose theory is not tested. A planted wrong fact passed every suite: A2 moved to "the 5th and 6th notes ... E up to G". | tests | Pin a hash of the IVALT/IVEXPL/IVTRAIL text in `interval_names_test`, so any wording change fails until the text is reviewed again. |
| C14 | Could | Small wording. Step 1 table: "4 letters: a 4th" (the mock-up said "four letters, so it is a 4th"). The trail's step 3 number sits above the link text on the phone, because the link is a 44 px flex box. | step 1 table, `.ivtrail` phone | Align `li::before` to the centre on the phone. |

## Register IV1-IV13 (independent check)

| ID | Result | Evidence |
|---|---|---|
| IV1 | PASS | `IVS` has 12 rows, one for each of 1..12 semitones (unit_test `ivs` = 1..12). A2, A5, d7, A6 and d5 are gone from the picker and the Gym. |
| IV2 | PASS | P8 is "perfect octave". The inversion of P8 reads "perfect unison (P1)". |
| IV3 | PASS | `gymLabel` returns `x.k`. Chips are unique at Levels 1-7, there is no Tritone chip, and the A4 chip reads A4. The chip count is by level (see C11). |
| IV4 | PASS | "augmented 4th (A4) (d5)" plus the pill shows only on A4, in all 612 views. The quiet "Other names for this sound" pill shows only when another spelling can be written (612/612 match). "Tritone" appears only inside the A4 fold-out, in step 2. The A4 Gym feedback adds "(also written d5)". |
| IV5 | PARTIAL | A, B, C and D are present and work. C step 2 falls short (M1), and the strip text has the issues in S1, S2, S4 and S5. |
| IV6 | PASS | Up, Down and Together are present. Together calls `play([a,b],0)` (simultaneous) and is spelled like Up (E♭ to G in both). "Play it again" and "Hear both" also play simultaneously in Together mode. Melodic and Harmonic each get one line. |
| IV7 | PARTIAL | IVALT is the one source of this text, and the rare spellings carry a reason. But the reason is not relative to the start note (S1), and double signs outside the 'rare' class go unexplained (S2). |
| IV8 | PASS | A4 shows the TT songs (Maria, The Simpsons). The notes now read "up an augmented 4th (e.g. C–F♯ ...)" (L144 item 5). |
| IV9 | PASS | The picker is no longer banded (L144). There is no empty band at Levels 1-7, and the numerals mark m2, A4, m6, m7 and M7 at Level 1 and A4 and M7 at Level 2. |
| IV10 | PASS | content_lint `interval_names` exempts only the IVALT-BEGIN/END block. A planted "Tritone" gym label outside the block made content_lint fail (fault 2). |
| IV11 | PASS (design notes) | layout_test and level_mark_test pass, there is no sideways scroll at 5 widths, and every 0.57 CSS rule starts with `#kp-intervals`. Design notes: C1, C7, C9 and S5. |
| IV12 | PASS | The suites were updated (unit, spelling, ordering, run_all) and the two new suites were added. All pass (see H). |
| IV13 | NOT DONE YET (not a failure) | The footer still reads "Composition Jungle Gym · 0.56". The STATUS entry still says "Next: explainer presentation choice ...". The design skill has not been updated. |

## Checks A-I (independent check)

**A.** See the register table above.

**B. Theory accuracy: PASS on the engine; text issues M1, S1, S2, S4, S5, S6, C5.**
- I dumped every start pad (17: C C♯ D♭ D D♯ E♭ E F F♯ G♭ G G♯ A♭ A A♯ B♭ B) × 12 intervals × 3 directions = **612 views** from the live page (`ivSpellInfo`, `ivAlt`). I checked **1,236 intervals with music21**: the 612 main intervals and 624 written alternatives. **0 errors.** Each alternative has the same semitones, a different letter distance, the same top pitch and the music21 name equal to its code.
- There are 39 "not written" cases (P5/AA4 ×12, P8/A7 ×9, P4/A3 ×6, P5/d6 ×6, M2/d3 ×3, m7/A6 ×3). All of them genuinely need a triple sign. The `dbl` flag is correct in every case.
- Step 1 ("That is N letters") and step 2 (the semitone count) are numerically right in all 612 views.
- The 'rare' rule: "Very rare" shows in exactly the 63 views where a double sign is needed from that start AND the spelling is rated rare (d3, d6, AA4). It never shows for d7, in any view.
- The claims as worded:
  - "Both spellings live in the major scale" (A4 and d5 diatonic): accurate.
  - A2 "between the 6th and 7th notes of the harmonic minor scale, F up to G♯ in A minor": accurate. This matches Wikipedia "Augmented second", which I fetched.
  - d7 "the outer notes of a diminished 7th chord, G♯ up to F": accurate.
  - "a key signature almost never contains one" (a double sign): accurate. Only theoretical keys do.
  - Other lines are correct: d4 (B to E♭ in C minor), A3 (C to E♯), A5 (C–E–G♯), A6 (A♭ to F♯ resolving outward to an octave), d8, A7, A1. The nickname ("three whole tones") and the resolution rule (A4 opens to a 6th, d5 closes to a 3rd) are also correct.
  - The overclaims are S4 and C5. The wording a teacher would object to is M1, S4 and S6.

**C. Names: PASS.** Only the words perfect, major, minor, augmented and diminished are used. There are exactly 12 sounds, and P8 is "perfect octave". There is no Tritone chip or heading. The word "tritone" appears only in A4's step 2. "(d5)" and the loud pill appear only on A4, and the quiet pill appears only when an alternative exists. One more place shows d5 legitimately: "Inverts to: diminished 5th (d5)" for A4.

**D. Beginner test (L143): PARTIAL.**
- Steps 1 and 3 use note names, letters and keys only; no key signatures, no circle.
- Step 2 uses "semitones" (defined on the spot) and "quality" (inferable from the heading). But it gives no rule (M1), and "whole tones" is not defined (C2).
- The strip, which is not part of the steps but is always visible, is not beginner-safe (S5).
- The trail "Where this leads" has 5 steps in the L143 order: chord, enharmonic, key signatures, circle of fifths, notation. Steps 1, 3 and 4 are real links that navigate: Chord Library (`#seed`), Keys > Scales (which shows a Key signature fact), Keys > Circle. Steps 2 and 5 are plain bold text, not links. There are no dead links.

**E. Behaviour: PASS.**
- Together sounds both notes at once and spells like Up (see IV6).
- The Gym was answered right and then wrong at each of Levels 1-7. The tally went from 1 of 1 to 1 of 2; the streak rose by 1, then reset to 0; best was kept; localStorage `cjg_kgym` was updated.
- Sing it back with `getUserMedia` rejected shows the MICFAIL text with no error.
- Keyboard:
  - Picker: ArrowRight, Home and End move focus, and Enter selects while focus stays on the cell.
  - Fold-out: Enter and Space toggle it.
  - Trail: Enter opens it.
  - The pill (Enter) opens the fold-out and moves focus to its summary.
  - Focus ring: 2 px solid `#f0d48a`.
- No console errors or page errors on a fresh load or on the tab at Levels 1-7.
- A retired key in `KS.iv.k` falls back to M3, and an invalid direction falls back to up. Tested keys: d7, A2, A5, A6, d5, "Tritone", junk. (`KS.iv` is not persisted, so this is defensive.)

**F. No collateral change: PASS, with S3.**
- At 1280 px I rendered full pages of 10 views on both `main` and the branch: Chords, Voices, Ear Lab, Gym, Analysis, Forms, Keys > Scales, Keys > Circle, Climbs, Oracle. Rendering used a fixed `Math.random` and empty storage. **All 10 are pixel-identical** (0 differing pixels, same page sizes).
- `git diff main -- index.html` touches these places outside the new tab block:
  - (1) The C5-5 phone CSS for `#kp-intervals`/`#ivGym` is retired. It is scoped to this tab, so that is OK, but it left the stray `}` (S3).
  - (2) `#ksType,#ivType` became `#ksType`. OK: the Scales picker is pixel-identical.
  - (3) The two IVSONGS TT notes now read "tritone up" → "up an augmented 4th". OK (L144 item 5).
  - (4) The click handlers `kis`, `kiv` and `kivd` now use `ivCur`/`ivPlay`. OK, tab-only.
  - (5) There are 3 new document listeners (click, toggle, keydown). Each is guarded by `#kp-intervals`, `#ivWhy`/`#ivLeads` or `#ivList`. OK.
  - (6) `gymSet`, `gymLabel` and `renderGymUI` changed. OK.
- No shared helper (`ksPads`, `drawLine`, `earTallyHTML`, `spell`, `play`) was changed.

**G. Layout: PASS, with design notes.**
- I took screenshots of the A4 state at 390, 768, 1100, 1280 and 1440 px (`/tmp/icw/iv_A4_*.png`), plus four other states at each width: F M2, G♭ M2, G♯ M6 down and C P8 together.
- `scrollWidth` equals the viewport at every width. No element lies outside the viewport and nothing is clipped.
- At 390 px every button, link, summary and label is at least 44 px tall; the only exception is the native checkbox squares, which sit inside 44 px labels.
- Text contrast, computed from the tokens:
  - On ink: ivory 15.4, ivory2 12.8, goldhi 13.7, gold 8.3, muted 6.5.
  - On panel: muted 6.2 (the lowest).
  - Ink on the gold button: 8.3.
  - All text is at least 4.5:1.
  - The outlines of chips and quiet buttons are only 1.2-1.3:1. The text labels identify them, so this is acceptable, but it is very faint.
- Design reviewer's view: clean, calm and mostly not AI-generated. One loud thing (the name), hairlines, one card, a restrained palette. Against that: the long A4 caption (S5), the triple US bracket (C1), the clipped trace glyphs (C7) and the phone order (C9).
- Deviations from `mockup/after_A4.png`:
  - Step 2 lost the stretched/squeezed explanation (M1).
  - Step 3 is now "Same keys, different spelling" with generic text, where the mock-up had "Context decides the spelling" with F♯→G and G♭→F (C3).
  - The strip captions are long IVALT `when` lines instead of the one-line context captions (S5).
  - The step 1 table wording changed (C14).
  - The step 2 heading and text carry "(US: half steps)" (C1).
  - The strip staves use stemmed notes where the mock-up had whole notes.
  - The app's real top bar and syllabus chips appear (expected).
  - The Gym state differs (7 chips at Level 1 against the mock-up's 12 at a later level, and "no answers yet").

**H. Tests on 31c83d4 (independent run, one at a time):**

| Suite | Result |
|---|---|
| content_lint | passed (interval_names exempt block = IVALT, IVEXPL, IVRARE, IVTRAIL only) |
| interval_names_test | 5,859 checks, 0 failures |
| interval_ui_test | 9,258 checks, 0 failures |
| unit_test | 1,237 checks, 0 failures |
| ordering_test | 140 checks, 0 failures |
| layout_test | 332 views, 0 findings, 0 page errors |
| level_mark_test | 1,269 checks, 0 failed |
| spelling_test | 169,337 checks, 0 failures (499 s) |

Fault injections (on copies):

| Fault | Planted change | Result |
|---|---|---|
| 1 | A5 letter distance 5 → 6 | **Caught** (interval_names_test, 50 failures) |
| 2 | `gymLabel` back to "Tritone" | **Caught** (interval_names_test 5 failures, content_lint failed, interval_ui_test crashed, see C12) |
| 3 | "Very rare" tag without the double-sign condition | **Caught** (interval_ui_test b, 69 failures) |
| 4 | Wrong A2 fact in the prose | **Not caught** by any suite (C13) |

Judgement: the tests guard the engine, the names and the rare rule well. They do not guard the meaning of the prose.

**I. Other:**
- No British/Australian spelling slips in the new prose ("round the circle", no -ize or -or forms; the "color"/"center" hits are CSS).
- The "(US: half steps)" glossary is applied automatically and correctly (hover plus bracket), though repeated (C1).
- No student names or personal data. The footer email is the existing public contact.
- Licence: the IVALT text is paraphrased. I compared it with Wikipedia "Diminished third" and "Augmented second". Only the standard textbook examples (F–G♯ in A minor, C♯–E♭) coincide, not the wording.

## What this check did NOT cover
- `tests/run_all` and any suite not listed in H (by instruction, two-core machine).
- Real audio output (only the calls to `play()` were checked) and a real microphone.
- Pixel comparison of other rooms at widths other than 1280 px. Firefox and Safari (Chromium only).
- Screen-reader testing (I checked ARIA attributes only).
- The ladder and climb names (OQ-IV1, out of scope) and the IV13 docs (not done yet).
- The song facts (IVSONGS sources were left unchanged, apart from the TT notes wording).

## After reading the builders' reports (written after the findings above; independent check)
- **Already known to the builder, now confirmed:**
  - The rare reason always says "from C" (STEP2 gaps), which is S1 here.
  - The "(US: half steps)" in step 2 (STEP2 gaps), which is C1 here.
  - The 'how' ratings, and phrases such as "mainly" and "strained, exotic", are the builder's judgement with no source (STEP1 gaps). See S6 and C5. Treat the 'common'/'uncommon' split as unsourced until Justin rules on it.
- **Missed by the builder's self-check:** the stray `}` from retiring C5-5 (S3). Their "no other room changed" check was pixel-only, and the dropped rule has no visible effect today, so pixels alone could not show it.
- **Fixed since the builder's report:** the d7 "no double accidental is needed" wording that STEP2 flagged is gone at 31c83d4. The d7 line now reads "such as G♯ up to F (in A minor)".
- **Chord Library height flicker** (STEP2): not seen in this check. With `Math.random` fixed, both builds measured 2647 px.
