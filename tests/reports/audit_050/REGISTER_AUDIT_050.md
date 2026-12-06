# Register: full detail audit of The Composition Lab (Composition Jungle Gym) 0.50

**What this is.** One correction register built from five audit reports (Lanes B to F, 7 Dec 2026), merged so duplicates become one row. Justin approves it row by row. Nothing has been fixed. Corrections come first (Part 1); new ideas are kept apart for later (Part 2); decisions that are his are in the Questions at the end.

**Baseline.** `main` @ 70e5f61, which is the 0.50 release (9a1892a) with records added. Lanes B and F ran on branch `audit-050` @ 54d31c0; `index.html` is unchanged since 9a1892a, so all five lanes audited the same app.

**Models.** Lane B Opus 5.5. Lane C Opus 5.5. Lane D Fable 5.2. Lane E Fable 5.2. Lane F Fable 5.2. This reconciliation: Sonnet 5.5. Every check was a self-contained audit by an agent that did not build the app. No ChatGPT check has been made yet (relay R010 covers the data tables: chord formulas, scales, cadences, songs, level placement; Lane E did not duplicate it).

**Source findings.** 147 ids: B 20, C 14, D 21, E 53, F 39. Two are recorded passes and not carried (E19, E43).

**Register totals (Part 1).** 118 rows. By severity: Must 20, Should 62, Could 32, no severity 4 (B3 contested, D12 closed, two already-logged layout items). By status: Confirmed 103, Already logged 8, Contested 3, Drafted 3, Closed 1. Part 2: 22 new features and 21 analysis pieces. Questions for Justin: 20.

**Status words.** Confirmed: found and reproduced. Already logged: in STATUS.md or the register already; still present. Contested: a lane disagrees with the spec or the approved decision. Drafted: reported but not verified (a source or edition could not be read). Closed: no longer true.

**Severity.** Must = broken, wrong, or misleads a student. Should = clearly worse than it should be. Could = improvement. Where two lanes differed I kept the higher and say so in the row (R3, R7). Lane F rated F2 (welcome and help) a Must; I moved it to Part 2 because it is a build, not a repair (N1).

**Not checked anywhere** (pooled from each lane):
- Real phones and Safari: hidden tab and phone lock, iOS audio unlock, Bluetooth delay, real touch (B, F). 390 px is Chrome emulation.
- Anything by ear: loop seam audibility, sound quality, clap and tone feel, playback of scores (B, C, D, F). Timing was read from scheduled audio times, not recordings.
- Clipboard and download dialogs: Copy chord chart, Save as text, Export MIDI; MIDI opened in a DAW (B, F).
- Only rung 1 of each Ear Lab drill was tried in the transport check; the repo transport_test covers all rungs and was not re-run (B). The four existing Ear Lab suites were not run (C). Ear Lab chord-quality, cadence and bass rows 13-21 are "as table" in the repo copy, so not checkable (C).
- Not clicked one by one: climb 12 other players, climb 13 fugue players, climb 2 three-voice players, climb 6 circle player (B, code only). Only climbs 1, 2, 9, 13, one form, one score and two Ear Lab drills were opened in the design lane (F).
- Long scores photographed only in part (K. 545 to about bar 60; rags to about bar 50-70); Chopin readings not compared with the 1839 first edition; music21 not installed so numeral_reread was not run (D).
- GitHub pages were blocked, so licences living only in a repo are Not confirmed (D). Two Hutchinson pages (circle of 5ths, chromatic mediants) were blocked, so E28 and E29 are Drafted (E). The First Nations research note and decision log L01-L111 were not readable (E).
- Checker messages were read in code, not each triggered (several hundred); song data, chord formulas, scales and cadence tables were not checked (E, R010).
- Listening map and "My progression" looked at empty only (D). Light theme: none exists to test (F). The live GitHub Pages site was not opened (F). Full tests/run_all was not run in any lane.


---

# PART 1: CORRECTIONS

Fix batches in this order. Each is a sensible unit of work. Shared fixes are noted (for example R21 to R24 are one change to how the Gym schedules sound).

| Batch | Rows |
|---|---|
| A1 Musts (all areas, broken or misleading) | 20 |
| A2 The Gym (playback and phone use) | 6 |
| A3 One Play/Stop toggle everywhere (L127) | 7 |
| A4 Solfa and terminology consistency | 7 |
| A5 Other text fixes (old names, builder notes, tags, accuracy) | 35 |
| A6 First use and design | 21 |
| A7 Ear Lab content | 12 |
| A8 Analysis accuracy | 10 |
| Total | 118 |

## A1 Musts (all areas, broken or misleading)

All Musts, whatever the area. The Gym Musts (R1, R6, R7) are here, not in A2.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R1 | B1 | Gym: change key, load a famous loop or Undo while the loop plays, and the sound keeps playing the old chords while the screen shows the new ones. | The loop reads the current chords at each pass, not the list it started with. | Must | Start a loop, change key / famous / undo: next pass plays the displayed chords. | Confirmed |
| R2 | B2 | Climb 1: after Esc, Space or the top Stop, the drone button still says "Stop the drone", and pressing it turns the drone on. | Redraw the drone button whenever sound is stopped. | Must | Drone on, press Esc: button reads "Drone on"; one press starts it. | Confirmed |
| R3 | B18 + F1 | A brand-new user opens at Level 5 (Senior), with no question asked. (B rated Could, F rated Must; kept Must because a Year 7 student is shown senior content first.) | Default to Level 1 for new visitors (Q1). The "which level?" welcome card is in Part 2. | Must | Clear storage: level is 1 and the first screen is at Level 1. | Confirmed |
| R4 | F3 | The first chord a Level 1 student meets is Bm7, a Level 3 chord listed under "Ahead of you"; Voicing opens on it too. | At Levels 1 and 2, with nothing saved, open Library and Voicing on C major. | Must | Level 1, fresh profile: Library and Voicing open on C. | Confirmed |
| R5 | F6 + E48 | Text says "Everything you have met is below" at Level 1 (Analysis, climb 2), but nothing is below, only "Ahead of you". Climb 2 shows the empty band twice. | Say what is true: "This climb starts at Level 3. Everything is open below, under Ahead of you." Show one note per page. | Must | Level 1: no "you have met" sentence in Analysis or climb 2; at most one empty-band note. | Confirmed |
| R6 | F13 | Gym chord cards have eight tiny unlabelled buttons (21 to 30 px), and the "▶" on them means "move right" while ▶ means Play everywhere else. | Tap a card to select it, then show one row of full-size labelled actions (Shorter, Longer, Invert, Copy, Remove, left, right). Never use ▶ for moving. | Must | 390 px: no button under 44 px in the Gym cards; no ▶ that is not Play. | Confirmed |
| R7 | F14 + B14 | Gym on a phone: Play and the chord buttons are never on screen together (Play at 926 px, chords at 1375 px). (B rated Should, F rated Must; kept Must because it is Justin's main tool.) | Loop cards first, chord buttons right under them, famous loops after. Sticky Play, tempo and Loop bar above the tab bar. Intro paragraph behind a "How this works" link. | Must | 390x844 with four chords: Play and the seven chord buttons are on the first screen. | Confirmed |
| R8 | F18 | Climb 9 function key runs together: "TtonicPDpre-dominantDdominant..." with no gaps. | Give each key item a gap and a space. | Must | Layout test: neighbouring key items do not touch. | Confirmed |
| R9 | C1 | Ear Lab rhythm place 2 is clapped but has minims and rests, so about 56% of questions have a second answer that sounds identical and is marked wrong ("Not this time, 3 of 4 beats"). | Play place 2 on a tone, as table 08 says. Until then, mark a clap-identical answer right. | Must | Clapped rungs have no two items with the same onsets; a place 2 item plays tones. | Confirmed |
| R10 | D1 | Rags (Maple Leaf, Entertainer), K. 545 and K. 331 play the first-time bar and second-time bar one after the other and play no repeats, so students hear music that is not written. | Build the play order from the source's own no-repeat list (skip first endings); better, play the repeats. Add "Repeats are not played" until then. | Must | No first-ending bar is followed straight by its second-ending bar in the play order. | Confirmed |
| R11 | D6 | Blind analysis: four items (O Haupt phrase 5, Jesu phrases 2 and 5, Chopin 20 bar 4) end on V after V-of-V, and the app answers "Imperfect". Heard alone it is a perfect cadence in the new key. | Accept both answers for these four, or take them out of the pool (Q10). The score labels are in A8. | Must | No blind item with a single-key answer where the last two chords are X/V then V. | Confirmed |
| R12 | E1 | Two sets of chromatic solfa: Ear Lab uses te, le, se, me, ra; climbs 7 and 8, Chord Library and Keys use ma and ta. A student sings "ta" in climb 8 and is marked on "te" in the Ear Lab. | Use Justin's chart everywhere (ma becomes me, ta becomes te), and fix the rule sentence at line 4436. | Must | Lint: one syllable table; fail on any solfa syllable outside it. | Confirmed |
| R13 | E2 | Climb 3 cadence cards use do-based minor (le to so, ti to do) even in a minor key; the Ear Lab uses la-based. | Make each sentence depend on the key's mode (la-based in minor). New wording is in Lane E. | Must | Open each cadence card in A minor: no "le", "me" or "te" syllables, "la" present. | Confirmed |
| R14 | E3 | Climb 3 Phrygian cadence says "the top rises to ti". The upper voice that makes it rises a tone to the dominant (re to mi), not to the leading note. | Reword: bass falls fa to mi while an upper voice rises re to mi. | Must | Card solfa matches the outer voices of the app's own iv6 to V voicing. | Confirmed (theory; app voicing not inspected) |
| R15 | E4 | Voicing coach says the cadential 6/4 resolves mi to re and do to ti in every key. In minor it is do to ti and la to si. | Take the syllables from the key (major or minor). | Must | satbCheck on i 6/4 to V in A minor says "la" and "si". | Confirmed |
| R16 | E5 | Climb 2 rule book uses "re-do" and "ti-do" for every mode, while the same page's ladder uses parent-major solfa. In Dorian, re is the final. | Say it without solfa ("from the note above or below"). Wording is in Lane E. | Must | Lint: no "re-do" or "ti-do" in the climb 2 rule table. | Confirmed |
| R17 | E8 | Climb 9 tells a Level 5 student to go to "Level 2 (Voices)", the old area name. | Say "in the Voices room". | Must | Lint: no "Level n" used as a place. | Confirmed |
| R18 | E9 | Climb 12 says "Level 1, Keys, Scales & Intervals", the old area name. | Say "in the Keys & Scales room". | Must | Same lint as above. | Confirmed |
| R19 | E14 | Phrase, period and sentence table uses "HC or IAC, then PAC" with no explanation (US abbreviations). | Write "imperfect cadence (or perfect, less final), then perfect cadence". | Must | Lint: HC, IAC, PAC, PD not in rendered text. | Confirmed |
| R20 | E45 + E46(a)(b) + F36 | The level list promises 11ths, 13ths, altered dominants, quartal and slash chords (Levels 6-7), augmented 6ths and melodic-minor colours (Level 6). They are not in the Library or Gym. Augmented 6ths exist in data but cannot be picked at Level 6. | No wording change (L133). Built in Batches 3-4. Add (a) and (b) to the Known gaps list. Whether to bring forward is Q14. | Must (to build) | Data test: every word in a level line matches at least one item at that level. | Already logged |

## A2 The Gym (playback and phone use)

Remaining Gym playback faults. R21 to R24 come from one design choice (each pass is scheduled all at once, then restarted); one small look-ahead scheduler fixes them together and makes the background-tab question (R25) safer.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R21 | B4 | Gym: tempo, groove and metre changes wait for the loop to come round (a tempo change heard 8.7 s late; up to 48 s on a slow blues). | Schedule a short window ahead (one bar or chord) so changes land at the next bar. Same fix as B5, B6, B16. | Should | Change tempo mid-pass: new beat spacing within one bar. | Confirmed |
| R22 | B5 | Gym: each loop restart is 36 to 55 ms late and clips the last chord (it stops everything, then restarts). | Schedule the next pass on the audio clock to begin exactly at the end of the last, letting the last chord ring over. | Should | Beat gap across the seam equals the beat (within 5 ms) for 10 passes. | Confirmed |
| R23 | B6 | Gym: "Loop: off" pressed while playing is ignored; the loop keeps going. Loop on during a single pass does not loop. | Read the Loop setting at each restart. | Should | Loop on, Play, Loop off: playback stops at the end of the pass. | Confirmed |
| R24 | B16 | Gym: tapping a chord while the loop plays turns the whole loop down until the next restart. | Play auditions through their own volume control. | Could | Audition during a loop: master volume unchanged. | Confirmed |
| R25 | B13 | Nothing stops sound when the browser tab is hidden or the phone locks (no handler). Not testable here on a real phone; it may also stall the Gym loop in the background. | Needs Justin's ruling (Q11): stop everything on hidden, or let the Gym loop keep running. | Should | Hidden event gives silence, or the Gym continues, per his answer. | Confirmed (behaviour); Contested (whether wanted) |
| R26 | F17 | Gym "Pop anthem" tooltip is cut off at "The " because the text has double quotes inside the title attribute. | Escape the quotes. | Should | Title equals the full text for all 16 famous loops. | Confirmed |

## A3 One Play/Stop toggle everywhere (L127)

Decision L127(3): one toggling Play/Stop. Sound already stops on every room change, Esc and Space (99 of 99 sounding controls tested).

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R27 | B7 + D14 + F39 | Separate "Stop" buttons remain in all ten Forms, Analysis and climb 13, next to Play buttons that already toggle (three Stops show at once). | Remove the separate Stop buttons. The toggle, top-bar Stop, Esc and Space cover them. | Should | No separate Stop button in any view. | Confirmed (decision already made, L127) |
| R28 | B3 | The spec says the Ear Lab still has separate Play and Stop. It does not: the ring button is one toggle at both widths, with a double-tap guard. Space, Esc and leaving the room all stop it. | No change. Strike the spec's "known finding". | – | Keep the Ear Lab section of transport_test. | Contested (already done in 0.50) |
| R29 | B9 | Quiz controls are not toggles: "Again" restarts instead of stopping, and in climb 1 Start turns the drone on, which the drone button then cannot stop with the melody. | "Again" shows "Stop" while its sound plays. Start stays as "next question". | Should | Again while playing reads Stop; pressing it gives silence. | Confirmed |
| R30 | B8 | A double tap on any Play (outside the Ear Lab) starts and stops at once, so nothing is heard (87 of 87 buttons). On quiz Start it skips question 1 unheard. | Use the Ear Lab's 300 ms double-tap guard for every Play. | Should | Two clicks 60 ms apart: still sounding after 0.5 s. | Confirmed |
| R31 | B10 | Keys intervals "Hear it again" and "Next interval" play over the last interval (2 notes, then 4, then 6 sounding). | Stop sound before each question plays. | Should | Press Again twice quickly: only the last pair sounds. | Confirmed |
| R32 | B11 | Climb 13 "Hear: a canon made by the app" plays the student's own leader, and "Compose a canon" overwrites the student's leader without asking. | Keep the app's canon separate with its own Play; leave the student's line alone. | Should | Write 2 notes, Compose: leader unchanged; Hear card plays the composed canon. | Confirmed |
| R33 | B12 | "Play mine" with nothing written gives no message (Forms, climbs 1 and 2); some show Stop over silence for up to 2 s. | One message: "Write some notes first" / "Add some chords first". | Could | Each empty "mine" player gives a message and no Stop. | Confirmed |

## A4 Solfa and terminology consistency

Wording rules: movable do, la-based minor, Australian terms first.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R34 | F7 + E11 | One room has up to three names: Chord Library / Chords / Seed Bank / "seed"; Voices / Voicing / Voicing Lab; Gym / Progression Playground. "Seed Bank" still shows in the page title, a Voices button and a Gym tooltip. | One name per room in rail, heading and buttons (Q3). Suggest Chord Library, Voicing, The Gym. | Should | Rail label, heading and cross-links use the same word. | Confirmed (needs Justin) |
| R35 | F8 | "Climb" means two things: the 13 lessons, and the Gym loop ("Your climb", "Famous climbs", "Climb cleared"). Every room says "Before you climb". | In the Gym say "your loop" ("Famous loops", "Loop cleared"). Rename the prompt "Before you write". | Should | No "climb" text in the Gym except links to Climbs. | Confirmed |
| R36 | E10 | Keys interval quiz says "Uses the intervals for your stage." | "for your level". | Should | Lint: "stage" in any case, outside the curriculum table. | Confirmed |
| R37 | E6 | Climb 13 messages are major-only (do, so, mi) though its built-in subject is A minor. | Add the minor-key syllables (la, mi, do). | Should | Fugue subject check in A minor names la and mi. | Confirmed |
| R38 | E16 | "Picardy third" is used 12 times; the Australian and UK name is tierce de Picardie. | First mention per room: "tierce de Picardie (US: Picardy third)" (Q6). | Should | terms_test gains the pair. | Confirmed (needs Justin) |
| R39 | E7 | Two song notes say "sol" where the app's syllable is "so". | Change to "so". | Could | Lint: "sol" in visible text. | Confirmed |
| R40 | C14 | Table 08 melody place 12 says "ta and fi"; the app uses "te". | Change the table to "te and fi". | Could | terms_test flags "ta" outside time names. | Confirmed |

## A5 Other text fixes (old names, builder notes, tags, accuracy)

Old names, builder notes, tags and accuracy of music facts. Wording for most rows is already written in Lane E.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R41 | E12 | Forms: the Fugue card says "Coming in climb 13" though climb 13 is built. | Say "In climb 13" and make the card a link. | Should | Fugue card has a working link. | Confirmed |
| R42 | E39 | Builder notes show to students on about 14 song cards ("Australian line (optional extra)", "describe as...", "stand-in"). | Split the field: keep student-useful music notes; move slot and sourcing notes into Teacher notes. | Should | Lint: no builder words in any printed song field. | Confirmed |
| R43 | E40 | Uptown Funk has two different content notes (Library vs Keys), and the Keys one admits "lyrics not word-checked". | Use one note in both places. | Should | A song in two tables carries the same note. | Confirmed |
| R44 | E41 + E42 | Vague teacher notes ("Mostly clean", "No content tag raised in the sources checked", "Clean; French phrases"); "Clean" is the stock word in about 30 notes. | Plain wording; "No content concerns." as the stock phrase. | Could | Lint on builder words. | Confirmed |
| R45 | E44 | Thunderstruck is a "metal-adjacent stand-in" in the Keys room; the slot-honesty check covers SONGS only, not SCSONGS. | Show a Metal gap or relabel; extend the check to scale songs. | Should | Slot-honesty check covers SCSONGS and IVSONGS. | Confirmed |
| R46 | E20 | Climb 13 checker messages carry no tradition tag. | Add "tonal counterpoint (Baroque)", "modal counterpoint (Renaissance)" or "this exercise". | Should | Every checker row has a tradition label. | Confirmed |
| R47 | E21 | Gym ending reader has no tradition tag. | Add "common practice", as Analysis does. | Should | Same test. | Confirmed |
| R48 | E22 | Climb 1 opens "Before harmony there was the drone" and puts raga and bagpipes in the past; it also lists a didgeridoo as a drone (it is not only a drone, and has its own protocols). | Reword so no tradition is an early stage (Lane E has the lines). Hold the didgeridoo until checked (Q7). | Should | Advisory lint on "before harmony", "long before". | Confirmed (needs Justin) |
| R49 | E23 | Major triad: "the triad that most music calls home". | "most Western tonal music". | Should | Advisory lint. | Confirmed |
| R50 | E24 | Climb 6: "which harmony usually avoids" has no tradition. | "which common-practice harmony usually avoids". | Should | Advisory lint. | Confirmed |
| R51 | E25 | Major pentatonic: "impossible to sound wrong", "every continent". | Plainer, truer wording (in Lane E). | Could | Advisory lint. | Confirmed |
| R52 | E26 | Harmonic minor and Phrygian dominant use "exotic" and "Middle-Eastern-flavoured". | Name the real uses (film villains, klezmer, flamenco, Hijaz). | Could | Advisory lint on "exotic". | Confirmed |
| R53 | E27 | "gypsy jazz" (minor 6th chord, Minor Swing) and Haydn's "Gypsy Rondo" use a word that is a slur to many Romani people. | "jazz manouche (often called gypsy jazz)"; "Rondo all'Ongarese" (Q8). | Could | – | Confirmed (needs Justin) |
| R54 | E15 | Gym says a perfect cadence "needs both chords in root position", then calls the same thing a perfect cadence. In Australian and UK use V to I is perfect in any position. | Reword: it is still perfect; for the strongest full stop use root position (text in Lane E). | Should | terms_test: Gym reading never says "needs both chords in root position". | Confirmed |
| R55 | E17 | Sonata table credits P, T, S, K letters to Hepokoski and Darcy. They are Jan LaRue's; H&D use P, TR, S, C. | Fix the attribution. | Should | – | Confirmed |
| R56 | E18 | Theme and variations table lists "tonality" as an element; it is not a syllabus element. | "pitch (tonality)". | Could | – | Confirmed |
| R57 | E28 | Climb 6 sends students to K. 545 bars 5-10 for the circle of 5ths; those bars are scales over a stepping bass. The falling-5ths passage is after the second tune (about bars 18-21). | Point to the right passage after checking bars in Analysis. | Should | – | Drafted (source check pending) |
| R58 | E29 | Climb 12 calls i to bVI (A minor to F major) a chromatic mediant; in minor that is the ordinary VI. A chromatic mediant needs a quality change (i to bvi). | Check Hutchinson 22.7, then reword. | Should | – | Drafted (source check pending) |
| R59 | E30 | Climb 12: "keep only one note from C major" is true of the chord, not the scale. | "share only one note with the C major chord". | Should | – | Confirmed |
| R60 | E31 | Climb 12 says parallel 5ths are what "climb 3's checker forbids"; climb 3 has no such checker (Voices does). | Point to the four-part checker in Voices. | Should | Cross-reference lint resolves pointers. | Confirmed |
| R61 | E38 | We Don't Talk About Bruno: "the key feels as much like G7 as C minor". A key cannot feel like a chord. | Reword (text in Lane E). | Should | – | Confirmed |
| R62 | E46(c) | Level 2 line says "the major scale, first cadences", but tables 2 and 4 put both at Level 1 and the Keys list shows Major under Level 1. | Reword Level 1 and 2 lines to match the tables (Q12). L128 approved the present wording, so needs Justin's tick. | Should | Data test: line words match tagged items. | Confirmed (needs Justin) |
| R63 | E47 | Empty-band wording differs between rooms (Library "arrive in a later update", Keys "Everything you have met is below", Analysis "No new scores"). | Use L133's wording where the tables plan items for that level. | Should | Band text depends on whether the table has items at that level. | Confirmed |
| R64 | E49 | Climb 13 says "Levels 2 to 7" but has nothing for Level 2 and its tabs say Level 4 and 6. | Show "Levels 4 to 7" (or "Rounds arrive in a later update"). Tab label "Levels 4-5". | Should | A climb's range starts at its first built content. | Confirmed (rounds Already logged, Batch 1) |
| R65 | E32 | Climb 11: "two dominant 9ths sliding down by semitones into V" (bIII9 to II9 is a semitone; II9 to V7 is a fifth). | "two dominant 9ths a semitone apart before V". | Could | – | Confirmed |
| R66 | E33 | Climb 2: "Fux's second book" for three-part writing. | "the second part of Fux's course". | Could | – | Confirmed |
| R67 | E34 | Rhythm cell called "long-short-short (siciliano)"; it is long-short-medium. | "long-short-medium". | Could | – | Confirmed |
| R68 | E35 | Climb 6 sentence about seven perfect 5ths is hard to follow. | Clearer wording (in Lane E). | Could | – | Confirmed |
| R69 | E36 | Climb 3 Phrygian "Where you hear it" says the same thing twice. | One sentence (in Lane E). | Could | – | Confirmed |
| R70 | E37 | "Ah ! vous dirai-je" and "Ah, vous dirai-je" both appear. | Use "Ah, vous dirai-je, maman" throughout. | Could | – | Confirmed |
| R71 | E50 | Process notes show as teaching text: blind analysis "re-read in music21..., 18 Nov 2026"; climb 2 teacher notes carry a dated change log. | Plain sentence; move the change list to docs. | Could | – | Confirmed |
| R72 | E51 | Climb 5: "do-ti-la(-so)-fa" bracket is confusing. | "steps down do, ti, la before dropping to fa". | Could | – | Confirmed |
| R73 | E52 | Isn't She Lovely note: "A dominant ninth leans on the tonic". | "A dominant 9th that pulls back to the home chord" (check data with R010 first). | Could | – | Confirmed |
| R74 | E53 | Climb 6 Fly Me to the Moon: "climbs down the circle". | "walks down the circle chord by chord". | Could | – | Confirmed |
| R75 | E13 + B19 (dead code) | Dead messages remain ("The Gym opens in the next build...", "The Oracle opens in the next build...") and a saved undo key (cjg_prog_undo) is written but never read. | Delete with the dead code already logged. | Could | – | Confirmed |

## A6 First use and design

First use, phone use, accessibility and the family design layer. The design-layer rows (colours, name, AI-look) wait for Q2, Q4, Q16, Q18 and Q20.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R76 | F4 | Climb 1 at Level 1 opens the drone on E (four sharps, "Ionian", "leading note"). | Default the drone to C (or D for Dorian) at Levels 1-2. | Should | Level 1, fresh: climb 1 drone is C. | Confirmed |
| R77 | F5 | Ear Lab opens on Cadences for everyone, including Level 1 where it shows "not yet" and lands on a Level 2 rung. | On first visit open the first drill with a written rung at the learner's level (Pulse and metre at Level 1). | Should | Fresh Level 1: Ear Lab opens on Pulse and metre. | Confirmed |
| R78 | F9 | Teacher information leads every student page: a "SYLLABUS ... 3 outcomes" strip and an all-caps kicker push the heading 200 px down on a phone. | Move the strip into a "For teachers" disclosure at the foot (or behind the Teacher notes switch), off by default (Q19). Drop the kicker on phones. | Should | 390 px: heading starts within 120 px of the top bar. | Confirmed (needs Justin) |
| R79 | F10 | The browser tab title never changes: "Composition Jungle Gym · Seed Bank" in every room. | Title follows the room. | Should | Title contains the room name after each hash change. | Confirmed |
| R80 | F11 | The app still says "Composition Jungle Gym" (top bar, title, footer, chord-chart export, MIDI track). The family name is The Composition Lab ("a Shmungfroi instrument"). | Rename (Q2). | Should | Design checker passes the name row. | Confirmed (needs Justin) |
| R81 | F12 | Most buttons are 28 px tall on phones (Gym Play, Loop, Rotate, Clear, Undo, level button 32 px, Journal close 24x30). The Ear Lab is already 44 px. | Give every button a 44 px minimum height under 760 px. | Should | Ear Lab 44 px check extended to all rooms at 390 px. | Confirmed |
| R82 | F19 | The Journal does not close with Escape, and its close button is 24x30 px. | Esc closes it and returns focus; 44 px close button. | Should | Esc removes the open state; focus returns. | Confirmed |
| R83 | F20 | Text under the 11 px charter floor: "Root" label, T/S marks in Keys, "split" on the blues form (10 px) and phone tab labels (10.5 px). Another 122 styles sit at 11-11.9 px (family floor is 12 px). | Lift the four to 11 px now (Q17). | Should | No visible text under 11 px in any room. | Confirmed |
| R84 | F21 | Stop button is white on #d15e5d, contrast 3.84:1 (needs 4.5). Climb 2 dimmed interval numbers are 3.22:1. | Dark text on the red, or the family danger pair; raise the dimmed number to the muted colour. | Should | Contrast of Stop at least 4.5. | Confirmed |
| R85 | F22 | Function colours are the retired values (tonic #9dc995, dominant #d15e5d); the family uses #8fbf6a and #d0574b. | Move to the family values with F23, after checking approved app decisions (Q18). | Should | Design checker "No retired colours" passes. | Confirmed (needs Justin) |
| R86 | F23 | The shared design layer is not in the app (no 1.0 marker, two stacked colour blocks, 44 off-token colours, no print rules, no brand line). | One alignment pass after the audit fixes, not during content batches. | Should | Design checker: marker present, 0 FAIL. | Confirmed |
| R87 | F24 | The app tiles its own trellis (charter-approved), not the family's number-diamond trace; the checker fails it. | Nothing changes until Justin answers (Q4). | Could | Per his answer. | Contested (charter approves the trellis) |
| R88 | F26 | Remaining "AI look" tells: 42 all-caps spaced labels, corner flourishes on every card, everything in rounded cards, blur on bars, 31 gradients. The music graphics look hand-made; the chrome looks templated. | Sentence-case card headings, fewer cards, flourish on one card type (Q20). | Should | Design checker "AI-look tells" clean; screenshot review. | Confirmed (needs Justin) |
| R89 | F27 | The "Ask, Hear, Understand, See, Try, Make" strip on the climbs list looks like tabs but does nothing. On climb 13, "See" and "Make" are dimmed with no reason. | Show it as a sentence on the list page. Dimmed steps say why. | Should | No tab-shaped inert items on the list; dimmed steps carry a note. | Confirmed |
| R90 | B17 | Lost on reload: instrument in the Chord Library (guitar goes back to piano), the current chord, Gym Loop on/off, triads/sevenths, Keys tab, Analysis score. | Store instrument first; then chord, Loop and the rest. | Should (instrument); Could (rest) | Set guitar and E-flat maj7, reload: still guitar and E-flat maj7. | Confirmed |
| R91 | B20 | Bad addresses (#bogus, #climbs/99) open a sensible room but stay in the address bar; a stored tempo of "fast" is accepted. | Rewrite the address to the real route; check stored tempo, groove and metre. | Could | #bogus becomes #seed; bad tempo becomes 90. | Confirmed |
| R92 | F28 | The "Before you climb" prompt changes on each visit and pushes controls down 60-110 px in four rooms. | One prompt per session, shown once, or fold it into the Journal button. | Could | Prompt text stable within a session. | Confirmed |
| R93 | F29 | Forms card shows "Open" twice (a status line above an "Open this form" button). | Drop the status line. | Could | – | Confirmed |
| R94 | F30 | The toast covers the phone tab bar for a few seconds. | Raise it above the tab bar and the floating Stop. | Could | Toast bottom is above the tab bar at 390 px. | Confirmed |
| R95 | F37 | Chord Library layout could be more intuitive; at 390 px "Plant in the Gym" sits at the very bottom. | As logged; add "Plant in the Gym" beside "Hear it". | – | – | Already logged |
| R96 | F38 | Keys & Scales picker card is half empty at 1440 px. | As logged. | – | – | Already logged |

## A7 Ear Lab content

Existing Ear Lab rungs only. Rungs shown as "not yet" are not defects. Building new rungs is in Part 2.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R97 | C2 | Level 1 rhythm is one rung of one bar. Place 1 and 3 are "not yet", and the jump to place 4 changes four things at once (2 bars, new metres, new note values, tone). | Build place 1 (clapped, no minim) and place 3 (2 bars in 2/4, 3/4, 4/4 on a tone). Place 4 then adds only the semibreve and dotted minim. | Should | Depth test: place 1 at least 60, place 2 at least 90, place 3 at least 500 distinct items. | Confirmed |
| R98 | C3 | Rhythm place 7 adds five new cells at once; the table puts the quaver rest and dotted crotchet-quaver at place 6. | Split: place 6 gets those; place 7 the semiquaver figures. | Should | New cells per rung equal the table's list. | Confirmed |
| R99 | C4 + C5 + D10 | Blind analysis has only perfect or imperfect at all three rungs, and 11 / 21 / 30 excerpts (floor is 40). Place 7 draws from 2 pieces, so students memorise answers. Rungs 10 and 13 carry rung 7's content. | Add plagal, interrupted and Phrygian / cadential 6/4 excerpts from the licensed chorales, and app-written SATB phrases for Levels 1-3. Until then, label the rungs honestly. | Should | Each blind rung has at least 40 excerpts, 4 pieces, and the table's answer set. | Already logged (D10); Confirmed (C4, C5) |
| R100 | C6 | Metre place 8 has no 7/4 (table: 7/8, 7/4). | Add 7/4 (4+3 and 3+4). | Should | Place 8 answers include 7/4. | Confirmed |
| R101 | C7 | Bass and numerals place 4 adds ii but not iii. | Add iii progressions. | Should | Place 4 pool includes iii. | Confirmed |
| R102 | C8 | Sing it back marks a note in the wrong octave, the wrong direction, or the inversion as right (octave up passes by singing the start note again). | Allow another octave only for both notes together; require the right side and size. | Should (could be argued Must: it marks wrong answers right) | Hit rule: inversions and unison are not hits. | Confirmed |
| R103 | C12 | Bass and numerals place 3 has only 14 progressions, learnable by heart in a session. | Add 3-chord and 8-chord items (about 40 progressions). | Could | Place 3 has at least 30 distinct progressions. | Confirmed |
| R104 | C10 | Interval quiz register tell: guessing from the top note alone is right 25% of the time at Level 1 (chance 15.5%). | Draw the pair around a fixed middle note; avoid the same question twice running. | Could | Held-out prediction at most chance + 5 points. | Confirmed |
| R105 | C11 | Sing it back score: "Next interval" without singing records nothing; "Hear the answer" after a success counts a miss as well. | Record a skip; do not count "Hear the answer" after a hit. | Could | Success then Hear the answer leaves n = 1. | Confirmed |
| R106 | C9 | Interval quiz and Sing it back have no rungs; at Level 1 the quiz asks 7 intervals up and down from question 1 (table rung 1 is M2 and m3 rising). | Build the rungs as the table says. Wording to say "level" (see E10). | Should | Answer set per rung equals the table. | Already logged |
| R107 | D11 | Forms cards for rag, sonata and sonata-rondo link to Ear Lab blind analysis, which only names cadences, and none of those pieces is in its pool. | Change the link text until a "which section is this?" task exists (Part 2). | Should | Link text matches what the drill does. | Already logged |
| R108 | C13 | Early melody order is diatonic-first (fa at place 2), not Kodaly's pentatonic-first. A choice, not a defect. | Justin to decide (Q9). | Could | – | Contested (approved table chose this order) |

## A8 Analysis accuracy

Accuracy of the ten scores. The labels that exist are accurate in their notes: 135 numerals and 31 cadence rows were checked and no wrong note or cadence type was found.

| id | source ids | finding | proposed change | M/S/C | regression test | status |
|---|---|---|---|---|---|---|
| R109 | D7 | Five chord labels are right in their notes but not what a teacher would write (O Haupt `II6` should be V6/V, Jesu `VII+6`, two O Haupt labels, chorale `IV42` on a passing bass). O Haupt bar 5 shows `vii°6` in one table and `V43` in another. | Hand-correct these six in meta.json; keep the "computed" warning. | Should | Fixture test of the six labels. | Confirmed |
| R110 | D6 | Score labels call a close on V after V-of-V "Imperfect", but a close on vi or IV after its own dominant "perfect in B minor / C major". (The four blind items are in A1.) | Label both ways: "Imperfect in E minor, reached through its own dominant; heard alone, perfect in B" (Q10). | Should | Any X/V then V cadence carries both readings. | Confirmed |
| R111 | D8 | K. 545 note says bar 13 is the pause (medial caesura). The pause is the end of bar 12; bar 13 is a one-bar lead-in. | Reword (T 5-12, bar 13 lead-in). | Should | Text fixture. | Confirmed |
| R112 | D17 | K. 331 theme bar 8 is labelled V7 to I; Variation III calls the same close "cadential 6/4, V, i". The two scores are not linked. | Write both as predominant, cadential 6/4, V(7), I and link them. | Should | Fixture. | Confirmed |
| R113 | D9 | Finer layer rows have no level mark: 0 of 38 numerals on "Jesu" carry one (applied chords Level 5, inversion figures Level 4). The Level 1 cadence layer shows tonicisations and a Picardy third. | Give each label a level in meta.json; dim or tag those above the learner's level. | Should | level_mark_test covers numerals. | Already logged (R-10) |
| R114 | D15 | Levels 1, 2, 6, 7 have no score of their own (Level 1 sees "0 new scores"). | Batch 1 as planned (folk song, hymn tune, 12-bar blues tune). | Should | level_mark_test. | Already logged (Batch 1) |
| R115 | D18 | O Haupt phrase 3 has a fermata with no tag, while five others are tagged. | Tag it "weak close (see table)". | Could | Layout test. | Confirmed |
| R116 | D19 | Small text slips: Chopin 20 "Close 13-13"; The Entertainer credit says "computed by the app" for hand-entered sections; the "computed" note shows under hand-labelled piano pieces. | Fix the three strings. | Could | Content lint. | Confirmed |
| R117 | D20 | Chopin 20 bar 3 has E natural (1839 first edition); many editions print E flat, and nothing explains it. Not checked against the scan. | Add one line to the notes. | Could | – | Drafted (edition not checked) |
| R118 | D12 | The carried gap "playback ignores note lengths" is fixed: one play of BWV 269 sent 229 notes with 8 different written lengths to the sound engine. | Close the item in STATUS.md and the register. Add one Analysis score to sound_test. | – | sound_test covers an Analysis score. | Closed |

---

# PART 2: NEW FEATURES FOUND (for later, after the corrections)

Not corrections. Size: S about a day, M two to four days, L a week or more.

## Features and tools

| id | idea | source ids | size |
|---|---|---|---|
| N1 | First-visit welcome card: "Where are you up to?" with the seven levels (default 1), three doors (Hear a chord, Loop some chords, Train your ear), and a permanent "?" that reopens a short walkthrough per room. Lane F rated this Must; it is new build and is the entry to the in-app guide (L127 item 5), so it sits here. | F1, F2 | M |
| N2 | In-app walkthrough per room and the Word guide (student and teacher layers). Decided in L127, built after the corrections. Lane F's room-by-room outline is the starting brief. | F2 (outline), L127 | L |
| N3 | "For teachers" page: what is at each level, what is stored and where, deep links to rooms, how to export evidence, curriculum and teacher-notes switches, content warning policy. | F (teacher walk) | M |
| N4 | Saved, named Gym loops ("My loops": Wonderwall, Riptide, 12-bar in A), each keeping key, tempo, groove and metre; and a list of saved journal entries. "My pieces" does not exist today. | B19, F15 | M |
| N5 | Typed chord names in the Gym: "C G Am F" turns into I V vi IV in the current key, and out-of-key chords such as Bb become bVII. Today it says "I couldn't read". | F16 | S |
| N6 | Tap tempo, plus typed tempo, minus and plus buttons, and a range of 40 to 200 bpm. | F32 | S |
| N7 | Chord shapes on Gym cards (piano, guitar, ukulele switch) so the loop works as a play-along sheet. | F34 | M |
| N8 | Count-in click and a beat-dot row that lights with the beat. | F33 | S |
| N9 | Space starts and stops the Gym loop (when not typing in a box). | B15, F31 | S |
| N10 | "Heard in:" line under a loaded famous loop, using existing verified song examples only. | F35 | S |
| N11 | Gym empty state with three buttons ("Start with I-V-vi-IV", "Pick chords", "Type chords"), and a "Too high? Change the key, your chords move with it" hint (capo hint for guitar). | F (Gym notes) | S |
| N12 | Export and import a Gym progression (JSON), and include the groove in the MIDI export (block chords only today). | B19 | S |
| N13 | Light theme and a Light / Dark / Auto switch (comes with the shared design layer; projectors in bright rooms). See Q5. | F25 | M |
| N14 | Analysis, interactive: a "Find it" mode on each layer (Hidden, Find it, Shown) with nine task types: find the cadence, name it, mark sections, label the chord, spot the non-chord tone, which key now, same or different, follow and stop, explain it. Nothing in the room can be answered today. | D4 | L |
| N15 | Analysis playback: play from a chosen phrase or section, "play this phrase" on each cadence row, loop a cadence. Today it always starts at bar 1. | D13 | M |
| N16 | Analysis deepening, chords: hand-checked chord layer for Chopin 20 (about 45 chords), Chopin 7, K. 331 theme and Var. III (small); numerals at phrase ends for K. 545 and the rags. | D3 | S each |
| N17 | Analysis deepening, K. 545 and the rags: cadences for every section, keys on the score, themes named. Seven of ten pieces have no chords and three have only section names. | D2 | M |
| N18 | Analysis new layers, in this order: key and modulation band; non-chord tones (chorales, K. 331); motif and sequence brackets; texture per section; Level 7 voice-leading commentary. | D5 | M each |
| N19 | Analysis section-recognition task ("which section is this?") for sonata and rag. Needed for the Forms links (see A7). | D11 | M |
| N20 | Listening map: a link field and prepared maps (about 60 planned, L123), hidden until the student has tried their own. Popular music stays links and timestamps only. | D16 | M |
| N21 | Ear Lab new rungs found thin by Lane C: rhythm places 1 and 3, melody place 1, interval quiz and Sing it back rungs, chord quality places 2-6, and a "choose the pattern you heard" step before writing. Unwritten rungs are not defects; the rest are in Batches 1-4. | C2, C9 (benchmark) | L |
| N22 | Link the K. 331 theme and its variations as one study (five of six variations are missing, so theme and variations cannot be studied as a form). Same work as expansion A1 below. | D21 | M |

## Analysis expansion list (Lane D)

Only confirmed licences can ship. "Confirmed in repo" = licence file already in `scores/src/licences/`. "Confirmed on the web" = read on the source's page on 7 Dec. "Not confirmed" = do not ship until someone reads the licence. Each piece also needs an independent theory check. Lane D's suggested order: fix D1 and D6-D8, deepen the ten, then A4, A1, A3, A2; C8 and C9; B1; C3; C1; B2; C10; C2; then C4, C5, C11, C12, C6, C7, C13. After A1-A3, C3, C8-C10 and C2, eleven of the twelve approved forms have a score (sonata-rondo needs C6). Coverage gaps: no medieval, Renaissance, 20th-century, jazz or Australian piece; 4 composers, all men; 3 of 12 approved forms fully covered. First Nations music is not proposed (needs its own permissions path).

| id | piece and what it fills | licence status | size |
|---|---|---|---|
| A1 | Mozart K. 331 i, all six variations, linked to the theme (fills theme and variations; also fixes D21, where theme and one variation are unlinked) | Confirmed in repo: Sapp, CC BY-NC-SA 4.0 (theme and Var. III already in) | M |
| A2 | Mozart K. 331 ii Menuetto and Trio (minuet and trio, ternary) | Confirmed in repo (same source); file name to confirm | M |
| A3 | Mozart K. 545 iii Rondo (rondo, Level 3) | Confirmed in repo (same source) | S-M |
| A4 | Bach: 12-20 more chorale phrases chosen for plagal, interrupted and Phrygian endings, plus two complete easy chorales (fixes the blind pool) | Confirmed in repo: Sapp 370 chorales, CC BY-NC-SA 4.0 | S each, M for the set |
| A5 | Chopin Prelude Op. 28 No. 4 (chromatic voice-leading, slow piece) | Confirmed in repo for Nos. 7 and 20 (NIFC, CC BY 4.0); No. 4 file to confirm | M |
| A6 | Chopin Mazurka (ternary character piece, dance rhythm) | Same NIFC repo, if the opus is in it: to confirm | M |
| B1 | Romantic Lied: a Schubert song and one by Clara Schumann or Fanny Hensel (voice and piano, strophic, first woman composer) | Confirmed on the web: OpenScore Lieder, CC0. Files need converting; titles to confirm | L first, M after |
| B2 | Satie, Gymnopedie No. 1 | Confirmed on the web: Mutopia piece 37, Public Domain. Notes must be re-encoded | M |
| C1 | Bach Two-part Invention No. 1 (or No. 8) | Not confirmed: humdrum-tools/inventions licence unread. Do not ship until read | M |
| C2 | Bach WTC I Fugue in C minor, BWV 847 (fugue, Levels 6-7) | Not confirmed: bach-wtc licence unread; Open WTC site says "free and public domain" but CC0 and formats not seen | L |
| C3 | Baroque binary dance: Minuet in G (Anna Magdalena Notebook) or a French Suite minuet | Not confirmed: Mutopia may hold it (check the piece page), or hand-encode from the public-domain Bach-Gesellschaft edition | S-M |
| C4 | Purcell, Dido's Lament (ground bass) | Not confirmed: hand-encode from a public-domain edition, or Mutopia if present | M |
| C5 | Josquin, Ave Maria (opening), Renaissance imitation | Not confirmed: Josquin Research Project states no licence; ask or read the repo | L |
| C6 | Beethoven Op. 13 iii (sonata-rondo) or Op. 49 No. 2 i | Not confirmed: README states no licence | L |
| C7 | Haydn string quartet minuet or slow-movement theme (four independent parts) | Not confirmed: neither source's licence read | L |
| C8 | Level 1 folk song and Level 2 hymn tune (the L121 pieces) | Not confirmed for the Essen collection. Safer: encode a traditional tune and a pre-1900 hymn by hand, credited to the printed source | S each |
| C9 | 12-bar blues tune (L121 piece) | Written for the app and labelled so. Avoid "St Louis Blues" (Handy died 1958, still in copyright in Australia by Lane D's reading) | S |
| C10 | Rhythm changes lead sheet (Level 6) | Changes-only sheet written for the app is safe. "I Got Rhythm" melody: public-domain status not confirmed, not legal advice; never the lyrics (Q15) | M |
| C11 | Schoenberg Op. 19 No. 6 or Debussy, La fille aux cheveux de lin (post-tonal or impressionist) | No open encoding confirmed; hand-encode from a first-edition scan and check the scan's status. Avoid Bartok Mikrokosmos | S-M (Schoenberg), M-L (Debussy) |
| C12 | Australian art music: a short Roy Agnew piece (died 1944) | Status of each score and edition not confirmed; hand-encode. Hill and Grainger are still in copyright in Australia | L |
| C13 | Medieval: a Hildegard chant or plainchant | Hand-encode from a public-domain source; not researched further | S-M |

---

# QUESTIONS FOR JUSTIN

Each has a recommended option marked (rec.).

**Q1. New visitors start at Level 1, or are asked their level? (B18, F1)**

A. Start at Level 1 now; add the "which level?" card with the welcome (rec.) Smallest fix, and juniors are safe straight away.

B. Ask on first visit only, no default change.

C. Keep Level 5.

**Q2. Rename the app to The Composition Lab, with "a Shmungfroi instrument" under it? (F11)**

A. Rename now, in batch A6 (rec.) The family name is approved (27 Nov) and the guide should not use the old one.

B. Rename with the Voice Lab wing version.

C. Keep "Composition Jungle Gym".

**Q3. One name per room? (F7, E11)**

A. Chord Library, Voicing, The Gym; "seed" only as the verb "plant"; "Progression Playground" becomes the one-line description (rec.) Matches L114 and the rail labels already in use.

B. Keep Seed Bank as the room name everywhere (change rail and heading to match).

C. Leave the mix.

**Q4. Trellis or the family number-diamond trace for the background? (F24)**

A. Keep the trellis as this app's own identity (rec.) The charter approved it, and nothing needs rebuilding.

B. Move to the family trace.

**Q5. Add a light theme? (F25)**

A. Not now; revisit after the guide (rec.) Corrections come first, and dark is the Garden look.

B. Add a Light / Dark / Auto switch with the design layer.

C. A projector-only light mode.

**Q6. Say "tierce de Picardie (US: Picardy third)" at first mention, or keep "Picardy 3rd"? (E16)**

A. tierce de Picardie (US: Picardy third) (rec.) Follows the Australian-first rule (L63).

B. Keep "Picardy 3rd" as the classroom word.

C. "Picardy third" only.

**Q7. Climb 1 drone wording and the didgeridoo line? (E22)**

A. Reword the "before harmony" lines and hold the didgeridoo out of the drone list until checked against the First Nations research note (rec.) It has its own protocols and is not only a drone.

B. Keep it as "the didjeridu (yidaki)".

C. Leave as is.

**Q8. "gypsy jazz" and Haydn's "Gypsy Rondo"? (E27)**

A. "jazz manouche (often called gypsy jazz)" and "Rondo all'Ongarese" (rec.) Keeps the searchable name without leading with a slur.

B. Keep both as they are.

C. Drop the term and say "in the style of Django Reinhardt".

**Q9. Kodaly order for early melody (pentatonic first), or keep the approved diatonic-first table? (C13)**

A. Keep the table (rec.) Approved in L122; moving fa and ti would renumber rungs and saved scores.

B. Move fa and ti after the pentatonic rungs.

C. Offer a Kodaly sequence switch later (with the Voice Lab).

**Q10. Cadence on V after V-of-V: how to label, and what blind analysis accepts? (D6)**

A. Label both ways; blind analysis accepts both answers for the four items (rec.) Both readings are defensible, and a student who hears it correctly is not marked wrong.

B. Always call it imperfect (the phrase's own key); leave blind analysis as is.

C. Remove the four items from the blind pool; fix the labels.

**Q11. When the browser tab is hidden or the phone locks? (B13)**

A. Stop everything.

B. Stop everything except the Gym loop, which keeps running (rec.) You loop chords to play along to songs, often with a chart or video open. Needs the B5 fix so it does not stutter, and a real-phone test.

C. Leave as is.

**Q12. Level 1 and 2 description lines: match the tables? (E46c)**

A. Level 1 "beat, do-re-mi, the major scale, major and minor chords"; Level 2 "sus and 7th chords, minor scales and the blues scale, more cadences" (rec.) The tables put the major scale and first cadences at Level 1.

B. Keep the L128 wording.

**Q13. Which Analysis pieces first, when we get to them? (D, expansion list)**

A. Deepen the ten, then the three Level 1-2 pieces (C8, C9), then Group A (rec.) Level 1-2 students have no score at all.

B. Lane D's own order (deepen, A4, A1, A3, A2, then C8, C9).

C. Forms gaps first (rondo, minuet, binary).

**Q14. Advanced chord types (11ths, 13ths, altered dominants) before Batch 1? (E45, F36)**

A. Keep Batches 3-4.

B. Bring all Batch 3-4 chord types forward.

C. Bring forward only the dominant extensions the Gym needs; scales and forms stay where they are (rec.) You flagged these on 22 Nov and 7 Dec. Batch 3 bundles instrument shapes, so ask for a size first.

**Q15. Rhythm changes in Analysis: changes only, or with the melody? (C10)**

A. Changes-only lead sheet written for the app, recordings as links (rec.) No copyright question.

B. Include the melody after a licence check.

**Q16. When to run the design alignment pass (shared layer, colours, name)? (F22, F23)**

A. Right after correction batches A1-A5, before any content batch (rec.) It is one change, and the guide's screenshots then need doing once.

B. With the Voice Lab wing version.

C. Not planned.

**Q17. Text size floor? (F20)**

A. Keep the charter's 11 px; lift the four under-11 items (rec.) Moving 122 styles to 12 px risks layout breaks.

B. Move the app to the family's 12 px floor.

C. 12 px on phones only.

**Q18. Function colours (tonic, dominant): move to the family values? (F22)**

A. Yes, with the design pass (rec.) One colour per function across the labs.

B. Keep this app's colours (an approved app decision outranks the skill).

**Q19. Syllabus strip at the top of every page? (F9)**

A. Move it into a "For teachers" disclosure, off by default (rec.) Students see the heading first; teachers keep it one tap away.

B. Keep it at the top.

C. Show it only when Teacher notes is on.

**Q20. Corner flourishes and all-caps card labels? (F26)**

A. Sentence-case headings, fewer cards, flourish on one card type only (rec.) Fixes the "templated" feel without losing the look.

B. Remove the flourishes.

C. Keep as is.

---

*Notes for the main session:* nothing new about Justin was learned in this reconciliation. Facts used from memory: the Gym is the part he finds most useful and he loops chords to play along to songs (task message and STATUS.md); student privacy rule (no student names appear in any lane).
