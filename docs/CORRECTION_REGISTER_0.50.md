# Correction register 0.50 — Levels (and the expansions that ride on it)

Copied from the Claude project doc `claude/cjg/CJG_Correction_Register_0.50.md` on 2026-12-07; this repo copy is now the working one. Status at copy: **Batch 0 built, checked and published as 0.50 (L135)**. Batches 1–4 not started.

Stage: DRAFT for Justin's approval (22 Nov); approved by L126. Built from `CJG_Levels_Framework.md` and re-tag tables 1–9 (all approved). Base: `main` = ee78f6b (0.49). Routing per the charter: Opus for engine, data and checkers; Sonnet for text and research; Fable for design (level control, ordering, rung picker) and review; independent Opus checker per batch. (Routing since amended by L129: Fable wherever possible.)

Batches go in order. Each batch is built, checked independently, run through `tests/run_all`, and published before the next starts.

## Batch 0 — the levels foundation (no new musical content) — DONE (0.50)
| ID | Item | Who | Check |
|---|---|---|---|
| V1 | Level engine 1–7: `S.level`, `localStorage` migration (4→2, 5→4, 6→5), every `[4,5,6]` check, the three auto-jump paths, `earStage()` | Opus | migration test; unit tests |
| V2 | Re-tag all **existing** data per tables 1–9 (chords, scales, intervals, cadences, climb examples and quizzes, climb 11 vocab, forms, analysis scores and layers, voicing types); a step number on every item | Opus | test: every item has one level and one step; steps rise with levels |
| V3 | Ordering rule replaces every cumulative filter: new at this level first, then the rest from Level 1 upward | Opus + Fable design | ordering test in every list |
| V4 | Level control (top bar and phone More sheet) with level names | Fable design, Sonnet build | layout at 1440, 1366×768, 1280×800, 1024, 390 |
| V5 | Area names Library · Voicing · Compose (rail, crumbs, kickers) | Sonnet | content lint: no "Level N" as an area label |
| V6 | All "Stage N" wording replaced (69 strings; card ranges become level ranges) | Sonnet | content lint: no "Stage" outside the curriculum map |
| V7 | Curriculum map for NSW (21 outcome codes, "≈ NSW Stage n" per level) and a Curriculum setting (NSW · None) | Sonnet; Opus check | every code present once; chips unchanged in content |
| V8 | Key bands by level for drills, quizzes and climbs (table 2) | Opus | key-range test per level |
| V9 | Ear Lab: built rungs move to their new numbers (melody 12, rhythm 10, the other seven tools' 3 each; cadence rung 1 split: new two-cadence rung 1, the built four-cadence rung becomes rung 4); empty rungs shown as "not yet" | Opus | ladder_ui and earlab suites; marking and tell tests unchanged |
| V10 | Rung picker redesigned for 21 rungs in 7 level groups | Fable design, Sonnet build | layout suite |
| V11 | Voicing coach: every rule checked always; explained in full at its level, flagged "comes at Level n" before | Opus | counterpoint and SATB suites unchanged |
| V12 | Climb 9: minor-key dominant voiced 7♭9 at Levels 5–6, 7♭9♭13 from Level 7 | Opus | voicing suite |

## Batch 1 — new content for Levels 1–2
Major blues scale · unison · rock V–IV–I · verse–chorus, strophic, ternary, call and response · the three new pieces (folk song, hymn tune, 12-bar blues tune) · climb 13 rounds · Ear Lab rungs 1–6 for all nine tools · blind-analysis pool for rungs 1–6 (hymn and folk excerpts; app-written SATB labelled "written for the app") · song examples and interval song starters for these items (L05 rules, Garden-style search links) · first listening maps.

## Batch 2 — Levels 3–4
Intervals (d4, M9) · cadences (Mixolydian ♭VII–I, double plagal, minor plagal, Aeolian, Aeolian plagal, Andalusian, Picardy) · forms (binary, 32-bar AABA, ABAC, 8- and 16-bar blues, minuet and trio, ground bass, sonatina, Baroque dances, ritornello) · Ear Lab rungs 7–12 · blind-analysis pool (licensed piano excerpts, Bach chorales) · listening maps. (No new chord types or scales sit at Levels 3–4.)

## Batch 3 — Levels 5–6
Chord types (6/9, 9sus4, 7♯9, 7♭9, 13; m(maj7), maj7♯5, 7♯5, 7♭5, 11, m11, add11, maj13, m13, m6/9, 13sus4; augmented sixths surfaced) with guitar, ukulele, piano and bass shapes under the 0.37–0.39 realism rules and the chord-library side panel measured (layout B) · scales (tone–semitone octatonic; melodic minor Classical/Jazz switch; Lydian augmented, Locrian ♮2, bebop dominant and major, Hungarian minor, double harmonic) · intervals (m9, A9, P11, M13, A1) · cadences (jazz ii–V–I, sus dominant, Neapolitan and augmented-sixth approaches, backdoor) · forms (modal AABA, rag breakstrain, da capo aria, Bird blues, concerto first movement, slow-movement sonata, through-composed, arch, film cue) · drop 3 · Ear Lab rungs 13–18 · listening maps.

## Batch 4 — Level 7
Chord types (7♭9♭13, 13♭9, 9♯11, 13♯11, 7♯9♯5, 7alt, maj7♯11, quartal, slash chords) · scales (Lydian dominant, altered, harmonic major, Messiaen mode 3) · intervals (A11, m13) · cadences (clausula vera, evaded) · process forms · upper-structure, quartal and drop 2-and-4 voicings · Ear Lab rungs 19–21.

## Carried items (from before 22 Nov)
- **Justin's fix list** ("there are things that need fixing", 22 Nov 07:14): not yet received; goes in at the top of the next batch when sent.
- **OQ23** full audit and user guide framework: resolved by L127 (audit after Batch 0, before Batch 1).
- Fable non-blocking Shoulds from 0.49 (offset-0 bass ladder rows and its test).
- Deferred: R19–R22; C21–C22, C26; C28–C30; C36–C43; hand-sign artwork (L99, on hold).

## Added 2026-12-07 (not yet approved for a batch)
- **Advanced chord types in the Gym:** Justin found while looping songs in the Gym that the dominant extensions are missing. They are the Batch 3 and Batch 4 chord types above. Question for Justin: build them as planned in Batch 3–4, or bring the chord types forward ahead of Batch 1.

## Checks for every batch
Content lint · unit · chord shapes and spelling (music21) · Ear Lab pools, tells and marking · counterpoint and SATB · layout (1440, 1366×768, 1280×800, 1024, 390) · page errors · transport · independent theory check on new content · source check on every example (L05).
