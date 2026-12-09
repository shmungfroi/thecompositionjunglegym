# Report: batch A5 (text fixes), The Jungle Gym 0.52

Builder: Claude Fable 5.2. Branch `052-a5` (from `052-base`). App file: `index.html`. Self-checked row by row against `SCOPE.md` and `REGISTER_AUDIT_050.md`; no independent check yet.

Scope change during the build (coordinator message, 9 Dec): Justin answered Q7, Q8 and Q12 with option A, so **R48, R53 and R62 moved from SKIP to BUILD**. R57, R58 and R73 stay skipped. R38 (Picardy) is in held batch A4 and was not touched.

## Rows

| Row | Result | What was done |
|---|---|---|
| R41 | Done | Fugue card in Forms reads "In climb 13" and opens climb 13 (full card: gold "Open climb 13" button; compact card: the whole card is the link). No longer dimmed. |
| R42 | Done | Song cards: builder notes removed from the line students see. Slot and sourcing notes moved to a new Teacher-notes line, "About this example" (new data field `tnote`). Student lines kept or rewritten: Johnny B. Goode and The Girl from Ipanema unchanged; Learn to Fly, Free Fallin', You Are the Sunshine of My Life (add9) and This Love use Lane E's wording or the same pattern. Weather With You, Back in Black, Dance Monkey, Dance to This, Somebody That I Used to Know, Let It Happen, Something, Summertime, Desperado, Maiden Voyage: no student line. Keys room: Amazing Grace and Voiles notes reworded ("Fallback:" gone); the stock line "Fallback pick for this genre" removed. |
| R43 | Done | Uptown Funk carries one note in both rooms: "One mild swear word and mild innuendo." "(lyrics not word-checked)" removed. |
| R44 | Done | "No content concerns." is the stock phrase (about 45 notes). Let It Happen, Bruno, Dance to This, Interstate Love Song, Michelle, Wait For It reworded per Lane E. See "Judgement calls" for Let It Happen. |
| R45 | Done | Thunderstruck relabelled from the Metal slot to "Australian pick" (AC/DC; the mode data is untouched) and its stand-in note removed. The Keys-room count now leaves the Australian pick out of "n of 5", as the Chord Library does. The slot-honesty check now covers SCSONGS and IVSONGS. |
| R46 | Done | Every climb 13 checker row ends with a tradition label from the practice switch: "tonal counterpoint (Baroque)" or "modal counterpoint (Renaissance)"; the app's own limits (FS0 length, FS2 span) say "this exercise". |
| R47 | Done | Gym ending reading carries the "common practice" label. |
| R48 | Done (added 9 Dec, Q7 A) | Climb 1 opening and "Why a drone?" lines use Lane E's wording; the didgeridoo is held out of the drone list. |
| R49 | Done | "most Western tonal music". |
| R50 | Done | "which common-practice harmony usually avoids". |
| R51 | Done | Major pentatonic: Lane E's wording. |
| R52 | Done | Harmonic minor and Phrygian dominant: Lane E's wording (film villains, klezmer, flamenco, Hijaz). |
| R53 | Done (added 9 Dec, Q8 A) | "jazz manouche (often called gypsy jazz)" in the minor 6th chord text and the Minor Swing note; Haydn: finale, Rondo all'Ongarese (the "Gypsy Rondo"), as Lane E wrote it. One source URL still contains "gypsy-jazz" (it is the address of the page). |
| R54 | Done | Gym: "It is still a perfect cadence; for the strongest full stop put both chords in root position, with do in the melody." |
| R55 | Done | P, T, S, K credited to Jan LaRue; Hepokoski and Darcy's P, TR, S, C named. |
| R56 | Done | Theme and variations table: element for Minore / maggiore reads "pitch (tonality)". Missed in my first pass and added in a later commit (`6509928`), after the slow suites had run. |
| R57 | Skipped | Source check pending (K. 545 bars). |
| R58 | Skipped | Source check pending (Hutchinson 22.7). |
| R59 | Done | "share only one note with the C major chord". |
| R60 | Done | Points to "the four-part checker in Voices". Room not renamed (A6). |
| R61 | Done | Bruno listen-for: Lane E's wording. |
| R62 | Done (added 9 Dec, Q12 A) | Level 1: "beat, do–re–mi, the major scale, major and minor chords". Level 2: "sus and 7th chords, minor scales and the blues scale, more cadences". Levels 3 to 7 unchanged (L133). |
| R63 | Done, in part | The "yet: they arrive in a later update" line now shows for scales at Levels 6 and 7, scores at Level 6 (not 7) and voicings at Level 7, where the log says the tables plan items (table 2; L121; L124). Not extended to intervals, cadences, forms or climb lists: the re-tag tables are project docs I cannot read here, so I could not confirm which levels they plan. |
| R64 | Done | Climb 13 shows "Levels 4 to 7" (card and page); tab reads "Levels 4–5 · Canon and invention". See "Judgement calls". |
| R65 | Done | "two dominant 9ths a semitone apart (♭III9, II9) before V". |
| R66 | Done | "The second part of Fux's course". |
| R67 | Done | "long-short-medium: the lilting siciliano rhythm". |
| R68 | Done | Lane E's wording. |
| R69 | Done | Lane E's wording. |
| R70 | Done | "Ah, vous dirai-je, maman" throughout. |
| R71 | Done | Blind analysis note is Lane E's sentence. Climb 2 Teacher notes keep the sources and source-label sentences; the dated change list moved to `docs/CLIMB2_RULE_AUDIT_16NOV.md`. |
| R72 | Done | "so the bass steps down do–ti–la before dropping to fa". |
| R73 | Skipped | Waits for relay R010. |
| R74 | Done | "walks down the circle chord by chord". |
| R75 | Done, in part | The two dead "opens in the next build" messages and the `cjg_prog_undo` write are deleted. The other logged dead code (`earGenMel`, `LADSTG`, `earBands`) is Ear Lab code and was left alone, because batch A7 is editing the Ear Lab on another branch. |

## Judgement calls to confirm

- **R64 changes data, not only a label.** `CLRANGE` for climb 13 went from [2,7] (table 5) to [4,7], so at Levels 2 and 3 climb 13 now sits under "Ahead of you" instead of "New". `unit_test` held the table 5 value and was updated with a note to put [2,7] back when the Level 2 rounds are built.
- **R45: relabel, not a gap.** The row allowed either. Thunderstruck stays as an example, under "Australian pick".
- **R44, Let It Happen:** "Mostly clean" became "No content concerns." I did not check the lyric; Lane E offered this wording as one of two options. Worth a look by someone who knows the song.
- **R42:** which notes count as "student-useful" was my call for Something, Summertime, Desperado, Maiden Voyage and the second half of Free Fallin' (all chart-disagreement notes: moved to Teacher notes).
- **R46:** only FS0 and FS2 are tagged "this exercise". Lane E also mentions "three bars" as an app limit; I found no checker message for it.

## Regression tests added

- `tests/content_lint.py`, new section `a5_text`: builder words in every printed song field (R42, R44); one content note per song across tables (R43); slot honesty over SCSONGS and IVSONGS, two new fixtures (R45); retired phrases stay out (R41, R48, R53, R54, R55, R70, R71, R75); "climb n's checker" pointers resolve and no climb number past 13 (R60); advisory list of over-general phrases, counted not failed (R48 to R52). Run against the `052-base` page it reports 82 failures; on this branch 0.
- `tests/terms_test.py`, new targeted block `A5` (browser): Gym reading never says "needs both chords in root position" and still calls V6–I perfect (R54); Gym reading has its label (R47); every climb 13 checker row has the right label, tonal and modal, canon and fugue (R46); the Fugue card, full and compact, opens climb 13 (R41).
- `tests/unit_test.py`: Level 1 and 2 lines, with every phrase matched to an item tagged at that level (R62); climb 13 range and tab label (R64).
- `tests/level_mark_test.py`: empty-band wording for scales, scores and voicings (R63). This suite already held the band-text check, so the test went there.

## Suites run

| Suite | Commit | Result |
|---|---|---|
| `content_lint` | `6509928` | Pass. All sections 0 failures (new `a5_text`: 0 failures, 0 advisories; 56 chord songs, 25 scale songs, 39 interval songs). |
| `terms_test` (TERMS_FAST=1) | `6509928` | Pass, 0 failures (64,224 counted checks; A5 block: 65). |
| `terms_test` (full, Levels 4 to 6) | `a838cc3` | Pass, 0 failures (153 views, 2,356 clicks scanned). |
| `unit_test` | `6509928` | Pass, 1,247 checks, 0 failures. |
| `level_mark_test` | `6509928` | 595 checks. Passed 2 runs of 4; the other 2 failed one check, "S2: focus after tab 2" (Ear Lab rung-tab focus, at 390 px once and 820 px once). The same check failed 1 run in 4 on `052-base`, so it is an existing intermittent check, not from this batch. All R63 checks passed every run. |
| `pageerrors_test` | `a838cc3` | Pass, 0 errors (357 views, 10,107 clicks, 881 random clicks). |
| `layout_test` | `a838cc3` | Pass, 332 views, 0 findings. |

`6509928` differs from `a838cc3` by one string (R56, "tonality" to "pitch (tonality)" in a table cell). `pageerrors_test`, the full `terms_test` and `layout_test` were not re-run after it.

## Not tested

- `level_mark_test` S2 (rung-tab focus) is intermittent on this machine, on the base branch too: worth hardening, like the logged sound_test check.
- No real phone, no iOS Safari, nothing judged by ear (text batch).
- The other suites in `run_all` were not run (left for the merge gate).
- Song facts were not re-checked: wording only (R010 owns the data).
- No independent check has been run on this batch.
