# Lane F: design and first-use experience

**Model:** Claude Fable 5.2 (audit only; no app file edited, nothing committed).
**Build audited:** working copy of `index.html` on `audit-050` (footer "0.50"), served through the offline harness (`tests/harness/cjg.py`), Chrome via Playwright, one browser at a time.

## What was run
- Screenshots and measurements of 16 views (Library/Chords, Keys, Voicing, Climbs list, climbs 1, 2, 9, 13, Gym empty and filled, Forms list, 12-bar blues form, Analysis, Ear Lab, Ear Lab rhythm, Oracle) at 1440×900, 1024×768 and 390×844, each at Level 1 and Level 5: 96 views, plus first-load, level list, More sheet, Journal, Gym playing, focus and search-error shots. All in `tests/reports/audit_050/shots/F/` (`room_width_level.png`; `_full` = whole page).
- Per view: text smaller than 12 px, contrast under 4.5:1, tap targets under 44 px, sideways scroll, page errors.
- Gym interaction walk: add chords, famous climbs, card buttons, play/stop, tempo and key change while playing, Esc/Space, clear/undo, reload, typed input.
- Keyboard walk (Tab) for focus rings; Escape on Journal, level list and More sheet.
- The family design checker: `shmungfroi-design/scripts/check_design.py index.html --lab composition` (13 pass, 3 fail, 15 warn).
- Scripts: `/home/claude/audit_scripts/F/` (`shots.py`, `inter.py`, `inter2.py`, `gym.py`, `gym2.py`, `probe.py`, `metrics.json`).

## What was not run
- No listening: sound quality, groove feel and timing were not judged (headless browser). Whether a tempo change is heard mid-loop was not confirmed by ear.
- Not every climb, form, score or Ear Lab rung was opened: climbs 1, 2, 9, 13, one form, the default Analysis score and two Ear Lab drills only. Other lanes cover content.
- Light theme: there isn't one to test (see F21). Real phones and Safari were not tested; 390 px is Chrome's phone emulation.
- Copy chord chart: the clipboard isn't available in the harness, so the copied text was not read.
- The live GitHub Pages site was not opened; findings are from the repo copy.

## Results in one paragraph
Nothing overflows sideways at any of the three widths, no page errors, focus rings are present and consistent (2 px gold), the Garden palette and both fonts are in place, and the Stop button is always reachable while sound plays. The craft level is high in the music graphics (keyboard, stave, climbing frame, chord cards). The weak side is the first minute: a new student is dropped at Level 5 on a B minor seventh chord with no welcome, a strip of syllabus codes above every heading, three different names for most rooms, and a Gym whose Play button and chord buttons are never on the same phone screen.

## Findings

| id | finding (evidence) | rule or standard broken | proposed change | impact | regression test | M/S/C | status |
|---|---|---|---|---|---|---|---|
| F1 | **A brand-new user starts at Level 5 (Senior).** Fresh browser, no saved data: level button reads "5 Senior ≈ NSW Stage 6" (`firstload_1440_L-default.png`, `firstload_390_L-default.png`; `let S={…level:5…}` line 2341). Nothing asks the student their level. | First use; L112 (levels are for the learner); "start with the student's next step" (not-ai-looking.md) | On first visit, ask once: "Where are you up to?" with the seven levels and their one-line descriptions (the list already exists), defaulting to Level 1. Teachers get the same card with "I'm a teacher: show me everything". | A Year 7 student sees Bm9, "Earlier levels 1 to 4" and senior content first, and has no reason to know the level button matters. | Fresh profile → first-visit card shows; after choosing, `cjg_level` is set and the card never returns. | **Must** | Confirmed |
| F2 | **No welcome, no "start here", no tour.** The app opens straight into Chord Library with Bm7 selected. There is no first-visit screen, no suggested first step, no help or "how this works" link anywhere (searched source for onboarding/welcome/start here: none). | First use; L127 item 5 (walkthrough) | The in-app walkthrough's entry point: a first-visit card with three doors ("Hear a chord", "Loop some chords", "Train your ear") and a permanent "?" / "How this works" button in the top bar and More sheet that reopens it per room. | The whole first-use problem hangs on this. | First visit shows the card; "?" reopens the room's walkthrough at all three widths. | **Must** | Confirmed |
| F3 | **The first chord a Level 1 student meets is Bm7**, a Level 3 chord listed under "Ahead of you" (`library_1440_L1.png`, `library_390_L1_full.png`). Voicing opens on the same Bm7 with an F♯ on a black key (`voicing_1440_L1.png`). | Ordering rule L112 (new at the learner's level first) | Default chord follows the level: C major at Levels 1–2. Keep the last-used chord for returning users. | First impression is a chord with two unfamiliar symbols; "Beginner 1–3–5" then tells them to leave a note out. | At Level 1 with no saved chord, Library and Voicing open on C. | **Must** | Confirmed |
| F4 | **Climb 1 at Level 1 opens with the drone on E**: "E Ionian (major)" with F♯ G♯ C♯ D♯, and the tags "leading note", "flattened 6th" (`climb1_1440_L1.png`). | L116 key bands by level; first use | Drone defaults to C (or D for Dorian) at Levels 1–2. Hand the wording question to Lane E. | Four sharps on the first lesson a 12-year-old opens. | Level 1, fresh: climb 1 drone is C. | Should | Confirmed |
| F5 | **Ear Lab opens on Cadences for everyone**, including Level 1, where Cadences shows "not yet" for First steps and lands the student on rung 4, Level 2 (`earlab_1440_L1.png`; `EAR={drill:EARSAVE.drill||'cad'` line 7414). | L122/L125 (rungs by level); first use | First visit opens the first drill that has a written rung at the learner's level (Pulse and metre at Level 1). | A new student's first ear question is above their level. | Fresh profile at Level 1 → Ear Lab opens on Pulse and metre. | Should | Confirmed |
| F6 | **"Everything you have met is below" is untrue at Level 1.** Analysis: "No new scores at Level 1. Everything you have met is below", and below is only "Ahead of you" (`analysis_1440_L1.png`). Climb 2 shows the empty "New at Level 1 · 0" band twice, with the same sentence (`climb2_1440_L1.png`). Climb 9 at Level 5 likewise (`climb9_1024_L5.png`). Line 2335. | Accuracy of interface text; L133 (empty band wording) | When nothing is below, say what is true and what to do: "Scores start at Level 3. You can open any of them now, or try a Level 1 climb first." Hide the empty "New at Level n" band inside a climb when the whole climb is above the level; one line at the top instead ("This climb starts at Level 3"). | Misleads; and Level 1 students find three rooms (Analysis, climb 2, parts of Ear Lab) with nothing for them and no pointer elsewhere. | At Level 1, Analysis and climb 2 show no "you have met" sentence; at most one empty-band note per page. | **Must** | Confirmed |
| F7 | **One room, three names.** Rail "Chords" · heading "Chord Library" · buttons "Seed Bank", card "The seed", "Pick a seed". Rail "Voices" · group "Voicing" · heading "Voices" · card "Voicing Lab". Rail "Gym" · heading "Progression Playground" · kicker "The Gym". The whole app is also "the Gym" (Ear Lab: "the rest of the Gym"; Journal: "Every technique in the Gym"; "Today in the Gym"). Screenshots: any `library_*`, `voicing_*`, `gym-*`, `journal_390_L1.png`. | L114 (area names Library · Voicing · Compose); words.md | Pick one name per room and use it in the rail, the heading and every button. Suggest: Chord Library (keep "seed" only as the verb "plant"), Voicing, The Gym (drop "Progression Playground", or keep it as the one-line description). Use "the app"/"the Lab" for the whole thing. A question for Justin, since Seed Bank is approved inner vocabulary. | The walkthrough can't say "go to the Gym" if the page says something else. A student told "open the Seed Bank" can't find it. | Each room's rail label, h1 and cross-links use the same word (text test). | Should | Confirmed |
| F8 | **"Climb" means two things.** The 13 lessons are climbs; in the Gym the student's chord loop is also "Your climb", "Famous climbs", "Climb cleared", "Your climb is empty", and every room carries a "Before you climb" prompt (including Voicing and the Oracle, where nothing is climbed). | Clarity of terms | In the Gym call it "your loop" or "your progression" ("Famous loops", "Loop cleared"). Rename the prompt "Before you write". | Students and the guide need one meaning per word. | No "climb" text in the Gym room except links to the Climbs. | Should | Confirmed |
| F9 | **Teacher information leads every student page.** The first line under the top bar in every room is "SYLLABUS Pitch · Harmony · … 3 outcomes" plus an Ear Lab chip, then an all-caps kicker, then the heading. On a phone that is about 200 px before the heading and 400–470 px before the first control (`gym-empty_390_L1.png`, `climb1_390_L1.png`, `keys_390_L1.png`). | Hierarchy; not-ai-looking.md (eyebrow labels; start with the next step) | Move the syllabus strip into a "For teachers" disclosure at the foot of the page (or behind the existing Teacher notes switch), off by default. Drop the kicker on phones. | The student's first screen is codes they can't use; teachers still get them one tap away. | At 390 px the room heading starts within 120 px of the top bar; syllabus strip present when Teacher view is on. | Should | Confirmed |
| F10 | **Browser tab title never changes**: "Composition Jungle Gym · Seed Bank" in every room (probe output: all nine rooms). | Accessibility (page title); naming | Title follows the room: "Voicing · The Composition Lab". | Screen-reader users and anyone with several tabs open. | Title contains the room name after each hash change. | Should | Confirmed |
| F11 | **Name on the page is still "Composition Jungle Gym"** (top bar, title, footer, chord-chart export, MIDI track name). The family's approved name is The Composition Lab with "a Shmungfroi instrument" beneath (lab-identities.md, 27 Nov); checker FAIL "Page title uses the approved name". | lab-identities.md § Names | Question for Justin: when does the rename land (with the Voice Lab wing version)? Until then leave as is. | Family consistency. | Checker passes the name row. | Should | Confirmed (question for Justin) |
| F12 | **Most buttons are 28 px tall on phones**, including the Gym's Play (65×28), Loop, Rotate, Clear, Undo; "Answer it in your journal"; "← All climbs"; Journal Save/Copy; instrument tabs 36 px; level button 32 px; Journal close × 24×30 (`metrics.json` taps; `gym-filled_390_L1_full.png`). Ear Lab controls are already 44 px (its own test enforces it). | tokens.md (tap targets ≥ 44 px) | Under 760 px give `.mini`, `.chip`, the close × and the level button a 44 px minimum height, as the Ear Lab and interval gym already do. | Mis-taps on the controls used most. | Extend the Ear Lab 44 px check to all rooms at 390 px. | Should | Confirmed |
| F13 | **Gym chord-card buttons are 21–30 × 22 px with eight unlabelled symbols**: ◀ − + inv ⧉ ❦ × ▶ (`gym.py` output; `gym-playing_390_L5.png`). Tooltips only, which phones never show. "▶" here means "move right", while ▶ means Play everywhere else. | Tap targets; clarity; L127 (one Play symbol) | Tap a card to select it, then show one row of full-size labelled actions under the row of cards (Shorter · Longer · Invert · Copy · Remove · ← →). Use ← → for moving, never ▶. | The core editing step of the looper is the hardest thing to hit in the app, and its symbols are unexplained. | No button under 44 px in `#prog` at 390 px; no "▶" that isn't Play. | **Must** | Confirmed |
| F14 | **Gym on a phone: Play and the chords are never on screen together.** Empty Gym: the controls start at 476 px, Play at 926 px, the chord buttons at 1375 px (1709 px once four chords are in), famous loops at 1671–2080 px (`gym-empty_390_L1.png`, `gym-filled_390_L1_full.png`). Adding a chord means scrolling down two screens, then back up to hear it. | Hierarchy; 390 px fit | Reorder for phones: loop cards first, then the chord buttons directly under them, then famous loops; key/tempo/groove in a compact bar; a sticky bottom transport (Play/Stop, tempo, loop) above the tab bar. Move the long intro paragraph behind "How this works". | The feature Justin found most useful is the most scroll-heavy on a phone. | At 390×844 with four chords, Play and at least the seven diatonic chord buttons are in the first screen. | **Must** | Confirmed |
| F15 | **The Gym saves only one loop.** One progression is kept (`cjg_prog`); loading a famous loop or another song replaces it (Undo exists; no warning). There is no "save this loop", no list, no names. The Journal has no pieces list either: entries are saved but can only be read back by Copy or text file; the panel shows just "Saved entries: n" (`journal_390_L1.png`; lines 2963–2967). The brief's "My pieces" does not exist in the app. | First use; gap | "Save loop" with a name → "My loops" list in the Gym (key, tempo, groove, metre saved with it), tap to load; show saved journal entries in the Journal, newest first. | Students can't keep a set of songs to practise; a teacher can't prepare three loops for a lesson. | Save two loops, reload, both listed and load with their own key/tempo/groove. | Should | Confirmed |
| F16 | **The Gym won't take chord names.** Typing `C G Am F` (how every song chart is written) gives "I couldn't read: C G Am F. Try I, ii7, V7/V…" (`gym2.py` output). The top-bar "Type a chord" box goes to the Library, not the Gym. | First use (playing along to songs) | Accept chord names in the Gym box and convert them in the current key (out-of-key chords kept as named). Placeholder: "C G Am F or I V vi IV". | The fastest route from a song's chord chart to a loop is closed. | `C G Am F` in C major adds I V vi IV; `Bb` in C adds ♭VII. | Should | Confirmed |
| F17 | **"Pop anthem" tooltip is cut off at "The "** because the description contains double quotes inside `title="…"` (line 3162; `gym.py` output `"ti": "The "`). | Broken text | Escape the quotes (or use single typographic quotes in the data). | Small, but visibly broken on hover. | Title attribute equals the full `why` text for all 16. | Should | Confirmed |
| F18 | **Climb 9 function key runs together**: "TtonicPDpre-dominantDdominantMDmodal dominantCcolour" (`climb9-legend_1440_L5.png`, `climb9_1024_L5.png`; `.fnkey` spans have no gap). | Layout; crafted look | Give `.fnkey` a flex row with gap and a space after each letter. | Unreadable legend on a senior page. | Layout test: adjacent `.fnkey` spans don't touch. | **Must** | Confirmed |
| F19 | **Journal does not close with Escape** and its × is 24×30 px (inter output: class stays `journal open` after Esc at all widths; level list and More sheet do close). On phones it covers the whole screen. | Accessibility (keyboard); tap targets | Esc closes the Journal and returns focus to the Journal button; 44 px close button. | Keyboard users are stuck in the panel. | Esc removes `.open`; focus returns. | Should | Confirmed |
| F20 | **Small text.** 10 px: "Root" label on the Library, the T/S step marks in Keys, "split" on the blues form; 10.5 px: phone tab-bar labels. A further 122 text styles sit at 11–11.9 px (legal under the charter's 11 px, under the family's 12 px). | Charter Part B (text ≥ 11 px); tokens.md (nothing below 12 px) | Lift the four under-11 items to 11 px now; decide with Justin whether the app moves to the family's 12 px floor. | Readability on phones. | No visible text under 11 px in any room (extend layout test). | Should | Confirmed |
| F21 | **Contrast.** Top-bar/floating Stop: white on `#d15e5d` = 3.84:1 (needs 4.5). Climb 2 dimmed interval number `.c2c` = 3.22:1 (`climb2_1440_L1.png`). Everything else measured passes; muted text is 6.2:1. | tokens.md contrast | Stop: dark text on the red, or the family danger pair. Raise the dimmed number to the muted token. | Stop is the safety control. | Contrast check ≥ 4.5 on `.tstop`. | Should | Confirmed |
| F22 | **Function colours are off the family values**: tonic `#9dc995` and dominant `#d15e5d` (plus one `#c8473b`), retired 27 Nov for `#8fbf6a` / `#d0574b` (checker FAIL "No retired colours": 16, 13 and 1 uses). | function-colours.md; checker Must | Move to the family values when the shared layer is copied in (F23). Check any approved app decision on these first. | A chord is a slightly different green in the Guitar Lab and here. | Checker row passes. | Should | Confirmed |
| F23 | **The shared design layer is not in the app yet** (checker: no `shmungfroi-design 1.0` marker; two stacked `:root` blocks, lines 8 and 640; `--ink` means the background here; 44 off-token colours; no print rules; no brand line "a Shmungfroi instrument"). | SKILL.md § Building; tokens.md | One alignment pass after the audit fixes: copy the 1.0 layer in, map the app's tokens to it, keep app rules after it. Not during content batches. | Family consistency; makes later restyles one change. | Checker: marker present, 0 FAIL. | Should | Confirmed |
| F24 | **Background trace.** The app tiles its own "trellis" (charter-approved), not the family's 2·3·3 number-diamond trace; the checker fails it as missing (decision D7). | tokens.md § trace vs charter Part B "trellis" | Question for Justin: does the Composition Lab keep its trellis as its own identity, or move to the family trace? An approved app decision outranks the skill, so nothing changes until he says. | Family consistency. | Per his answer. | Could | Contested (the charter approves the trellis; raised as a question) |
| F25 | **Dark only.** No light theme and no Light/Dark/Auto control; a device set to light still gets black (`probe.py`: body stays `rgb(11,9,6)`). | tokens.md § theme control | Comes free with F23 if Justin wants it; classroom projectors in bright rooms are the case for it. Question for Justin. | Projected in daylight the thin Poiret headings wash out. | Light scheme renders with the light tokens; contrast passes. | Could | Confirmed (question for Justin) |
| F26 | **AI-look tells that remain**: 42 all-caps letter-spaced labels (every card heading and kicker: "THE SEED", "ON YOUR INSTRUMENT", "LIBRARY · EVERY CHORD, HOW IT'S BUILT…"); green and pink corner flourishes on every card; nearly every block in the same rounded card; blur on the top bar and tab bar; 31 gradients. | not-ai-looking.md | Sentence-case card headings in muted Outfit; keep the kicker line only on the room heading or drop it; let some content sit on the page without a card (the Gym's key/tempo row already does); keep the corner flourish for one card type only, if Justin likes it. | The music graphics look hand-made; the chrome around them looks templated. This is the standard Justin cares about most. | Checker "AI-look tells" row clean; screenshot review. | Should | Confirmed |
| F27 | **Climbs list: the "Ask · Hear · Understand · See · Try · Make" strip looks like tabs but does nothing**, and is dimmed (`climbs_1440_L1.png`; six plain `<span>`s). On climb 13 "See" and "Make" are dimmed with no reason given (`climb13_390_L1.png`). | Clarity; affordance | On the list page show it as a sentence or a small diagram, not tab shapes. Inside a climb, a dimmed step says why ("See arrives in a later update"). | Students tap it and nothing happens. | List page has no tab-shaped inert elements; dimmed steps carry a title/note. | Should | Confirmed |
| F28 | **"Before you climb" prompt changes at random** on each visit and sits between the heading and the tools in four rooms, pushing controls down (Voicing, Climbs list, Gym, Oracle). | Hierarchy | One prompt per session, shown once at the top of Compose rooms, collapsible; or move it into the Journal button ("Journal: what do you want to say?"). | 60–110 px of every phone screen. | Prompt text stable within a session. | Could | Confirmed |
| F29 | **Forms card shows "Open" twice**: a gold "Open" line (a status) directly above the "Open this form →" button (`forms_1440_L1.png`). | Clutter | Drop the status line, or word it as a state ("Ready"). | Minor confusion. | — | Could | Confirmed |
| F30 | **Toast covers the phone tab bar** for a few seconds (labels of Chords/Voices/Climbs hidden; `gym-playing_390_L5.png`). | 390 px fit | Raise the toast above the tab bar (and above the floating Stop). | Brief; blocks navigation while showing. | Toast bottom ≥ tab bar top at 390 px. | Could | Confirmed |
| F31 | **Space stops but never starts.** Esc and Space stop sound (good, meets the charter). Space with nothing playing does nothing in the Gym. | Gym flow | In the Gym, Space toggles Play/Stop when focus isn't in a field. | Play-along users have their hands on an instrument; one big key helps. | Space starts and stops the loop. | Could | Drafted |
| F32 | **Tempo is a 140 px slider only** (50–170 bpm, no typing, no ±, no tap tempo); on a phone a 1 bpm change is under 1.2 px of thumb travel. Tempo, groove and key do persist across reloads (checked). | Gym flow | Add − / + (1 bpm, hold for 5) and a "Tap" button; let the number be typed; widen the range to 40–200. | Matching a recording's tempo is the first job when playing along. | Typing 128 sets 128; four taps at 500 ms give 120. | Should | Drafted |
| F33 | **Gym has no count-in and no beat display** beyond the lit chord card. | Gym flow | Optional one-bar count-in click; a beat dot row on the current card (the four dots are already drawn) that lights with the beat. | Starting together with the loop is hard without a count. | Count-in on: first chord sounds one bar after Play. | Could | Drafted |
| F34 | **Gym shows chord names but not shapes.** To see how to play G on guitar a student must leave for the Library (the ❦ button), which stops the loop. | Gym flow | "Show shapes: Piano / Guitar / Ukulele" switch that draws the Library's existing diagram on each card (or for the current chord under the row). | Turns the looper into a play-along sheet. | With Guitar on, each card shows the Library's shape for that chord. | Should | Drafted |
| F35 | **Famous loops name no songs.** "Pop anthem · major" gives a one-line description in a toast that disappears; the Library already holds checked song examples. | Gym flow; charter (song exemplars) | Under a loaded famous loop, one line: "Heard in: …" using existing verified exemplars only (links/timestamps), or a link to climb 5. Don't add unverified songs. | Connects the loop to music students know. | — | Could | Drafted |
| F36 | **Advanced chord types missing limits the Gym at Levels 5–7** (stops at 9ths; no 11ths, 13ths, altered dominants, slash chords, so many jazz and pop charts can't be entered exactly). Still present. | STATUS.md Known gaps | As scheduled, Batches 3–4. | — | — | — | Already logged |
| F37 | **Chord Library layout could be more intuitive.** Still present: at 1440 px the picker column, the chord, the instrument and the song list compete; at 390 px the page is 4,231 px long with "Where it lives" and "Plant in the Gym" at the very bottom (`library_390_L1_full.png`). | CJG_Future_Flags | As logged. Add to that flag: "Plant in the Gym" should sit beside "Hear it". | — | — | — | Already logged |
| F38 | **Keys & Scales picker half-empty card.** Still present at 1440 px (the right half of the picker card is blank; `keys_1440_L1.png`). | STATUS.md Known gaps | As logged. | — | — | — | Already logged |
| F39 | **Analysis has separate Play and Stop** (`analysis_1440_L1.png`), as the Ear Lab does. | L127 item 3 | As decided; other lanes report the detail. | — | — | — | Already logged |

### Checked and fine
- No sideways scroll and no element past the right edge in any of the 96 views; no page errors.
- Focus: every button, select, slider and summary shows a 2 px `#f0d48a` outline; the search box shows a gold border and ring instead. Reduced-motion rule present.
- Stop is always reachable: top bar at 1024/1440, floating button at 390; Esc and Space stop; Play buttons turn into Stop; changing key mid-loop keeps playing and re-spells the chords (C G Am F → G D Em C).
- Gym Undo/Redo recover a cleared or replaced loop; the loop, key, tempo and groove survive a reload.
- Level list (popover and More sheet) is clear, fits, and its one-line descriptions read well. It is the best-explained control in the app.
- Bad chord search gives a helpful message ("Try a chord symbol like Bm7, F#dim7 or Ebmaj9").

## The Gym (progression looper): what would make it faster and clearer

What works now: tap chords in the key to build a loop; Play loops it; the current chord lights up; key, mode, tempo, metre and groove are one row; famous loops load in one tap; Rotate, Undo/Redo, MIDI export and a chord-chart copy exist; everything persists. At Level 1 only the seven diatonic chords show, which is right.

In order of value for "loop chords and play along to a song":
1. **Phone layout (F14).** Cards, then chord buttons, then famous loops; sticky Play/tempo bar. Today it is three screens tall before the first chord button.
2. **Type the song's chords (F16).** `C G Am F` should just work.
3. **Card editing (F13).** Select a card, then full-size labelled actions. "How long is each chord" is the most-needed edit and is a 21 px "+".
4. **Save and name loops (F15).** "My loops": Wonderwall, Riptide, 12-bar in A. Each remembers key, tempo, groove.
5. **Tempo (F32).** Type it, nudge it, tap it.
6. **Shapes on the cards (F34).** Guitar/ukulele/piano shape under each chord name.
7. **Count-in and beat dots (F33)**, **Space to play (F31)**.
8. **Words (F7, F8).** One name (the Gym), "your loop" not "your climb", a one-line intro. The current four-line intro talks about voice leading and composition software before the student has pressed anything.
9. **Key change for singers.** It already transposes correctly; say so next to the Key menu ("Too high? Change the key: your chords move with it") and consider a capo hint for guitar.
10. Advanced chord types (already logged) will matter here more than anywhere.

Empty state today: "Your climb is empty. Tap chords below, load a famous climb, or draw cards in the Oracle." On a phone "below" is two screens away. Better: three buttons inside the empty card: "Start with I–V–vi–IV", "Pick chords", "Type chords".

## First-use walks

### As a 12-year-old at Level 1 (phone)
1. Opens the app: "JUNGLE GYM", a level button saying "5 Senior", a box "Type a chord: Bm7, E♭9…", then "SYLLABUS Pitch · Harmony · Performing media and timbre | Theoretical · Notational 3 outcomes", then "Chord Library", then Bm7. Nothing says what the app is for or what to press. *(F1, F2, F3, F9)*
2. Presses "Hear it": works, and is satisfying. This is the first good moment, and it's 520 px down.
3. Doesn't know the level button is theirs to change. If they do open it, the list is clear.
4. Tab bar: Chords, Voices, Climbs, Gym, More. "Voices" (not singing), "Climbs" and "Gym" (not exercise) are all unexplained metaphors. Keys, Forms, Analysis, Ear Lab and Oracle are hidden under More.
5. Climbs: "New at your level: 4 climbs" is good. Opens "Drones and modes": E major with four sharps, "Ionian", "leading note". Six steps Ask/Hear/Understand/See/Try/Make are a clear path once noticed. *(F4)*
6. Gym: a four-line paragraph, five menus, a journal prompt, then an empty box; the chords are far below. If they find "Pop anthem" and press Play, it's the second good moment. *(F14)*
7. Ear Lab: lands on Cadences, Level 2. *(F5)* Analysis: "No new scores at Level 1." *(F6)*
8. Never finds out what the coloured dots, the Roman numerals or "home · away · pull" mean unless they read climb 3.

Where they get lost: the first screen; the level; the room names; the Gym's layout; rooms with nothing at their level.

### As a teacher (laptop, 1440)
1. Sees a polished app and a syllabus strip (useful to them), but no "about", no teacher page, no statement of what is saved and where. The footer says "no accounts, no tracking" in 12 px at the bottom.
2. Level button: clear. But nothing says the level is per browser, that students set their own, or how to put a class on Level 1.
3. "Teacher notes: off" exists only inside the Library's song card; "Curriculum" is in the level list; "Syllabus map" is inside the Journal. Three teacher tools in three places, none signposted.
4. Wants to set work: there's no way to share a loop, a climb link with a level, or a list of tasks. (Deep links like `#climbs/5` do work and should be documented.)
5. Wants evidence: Journal "Copy journal" / "Save as a text file", Ear Lab "Save to journal". Not explained anywhere that this is the portfolio route.
6. Projector: dark only; card headings are small caps at 11–12 px.

Teachers need: one "For teachers" page (what's at each level, what is stored, how to link to a room, how students export evidence, curriculum switch, teacher notes switch, content warnings policy).

## What the walkthrough must explain, room by room

Each room's walkthrough should be three to five steps, reopened from a "?" button. Student layer first; teacher layer marked T.

**First visit (before any room)**
- What this is in one sentence: hear, see and build chords and progressions, then train your ear.
- Choose your level; you can change it any time; nothing is locked ("Ahead of you" is folded, not hidden).
- Three ways in: hear a chord, loop some chords, train your ear.
- Your work stays in this browser on this device. No account.
- The red Stop button, and that Esc or Space stops any sound.
- T: levels ≈ syllabus stages; the curriculum switch; where the syllabus strip, teacher notes and syllabus map are; data stays on the device; deep links to rooms.

**Top bar, level control, More sheet**
- The level button: what the number means, the "≈ NSW Stage" hint, the three bands (New at your level · Earlier levels · Ahead of you).
- "Type a chord" box: what it accepts (Bm7, F#dim7, Ebmaj9) and that it opens the Chord Library.
- On phones: five tabs plus More (Keys, Forms, Analysis, Ear Lab, Oracle, level, Journal).
- Journal button.

**Library · Chords (Chord Library / Seed Bank)**
- Pick a root, a chord type, an inversion; press Hear it / Arpeggiate.
- What the note boxes show: note name, degree number (1 ♭3 5 ♭7), and the colour key (root, 3rd, 5th, 7th, colour tones).
- On your instrument: Piano/Guitar/Ukulele/Bass tabs; "Beginner · one hand" vs "Full · two hands"; finger numbers; tap a key to hear it.
- Hear it in a song: what "3 of 5 checked" means, the ⚠ content warnings, why some slots say "gap", YouTube/Spotify links leave the app.
- On the stave; Where it lives (which keys the chord belongs to and its job: home, away, pull); "Plant in the Gym" and "Send to the Oracle".
- What an inversion is, in one line.
- T: Teacher notes switch; how exemplars are verified; suggesting a song.

**Library · Keys (Keys & Scales)**
- Three tabs: Scales & Modes, Keys & the Circle, Intervals & Aural Gym.
- Home note, scale, going up / coming down; Up/Down play buttons.
- Sol-fa under the notes (movable do, la-based minor) and the degree numbers; the T and S marks between notes (tone, semitone).
- The circle of fifths: how to read it.
- Interval gym: name it, sing it back; where the score is kept.
- T: movable-do policy; key bands by level.

**Voicing (Voices / Voicing Lab)**
- "Voices" here means the notes of a chord as separate parts, not singing.
- Voicing Lab: choose a voicing (Beginner 1–3–5, Close, …), hear it, read span and widest gap.
- The chord shown is the one last picked in the Library ("Change chord in the Seed Bank").
- Voice-leading coach: Block vs Smooth, "Use my Gym climb" vs demo; what the coach's findings mean and the "comes at Level n" notes.
- T: the coach checks every rule at every level; tradition tags on each rule.

**Compose · Climbs (list)**
- A climb is a guided lesson; all thirteen are open; "New at your level" comes first.
- Every climb has the same six steps: Ask, Hear, Understand, See, Try, Make.
- The "Before you climb" question and the Journal.

**Climb 1 · Drones and modes**
- What a drone is; Drone on/off; choosing the drone note; "one drone, every mode" vs "white-note modes".
- Tap a mode to hear its scale then a tune; hum the drone, sing against it.
- The character note (the violet box); sol-fa under the stave.

**Climb 2 · Modal polyphony**
- It starts at Level 3: what a Level 1–2 student can still do here (listen).
- Cantus firmus, species, C clefs switch; how to enter notes; how feedback reads (rule, tradition tag, where).
- Play/Stop; writing your own cantus in Make.

**Climb 9 · ii–V–I**
- Key menu; the three voicing choices (guide tones, shells, rootless A/B); the function key T/PD/D/MD/C; Play; "Open in the Gym".
- Why the pianist leaves the root out.

**Climb 13 · Imitation and fugue**
- Tonal vs Modal practice switch; the round first (Level 2), then canon, invention, fugue tab; which steps aren't written yet.

**All climbs (shared)**
- The sticky step strip jumps down the page; "← All climbs"; the Ear Lab chip opens the matching drill; "New at Level n / Earlier levels / Ahead of you" inside a climb.

**Compose · Gym (progression looper)**
- Build a loop three ways: tap chords in the key, type them, or load a famous loop.
- Press Play; Loop on/off; Stop (button, Esc, Space).
- Key and mode: changing key moves your chords with it (good for singers).
- Tempo, metre, groove: what each groove sounds like in a line.
- A chord card: Roman numeral, chord name, job (home/away/pull) and colour, beats (dots); each of the eight card buttons.
- Rotate; Undo/Redo; Clear; Copy chord chart; Export MIDI (and what to do with a MIDI file).
- "Showing triads" switch; colour chords (hidden at Level 1, shown at Level 5; the level they first appear at was not checked).
- The ending line ("Open ending. The progression stops away from home…").
- The climbing frame: each line is a voice; green = held note; dashed red = bass.
- Play-along recipe: find the song's chords, set the key, set the tempo, loop, play.
- T: playback voicing is a sketch, not model part-writing (the page says so; keep it for teachers); only one loop is saved at present.

**Compose · Forms**
- A form is the plan of a whole piece; cards by level; each form uses the same six steps; Key menu; the bar map and how to play it; "split" bars in the blues.

**Compose · Analysis**
- Three tabs: Score analysis, My progression, Listening map.
- Choosing a score; Play, Speed, follow; the Layers switches (cadences, chord on every beat, form) and the level badge on a layer; phrase list.
- My progression reads the Gym loop and writes a report; "Save this report to my journal".
- Listening map: for any recording; popular music is links and timestamps only.
- Scores start at Level 3: what to do before then.
- T: every judgement carries its tradition; licences and credits (Credits at the foot).

**Compose · Ear Lab**
- Seven drills; what "rungs" are (21 places, 3 per level) and what "not yet" means (not written yet, not locked).
- One question: Play, listen, answer, see the answer; replay; score line; Reset score; Save to journal.
- "Listening for it" tips on the right.
- Rhythm: how to enter the rhythm, and its pulse and tempo options. Melody: sol-fa or letter names. (Options read from the source, not each one tried: confirm against Lanes B to D.)
- Australian names first (perfect/plagal/imperfect/interrupted), US in brackets.
- T: rung = 3 × (level − 1) + step; how marks are kept; evidence via the Journal.

**Compose · Oracle**
- For when you're stuck: Chord cards, Dice, Strategy cards.
- Draw, keep the cards you like, draw again; Ending menu; "start at home"; Hear the hand; Add to the Gym.
- The colour key (home, away, pull, colour).

**Journal**
- Four questions; "Save today's entry"; where it is stored (this browser only); Copy journal / Save as a text file for a portfolio.
- "Today in the Gym" log; Syllabus map (T).
- Clearing the browser's data deletes it: export regularly.
- T: this is the process-diary evidence route; what an export contains.
