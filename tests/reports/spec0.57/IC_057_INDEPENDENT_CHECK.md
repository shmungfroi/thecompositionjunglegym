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

## Re-check at b079d58 (independent check, fixes only)

- **Scope:** only the fixes to this report's findings. Fix commits e5b8836, f774659 and d696f4f; FIX_REPORT b079d58. Diffed against ab65ea4. I read FIX_REPORT.md but verified every claim myself. I edited no code.
- **Verdict: PASS. 0 Musts remain.** Every fix asked about passes. The fixes introduced **1 new Should (N1)**. I recommend fixing it before merge, but it does not block. There are also 3 new Coulds.

### Item by item (independent check)

| ID | Result | Evidence |
|---|---|---|
| M1 | **PASS** | I read step 2 for all 12 sounds from C and F♯ in full, and machine-checked it in all 612 views (17 starts × 12 × 3 directions). Every sentence of the form "X is normally N semitones (perfect)" and "a major X has N, a minor X has N-1" was checked against the reference sizes, and every verdict (major, minor, perfect, augmented, diminished, doubly augmented) was checked against music21's quality for the drawn notes. That is **2,472 claims and verdicts, 0 errors.** Teacher's view: the references are right (unison 0, 4th 5, 5th 7, octave 12 perfect; 2nd 2/1, 3rd 4/3, 6th 9/8, 7th 11/10). Augmented is measured from major, diminished from minor, and AA4 is "two more ... doubly augmented". P8 reads "An octave is normally 12 semitones, and that normal size is called perfect." The A4 stretched/squeezed pair matches the approved mock-up. Beginner's view: plain and sequential. "there is 1 / there are 2" agrees. "four letters" is in words. Each sound gets one rule and one comparison. It is dense for A4 and P5 (about 8 lines), but nothing assumes key signatures. |
| S1 | **PASS** | In all 63 "Very rare" views the reason reads "From {drawn start}, this spelling needs {the doubled note drawn}". Each named accidental matches the stave note. For example, F, M2: "From F, this spelling needs A double flat". "Written from C" appears nowhere. |
| S2 | **PASS** | The neutral line ("A double flat lowers a note by two semitones." / "A double sharp raises ...") appears in exactly the views where a shown spelling that is not "Very rare" uses that sign, the page's own spelling included. It appears in 231 views, with 0 mismatches and no "rare" wording. The d7 `reason` has been deleted. |
| S3 | **PASS** | The orphan `}` is gone. CSSOM, walking media rules too: main and branch each list the same 6 `.search` rules, `.search { min-width: 0px; }` included. |
| S4 | **PASS** | The d5 lead line now reads "The name follows the letters: composers choose the spelling that shows where the notes go next." Its context line is "F♯ rises to G and G♭ falls to F". Correct. |
| S5 | **PASS** | Each lead line is short and plain. The scale and chord context sits in a quieter `ctx` line, and "key signature" is gone from the rare reason. The A4 caption is now 2 lines plus 1 line at 1280 px. See N1 for a wording slip in the new reason. |
| S6 | **PASS** | "exotic" is gone. The line reads "tense, stretched sound". |
| C1 | **PASS** | "(US: half steps)" appears once in step 2. On the whole A4 tab it appears 3 times: facts, step 2 and step 3 ("semitone (US: half step)"). That is the app's L63 rule and acceptable. |
| C2 | **PASS** | The page renders "three whole tones (US: whole steps; six semitones)". |
| C3 | **PASS** | The resolution sentence was checked with music21 from all 17 starts × 3 directions (204 moves). Every move is a minor 2nd to the next letter. The A4 opens to a minor 6th (8 semitones) and the five-letter spelling closes to a major 3rd (4 semitones). The text names exactly the notes shown. Example, A♯ up: "A♯ to G𝄪 and D𝄪 to E♯". This is correct, if hard for a beginner. |
| C4 | **PASS** | The text now reads "would need three sharps or flats on one note". The music21 sweep confirms all 39 unwritable cases genuinely need a triple sign. |
| C5 | **PASS** | d3 context: "Most often met when the notes of an augmented 6th chord are turned upside down." d6 context: "Met only in very chromatic writing." |
| C6 | **PASS** | The sub-line, strip, step-1 table and steps now say "C up to the C above", "C down to the C below" and "C and the C above together". d8 reads "C to the C♭ above". A1 (C to C♯) correctly gets no cue. |
| C7 | **PASS** | The computed trace position is `24px 115px`. In the 1280 px screenshot no cut numerals show at the left edge. |
| C8 | **PASS** | There is one tab stop in the listbox: Tab goes from the start pads to the selected cell, then straight to Up. After two arrow presses the new cell is the only `tabIndex 0`, and the next Tab reaches Up. Clicking a cell keeps one tab stop. The split black-key pads are 44 px tall at 761, 768, 1000 and 1024 px. |
| C10 | **PASS** | Gym feedback now reads "Not quite. It was an augmented 4th ...", and Sing it back says "Sing a minor 2nd up ...". Both seen in the code and the tests. |
| C12 | **PASS** | I planted the gym label back to "Tritone" on a copy. `interval_ui_test` now reports 1 named failure ("j: the Gym could not be driven: ...") and no traceback. |
| C13 | **PASS** | On a copy I changed one word in the IVALT text ("stretched" to "strained"). `interval_names_test` exits 1 with: "p: the explainer wording changed (now 5484…, pinned cf67…). Review it, then update IVALT_HASH in this file". |
| C14 | **PASS** | Step 1 reads "four letters, so it is a 4th". At 390 px the trail numbers line up with their 44 px rows: no control under 44 px apart from the native checkbox squares inside 44 px labels. |
| IV13 build step | **PASS (partial by design)** | The footer reads "Composition Jungle Gym · 0.57". The STATUS.md 0.57 entry is rewritten: what changed, IC_057, the fix pass and open questions. The decision log is left to the main session, as the fixer says. |

### Collateral and layout (independent check)
- **Pixels against `main` at 1280 px, 10 views** (Chords, Voices, Ear Lab, Gym, Analysis, Forms, Keys > Scales, Keys > Circle, Climbs, Oracle): every difference sits in one 12 px band from x 252 to 924. That band is the footer's version number, 0.56 to 0.57, and the difference is expected. Nothing else changed. A first Oracle run also showed a few pixels at its top-right ornament; a repeat run and a main-against-main control showed that is a transient, not a change.
- No sideways scroll at 390, 768, 1100, 1280 or 1440 px in 5 states. Nothing is clipped. There are no console or page errors.

### Suites at b079d58 (independent run, one at a time)

| Suite | Result |
|---|---|
| content_lint | passed |
| interval_names_test | 12,752 checks, 0 failures |
| interval_ui_test | 10,509 checks, 0 failures |
| unit_test | 1,237, 0 failures |
| ordering_test | 140, 0 failures |
| layout_test | 332 views, 0 findings |
| level_mark_test | 1,269, 0 failed |
| spelling_test | 169,303 checks and, on a second run, 169,231; 0 failures both times |

**Spelling_test count (169,309 against my earlier 169,337): no coverage was lost.**
- The fixer's test edits (C6 octave cue, C14 count in words) change only expected strings, not how many checks run.
- The total also varies between runs of the same commit. I got 169,303 and 169,231 on b079d58, against the fixer's 169,309.
- The variation comes from **"climb progressions captured"** (9,293, 9,291, 9,281). That figure drives the two R-section SATB and classical counts (36,248, 36,223, 36,184).
- The interval section is complete in every run: "I: interval spellings", "I: semitone counts" and "I: inversions" are each **408**, which is 17 × 12 × 2.
- The run-to-run drift belongs to the Climbs capture. It is not part of 0.57.

### New findings from the fix diff (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| N1 | Should | **Overclaim in the new rare reason:** "A double sharp or double flat moves a note two semitones, and music almost never needs one." Sharp minor keys need them all the time: the leading note of G♯ minor is F𝄪, and of D♯ minor C𝄪. A theory teacher would object. This wording came from **my own S5 proposal**, so the error is the checker's, not the fixer's. Shown in the 63 "Very rare" views. | `IVRARE` | "... two semitones; you meet them mainly in keys with many sharps or flats, and in very chromatic music." |
| N2 | Could | The `ctx` example lines are fixed text, not built from the drawn notes. For example, at C, m7 the figure is C to A♯, but the context says the notes "pull apart ... to land on G and the G an octave above", which is true only of its own A♭–F♯ example. | `IVALT.m7[0].ctx` | "... such as A♭ to G and F♯ to G, landing on an octave." |
| N3 | Could | Steps 2 and 3 use the glyphs 𝄪 and 𝄫 in running text ("A♯ to D𝄪", "G𝄪"). The step-1 table and the strip use words ("D double sharp"). The project's own note (`ivSay`) says to use words in running text. | `ivSpellInfo` (uses `pretty`) | Use `ivSay` in the step text. |
| N4 | Could | For the A4 and P5 views, step 2 is now one 8-line paragraph. | step 2 | Give each spelling its own line, as in the mock-up. |

### Not checked in this re-check
- The whole build again: only the fixes and their diff (by instruction).
- `tests/run_all`; real audio; screen readers; Firefox and Safari; widths other than 1280 px for the other rooms.
- C9 and C11, which were not fixed and are open questions for Justin.
- The decision-log entry, which is left to the main session.

## Re-check at dc2589d (independent check, the changes since d6f3747 only)

- **Scope:** `git diff d6f3747..dc2589d`, which covers N1, the inversion note and the inverted chord, L145 (the Gym uses all 12 intervals) and L146 (phone and tablet order). I did not edit any code.
- **Verdict: PASS. 0 Must, 1 Should (R1), 4 Coulds.**

### Item by item (independent check)

| Item | Result | Evidence |
|---|---|---|
| 1. N1 wording and hash | **PASS** (one Could) | `IVRARE` now says "... and a key signature never contains one." It appears only in the "Very rare" note (d3, d6, AA4 with a double sign from the chosen start). Standard key signatures never use a double sign, so the sentence is true as school theory teaches it. Strictly, Wikipedia's "Theoretical key" says such keys are "not normally used", which is not "never" (see Q1). The hash pin was updated deliberately: e5ebe92 changes `IVRARE` and `IVALT_HASH` together and nothing else, and `interval_names_test` p passes at dc2589d. |
| 2. Inversion note (`ivInvNote`) | **PASS** | I checked all 612 states (17 starts × 12 sounds × up/down/together) against an expected sentence built with music21: the named lower note (in words); the inversion name (equal to music21's `complement`); "(n + m)" adding to 9; the quality wording ("a perfect interval stays perfect" for P4, P5 and P8, "augmented and diminished swap places" for A4 to d5, "major and minor swap places" for the rest); P8 to "perfect unison". **0 mismatches.** The "Inverts to" fact agrees with music21 in all 612. Beginner's view: it uses only words the page has already shown (octave, note, the interval names), and the "(3 + 6)" makes "the two numbers" concrete. |
| 3. Inverted chord on the stave | **PASS** (one Could) | The 4th item is {upper note, lower note + 12}, keeping the lower note's spelling. Checked with music21 in all 612 states, double-sign starts included (for example A♯ M3: C𝄪4 and A♯4 make m6). The label "inverted · <code>" equals the complement in all 612. All 612 drew an SVG with no error, no scroll frame and no sideways scroll. Text labels: 0 overlaps and 0 outside the stave box, in 7 states at each of 390, 768, 1000, 1100, 1280 and 1440 px. The page never scrolls sideways. The main stave box is 558 px wide (372 × 1.5), capped at 362 px on a 390 px phone. The mini staves in the strip are unchanged at 211 px. Accidentals follow the bar rule: an A♯ or D♭ is repeated only in a new octave. P8 shows the unison as two noteheads side by side, the standard engraving. In the screenshots the label shows as "inverted", then the code on a second line. See Q3 on the clef. |
| 4. L145, the Gym uses all 12 | **PASS** | At Levels 1-7, with the tally reset: 12 unique chips; `newQ` reached all 12 intervals within 400 draws; a wrong answer gives "Not quite. It was a major 6th ..." with the tally at 0 of 1; the empty state reads "no answers yet"; the line reads "Uses all 12 intervals." No errors. |
| 5. L146, phone and tablet order | **PASS for the visual order. Should R1 for keyboard and screen-reader order.** | Visual order (page y) at 390, 768 and 1000 px: See it, Gym, Songs, Same sound, Why, Where this leads. Desktop (1100, 1280, 1440 px) keeps two columns, with the Gym at x 674 or 826. The hairlines still apply (`.ivleft>section` matches through `display:contents`): See it, Same sound, Why and Leads each have a 1 px top border, and Songs has none. Spacing looks even in the screenshots at 390 and 1000 px. |
| Other rooms | **PASS** | Pixels at 1280 px against `main`, 10 views (Chords, Voices, Ear Lab, Gym, Analysis, Forms, Keys > Scales, Keys > Circle, Climbs, Oracle): the only difference is the footer version band (main still says 0.56). On the first pass Keys > Scales showed 25 more pixels at the right edge. Two repeat runs gave only the footer band, so that was a transient. |

### Findings (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| R1 | Should | **On phones and tablets (≤1000 px), the keyboard and screen-reader order does not match what the reader sees.** `display:contents` plus `order` moves only the boxes; the DOM order is unchanged. I pressed Tab from "Play it again" at 390, 768 and 1000 px (fold-outs open). Focus went: Same sound, Why, Where this leads, **then back up** to the Gym, then Songs. The screen shows See it, Gym, Songs, Same sound, Why, Leads. A keyboard user on a tablet therefore jumps about 1,400 px down past the Gym, then back up. A screen reader on a phone (VoiceOver or TalkBack swipe) reads the explainer before the Gym. This is the WCAG 2.4.3 Focus Order and 1.3.2 Meaningful Sequence risk (Level A). The new check m in `interval_ui_test` tests only positions on screen, so it cannot catch this. | `.ivcols` markup and the ≤1000 px CSS | Put the sections in the DOM in the phone order: `.ivsee`, `.ivg`, `.ivsongs`, `.ivsame`, `#ivWhy`, `#ivLeads`. Drop `display:contents` and `order`. On desktop, place them with `grid-template-areas`: a left column (see, same, why, leads) and a right column (gym, songs, spanning rows). Add a Tab-order assertion to check m. |
| Q1 | Could | "a key signature never contains one". Wikipedia "Theoretical key" says such keys are "not normally used" because they would need a double sign in the key signature (G♯ major would need F𝄪). That is not quite "never". | `IVRARE` | "a normal key signature never contains one". |
| Q2 | Could | The note sits in `<dl>` as `<div class="ivinvnote"><dd>` with no `<dt>`. That grouping is invalid HTML: a `div` in a `dl` must hold a dt and then a dd. A screen reader may announce it as a definition with no term. | `#ivFacts` | Move the note out of the `dl` into a `<p>` right after it, or give it a visually hidden `<dt>`. |
| Q3 | Could | The clef now comes from the raised note, which is always at least G4, so **the bass clef never appears** (612 of 612 states are treble). Low states that used the bass clef before now sit on ledger lines in the treble: G3 with 2 lines, and C3 with 4 lines (C3 was already treble before). This is readable but busier for low intervals. | `cl` in `renderIntervals` | Choose the clef from the two written notes, as before, and let only the inverted chord use ledger lines. Or accept it and note it in the log. |
| Q4 | Could | Check m in `interval_ui_test` checks only bounding boxes, not focus order (see R1). | `tests/interval_ui_test.py` | After the DOM fix, assert that Tab from "Play it again" reaches the Gym before the strip at ≤1000 px. |

### Suites at dc2589d (independent run, one at a time)

| Suite | Result |
|---|---|
| content_lint | passed |
| interval_names_test | 12,754 checks, 0 failures |
| interval_ui_test (incl. m) | 10,528, 0 failures |
| unit_test | 1,237, 0 failures |
| ordering_test | 140, 0 failures |
| layout_test | 332 views, 0 findings |
| level_mark_test | 1,269, 0 failed |
| spelling_test | 169,251 checks, 0 failures |

The spelling_test total varies between runs because the Climbs capture count varies (see the previous re-check).

### Not checked in this re-check
- A real screen reader (the reading order above is reasoned from the DOM order).
- `tests/run_all` (left to the coordinator); real audio; Firefox and Safari.
- Other rooms at widths other than 1280 px.
- The full Wikipedia "Theoretical key" page: the direct fetch was blocked, so I used a mirror copy (wikiwand).

## Re-check at d76c1d2 (independent check, the fixes since dc2589d only)

- **Scope:** `git diff dc2589d..d76c1d2` (R1, Q1, Q2, Q3, Q4). I edited no code.
- **Verdict: CHANGES NEEDED.**
  - **1 Must (D1):** the R1 fix opened gaps between the left-hand sections on desktop.
  - **Q3 is not effective (Could, still open).**
  - **R1, Q1, Q2 and Q4 pass.**

### Item by item (independent check)

| Item | Result | Evidence |
|---|---|---|
| R1, source and Tab order | **PASS** | The page source is now See it, then the right-hand block (Gym, Songs), then Same sound, Why, Leads. I pressed Tab from "Play it again" with both fold-outs open at **390, 768, 1000, 1001, 1100, 1280 and 1440 px**. Focus visits Gym, Songs, Same sound, Why, Leads in that order at every width. That matches the phone order on screen (one column up to 1000 px) and is the natural order on desktop (left section, right column, then the rest of the left). No sideways scroll and no console errors at any width. |
| R1, desktop looks the same | **FAIL, see D1** | I compared the positions of the 6 sections against dc2589d at 1001, 1100, 1280 and 1440 px, in 5 states. They are identical when the left column is the taller one (A4 open, M3 open or closed). They change when the right column (Gym + Songs) is taller. The hairlines are still on See it, Same sound, Why and Leads (the `.ivcols>section/details` rule), and nothing appears on Songs. |
| R1, phone and tablet spacing | **PASS** | At 390, 768 and 1000 px the order is See it, Gym, Songs, Same sound, Why, Leads. With `row-gap:0` and the right block's 20 px margins, sections sit 20-60 px closer than at dc2589d: the Gym-to-Songs gap is 20 px tighter, and Same sound, Why and Leads 20 px tighter each. The screenshots look even and uncramped. |
| Other rooms | **PASS** | Pixels at 1280 px against `main`, 10 views: the only difference is the footer version band (0.56 to 0.57). |
| Check m (Q4) | **PASS** | m now asserts that the source order is the reading order and that the Gym's controls come before the strip and the fold-out in Tab order, at every width. I planted a fault on a copy (Gym and Songs moved back after the trail in the source). m then failed 14 times, with clear messages at 390 and 768 px and the other widths. |
| Q1 | **PASS** | The text now reads "... and a normal key signature never contains one." The hash re-pin is deliberate: d76c1d2 changes `IVRARE` and `IVALT_HASH` in the same commit, and `interval_names_test` p passes. |
| Q2 | **PASS** | `#ivFacts` children: 5 × `DIV: DT, DD`, which is a valid `dl` grouping. The new `<dt class="ivvh">What an inversion is</dt>` is 1×1 px, absolutely positioned and clipped, so a screen reader announces a term while the reader sees nothing. No layout shift: the facts and See it positions are unchanged against dc2589d at every desktop width. |
| Q3 | **NOT EFFECTIVE (Could, still open)** | The new rule `hi<57 && up8.midi<=64` can never be true. hi < 57 happens only going up from G, G♯ or A♭ (lower note 55 or 56), and then the raised note is at least 67. All **612 of 612** states still draw the treble clef. The lowest written notes are still C3 and D♭3 (C going down), on 4 ledger lines. The pitches and the inversions are still right: I re-ran the music21 sweep on 612 states and found 0 errors. | 

### Findings (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| D1 | **Must** | **Desktop rows stretch: gaps open between the left-hand sections.** `.ivright` spans grid rows 1-4. When it is taller than See it + Same sound + Why + Leads, the grid shares the extra height among those 4 auto rows, and each left section sits at the top of a taller row. Example at 1280 px, G♭ M2 with the fold-outs closed: Same sound moves down 62 px, Why 124 px and Leads 186 px against dc2589d, leaving three empty bands about 62 px tall in the left column. Screenshots before and after: `/tmp/icw/gb.png`, not committed. Across 3 starts × 12 intervals × fold-out closed or default, **12 of 72 states at 1280 px and 18 of 72 at 1100 px** have the stretch: M2, m3 and P4, plus others from F♯ and B♭. Worst case: 162 px of extra space spread over 3 gaps. The approved lean design (L144) had no such gaps. Neither layout_test nor check m catches it. | `.ivcols` desktop grid | Give the grid a last flexible row that takes the extra height: `grid-template-rows:repeat(4,auto) 1fr`, with `.ivright{grid-row:1/span 5}` (or `1/-1` with explicit rows). Then the left sections stay packed at the top. Add a check: at ≥1001 px, the gap between See it, Same sound, Why and Leads is 0 px, including for a tall right column such as G♭ M2. |
| Q3 | Could (open) | The clef rule cannot choose the bass clef (see above). | `cl` in `renderIntervals` | Use `hi<57` (as before the inversion was added) and let the inverted chord sit on ledger lines above the bass stave. Or drop the condition and record that treble is always used. |

### Suites at d76c1d2 (independent run, one at a time)

| Suite | Result |
|---|---|
| content_lint | passed |
| interval_names_test | 12,754 checks, 0 failures |
| interval_ui_test (incl. new m) | 10,544, 0 failures |
| unit_test | 1,237, 0 failures |
| ordering_test | 140, 0 failures |
| layout_test | 332 views, 0 findings |
| level_mark_test | 1,269, 0 failed |
| spelling_test | 169,255 checks, 0 failures |

The spelling_test total moves between runs with the Climbs capture count (see the earlier re-check).

### Not checked
- A real screen reader. The order is reasoned from the source and checked with Tab presses.
- `tests/run_all` (left to the coordinator); Firefox and Safari; real audio.
- Other rooms at widths other than 1280 px.

## Re-check at 598a685 (independent check, the D1 and Q3 fixes only)

- **Scope:** `git diff d76c1d2..598a685`. The change is CSS only: a 5th `1fr` grid row, `.ivright` spanning 5 rows, and rows reset on phones. The clef is now a constant 'treble'. The zero-gap assertion was added to check m. I edited no code.
- **Verdict: PASS for D1 and Q3. 0 Musts remain.**
  - This sweep found one older defect, **N5 (Should)**: some 8-letter rows in step 1 push the page sideways on phones.
  - It was not caused by this fix; the same overflow is present at d76c1d2.

### Item by item (independent check)

| Item | Result | Evidence |
|---|---|---|
| D1, no gaps | **PASS** | Swept every state at 1001, 1100, 1280 and 1440 px: 17 starts × 12 intervals × Up/Down/Together × fold-out open/closed × trail open/closed = 2,448 states per width. The largest gap between See it, Same sound, Why and Leads is **0 px in all 9,792**, including G♭ M2 with everything closed. |
| D1, page height and Songs | **PASS** | In the same 9,792 desktop states, the Songs and Gym positions, the `.ivcols` height and the page height are **identical to dc2589d**, the last build before the R1 restructure. So desktop looks exactly as it did before R1. |
| Phone and tablet unchanged | **PASS** | At 390, 768 and 1000 px, 2,448 states each: positions and heights are identical to d76c1d2. |
| Tab order unchanged | **PASS** | The fix changes CSS only. The page source order is the same as at d76c1d2, where I confirmed Tab order at 7 widths. Check m (source order and Tab order) still passes. |
| Zero-gap check bites | **PASS** | On a copy I reverted D1 (no 5th row, span 4). `interval_ui_test` then failed check m 4 times with clear messages ("m: 1280px gaps between the left sections in 1 states, e.g. ['Gb M2 false 10']", and at 1024 and 1100 px). The check covers only Up and two fold states, so it finds fewer cases than my sweep (see Q5), but it catches the regression. |
| Q3, clef | **PASS** | The clef is now an explicit 'treble', and the dead condition is gone. The music21 sweep was re-run on all 612 states: inverted chord, labels and inversion note, 0 errors; treble in 612/612. |
| Other rooms | **PASS** | Pixels at 1280 px against `main`, 10 views: the footer version band is the only difference. |

### Findings (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| N5 | Should | **Sideways scroll on phones in step 1 of the fold-out.** It happens for M7 from a black-key start going down or together. Step 1's letter table then has a row such as "C♯ to the C double sharp below", whose long label (lengthened by the C6 octave cue) puts the 8 letter tiles past the right edge. Example: at C♯, M7, down, 390 px, fold-out open, the page is 449 px wide and the letters "D C" are cut off (screenshot `/tmp/icw/sw.png`, not committed). Seen in 25 of 2,448 states at 390 px (page 432-452 px wide) and 6 at 768 px (769-771 px wide). All are M7 with the fold-out open, from C♯, D♭, D♯, E♭, F♯, G♭, G♯, A♭, A♯ and B♭. The numbers are identical at d76c1d2, so this fix did not cause it. Check k missed it because it tests only a few states. | `.ivletters` at ≤760 px | Let the letter cells wrap on the phone: give the row `flex-wrap`, or put the letters on their own line under the label. Add check k states: M7 down from C♯ and D♯ with the fold-out open, at 390 and 768 px. |
| Q5 | Could | The new zero-gap check covers Up only, and the fold-out default or open. My sweep found the D1 regression also in Down/Together and with the fold-outs closed. | check m | Add Down and A4 with the fold-out closed to the loop. |

### Suites at 598a685 (independent run, one at a time)

| Suite | Result |
|---|---|
| content_lint | passed |
| interval_names_test | 12,754 checks, 0 failures |
| interval_ui_test (incl. zero-gap m) | 10,548, 0 failures |
| unit_test | 1,237, 0 failures |
| ordering_test | 140, 0 failures |
| layout_test | 332 views, 0 findings |
| level_mark_test | 1,269, 0 failed |
| spelling_test | 169,290 checks, 0 failures (the total moves between runs with the Climbs capture count) |

### Not checked
- `tests/run_all` (left to the coordinator); a real screen reader; Firefox and Safari; real audio.
- Other rooms at widths other than 1280 px.

## Re-check at 6b18e55 (independent check, the N5 fix only)

- **Scope:** `git diff 598a685..6b18e55`. Two CSS rules let the step-1 letter rows wrap: one inside `@media (max-width:1000px)`, one inside the ≤760 px block. Check n was added to `interval_ui_test`. I edited no code.
- **Suites:** as the coordinator asked, I ran only `interval_ui_test` plus my own measurements, because `tests/run_all` was running on this machine.
- **Verdict: PASS. 0 Musts, 0 Shoulds remain; 2 new Coulds.**

| Item | Result | Evidence |
|---|---|---|
| No sideways scroll | **PASS** | Swept 17 starts × 12 intervals × Up/Down/Together = 612 states per width, at **390, 600, 761, 768, 900 and 1000 px**. In each state I rendered twice so the "Why" fold-out was really open (verified: 0 states closed). The overflow (`scrollWidth − clientWidth`) is **0 in all 3,672 states**. The same sweep found 25 states at 390 px and 6 at 768 px before the fix. |
| Wrapped rows read well | **PASS (one Could)** | Screenshots of the worst cases: C♯ M7 down at 390 px, G♯ M7 down at 768 px, B♭ P8 up at 390 px and D♯ M7 together at 600 px (`/tmp/icw/n5c.png`, not committed). Nothing is cut off and every label is readable. The 8-letter runs break in the middle at 390 px ("C B A G" then "F E D C"; also "B C D E F G" then "A B" for every black-key P8). At 768 px the label wraps too ("G♯ to the G double / sharp below"). See Q6. |
| 44 px tap targets | **PASS** | At 390 and 600 px, 0 buttons, links, summaries or tick labels are under 44 px tall in all 1,224 states. From 761 px up, 11 controls per state are under 44 px (pills 40 px, trail links 23 px). That is the long-standing desktop and tablet behaviour (the 44 px rule is for phones, ≤760 px) and is unchanged by this fix. |
| Desktop unchanged | **PASS** | Both new rules sit inside `@media (max-width:1000px)` (line 2017 on), so nothing changes at 1001 px and up. The D1 sweep at 598a685 already covered desktop. |
| Other rooms | **PASS** | Pixels at 1280 px against `main`, 10 views: the footer version band is the only difference. |
| Check n bites | **PASS (one Could)** | On a copy with 598a685's `index.html` (the fix taken out), `interval_ui_test` failed n twice: "n: 390px sideways scroll with the fold-out open in 10 states, e.g. ['C# M7 down +59', ...]" and "768px ... 3 states". On 6b18e55, `interval_ui_test` gives **10,553 checks, 0 failures**. |

### New findings (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| Q6 | Could | On the phone, an 8-letter run wraps in the middle of the letters ("C B A G / F E D C"), so a beginner counts across two lines. This is common: every black-key octave wraps at 390 px. The 8 tiles need only about 184 px, so they would fit on a line of their own. | `.ivletters` at ≤760 px | Give the letters their own full-width line on the phone: label, then the letters, then the count. |
| Q7 | Could | Check n leaves the fold-out closed in the "Up" states. It sets `IVUI.why=true` and renders once, but `renderIntervals` resets `IVUI.why` whenever the interval changes, and Up is the first direction tried for each interval. So the Up states are tested with the fold-out closed (A4 apart). That is why it found 10 of the 25 states at 390 px (no "up" cases). It still bites. | check n | Render once, set `IVUI.why=true`, render again (or reset `IVUI.k`), and assert `$('ivWhy').open`. |

### Not checked
- The other 7 suites. They were left to the coordinator's `tests/run_all`, which was running on this machine.
- A real phone; Firefox and Safari; a screen reader.

## Re-check at d53dd5c (independent check, the full-gate fix only)

- **Scope:** `git diff 6b18e55..d53dd5c`.
  - (a) score_measure_test divides by an approved `.ivzoom` (1.5 or 1.2) and flags any other zoom.
  - (b) A media rule sets the See-it stave to zoom 1.2 at 1001-1180 px.
  - (c) New check o in `interval_ui_test`.
- **Suites:** as asked, I ran only `score_measure_test`, `interval_ui_test` and my own measurements. I edited no code.
- **Verdict: PASS. 0 Musts, 0 Shoulds; 1 new Could (Q8).**

| Item | Result | Evidence |
|---|---|---|
| (a) The standard is not weakened elsewhere | **PASS** | The zoom divisor applies only to frames inside `#kp-intervals .ivzoom`. Every other score is measured with Z = 1, exactly as before. Faults planted on copies: **fz1**, the strip's `.ivzoom.sm` set to 1.3, was caught as "Z unapproved zoom 1.3" in 6 scores at 1440, 1024 and 390 px (its staff-space alone would have passed, since 7.8 / 1.3 = 6). **fz2**, a non-interval score enlarged (`#room-seed .sframe svg.vfx{zoom:1.2}`), was caught as "S staff-space 7.20 px, want 6" in the Chords room at all 3 widths. On d53dd5c: **288 scores measured, 0 with findings, 0 page errors.** Note: the text rule (at least 11 px on screen) still measures screen size, which is the reader's real size, so a zoomed label cannot pass below 11 px on screen. |
| (b) No stave frame scrolls | **PASS (one Could)** | I swept 17 starts × 12 intervals × Up/Down/Together × fold-out open and closed = 1,224 states per width, checking the fold state each time. At **1024, 1100, 1180, 1181, 1280 and 1440 px**: no `.staff` frame scrolls, no sideways page scroll, no stave label outside the stave box, and the stave never overlaps "Play it again". **0 problems in 7,344 states.** The zoom is 1.2 up to 1180 px and 1.5 from 1181 px. **At 1001 px** the See-it stave (427 px) is 5 px wider than its column (421 px) in all 1,224 states. See Q8. |
| See-it stave at 1001-1180 px | **PASS** | Screenshots of A♯ M7 together at 1001, 1100 and 1180 px: all four labels are clear ("start", "M7", "together", "inverted m2"), the Play button sits below with no overlap, and pitches and accidentals are right (G𝄪4 and A♯4 make m2). |
| (c) Check o bites | **PASS** | On a copy with (b) removed (fz3), `interval_ui_test` failed o in 612 states at both 1024 and 1100 px, and `score_measure_test` reported "O scrolls sideways by 60 px" at 1024 px. On d53dd5c, `interval_ui_test` gives **10,558 checks, 0 failures**. |
| Other rooms | **PASS** | Pixels at 1280 px against `main`, 10 views: the footer version band is the only difference. |

### New finding (independent check)

| ID | Pri | Finding (evidence) | Where | Proposed fix |
|---|---|---|---|---|
| Q8 | Could | **At 1001-1004 px the See-it stave is still a few pixels too wide.** At 1001 px it overflows by 5 px. The engine marks the frame `scrolls` and prints its scroll hint above the stave ("bar (US: measure) 1 of 1 · scroll →"), and the right end of the stave is cut. Screenshot `/tmp/icw/so_1001row.png`, not committed. By 1005 px the overflow is 2 px with no hint, and from 1010 px it is 0. The band is only about 4 px wide in viewport width, so few real screens will hit it. Check o and score_measure_test do not test 1001 px (their widths start at 1024). | `.ivzoom` at 1001-1180 px | Give `.ivzoom` `max-width:100%` with a width that fits the left column at 1001 px, or start the two-column layout a few pixels later. Add 1001 px to check o. |

### Not checked
- The other suites (pageerrors_test was running; the coordinator reports the full gate).
- A real device, Firefox and Safari, a screen reader.
