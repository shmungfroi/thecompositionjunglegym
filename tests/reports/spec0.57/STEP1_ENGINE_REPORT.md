# 0.57 step 1: engine report (Opus builder)

STEP 1 · The Jungle Gym 0.57 · 14 Dec 2026
Read: spec ✓ register ✓ (incl. L143 amendment) · decision log L141-L144 ✓ · mock-up notes ✓ · build-method skill ✓ · Gate: build (engine) · Approved by: Justin 14 Dec 22:09, L144 "yes to all"
Routing: engine Opus (this agent) · UI Fable (next) · check: one independent check after merge (not yet run) · unavailable: none
Open questions touching this step: OQ-IV1 (ladders and climbs untouched, as ruled); the d7 'rare' conflict below (new).

Branch `057-interval-names`. Build commit `e800fb4`; this report and the sources file are in the commit after it.
All checks in this report are **self-checks** by the builder. No independent check has been run.

## What was built, per register id

| Id | Done | Where (index.html) |
|---|---|---|
| IV1 | `IVS` is 12 rows in size order: m2 M2 m3 M3 P4 A4 P5 m6 M6 m7 M7 P8. A2, A5, d7, A6, d5 removed as rows. Fields l, stp, c, so, tt kept (A4 keeps `tt:1`, so `IVSONGS['TT']` still works). `ivInv` rebuilt on a generic namer: A4 inverts to `{k:'d5',n:'diminished 5th',num:5,s:6}`; P8 to P1 "perfect unison". `ivCur()` falls back to M3 for any key that is not a row (and to 'up' for an unknown direction) and writes the fallback back into `KS.iv`, so start-pad, picker and direction clicks can no longer read a stale key. | `/* ---------- intervals ---------- */` block |
| IV2 | P8 named "perfect octave". Facts "Quality" now reads "perfect" for P8. | IVS |
| IV3 | `gymSet()` filters by level only; `gymLabel(x)` is always `x.k`; no Tritone chip. Feedback names the interval once; for A4 it appends "(also written d5)" once, from `IVEXPL.alsoA4`. | Aural gym block |
| IV4 (minimal, needed by the lint) | The facts line's "a tritone (three whole tones): A4 and d5 sound the same..." is replaced by "augmented · also written **d5**". The full "(d5)" + pill treatment is Fable's. | `renderIntervals` |
| IV5 (data) | `IVALT`, `IVEXPL` (pill text, the three step titles, the A4 nickname "tritone", the A4 movement line, the unavailable template), `ivAlt()`, `ivSpellInfo()`. No UI. | explainer block |
| IV6 (engine) | `KS.iv.dir` accepts up / down / harm. `ivNotes` spells 'harm' as 'up'. `ivPlay(a,b,dir)` plays both at once for 'harm' (`play([a,b],0)`). Direction row has a third button "Together" (`data-kivd="harm"`); subtitle reads "C and E together". Two one-line definitions in a new row under Direction (`#ivDefs`). Nothing new persisted. The stave already draws start / interval / together chord. | `renderIntervals`, click handlers, picker HTML |
| IV7 | `IVALT` is the single source: every sound has at least one alternative (13 in all), each with k, n, num, s, how, when; rare ones with reason. Sources in the comment above the table and in `IVALT_SOURCES.md`. | explainer block |
| IV8 | Both `IVSONGS['TT']` notes reworded "tritone up" to "up an augmented 4th"; songs, credits unchanged; no other IVSONGS text says tritone. | IVSONGS |
| IV9 | The picker passes `later:true` to `lvBands`, so at Levels 4-7 the empty "New at Level n" band shows "No new intervals at Level n yet: they arrive in a later update. Everything you have met is below." Checked at every level 1-7. (L144 point 2 replaces this banded picker with a by-size row in Fable's UI; `IVS` is already in size order.) | `renderIntervals` |
| IV10 | `content_lint` section 7 "interval_names": no "tritone" and no retired rows (as `k:'A2'` etc. or their full names) in the Intervals tab code or IVSONGS, except inside one marked block `/* IVALT-BEGIN ... /* IVALT-END */` (IVRARE, IVALT, IVEXPL, IVTRAIL). The exemption is tested: exactly one block, exactly those four consts, no `function`, inside the tab code; plus in/out probes. Fault-injected: a Tritone chip is caught. | tests/content_lint.py |
| IV12 | unit_test (interval semitones now 1..12), spelling_test (`ivname`: "perfect octave", "perfect unison"; P8 quality "perfect"), ordering_test (no change needed: it reads IVS generically; passes). New `tests/interval_names_test.py`, registered in `tests/run_all` after spelling_test. | tests |
| L143 trail | `IVTRAIL`, 5 steps in order with targets: chord → `{room:'seed'}` (Chord Library; the register's "Chord Lab"), enharmonic → `null`, keysig → `{room:'keys',tab:'scales'}`, circle → `{room:'keys',tab:'circle'}`, notation → `null`. | explainer block |

### Interface for the Fable UI agent (stable; please call, do not copy text)
- `IVS` (12 rows) · `ivCur()` → current row (fallback M3) · `ivNotes(start, iv, dir)` → `[a,b]` spelled notes (`{li,acc,midi,name,oct}`) · `ivPlay(a,b,dir)`.
- `IVALT[k]` → `[{k,n,num,s,how,when,reason?}]` for each of the 12 codes.
- `ivAlt(iv, start=KS.iv.start, dir=KS.iv.dir)` → `[{k,n,num,s,how,when,alt, notes:[a,b]|null, dbl, unavailable, reason?}]`. `alt` is the IVALT entry (the rare reason is `alt.reason`); `reason` at top level exists only when `unavailable` ("from D♭ this spelling would need three or more sharps or flats, so it is not written"). `dbl` = a double sharp or flat is needed from this start (use it to decide whether to show `alt.reason`). To play the alternative, `ivPlay(x.notes[0], x.notes[1], dir)`; to draw it, `drawLine(el,[x.notes[0],x.notes[1]], clef, null, 'h')`.
- `ivSpellInfo(iv, start, dir)` → `{a,b,dir,letters:['C','D','E'],num,ord:'3rd',semis,keys:[midi…],alts,nick,steps:[{id:'number'|'quality'|'spelling',title,text}×3]}`. `keys` = every key from low to high note inclusive (for lighting the keyboard count). `nick` is the tritone sentence for A4 only (null otherwise): the only place the word may show.
- `IVEXPL.pill` (pill text), `IVEXPL.alsoA4` ("also written d5"), `IVEXPL.a4move`, `IVEXPL.steps` (titles).
- `IVTRAIL` → `[{id,label,plain,target:{room,tab?}|null}]`. Navigate with `location.hash=room;room(room)` and for Keys tabs `KS.tab=tab;renderKeysRoom()`.
- Keep new explainer copy inside the IVALT-BEGIN/END block (as data in `IVEXPL`) or the lint will flag "tritone"/old names elsewhere in the tab.
- `#ivDefs` row and the Together button are minimal markup for Fable to restyle.

## Suites run (all on commit e800fb4, run by this agent)
| Suite | Result |
|---|---|
| content_lint | pass (all sections, incl. new interval_names: 0 failures) |
| interval_names_test (new) | pass, 5863 checks, 0 failures (5.5 s). Fault injection (Tritone chip, P8 "octave", d7 not rare) gave 8 failures: the test bites |
| unit_test | pass, 1237 checks, 0 failures |
| spelling_test | pass, 169212 checks, 0 failures (382 s; I: 408 interval spellings, inversions, semitone counts = 17 pads × 12 rows × 2 directions) |
| ordering_test | pass, 147 checks, 0 failures, no page errors |

**Not run:** pageerrors_test (started, stopped by my 580 s time limit before finishing: it clicks every room and is not a suite I changed; interval_names_test check i covers page and console errors on the Intervals tab at Levels 1-7 instead), layout_test, level_mark_test and every other suite in run_all, the full gate (`tests/run_all`, ~1.5 h, not run by instruction). No listening by ear, no real devices.

## Self-check against the spec and the brief, item by item
1. 12 rows, one per semitone, only quality words, P8 "perfect octave" ✓ (test a, b). 2. "Perfect" kept ✓. 3. A4 is the one place both spellings show: engine shows "also written d5" on the facts line and in Gym feedback; the "(d5)" beside the name and the pill are Fable's ✓ (data ready). "Tritone" only in `IVEXPL.nick` ✓ (lint). 4. A2, A5, d7, A6, d5 out of picker, chips, feedback ✓ (tests a, c, lint). 5. Explainer data: number counts letters, quality counts semitones, same keys different spelling, alternative from the same start, notes ready to play and draw ✓ (presentation: Fable). 6. Up / Down / Together with melodic and harmonic lines ✓ (test g). 7. Gym single names, A4 chip ✓ (test c). 8. Compound intervals: not built (out of scope). Brief items: unavailable triple-accidental case ✓ (26 of 442 alternative spellings (17 pads × 13 alternatives × 2 directions); test d checks the exact set against music21); steps never say key, key signature, circle or tritone ✓ (test j, every pad × row × direction); IVTRAIL targets exist or null ✓ (test f); saved-state fallback ✓ (test h).

## Gaps and honest notes
- **Conflict for Justin (not resolved):** L142 calls d7 rare, and the build follows it (from C it needs B double flat). But the diminished 7th chord's G♯ up to F needs no double accidental and is everyday harmonic-minor music. The `when`/`reason` text says so; `ivAlt()` gives `dbl:false` from G♯. Recommend 'common', or showing the rare label only when `dbl` is true. Details in `IVALT_SOURCES.md`.
- **'how' ratings** are a rule, not a source: rare = double accidental from C (L142); 'common' vs 'uncommon' is my judgement (no source rates frequency). A few `when` phrases are my judgement ("mainly", "strained, exotic", "a spelling puzzle"); IVTRAIL "notation" line is an unsourced draft. All listed in `IVALT_SOURCES.md`. The fetch tool gave page summaries with quotes, not the full pages.
- **IV10 reading:** the register feared the US-terms rule (L63) would flag the explainer. It does not (the explainer names spellings, not US terms), so L63 is **not** exempted anywhere; the exemption applies to the new one-name-per-interval rule instead. If Justin meant L63 itself, that is a change to make deliberately.
- **Saved state:** `KS.iv` is not stored in localStorage in 0.56 (checked), so no stored value can point at a removed key; the fallback guards the in-memory state and any future route that sets it.
- **Enharmonic trail step** has `target:null`: it is taught by the explainer on this same tab (no other room covers it). **Notation step** `target:null`: no notation-reading room exists.
- Leftover unused `const bad=...` in `renderIntervals` (pre-existing) left alone.
- A1 is named "augmented unison"; d8 "diminished octave" (unison/octave words, per the brief's rule for numbers 1 and 8).
- Not done by design: IV4 full form, IV5 UI, IV11 lean pass (Fable); IV13 docs (STATUS, decision log) at the end of the build.

## New items worth remembering (for the main session)
- The tab's interval explainer text must live in `IVEXPL`/`IVALT`/`IVTRAIL` between the IVALT-BEGIN/END markers; content_lint enforces it.
