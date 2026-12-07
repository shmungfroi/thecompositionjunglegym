# Fix batches A1 and A2: UI and text rows

Branch `fix-a1-ui` (from `audit-050` @ 2b72228). Built by Fable 5.2. This is the builder's own report and self-check; no independent check has been made yet.
Spec: `tests/reports/audit_050/REGISTER_AUDIT_050.md`, approved in L138; names from L139.

## Rows done

| Row | What changed | How |
|---|---|---|
| R6 | Looper chord cards no longer carry eight small symbols. Tap a card to hear and select it; a row under the cards names the chord ("V G 4 beats") and gives labelled buttons: Shorter, Longer, Invert, Copy, Move left, Move right, Remove. All are 44 px high. Arrows for moving are ← and →; ▶ is on Play only. | Cards are `role="button"` with a spoken label and `aria-pressed`; Enter selects. Actions are drawn by `renderGym` into a new `#ptools`. Buttons that cannot act are disabled (Move left on the first chord, Shorter at one beat). Keyboard focus stays on the button after each press. |
| R7 | On a phone the looper runs: heading, loop cards (four to a row), chord actions, the key menus and the chords of the key, then the ending reading, tools, metre and groove, typed numerals, famous loops, the climbing frame and the journal prompt. Play, tempo and Loop sit in a bar fixed above the tab bar. The intro paragraph opens from "How this works". | The same controls are moved, not copied, into phone slots by `gymArrange()` when the window is 760 px or narrower, and moved back when it widens, so ids, handlers and reading order hold. The bar is `#gDock`, beside the tab bar in the page. |
| R26 | All 16 famous-loop tooltips show their full text. | `title` now goes through `esc()`. |
| R8 | Climb 9 function key reads "T tonic · PD pre-dominant · D dominant · MD modal dominant · C colour" with gaps. | A space after each letter and a flex row with a 20 px gap (`.fnkey` had no style at all). |
| R5 | An empty "New at Level n" band now says "Everything you have met is below" only when an Earlier levels band exists. When everything is still ahead it says "This climb starts at Level 3. Everything is open below, under Ahead of you." (in a climb) or "Scores start at Level 3. …" (Analysis and other lists). Climb 2 shows one note, not two. | New `lvNone()` used by `lvBands` and `lvCards`; the climb 2 species list passes `again:true` and stays quiet when the cantus list has already said it. |
| R17 | Climb 9: "in the Voicing Lab, load your Gym progression…" | Text. |
| R18 | Climb 12: "Explore the modes themselves in the Keys & Scales Lab." | Text. |
| R19 | Phrase, period and sentence table: "imperfect cadence (or perfect, less final), then perfect cadence". | Text. The app's own term notes add "(US: half cadence …)" and "(US: authentic cadence)" on first mention, as they do everywhere. |

## Tests

New suite `tests/fix_a1_ui_test.py`: one section per row, at 1440×900 and 390×844.

| Suite | Result | Commit |
|---|---|---|
| fix_a1_ui_test | 75 of 75 checks (R5 5, R6 37, R7 19, R8 3, R17 2, R18 1, R19 3, R26 3, page errors 2) | 3b821d6 |
| layout_test | 332 views, 0 with findings | 3b821d6 |
| content_lint | pass, 0 failures in all ten sections | 3b821d6 |
| pageerrors_test | 357 views, 10,100 clicks, 881 random clicks, 0 errors | 93eb27d |
| transport_test | not completed: stopped at my 550 s limit with no result | 3b821d6 |

After 93eb27d only three colour values in the new CSS and the test file changed, so pageerrors_test was not run again.
`tests/run_all` was not run. The new suite is not yet listed in `tests/run_all`.
Design checker (shmungfroi-design, self-check): 13 PASS, 3 FAIL, 15 WARN, the same counts as before this work; the three FAILs are the family-alignment items held for a later batch.

Screenshots: `tests/reports/fix_a1/shots/` (10 images: before and after at 390 px and 1440 px).

## The R7 test, measured at 390×844 with four chords

Loop cards 278 to 375 px. Seven chords of the key 595 to 709 px. Play bar 726 to 783 px, tab bar from 783 px. Before: Play at 946 px, chords of the key at 1726 px.
With a chord selected the seven chords of the key are still above the bar (checked in the suite). With eight chords the cards wrap to two rows.

## Gaps and things to decide

1. **R6 on a phone is two rows of buttons, not one.** Seven labelled 44 px buttons do not fit across 390 px. Row one is Shorter, Longer, Invert, Copy; row two is Move left, Move right, Remove. On wider screens it is one row.
2. **An eighth action is kept: "See it in the Chord Library"** (it was the ❦ symbol). It uses the room's present heading; the L139 name (Chord Lab) comes with the app-wide rename.
3. **Changes on the phone looper that the row did not name.** The gold kicker line is hidden; the "Before you climb" prompt moves to the foot of the page; Key and Mode sit beside the chords of the key; Metre and Groove sit lower with the tools. Desktop keeps all of these where they were.
4. **Old words are still there**: "Progression Playground", "Your climb", "Famous climbs", "Climb cleared". Left for the rename batch, as instructed.
5. **Other small buttons outside the looper** (R81) are untouched. Inside the looper on a phone every control is now 44 px.
6. **The red Stop button floats above the Play bar on phones** (moved up 56 px in the looper so it does not cover Loop). It can sit over the bottom-right chord button while sound plays.
7. **Syllabus strip** (R78) still takes about 90 px above the looper heading on a phone. Not in this batch.
8. **R19 lint as the register words it** ("HC, IAC, PAC, PD not in rendered text") is checked on that table only. "PD" is the function key's own letter in climb 9, so it is not banned app-wide.
9. **Not checked**: a real phone or Safari; touch dragging of cards; the light theme (none exists); anything by ear.

## For the merge with the engine branch

Changed in `index.html`:
- Markup: the whole `#room-gym` section (new ids `gHd`, `gHow`, `gSub`, `gPick`, `gLoopCard`, `gBar`, `ptools`, `gChordCard`, `gPal`, slots `gSlot*`); `#gDock` added before the tab bar. All earlier ids are kept (`gPlay`, `gLoop`, `gBpm`, `gKey`, `gMode`, `gMet`, `gPat`, `prog`, `cad`, `palD`, `palC`, `famous`, `frame`, `gMetNote`).
- `renderGym`: the `$('prog').innerHTML=` block replaced (cards, `#ptools`, focus keeping); `title="${esc(f.why)}"` on the famous line. Nothing else in it.
- Click handler: two edits only. `data-pa` takes its chord from `G.sel` when the button is in `#ptools`; `data-pi` ignores the name label in `#ptools`.
- New UI block before the `change` listener: `GMQ`, `gymArrange()`, the `gHow` click, Enter/Space on cards.
- `lvNone()` new; `lvBands` and `lvCards` empty-band lines; `again:true` on the three climb 2 species lists.
- `FNKEY`, climb 9 and climb 12 notes, the phrase table cell.
- CSS: one block at the end of the style sheet, headed "A1 (audit 050)".
Not touched: `playList`, `gymStep`, `stopAll`, the `gPlay`/`gLoop`/`gBpm` handlers, `voiceProg`, `cadence`, defaults, Ear Lab, Analysis playback.
