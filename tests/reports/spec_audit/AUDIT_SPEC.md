# Full detail audit: approved spec (for every audit agent)

Approved: framework drafted 21 Nov 2026 (`CJG_Full_Audit_and_Guide_Framework.md`, Claude project); its six decisions settled by Justin on 25 Nov (decision L127, `docs/DECISION_LOG_050.md`). Started 7 Dec 2026 at Justin's instruction ("yes, give me the audit").

Baseline: `main` @ 70e5f61 (app = 0.50 release 9a1892a). Live: https://shmungfroi.github.io/thecompositionjunglegym/

## Aim (Justin, 21 Nov)
"Probs need to run a full detail audit of functions and content … play and stop tab behaviour and all rungs for instance for early rhythm recognition seem a little light. Analysis seems light in content. And at the end of all this a user guide with detailed scaffolding for users and students should be built."

Audit every function and every piece of content, end to end, not only recent work. Findings are reconciled into one correction register for Justin's approval. Nothing is fixed during the audit.

## Settled decisions (L127)
1. The audit runs now that 0.50 Batch 0 is published.
2. Audit and fixes come before Batch 1 content.
3. **One toggling Play/Stop everywhere, Ear Lab included**, and sound always stops on switching tabs or leaving a room. (The Ear Lab still has separate ▶ Play / ■ Stop: a known finding.)
4. Analysis: deepen the existing pieces **and** add pieces across periods and styles. Popular music stays links and timestamps only.
5. Guide = in-app walkthrough + Word document (built after the fixes, not now).
6. Guide audience: two layers, student scaffolding and teacher/user.

## Context since then
- The app now has 7 levels (L112). Area names Library · Voicing · Compose (L114).
- Ear Lab: 21 rungs per tool, 3 per level (L122). Most rungs are not written yet and show "not yet": record what exists, don't count unwritten rungs as defects, but do say where an existing early rung is thin.
- 7 Dec: Justin found the Gym (progression looper) is very useful, and that the advanced chord types are missing. Known; scheduled in Batches 3–4 (`docs/CORRECTION_REGISTER_0.50.md`). Note how it affects the Gym, but don't re-report it as new.
- ChatGPT is checking the data tables (chord formulas Q, SCALES, CADS, SONGS, level placement) under relay R010. Lane E does not duplicate that: it covers prose and feedback text.
- Known items already logged (see `STATUS.md` "Known gaps"): confirm still present, mark "Already logged", don't rewrite.

## Approved specs to check against
`tests/reports/spec050/` (levels framework and re-tag tables 1–9), `docs/DECISION_LOG_050.md`, and the charter standards below.

## Charter standards (Part B, abridged)
- Every rule and message carries a tradition tag (Modal/Fux, Tonal/common practice, Jazz, Popular, Post-tonal, This exercise). No tradition presented as universal.
- Australian/UK terms first, US in brackets (cadences, note values, bar/measure, stave/staff, tone/semitone), per the clutter rule (L63).
- Movable do, la-based minor. Function taught across all music, not one style.
- Song exemplars: two sources or one authoritative; gaps shown honestly. Content warnings ⚠ Language/⚠ Themes; never censor; original recording.
- Scores: never approximated; checked for rests, stems, beams, bar totals; fit for task.
- Licensing: only open or permitted material, credited; non-commercial; popular music as links/timestamps only.
- Design: Garden system (warm black, gold, ivory; Poiret One + Outfit; trellis; degree and function colours). Must look crafted, not AI-generated.
- Accessibility: text ≥ 11 px, visible focus ring, reduced motion honoured, every view fits 390 px, Stop always reachable (Esc and Space).

## Report format (every lane)
Write `tests/reports/audit_050/LANE_<X>.md`. Start with: model used, what was run, what was not run. Then a findings table:

| id | finding (evidence: room, control, steps, line no., screenshot path) | rule or standard broken | proposed change | impact | regression test | Must/Should/Could | status |

Status is one of: Confirmed · Contested (with reason) · Already logged · Drafted.
Must = broken, wrong, or misleads a student. Should = clearly worse than it should be. Could = improvement.
IDs: lane letter + number (B1, B2 …). Plain language: Justin reads these on his phone.
Screenshots go in `tests/reports/audit_050/shots/<lane>/`.

## Working rules for agents
- The repo is at `/home/claude/thecompositionjunglegym` (branch `audit-050`). **Do not edit `index.html` or any app file. Do not git commit or push**: the coordinator commits reports.
- Do not clone the repo again. To serve it, run your own `python3 -m http.server <your port>` from the repo folder (ports: B 8801, C 8802, D 8803, E 8804, F 8805).
- The machine has 2 CPUs and 7 GB shared by five agents: run one browser at a time in your lane, close it when done, and don't run the whole `tests/run_all`.
- Chrome: `/usr/bin/google-chrome` with Playwright (`executable_path`). The CDN libraries (VexFlow, Verovio) may be blocked by the sandbox proxy: if a score panel says it needs a connection, note it as "not checkable here", not as a defect.
- Never name a student. Never guess: if something can't be checked, say so.

## Offline harness (use it)
`tests/harness/cjg.py` serves the app at `http://app/` with VexFlow, Verovio and the fonts from `tests/harness/node_modules` (already installed). Use `make_route(repo)` and `launch(p)` as the existing suites do (see `tests/layout_test.py` for a pattern). With it, scores and fonts render, so "needs a connection" should not appear.
