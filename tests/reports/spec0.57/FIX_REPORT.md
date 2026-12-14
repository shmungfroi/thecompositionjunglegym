# 0.57 fix pass after IC_057 (15 Dec 2026)

- Branch `057-interval-names`. Started from `ab65ea4` (the IC_057 report). Fix commits: `e5b8836` (index.html), `f774659` (tests, hash pin, sources), `d696f4f` (spelling_test, STATUS), then this report.
- Fixer: Opus, working alone on `index.html` and the tests. **Every check below is a self-check.** The fixes have NOT had an independent re-check.
- The finding ids are from `IC_057_INDEPENDENT_CHECK.md`. `index.html` functions named are in the intervals block (`/* ---------- intervals ---------- */`).

## Findings -> change -> test

| ID | What changed (file, function or data) | Test that covers it (self-check) |
|---|---|---|
| M1 | `index.html`: new `ivQualWhy(x)` with `IVPREF`/`IVMAJ`; new IVEXPL text `semis`, `written`, `refP`, `isP`, `isMm`, `more`, `fewer`; `ivSpellInfo` step 2 now gives the normal size for the number and the plain comparison, for this page's spelling AND each written alternative (mock-up pattern): "A 4th is normally 5 semitones (perfect), so 6 is one more: a stretched 4th, called augmented. Written C to G♭, the letters make a 5th. A 5th is normally 7 semitones (perfect), so 6 is one fewer: a squeezed 5th, called diminished." For 2nds/3rds/6ths/7ths: "A major 3rd has 4 semitones and a minor 3rd has 3, so 4 makes it major." "is 6. 6 semitones" is gone. | `interval_names_test` check **m**: all 17 start pads × 12 sounds × 3 directions, every spelling (main + alternatives): the reference size (from music21) is in the text, the one more / one fewer / two more wording matches, the quality word matches music21's name; plus the exact C A4 sentence. |
| S1 | `IVRARE(from,need,why)`; strip render builds the reason from the notes drawn: "From F, this spelling needs A double flat, so it turns up only in very chromatic passages ..." `reason` in IVALT is now only the closing clause. | `interval_ui_test` **s1** (all 612 strip states): the reason with the drawn start and doubled note shows exactly when 'Very rare' shows; no "Written from C" anywhere. |
| S2 | Strip render: one quiet line (`.ivnote.ivdbl`, `data-ivdbl`) "A double flat lowers a note by two semitones." / "A double sharp raises a note by two semitones." when any shown spelling that is not 'Very rare' (this page's own spelling included, e.g. D♯ up to F double sharp) uses a double sign; once per strip. The dead d7 `reason` is deleted. | `interval_ui_test` **s2** (all 612 states: exact text expected from the drawn spellings, no "rare"); `interval_names_test` **o** (d7 has no reason). |
| S3 | Orphan `}` after the C5-5 comment deleted (comment kept). | CSSOM self-check against `main` 6d9aa95: both list 6 `.search` rules (3 top level), identical, including `.search { min-width: 0px; }`. Pinned in `interval_ui_test` **s3**. |
| S4 | `IVALT.A4[0].when`: "The name follows the letters: composers choose the spelling that shows where the notes go next." `ctx`: "For example, F♯ rises to G and G♭ falls to F." | `interval_names_test` **o** + **p** (hash); theory checked by hand (F–B / B–F resolutions, W-TT). |
| S5 | IVALT entries split into `when` (one short plain lead, no scale/chord/key words) and `ctx` (optional, quieter, 13 px muted) holding the scale/chord context. IVRARE says "music almost never needs one". Two-figure strips now use two columns (`.ivsames.n2`), so the A4 caption is 2 + 1 lines at 1280 px. | `interval_names_test` **o** (lead ≤ 110 characters, no scale/chord/key words, ctx one sentence, no "key signature"); `interval_ui_test` **s5** (captions equal the data; A4 caption under 4.2 lines at 1280 px). Screenshots looked at. |
| S6 | A2 `ctx`: "... which gives the scale its tense, stretched sound." | `interval_names_test` **o** (no "exotic"). |
| C1 | Step 2 heading `<h4 data-notm>`. | `interval_ui_test` **c1**: "(US: half steps)" once in step 2. |
| C2 | `IVEXPL.nick.A4`: "three whole tones (six semitones)". The app's term pass adds "(US: whole steps" inside the same bracket, so it reads "three whole tones (US: whole steps; six semitones)". | screenshot (self-check); hash **p**. |
| C3 | `IVEXPL.a4move(...)` + new `ivResolve(a,b,c)`: step 3 for A4 is built from the notes shown: "Written C to F♯, the two notes usually move apart by a semitone each, C to B and F♯ to G, opening out to a 6th. Written C to G♭, they usually move together, C to D♭ and G♭ to F, closing in to a 3rd." | `interval_names_test` **n**: every start pad × 3 directions, music21 checks each move is a minor 2nd to the next letter, A4 opens to a 6th (8 semitones), the other spelling closes to a 3rd (4 semitones), and the text names those notes. |
| C4 | `IVEXPL.unavailable` and new `unavailableAll`: "would need three sharps or flats on one note". | `interval_names_test` **d**, `interval_ui_test` **b**. |
| C5 | d3 `ctx`: "Most often met when the notes of an augmented 6th chord are turned upside down." d6 `ctx`: "Met only in very chromatic writing." (The d6 lead keeps the example A♯ up to F.) | hash **p**; theory by hand (d3 is the inversion of A6). |
| C6 | New `ivTo(a,b)`; sub-line, strip labels, step-1 table and steps 1-3 say "C up to the C above" / "C down to the C below" / "C and the C above together" for a same-letter octave (also d8 such as C♯ to the C double sharp below). | `interval_ui_test` **c6**; `spelling_test` (sub-line and step 1 for every start, updated to expect the cue). |
| C7 | Trace `background-position` x 190 px -> 24 px on `#kp-intervals::before` (keeps every numeral of the 600 px and 470 px tiles clear of the left edge). | `interval_ui_test` **c7** (computed style); screenshots at 1280 and 390 px looked at: no cut numerals at the left edge. |
| C8 | Picker cells get a roving tabindex (selected = 0, others -1; arrows move it): the listbox is one tab stop. 761-1024 px: split black-key start pads are 44 px each (stacked). | `interval_ui_test` **c8** (one tab stop at L1/L3/L7, after the arrows, one Tab reaches Up; pads ≥ 44 px at 768 and 1024 px). |
| C10 | `renderGymUI`: "Not quite. It was an augmented 4th ..."; Sing it back: "Sing a minor 2nd up ...". | `interval_ui_test` **c10** (both modes); `interval_names_test` **c** (grammar of wrong-answer feedback at Levels 1-7). |
| C12 | `interval_ui_test` Gym block wrapped in try/except with a named failure. | Fault injection (self-check): `gymLabel` planted back to "Tritone" in a copy -> `interval_ui_test` gives 1 named failure "j: the Gym could not be driven: ..." and exits 1, no traceback. |
| C13 | `interval_names_test` **p** pins a SHA-256 of the text from `/* IVALT-BEGIN` to `/* IVALT-END */` (IVRARE, IVALT, IVEXPL, IVTRAIL). How to update is in the test's docstring: review the wording, then copy the 'now' hash from the failure into `IVALT_HASH`. | the check itself; confirmed it failed while the hash was unset. |
| C14 | Step-1 table: "four letters, so it is a 4th" (and step 1 text "That is four letters"). Phone: trail numbers `line-height:44px`, plain-text steps 44 px flex boxes, so numbers sit level with their text. | `interval_ui_test` **c14** (390 px); `spelling_test` (count in words). Phone screenshot looked at. |
| IV13 | Footer "0.56" -> "0.57" (no test asserted the version string). STATUS.md 0.57 entry. Decision log NOT edited (main session). | grep; content_lint passes. |

Not changed, as instructed: **C9** (phone Gym order) and **C11** (Gym chips by level: 7 / 10 / 12) are open questions for Justin. Ladders and climbs untouched (OQ-IV1).

## Suites (run one at a time; not `run_all`)

`index.html` is identical on `f774659` and `d696f4f` (only spelling_test and STATUS.md changed between them).

| Suite | Commit | Result |
|---|---|---|
| interval_names_test | f774659 | 12,752 checks, 0 failures |
| interval_ui_test | f774659 | 10,509 checks, 0 failures |
| content_lint | f774659 | passed |
| unit_test | f774659 | 1,237 checks, 0 failures |
| ordering_test | f774659 | 140 checks, 0 failures |
| layout_test | f774659 | 332 views, 0 findings, 0 page errors |
| level_mark_test | f774659 | 1,269 checks, 0 failed |
| spelling_test | d696f4f | 169,309 checks, 0 failures (first run on f774659 failed 442 checks: it still expected "That is 4 letters" and "C up to C"; test updated for C6/C14, rerun clean) |

## Screenshots looked at (self-check)
A4 from C at 1280 px (whole tab); F + M2 Up (the rare case: "From F, this spelling needs A double flat"); M6 from C (d7 with the neutral double-flat line, no "rare"); P8 from C with the fold-out open ("C to the C above"); A4 at 390 px (strip, fold-out, trail numbers); picker at 768 px (44 px split pads). Captions read plainly; the A4 strip caption is 3 lines.

## Not run / gaps
- No independent re-check of the fixes (needed before merge).
- `tests/run_all` and suites not named in the brief were not run (2-core machine).
- spelling_test reports 169,309 checks against IC's 169,337; I did not trace the 28-check difference (0 failures either way).
- Step 3 and the strip also get the app's automatic "(US: half step)" bracket where "semitone" first appears in those blocks (L63); only step 2 was asked to show it once.
- Wording sources: no new pages fetched; changes are paraphrases of the sources already listed, recorded in `IVALT_SOURCES.md` (addendum). The 'stretched / squeezed' wording is the approved mock-up's.
- Real audio, screen readers, Firefox/Safari not checked.

## Open questions for Justin
C9 (move the Gym above the fold-outs on the phone?), C11 (confirm 7 / 10 / 12 chips by level), OQ-IV1 (ladders and climbs), and the design skill still naming the app "The Composition Lab".
