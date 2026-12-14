# 0.57 step 2: UI report (Fable builder)

STEP 2 · The Jungle Gym 0.57 · 14 Dec 2026
Read: spec ✓ register ✓ (incl. L143 amendment) · decision log L141-L144 ✓ · mock-up notes, mockup.html and the four approved screenshots ✓ · step 1 engine report ✓ · skills: shmungfroi-design, frontend-design, build-method ✓
Gate: build (UI) · Approved by: Justin 14 Dec 22:09, L144 "yes to all"
Routing: UI Fable (this agent, working alone on index.html) · engine Opus (step 1, done) · check: one independent check after merge (NOT yet run) · unavailable: none
Open questions touching this step: OQ-IV1 (ladders and climbs untouched, as ruled).

Branch `057-interval-names`. Code commit **5c1b398** (all suites below ran on it); this report is in the commit after it (docs only).
Every check in this report is a **self-check** by the builder. No independent check has been run.

## What was built, per register id

| Id | Done | Where (index.html) |
|---|---|---|
| IV4 (full form) | The name is the one loud thing: "augmented 4th (A4)" in 62 px Poiret One with "(d5)" in smaller parentheses, and the pill `IVEXPL.pill` beside it, for A4 only. Every other interval shows its name and code, and a quiet pill "Other names for this sound" only when `ivAlt()` gives at least one spelling that can be written from the chosen start. Both pills open the fold-out, scroll to it and move focus to its summary. The "(d5)" is read from `IVALT`, not typed. | `renderIntervals`; `#ivName`, `#ivCode`, `#ivAlso`, `#ivPill` |
| IV5 B (strip) | "Same sound, other spelling", always visible: this page's spelling first, then every `ivAlt()` result from the same start note and direction, each with a small stave (`drawLine`), name, "C to F♯" label from the real notes (double signs in words), and the `when` sentence; one button "Hear both / all three: they sound the same" plays this spelling and then each other one with `ivPlay`. A spelling that would need three accidentals gets one plain line with the engine's reason and no stave. When no other spelling can be written, one plain line says so and there is no Hear button. "Very rare" and `alt.reason` ("Why is the ... so rare?") show only when `dbl` is true from this start AND `how==='rare'`; d7 is never labelled rare. | `renderIntervals`; `#ivSame` |
| IV5 C (fold-out) | `<details id="ivWhy">` "Why the same interval is called different things": three numbered steps from `ivSpellInfo` (titles and text are the engine's). Step 1 adds a letter table for this spelling and each available one; step 2 a small keyboard lit from `keys` with the semitones numbered from the start note, and `nick` for A4 only; step 3 the engine's text. Open by default only for A4; once the reader opens or closes it, that choice holds until they pick another interval. | `renderIntervals`; `#ivWhyBody` |
| IV5 D / L143 trail | `<details id="ivLeads">` "Where this leads", closed by default: the 5 `IVTRAIL` lines, numbered. Steps with a target are real links (`location.hash=room;room(room)`, and `KS.tab=tab;renderKeysRoom()` for Keys tabs); steps with `target:null` (enharmonics, notation) are plain bold text, no dead link. | `#ivTrail`, click handler |
| IV6 (UI) | "Play it": Up / Down / Together (selected one carries a tick and a gold ring), with the two lines "Melodic means ..." and "Harmonic means ..." in `#ivDefs`. "Play it again" under the stave. | markup, `renderIntervals` |
| IV11 / L144 | Five cards became one page parted by hairlines; only the Aural gym is a card. Picker: start pads (plain letters, gold ring) and ONE row of the 12 cells in size order with code, plain name and a small numeral for later levels, plus one line explaining it (the line shortens to "Smallest to largest." when nothing is ahead). Facts in four short columns (Semitones, In solfa, Inverts to, How it sounds). Flat two-octave keyboard drawn as SVG, both notes marked by a labelled dot (clicking a key still plays it); one tight octave on phones. Song starters as a quiet list (song, artist and year, where, "Find it on YouTube"); the bracketed source notes are no longer shown. Trace at .07 on this tab. All new CSS is one block at the end of the style element and every rule starts with `#kp-intervals`. | CSS block "0.57 step 2 (IV11, L144)"; `#kp-intervals` markup |
| Aural gym (IV3 UI) | Card head: "Aural gym" left, the tally right (the Ear Lab's `earTallyHTML`, restyled only inside this tab: 24 px numeral, a muted "streak 3, best 5" line). Tabs "Hear it, name it" / "Sing it back" (role=tab). Up / Down / Together ticks, "Start" / "Next interval" (the one filled button), "Hear it again", 12 chips (the right answer gets a tick and gold ring; a wrong pick is struck through, with an aria-label), feedback names the interval once with solfa and "(also written d5)" for A4. Sing it back: voice choice, Start / Next, Starting note, Hear the answer, a flat pitch meter. Scoring, streaks, microphone pitch detection, the MICFAIL message and the `cjg_kgym` localStorage tally are the engine's own code, untouched: only the HTML that `renderGymUI` writes changed. | `renderGymUI` |
| Keyboard and focus | Picker cells keep `role="option"` / `aria-selected` inside a `role="listbox"`; new: arrow keys, Home and End move focus along the row; Enter or Space selects; focus is put back on the same control after every re-render (picker, pads, Play it, Gym), which the old tab did not do. 2 px gold-hi focus ring on every control. | `ivKeep`, keydown handler |

New explainer copy: five short strings added to `IVEXPL` inside the IVALT-BEGIN/END block (`other`, `thisPage`, `veryRare`, `rareQ`, `only`). Nothing else was added to the data. No engine behaviour was changed; no engine bug was found.

## Screenshots (tests/reports/spec0.57/step2/; retake with `shots.py <repo> <outdir>`)
`before_A4.png` (the tab before this step) · `A4.png`, `m3.png`, `P5.png` (1280 px, from C) · `Db_P5_triple.png` (D♭: diminished 6th cannot be written, plain line) · `Fs_M6_down.png` (F♯ down: d7 needs a double sharp, not labelled rare) · `Gs_M6_d7.png` (G♯: the everyday d7) · `A4_gym_answered.png`, `gym_wrong_L7.png`, `gym_sing.png` · `A4_1100.png`, `A4_1440.png`, `A4_768.png` · `A4_phone.png`, `Db_P5_phone.png` (390 px).
I looked at these over three rounds. Fixed along the way: staves too small (now drawn 1.5x and 1.2x), staves with a double sign turning into the engine's scroll frame, a phone sideways scroll of 20 px from the stave, a stray pill border round the step-2 keyboard (class clash with `.mini`), letter rows wrapping at 1100 px, "Hear all four" said for three spellings, the selected cell's plain name going bold.

## Suites run (all on commit 5c1b398, by this agent)
| Suite | Result |
|---|---|
| content_lint | pass (all sections, incl. interval_names) |
| interval_names_test | pass, 5859 checks, 0 failures (4 fewer than step 1: the "empty New band" note is not checked at Levels 4-7 because the picker has no bands now) |
| interval_ui_test (new, registered in tests/run_all after interval_names_test) | pass, 9258 checks, 0 failures. Fault injection on a copy (a code beside every name, d7 tagged rare, fold-out always open, a 40 px phone control, dead trail links, an unscoped CSS rule) gave 489 failures across checks a, b, d, e, f, i, l: the test bites |
| ordering_test (edited: the `ivList` row removed, L144 supersedes banding for this picker; size order is checked in interval_ui_test h) | pass, 140 checks, 0 failures |
| unit_test | pass, 1237 checks, 0 failures |
| layout_test | pass, 332 views, 0 with findings, no page errors |
| level_mark_test | pass, 1269 checks, 0 failed |
| spelling_test (edited: section I reads the four fact columns by name, and the number from step 1 of the fold-out) | pass, 169277 checks, 0 failures (429 s) |

Other self-checks
- **No other room changed:** full-page screenshots of Scales, Circle, Chord Library, Ear Lab and Voices at 1280 and 390 px, before (d18b0c5) and after: 10 of 10 pixel-identical. Note: the Chord Library page at 1280 px comes out at one of two heights (2647 or 2671 px) at random on BOTH the old and the new build (6 loads each); I compared a matching pair. That flicker is older than this step and is not fixed here.
- **Widths:** no sideways scroll at 390, 768, 1100, 1280, 1440 px in four states each (interval_ui_test k). **Phone:** every button, link, summary and tick label is 44 px or taller in those four states (f).
- **Contrast** (same colour tokens as the mock-up; figures carried from MOCKUP_NOTES, where they were computed, and the checker re-computed muted 6.17:1 and gold-hi 13.12:1 on the card): ivory 15.4:1, ivory2 12.8:1, muted 6.5:1, gold 8.3:1 on the page; on the Gym card 14.7, 12.3, 6.2; black on the gold button 8.3:1. All above 4.5:1.
- **Design checker** (`check_design.py --lab composition`): whole app **15 PASS, 2 FAIL, 14 WARN** (before this step 14 / 3 / 14: the trace check now passes). The two FAILs are app-wide and older than this step: retired function colours elsewhere in the app, and the page title "Composition Jungle Gym" (the checker wants "The Composition Lab"; the app name is The Jungle Gym per L139; not changed, as instructed). Rendered tab alone (the 0.57 CSS plus the tab's markup): **21 PASS, 2 FAIL, 7 WARN**; its two FAILs are the app's `:root` token line, which still defines the old red and green that this tab does not use, and the same name check. Outputs: `step2/design_check_app.txt`, `step2/design_check_tab.txt`.

**Not run:** tests/run_all (the full gate), pageerrors_test, earlab_ui_test (its Keys tally check reads text I kept, but I did not run it), terms_test, transport_test, sound_test and every other suite not listed above. No listening by ear, no real phone or tablet, no screen reader, Chromium only. No light theme (the app has none).

## Self-check against the brief, item by item
1 lean layout as the mock-up ✓ (deviations below). 2 strip for every interval, pad and direction, unavailable line, rare rule, d7 never rare, "no alternative" line ✓ (test b, 612 states). 3 fold-out: three steps from `ivSpellInfo`, keyboard lit from `keys`, no key/circle words in the steps, closed except A4, `<details>`, nickname only in step 2 of A4 ✓ (d). 4 trail closed, 5 lines, real links navigate, null targets plain ✓ (e). 5 Gym: behaviour kept, one quiet tally, 12 chips, A4 chip, feedback once ✓ (j, plus interval_names_test c at Levels 1-7). 6 phone ✓ (f, k). 7 tokens, trace .07, no gradients, glow or emoji, focus ring, reduced motion, scoped CSS ✓ (l, g). 8 tests ✓.

## Deviations from the approved mock-up
1. **Fold-out step titles and text are the engine's** ("The number counts letter names", "The quality counts semitones", "Same keys, different spelling"), not the mock-up's draft wording, as the brief required.
2. **The first figure in the strip says "The name this page uses."** The mock-up gave it a context sentence; the engine has no `when` for the main spelling.
3. **Black-key start pads are two buttons** (C♯ over D♭), not one: the app has 17 start notes. On phones they become 17 separate 44 px pads.
4. **One "Why is the ... so rare?" paragraph per rare spelling** (P5 from C shows two), from `alt.reason`; the mock-up merged them into one.
5. **Staves** are the app's engraver enlarged with CSS `zoom`, so they are a little smaller than the mock-up's static ones, and strip staves show minims (half notes), not semibreves.
6. **Gym tab label** reads "Hear it, name it" (the mock-up's wording; the old label used a middle dot).
7. **Content warnings** on songs read "Check first: mature themes." in quiet text (the mock-up did not draw them; the old red badges would break the palette).
8. Between 761 and 1000 px the picker is two rows of six.

## Gaps and honest notes
- **The app's term glossary adds "(US: half steps)"** inside step 2's title and text and "(US: measure)" in a song line. That is the app-wide L63 behaviour, not new, but it makes step 2 wordier than the mock-up.
- **`alt.reason` always says "From C it needs ..."** even when the reader started on another note (for example D with a rare spelling). True, but off the point. Engine data; left alone.
- **d7 from F♯ going down** shows a double sharp while its `when` sentence says "no double accidental is needed" (it is talking about G♯ up to F). Not labelled rare, per the ruling. Engine wording; worth a look by Justin.
- **Doubly augmented 4th from D♭** (D♭ to G♯) needs no double sign, so by the rule it carries no "Very rare" label, though its `when` sentence still says you will almost never see it.
- **CSS `zoom`** on the staves needs Firefox 126 or later; older Firefox shows the staves at the app's normal small size (nothing breaks).
- **Footer still reads 0.56**, STATUS and the decision log are not updated (IV13, for the end of the build). The design skill's name fix (L144 point 4) is not part of this step.
- **Trail step 1 goes to the Chord Library room** (`seed`), the engine's target for the register's "Chord Lab".
- Old CSS for this tab (C5-5 phone rules) was removed and replaced by the scoped block; `#ivType` was taken out of the shared `#ksType,#ivType` rule. Shared classes that other rooms use (`.kqhead`, `.gtabs`, `.istart`, `.ip`) are untouched but no longer used by this tab.
- Desktop tick labels in the Gym are 32 px tall, as in the mock-up (44 px on phones).
- Leftover unused code from before (`lvReveal` call removed from this tab only; `IVUI.timers` cancels a running "Hear both" on re-render but not on leaving the room, where `stopAll()` already silences sound).

## New items worth remembering (for the main session)
- The Chord Library page height flickers between two values at 1280 px on old and new builds alike (found during the before/after comparison).
- `check_design.py` finds the trace only by the name `trace-dark` or an un-encoded SVG; the tab's trace variable is named `--trace-dark` for that reason.
