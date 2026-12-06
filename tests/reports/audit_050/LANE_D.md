# Lane D: the Analysis room

**Model:** Claude Fable 5.2 (audit agent; did not build the app). 7 Dec 2026. Baseline `main` @ 70e5f61, branch `audit-050`. No app file was edited; nothing was committed.

## What was run

- Read: `AUDIT_SPEC.md`, `STATUS.md`, `docs/DECISION_LOG_050.md`, `spec050/07_Analysis.md`, `06_Forms.md`, `NOTICE.md`, `scores/meta.json`, `scores/src/README.md`, and the Analysis and blind-analysis code in `index.html` (lines 6950–7130, 8440–8461, 9566–9592).
- **All ten scores rendered in Chrome through the offline harness** at 1440 px with every layer on, and one at 390 px. 25 screenshots in `tests/reports/audit_050/shots/D/`. No page errors. No "needs a connection" message.
- **Every Roman numeral checked against the notes.** All 135 numerals on the three chorales (54 + 40 + 41) were compared, chord by chord, with the notes in the Humdrum source files (`scores/src/chor001.krn`, `chor080.krn`, `chor138.krn`) using my own slice reader (`/home/claude/audit_scripts/D/slices.py`), not the app's.
- **Every cadence label checked.** All 31 cadence rows (18 chorale, 13 piano) were compared with the sounding notes at and before the arrival (`cadchk.py`, from `meta.json` note events).
- Form labels for K. 545, the two rags, K. 331 and both Chopin preludes read against the engraved pages and the repeat structure in the source files.
- Browser checks (`interact.py`): what a Level 1 and Level 3 learner sees, whether anything in a score can be clicked, what playback sends to the sound engine, Esc / Space / tab switch, the blind-analysis pool and its answer buttons at all three rungs.
- Licence checks on the web for the expansion list (see that section for what could and could not be confirmed).

## What was not run

- The long scores were photographed only in part (K. 545 to about bar 60, the rags to about bar 50 to 70); their later sections were checked from `meta.json` and the source files, not by eye.
- I did not listen to audio (no ears here): playback was checked by what the app sends to the sound engine, not by sound.
- music21 is not installed, so `tests/numeral_reread.py` was not run. My check is independent of it.
- GitHub pages were blocked from this sandbox (proxy 403; two fetches timed out waiting for permission: `github.com/craigsapp/beethoven-piano-sonatas`, `github.com/humdrum-tools/bach-wtc`). Licences that live only in a GitHub repo are marked **not confirmed**.
- The "My progression" report was looked at empty only (Lane for the Gym covers the engine). No full `run_all`.
- Chopin dynamics and readings were not compared with the 1839 first edition itself, only with the engraving.

## Headline

The ten scores are **well engraved and the labels that exist are accurate**: I found no numeral whose notes are wrong and no wrong cadence type. Justin's "light in content" is fair for three reasons: (1) seven of ten pieces have no chord layer at all, and three have nothing but section names; (2) the student can only look and listen, there is nothing to answer or find; (3) the ten pieces cover four composers, two instruments and three of the twelve approved forms.

---

## Findings

| id | finding (evidence) | rule or standard broken | proposed change | impact | regression test | M/S/C | status |
|---|---|---|---|---|---|---|---|
| D1 | **The rags play the first-time bar and the second-time bar one after the other, and no repeat is played.** Maple Leaf Rag: bar 16 (1st ending) is followed straight by bar 17 (2nd ending); the same at 33→34, 66→67, 83→84. The Entertainer has the same at each strain end. `meta.json` gives all 85 Maple Leaf bars consecutive times 1200 ms apart (100.8 s total); source `mapleleaf.krn` marks them `A1`/`A2`, `B1`/`B2`… and gives a no-repeat order `norep[I,A,A2,B,B2,C,D,D2,E,E2]` that skips the first endings. Volta brackets are drawn (`shots/D/maple_01.png`, bars 66–67). K. 545 and K. 331 also play no repeats while their notes say "repeated". | Scores never approximated; what is heard must match the score. A student following bar 16→17 hears music that does not exist. | Build playback order from the source's own `norep` list at the least (skip first endings); better, play the written repeats with the bar highlight jumping back. Say "Repeats are not played" under the controls until then. | Rags, K. 545, K. 331 | Test: for each score with endings, no first-ending bar is immediately followed by its second-ending bar in the play order. | **Must** | Confirmed |
| D2 | **Three pieces carry section names and nothing else**: K. 545 (9 sections), Maple Leaf Rag (5), The Entertainer (7). No cadences, no chords, no keys marked in the score, no themes. `meta.json` `cads: []`, `labels: []` for all three (`shots/D/k545_00.png`). | Decision L127(4) "deepen the existing pieces"; table 7 gives cadences from Level 1. | Add at least: every structural cadence (K. 545: bar 12 imperfect in C / on V, bar 25–26 perfect in G, bar 41–42, bar 57, bar 70–71; rags: the cadence closing each strain), key areas drawn on the score, and the main themes named. Hand-checked, not computed. | 3 of 10 pieces; the only sonata and the only rags | Test: every score has at least one cadence row per section. | Should | Confirmed |
| D3 | **Only the three chorales have Roman numerals.** Seven pieces have none: both K. 331 pieces and Chopin No. 7 (the three Level 3 pieces, where table 7 starts "Roman numerals in root position"), K. 545, both rags, and Chopin No. 20, which has a new chord on every beat and is the most-taught harmony piece in the set. The app says so itself: "This score has no chord labels yet, so they are not marked." | Table 7 row 3 (numerals from Level 3); L134 R-3 left this as a note, not a fix. | Add a hand-checked chord layer to Chopin 20 (13 bars, about 45 chords), Chopin 7 (16 bars, about 10 chords), K. 331 theme and Var. III (one or two chords a bar). These four are small. For K. 545 and the rags, numerals at phrase ends and section starts only. | Levels 3–6 | Extend `score_ids_test` and the numeral re-read to the new labels. | Should | Confirmed |
| D4 | **Nothing in the room asks the student to do anything.** No note, bar, numeral or cadence tag responds to a click (cursor `auto` on all; the only click targets are Play, Stop, the layer ticks, the score picker and the section list). The layers show the answers; there is no way to hide an answer, guess it, and check. | Aim: active learning; Charter "function taught across all music". A room that is only read is where "light" comes from. | See "Interaction design" below: a Find-it mode on top of the layers that already exist (the data is there for cadences and sections today). | Whole room | New test suite for the task mode. | Should | Confirmed |
| D5 | **Layers a senior teacher would mark that do not exist anywhere**: non-chord tones (only suspensions appear, as figures inside chorale numerals; passing notes, neighbours, appoggiaturas, anticipations are never named); modulation and key areas on the score (in table text only); phrase structure beyond the section name (no 2+2+4 sentence, no antecedent/consequent brackets except as section labels in K. 331); motifs and their returns; sequences (K. 545 transition and development are built from them and it is not shown); texture; pedal points; the falling chromatic bass in Chopin 20 is described in words but not traced on the score; voice-leading commentary (table 7, Level 7). | Table 7 rows 4–7 (non-chord tones and modulation at 4, voice-leading at 7). | Add layer types in this order: (1) keys/modulation band, (2) non-chord tones on the chorales and K. 331, (3) motif/sequence brackets, (4) texture note per section, (5) Level 7 commentary. | All pieces | Each new layer has a level in `ANLAY`; layout test covers it. | Should | Confirmed |
| D6 | **A phrase that ends on V after V-of-V is called "imperfect", while one that ends on vi or IV after its own dominant is called "perfect cadence in B minor / C major".** O Haupt phrase 5 (bar 10: B7 – E – A, shown `V/V – V`, "Imperfect"), Jesu phrase 2 (bar 4, `V65/V – V`) and phrase 5 (bar 11, `V(4–3)/V – V`, a full F♯ – B close), Chopin 20 bar 4. Both readings are defensible, but the two rules are not the same rule. These four are also blind-analysis items, where the student hears a dominant-to-its-tonic close and must answer "Imperfect". | Internal consistency; Charter: no tradition presented as universal; "Must = misleads a student" applies to the blind items. | Label both ways: "Imperfect cadence in E minor (ends on V), reached through its own dominant; heard on its own it is a perfect cadence in B". In blind analysis either accept both answers for these four or take them out of the pool. | 4 of 31 cadence rows; 4 of 30 blind items | Test: any cadence whose last two chords are `X/V – V` carries both readings; blind pool has none with a single key. | Should (Must for the blind items) | Confirmed |
| D7 | **Five chord labels are right in their notes but not what a teacher would write** (the layer is computed): O Haupt bar 9 beat 2 `II6` (E major over G♯, straight after `V65/V`: write `V6/V`); Jesu bar 9 beat 3 `VII+6` (F♯–A♯–D: an F♯ dominant with D held over, write `V/v` with the 6th noted); O Haupt bar 7 beat 2 `iiø42/ii`; O Haupt bar 10 beat 1 `V65/ii` (it resolves to E major, V/V, not to ii); chorale bar 3 beat 2 `IV42` (the bass B is a passing note in a C–B–A–G walk). Also O Haupt bar 5 beat 4 shows `vii°6` in the chord row but the cadence table calls the same chord `V43` (the tenor A arrives on the half beat). | Charter: truth, accuracy; a label a teacher would cross out teaches the wrong habit. | Hand-correct these six in `meta.json` (and add them to the re-read script's decided list). Keep the on-screen warning that the layer is computed. | 6 of 135 numerals | Fixture test of the six labels. | Should | Confirmed |
| D8 | **K. 545: "T (transition) 5–13 … bar 13 is the pause (medial caesura)" is not right.** The pause is the end of bar 12 (three crotchet Gs, then rests: `shots/D/k545_00.png`, third system). Bar 13 is one bar of left-hand accompaniment in G that leads into the second subject. | Accuracy of form labels. | Reword: "ends in bar 12 on V of the new key, with a pause (the medial caesura); bar 13 is a one-bar lead-in". Consider T 5–12 and a tan "lead-in" bar 13, or S from 13. | K. 545 | Text fixture. | Should | Confirmed |
| D9 | **Finer layer rows are not marked (R-10).** At Level 3, 0 of the 38 numerals on "Jesu, meine Freude" carry a level mark, though the row holds applied chords (`V65/V`, `vii°65/v`: Level 5) and inversion figures (Level 4). At Level 1 the cadence layer shows tonicisations and a Picardy third (Level 2 and later ideas). The one level mark the code has (`ANCHROM`, chromatic chords in Chopin 20) can never appear because Chopin 20 has no chord labels. | Table 7, layer rows 2–6; IC_050_B0R R-10. | Give each label a level in `meta.json` (plagal/interrupted 2, figures 4, applied and borrowed 5, augmented 6ths and Neapolitan 6) and dim or tag those above the learner's level. | All labelled scores | `level_mark_test` extended to numerals. | Should | Already logged (R-10): still present |
| D10 | **Blind analysis offers Perfect and Imperfect only, at all three rungs.** The pool is 30 excerpts from 7 scores: 18 perfect, 12 imperfect, no plagal, no interrupted (none exists in the ten scores; O Haupt phrase 3 is correctly held out). Rung 7 has 11 items, rung 10 has 21, rung 13 has 30; L123 asks for 40 or more per rung. The three rungs differ only in which scores feed them. (`shots/D/blind_analysis.png`) | L123 (≥ 40 real excerpts per rung); table 4 cadences. | More chorales from the same 370-chorale source bring plagal, interrupted and Phrygian endings at no licence cost (see expansion A4). | Ear Lab blind rungs 7, 10, 13 | `earlab_items_test`: pool size and at least three cadence types per rung from rung 10. | Should | Already logged: still present |
| D11 | **No sonata or rag section recognition.** The Forms cards for rag, sonata and sonata-rondo point to "Ear Lab: blind analysis" (`ear:'blind'`), but that drill only names cadences, and K. 545 and both rags are not in its pool at all (`EARSC` has seven scores; these three have no cadence data). | Forms table 6 Level 5; promise made by the link. | Add a "which section is this?" task (play 8 bars: first subject, transition, second subject, development; or A strain / B / trio) using the section data that already exists. Until then, change the link text. | Forms → Ear Lab | New drill test. | Should | Already logged: still present |
| D12 | **"Playback ignores note lengths" is no longer true.** One play of BWV 269 sent 229 notes with eight different written lengths (0.3 s to 1.8 s) to the sound engine; `anPlay` passes each note's length and the piano sample is released at its end (code comment R1). | — | Close the item in `STATUS.md` / the register. | — | `sound_test` already covers lengths for the Ear Lab; add one Analysis score. | — | Contested: the gap is fixed, not present |
| D13 | **Playback follows the bar, not the note, and always starts at bar 1.** The playing bar is highlighted (one `measure annow`); there is no way to play one phrase, start from a section, or loop a cadence. Clicking a section in the list scrolls but does not move the play point. Speed has three steps. | Usability for teaching: "listen to bars 5–8 again" is the commonest request in an analysis lesson. | Play from the chosen section / phrase; "play this phrase" on each cadence row; optional loop; a note-level cursor is a Could. | Whole room | Transport test: play-from-section starts at that bar's time. | Should | Confirmed |
| D14 | **Analysis still has separate ▶ Play and ■ Stop.** While playing, the Play button itself turns into "■ Stop", so two Stop buttons sit side by side. Esc, Space and switching tab all stop the sound (checked). | Decision L127(3): one toggling Play/Stop everywhere. | Remove the second button. | Analysis controls | `transport_test`. | Should | Already logged (decision 3): present here too |
| D15 | **Levels 1, 2, 6 and 7 have no score of their own.** A Level 1 learner sees "New at your level: 0 scores" and ten pieces "Ahead of you" (`shots/D/level1_room.png`). | L121: three new Level 1–2 pieces (folk song, hymn tune, 12-bar blues tune). | Batch 1 as planned; see expansion list for Levels 6–7. | Levels 1–2, 6–7 | `level_mark_test`. | Should | Already logged (Batch 1) |
| D16 | **The Listening map is an empty form.** No prepared map exists (L123 plans about 60), so popular music, jazz, film and Australian music have no content in this room, only a blank table (`shots/D/listening_map.png`). There is no field for a link, so "links and timestamps only" has timestamps but no link. | L123; L127(4) "popular music stays links and timestamps". | Add a link field and ship prepared maps (search link, timestamps, section, what to hear), with the map hidden until the student has tried their own. | Listening map tab | Content lint for map data. | Should | Already logged (Batch 1+): still present |
| D17 | **K. 331 theme bar 8 is written `V7 – I` but the same close in Variation III is written "cadential 6/4 – V – i".** The theme also has ii6 – I6/4 – V7 – I (notes checked at bar 8 and bar 18). | Consistency between two views of the same music; this pair is the app's only theme-and-variation example. | Write both as predominant – cadential 6/4 – V(7) – I, and link the two scores ("compare with the theme"). | K. 331 pair | Fixture. | Should | Confirmed |
| D18 | **O Haupt phrase 3 has a fermata and no tag in the score** (the table explains it well: V4/3–I with a neighbour 6/4, not a plagal cadence). On the page the student sees five tagged fermatas and one bare one (`shots/D/ohaupt_00.png`, bar 6). | Clarity. | Tag it "weak close (see table)" or similar. | 1 phrase | Layout test. | Could | Confirmed |
| D19 | Small text slips: Chopin 20 "Close · 13–13" (should read "bar 13"); the credit line under The Entertainer says "Analysis layer … computed by the app" though it has only hand-entered sections (K. 545 and Maple Leaf say "Form layer"); the note "cadence labels are computed by the app from the notes" also shows under the piano pieces, whose labels carry hand-written wording. | Honest crediting; polish. | Fix the three strings. | Info panel | Content lint. | Could | Confirmed |
| D20 | **Chopin 20 bar 3, last beat, has E natural** (this first edition's reading; many later editions print E flat). A student comparing with their own copy will see a difference and nothing explains it. | Charter: sources shown honestly. | One line in the notes: "This is the 1839 first edition's E natural; many editions have E flat". I did not check this against the edition scan. | Chopin 20 | — | Could | Drafted |
| D21 | **The K. 331 theme and its variation are two separate cards with no link between them**, and five of the six variations are missing, so "theme and variations" (approved form, Level 3) cannot be studied as a form. | Table 6 Level 3. | Expansion A1. | Forms / Analysis | — | Should | Confirmed |

### Accuracy summary (item 1 of the brief)

| Piece | Layers present | Checked | Result |
|---|---|---|---|
| Bach, BWV 269 "Aus meines Herzens Grunde" (L4) | phrases (6), cadences (6), chord on every beat (54), suspension figures | all 54 numerals, 6 cadences | All correct. One label to tidy (`IV42`, D7). |
| Bach, BWV 244/44 "Befiehl du deine Wege" (L5) | phrases (6), cadences (5 tagged + 1 explained), chords (40) | all 40, 6 | Notes all correct. Four labels to tidy (D7); phrase 5 reading (D6). |
| Bach, BWV 64/8 "Jesu, meine Freude" (L5) | phrases (6), cadences (6), chords (41) | all 41, 6 | Notes all correct. One label to tidy (`VII+6`); phrases 2 and 5 reading (D6). Picardy third noted correctly. |
| Mozart, K. 331 i theme (L3) | sections (4: period, rounded binary), cadences (4) | 4 cadences, sections | Correct. No chords (D3); bar 8 wording (D17). |
| Mozart, K. 331 i Var. III (L3) | sections (4), cadences (4) | 4 cadences | Correct, including `vii°7/V – V` at bar 12. No chords. |
| Mozart, K. 545 i (L5) | sections (9) with keys in the table | section bars, keys | Bars and keys correct (incl. the F major recapitulation). Bar 13 wording wrong (D8). No cadences, no chords (D2). |
| Joplin, The Entertainer (L5) | sections (7) | section bars against the source's repeat map | Correct. Nothing else (D2). Playback wrong at endings (D1). |
| Joplin, Maple Leaf Rag (L5) | sections (5) | as above | Correct (trio in D♭, last strain back in A♭). Nothing else. Playback wrong at endings (D1). |
| Chopin, Prelude Op. 28 No. 7 (L3) | phrases (2) with a prose harmonic outline, cadences (2) | cadences, the F♯7 in bar 12 | Correct. No chord layer (D3). |
| Chopin, Prelude Op. 28 No. 20 (L5) | sections (4), cadences (3) | cadences, bass line C–B–B♭–A–A♭–G in bars 5–6, the D7♭5 in bar 4 | Correct. No chord layer though there is a chord on every beat (D3). |

What a student can do today, every piece: choose a score, tick layers on and off, press Play (three speeds, bar follows), jump to a section or phrase, read two tables. Nothing can be answered, marked or found (D4).

---

## Coverage map (item 2)

**By period and style**

| Period / style | Pieces now | Gap |
|---|---|---|
| Medieval (chant, monophony) | 0 | No piece |
| Renaissance (imitative polyphony, modal) | 0 | No piece |
| Baroque | 3 Bach chorales | No instrumental piece, no binary dance, no fugue or invention, no ground bass, no ritornello |
| Classical | 3 (all Mozart, all piano) | No minuet and trio, no rondo, no full theme and variations, no Haydn or Beethoven, no chamber music |
| Romantic | 2 Chopin preludes | No Lied (voice and piano), no ternary character piece, no woman composer |
| Late Romantic / Impressionist | 0 | No piece |
| 20th century art music | 0 | No piece (no modal, whole-tone, atonal or minimalist example) |
| Ragtime | 2 Joplin | Covered |
| Blues | 0 | No 12-bar tune (planned, L121) |
| Jazz | 0 | No lead sheet, no rhythm changes |
| Folk song, hymn tune | 0 | Planned Level 1–2 pieces (L121) |
| Australian art music | 0 | No piece |
| First Nations music | 0 | Needs its own permissions path (see `CJG_FirstNations_Research.md`); not proposed here |
| Popular, film, contemporary | Listening map tab (blank form) | No prepared maps (D16) |

Composers: 4 (Bach, Mozart, Joplin, Chopin), all men. Instruments: piano 7, SATB 3. No voice and piano, no strings, no ensemble.

**By texture**

| Texture | Pieces now |
|---|---|
| Homophonic, chordal | 3 chorales, Chopin 20 |
| Melody and accompaniment | K. 331, K. 545, Chopin 7, both rags |
| Monophonic | none |
| Polyphonic / imitative (two-part, fugue) | none |
| Melody with independent accompaniment and text (Lied) | none |

Minor key: 3 of 10 (Jesu, K. 331 Var. III, Chopin 20). Metres: 3/4, 4/4, 6/8, 2/4; no compound duple beyond K. 331, no 5 or 7.

**By approved form (table 6, the twelve existing forms)**

| Level | Form | A score shows it? |
|---|---|---|
| 1 | phrase and period | Yes: K. 331 theme (parallel period) |
| 2 | 12-bar blues | **No** |
| 3 | sentence | **No** (K. 545 bars 1–4 could carry it; not labelled) |
| 3 | rondo | **No** |
| 3 | theme and variations | Partly: theme + one variation, not linked (D21) |
| 4 | jazz blues | **No** |
| 4 | minor blues | **No** |
| 5 | rag | Yes: two |
| 5 | sonata form | Yes: K. 545 |
| 6 | rhythm changes | **No** |
| 6 | sonata-rondo | **No** |
| 6–7 | fugue (and stretto, countersubject) | **No** |

Three of twelve fully, one partly. Of the Batch 2 forms in the register (binary, 32-bar AABA, ABAC, minuet and trio, ground bass, sonatina, Baroque dances, ritornello) only rounded binary appears (inside the K. 331 theme).

---

## Carried gaps (item 3)

| Gap | Result |
|---|---|
| Playback ignores note lengths | **Fixed.** Written lengths are played (D12). A new playback fault was found instead: endings and repeats (D1). |
| Blind analysis offers perfect and imperfect only | **Still present** (D10). Pool 30; no plagal or interrupted anywhere in the ten scores. |
| No sonata or rag section recognition | **Still present** (D11). |
| Analysis finer layer rows (R-10) | **Still present** (D9). |

---

## Costed expansion list (item 4)

Effort: **S** = about a day (short piece, existing pipeline, one or two layers), **M** = two to four days (new layer types or 40+ bars), **L** = a week or more (new file pipeline, long piece, or the notes must be encoded by hand). Every piece also needs an independent theory check before release.

Licence status words: **Confirmed in repo** = the licence file is already in `scores/src/licences/`. **Confirmed on the web** = I read the statement on the source's own page today. **Not confirmed** = the source exists but I could not read its licence from here (GitHub blocked); do not ship until someone reads the repo's licence file.

### Group A: same sources the app already uses (licence already held; cheapest)

| # | Piece | Fills | Source and licence | Layers | Effort |
|---|---|---|---|---|---|
| A1 | Mozart, K. 331 i: all six variations, linked to the theme | Theme and variations (Level 3) | Sapp, mozart-piano-sonatas, CC BY-NC-SA 4.0. Confirmed in repo (theme and Var. III already in). | What changes in each variation (melody decoration, mode, metre, texture), cadences, same-bar compare with the theme | M |
| A2 | Mozart, K. 331 ii: Menuetto and Trio | Minuet and trio; ternary; binary inside each part | Same repo, same licence. File name to confirm in the repo. | Form (minuet / trio / da capo), binary halves, keys, cadences, chords at cadences | M |
| A3 | Mozart, K. 545 iii: Rondo | Rondo (Level 3) | Same repo, same licence. | Refrain and episodes, keys, cadences | S–M |
| A4 | Bach: 12–20 more chorale phrases, chosen for plagal, interrupted and Phrygian endings, and two complete easy chorales | Blind analysis pool and cadence types (D10) | Sapp, bach-370-chorales, CC BY-NC-SA 4.0. Confirmed in repo. | Cadences; chord layer on the complete ones | S each; M for the set |
| A5 | Chopin, Prelude Op. 28 No. 4 in E minor | Romantic chromatic voice-leading; a slow piece for non-chord tones | NIFC humdrum-chopin-first-editions, CC BY 4.0. Confirmed in repo for Nos. 7 and 20; No. 4 file to confirm. | Chords, falling inner lines, cadences, phrase structure | M |
| A6 | Chopin, a Mazurka (for example Op. 68 No. 3 or Op. 7 No. 5) | Ternary character piece, dance rhythm, modal colour | Same NIFC repo, if the opus is in it: to confirm. | Form, cadences, chords, rhythm feature | M |

Deepening the existing ten (D2, D3, D5, D7, D8, D17) is also Group A work: Chopin 20 chords **S**, Chopin 7 chords **S**, K. 331 pair chords **S**, K. 545 cadences, keys, themes and sequences **M**, the two rags' cadences and strain keys **M**, six label corrections **S**, playback endings and repeats **M**.

### Group B: open sources with the licence confirmed on the web

| # | Piece | Fills | Source and licence | Layers | Effort |
|---|---|---|---|---|---|
| B1 | A Romantic Lied: Schubert (for example "Heidenröslein", strophic) and one by Clara Schumann or Fanny Hensel | Lied; voice and piano texture; strophic form; first woman composer | OpenScore Lieder Corpus, **CC0** (stated on github.com/OpenScore/Lieder: "released under Creative Commons Zero"). Files are MuseScore `.mscx`; they must be converted to MusicXML for Verovio. Which songs and composers are in the corpus is in its `data/composers.tsv`: I could not open it, so confirm each title. | Text and music (word painting), form, cadences, chords, piano figure | L for the first (new conversion path, lyrics on the page), M after |
| B2 | Satie, Gymnopédie No. 1 (1888) | Late Romantic / early modern; modal colour, major 7ths, stillness | Mutopia Project piece 37: **Public Domain** (read on the piece page; source Dover edition). Files are LilyPond, MIDI and PDF, so the notes must be re-encoded for Verovio. Satie died 1925. | Form (A A′), the two-chord vamp, modal notes, melody shape | M |

### Group C: good candidates whose licence I could **not** confirm from here

| # | Piece | Fills | Source | Layers | Effort |
|---|---|---|---|---|---|
| C1 | Bach, Two-part Invention No. 1 in C (or No. 8 in F) | Two-part imitative counterpoint; motif and sequence layer | `humdrum-tools/inventions` (listed in humdrum-data). Licence not confirmed. | Subject entries, inversion, sequence, keys, cadences | M |
| C2 | Bach, WTC I Fugue in C minor, BWV 847 | Fugue (Levels 6–7): subject, answer, countersubject, episodes | `humdrum-tools/bach-wtc`: licence not confirmed. Or the Open Well-Tempered Clavier, whose site calls its score "free and public domain"; the word CC0 and the file formats are not on the page I read. | Entries by voice in colour, episodes, keys, stretto | L |
| C3 | Baroque binary dance: the Minuet in G from the Anna Magdalena Notebook (Petzold), or a Bach French Suite minuet | Binary form; Baroque dance (Level 3–4) | No licensed encoding confirmed. Mutopia may hold it (each piece has its own licence: Public Domain, CC BY or CC BY-SA; check the piece page). Otherwise encode by hand from the Bach-Gesellschaft edition (public domain). 32 bars. | Two halves, modulation to V and back, cadences, chords | S–M |
| C4 | Purcell, "Dido's Lament" (ground bass) | Ground bass; lament bass (pairs with Chopin 20) | No encoding confirmed. Hand-encode from a public-domain edition, or Mutopia if present. | The ground marked on each return, phrase overlap, chords | M |
| C5 | Renaissance: Josquin, "Ave Maria … virgo serena" (opening) | Renaissance imitation, modal cadence | Josquin Research Project (Humdrum). The JRP "About" and "Under the hood" pages state **no licence**; the repo was blocked. Not confirmed: ask or read the repo. Alternative: Tallis "If ye love me" from CPDL (licence differs by edition; not checked). | Points of imitation, cadence types of the period, text | L |
| C6 | Beethoven, Sonata Op. 13 iii (sonata-rondo) or Op. 49 No. 2 i (easy sonata form) | Sonata-rondo (Level 6); a second sonata form | `craigsapp/beethoven-piano-sonatas`. The README copy I could read states no licence. Not confirmed. | Sections, keys, themes, cadences | L |
| C7 | Haydn string quartet minuet, or a quartet slow-movement theme | Chamber texture, four independent parts | `musedata/humdrum-haydn-quartets` or OpenScore String Quartets. Neither licence confirmed. | Texture roles, form, cadences | L |
| C8 | Level 1 folk song (for example a pentatonic tune) and Level 2 hymn tune (for example "Old 100th") | L121 pieces; first cadences; phrase shape | Essen Folksong Collection (`ccarh/essen-folksong-collection`): licence not confirmed. Safer: encode a traditional tune and a pre-1900 hymn harmonisation by hand (public domain), credited to the printed source. | Phrases, perfect and imperfect cadences, I–IV–V only | S each |
| C9 | 12-bar blues tune | 12-bar blues (Level 2); later jazz and minor blues | Written for the app and labelled so (as L123 allows for SATB). W. C. Handy died in 1958, so "St Louis Blues" is still in copyright in Australia by my reading (life + 70): avoid. | The three lines, I–IV–V plan, call and response | S |
| C10 | Jazz standard, lead sheet only: rhythm changes | Rhythm changes (Level 6); 32-bar AABA | Safest: a **changes-only** lead sheet written for the app (chord symbols and bar lines, no melody), with recordings as links and timestamps. A melody needs care: "I Got Rhythm" was published in 1930 (music George Gershwin, died 1937; words Ira Gershwin, died 1983). I believe the 1930 publication is now public domain in the US and the music alone in Australia, but I did **not** confirm this and it is not legal advice: decide before using any melody. Never the lyrics. | A A B A sections, the turnaround, the bridge's chain of dominants, Jazz tradition tag | M |
| C11 | 20th century: Schoenberg, Op. 19 No. 6 (1913, 9 bars) or Debussy, "La fille aux cheveux de lin" (1910) | Post-tonal or impressionist example; a piece where Roman numerals are the wrong tool | Composers died 1951 and 1918. No open encoding confirmed; hand-encode from a first-edition scan. Check the scan's own status. Bartók's Mikrokosmos (published 1940) is not safe everywhere: avoid. | Schoenberg: the two chords, gesture, dynamics, "Post-tonal" tag. Debussy: pentatonic melody, parallel chords, plagal close. | S–M (Schoenberg), M–L (Debussy) |
| C12 | Australian art music: a short piano piece by Roy Agnew (1891–1944), for example one of the Preludes or "Rabbit Hill" | Australian composer; early 20th-century colour | Agnew died in 1944; IMSLP lists 44 works and the National Library of Australia holds digitised scores. By my reading a composer who died before 1955 is out of copyright in Australia, but I did **not** confirm the status of any single score or edition. No open encoding exists that I could find, so the notes must be encoded by hand. Alfred Hill (died 1960) and Percy Grainger (died 1961) are still in copyright in Australia. Living composers: listening maps with links only. | Form, harmony colour, texture | L |
| C13 | Medieval: a Hildegard chant or a plainchant melody | Monophonic texture; mode | Hand-encode from a public-domain source. Not researched further. | Mode, phrase shape, text setting | S–M |

**Suggested order** (best value first): fix D1, D6–D8; deepen the ten (Group A deepening); A4, A1, A3, A2; C8 and C9 (the three L121 pieces); B1; C3; C1; B2; C10; C2; then C4, C5, C11, C12, C6, C7, C13. After A1–A3, C3, C8–C10 and C2, eleven of the twelve approved forms have a score (all but sonata-rondo, which needs C6).

Web sources read: github.com/OpenScore/Lieder (CC0 statement); ibiblio.org/mutopia piece 37 (Public Domain) and legal.html (licence types); github.com/humdrum-tools/humdrum-data (list of repositories; it says each repository's licence must be read from that repository); jrp.stanford.edu/about and /under-the-hood (no licence stated); welltemperedclavier.org ("free and public domain"); imslp.org Category:Agnew, Roy (44 works listed, no status shown).

---

## Interaction design for a deeper room (item 5)

One principle: **every layer that can be shown can also be asked.** Each layer gets three states: Hidden, **Find it** (the student answers, the app marks against the same data), Shown. The cadence and section data to do this exists today for seven and ten pieces; chords need D3 first.

**Task types**

1. **Find the cadence.** "Tap the bar where phrase 2 ends." Then "Which cadence?" Marked against `cads`. Feedback plays the last two chords slowly (the Ear Lab already does this).
2. **Name the cadence** at a marked fermata or bar (the reverse of 1; easier).
3. **Mark the sections.** Drag section letters or names (A, B, A′; first subject, transition…) onto the score, or tap where each starts. Marked against `sections`.
4. **Label the chord.** A chord is boxed; choose the numeral from four. From Level 4 choose the inversion as well; from Level 5 applied chords appear among the choices.
5. **Spot the non-chord tone.** A circled note: passing, neighbour, suspension or appoggiatura? (Needs the D5 layer.)
6. **Which key now?** At a marked bar, choose the key and its relation to home (dominant, relative minor…).
7. **Same or different?** Two phrases side by side (antecedent and consequent; theme and variation): what changed? Melody, harmony, rhythm, texture, mode.
8. **Follow and stop.** Play with the score; the student presses when the second subject, the trio, or the return arrives. This is the missing sonata and rag recognition (D11) and works on a phone.
9. **Explain it.** One sentence to the journal from a prompt ("Why does bar 12 sound like the climax?"), with a model answer shown afterwards. Not auto-marked.

**Scaffolded by level** (follows table 7)

| Level | Piece type | Tasks |
|---|---|---|
| 1 | folk song, hymn tune | Tap the end of each phrase. Does it sound finished or unfinished? Colour the sections same/different. |
| 2 | hymn tune, 12-bar blues | Name the cadence from all four. Put A and B on the sections. Find where the blues moves to IV. |
| 3 | K. 331 theme, Chopin 7, a binary dance | Find the cadence unaided. Label root-position chords from T/PD/D colour first, then the numeral. Antecedent or consequent? |
| 4 | easy chorale, minuet and trio, rondo | Chords with inversions. Spot the passing note and the suspension. Where does it reach the dominant key and where does it come home? |
| 5 | chorales, K. 545, rags, Chopin 20, a Lied | Applied chords and the cadential 6/4. Mark exposition, development, recapitulation by ear, then check. Strain order of a rag. Word and music in the Lied. |
| 6 | Chopin 20 and No. 4, fugue, rhythm changes | Augmented sixths and the Neapolitan. Find every subject entry. The bridge of rhythm changes. |
| 7 | fugue, a 20th-century piece | Voice-leading commentary: write, then compare. Stretto. A piece where numerals do not fit: say why. |

**Supporting changes**: play from any phrase or section and loop it (D13); a "reveal one hint" step before the answer (the bass note, then the function colour, then the numeral); results saved to the journal and counted like Ear Lab rungs; a teacher switch to lock layers Hidden for a class test; the blind-analysis "Open this score in Analysis" link landing on the phrase just heard, not the top of the score.

---

## Screenshots

`tests/reports/audit_050/shots/D/`: `room_chorale_1440.png` (the room), `<score>_NN.png` for all ten scores with every layer on (for example `ohaupt_00.png`, `k545_00.png`, `k545_01.png`, `maple_01.png`, `chopin20_00.png`), `level1_room.png`, `blind_analysis.png`, `listening_map.png`, `my_progression_empty.png`, `phone_k331a.png`.

Scripts (outside the repo): `/home/claude/audit_scripts/D/slices.py`, `cadchk.py`, `shots.py`, `interact.py`.
