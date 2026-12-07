# 0.51 gate (batches A1 minus R12–R16, and A2)

Branch `fix-a1`. Built: engine Opus (`fix-a1-engine`), UI and copy Fable (`fix-a1-ui`), merged at 6baade0 (no conflicts). Independent check: Opus, `IC_A1_report.md`, CHANGES NEEDED (2 Musts, 5 Shoulds). Fixes after the check (main session, Opus): 904b41b (M1 transport_test selector, M2 STATUS known gaps, S1 earJudge guard, S2 floating Stop hidden in the looper on phones, S3 R11 wording), 7a003d5 (earlab_items_test follows the S3 wording). S4 (lab names ahead of the rename batch) and S5 (two rows of actions on phones) noted for Justin, not changed. The fixes after the check are self-checked only.

## Suites
Full `tests/run_all` on 6baade0: 21 of 23 pass.
- transport_test: FAIL on 6baade0 (the M1 selector; stopped at 630 s). **Re-run on 7a003d5: pass** (0 fails; gym R1 18 chords, R21 15 beats, R22 10 seams, R23 2, R24 3, R25 4, R2 4; Ear Lab 256 stop events).
- sound_test: FAIL, 4 failures, all "rung 1 72 bpm: 3 onsets detected, 2 written" on the legacy clapped render path. **The same 4 failures occur on the 0.50 baseline (70e5f61)**, so this is the pre-existing flaky clap-onset check already logged (L134, STATUS), not a regression.

Re-run after the check fixes:
- 6188cc4: fix_a1_ui_test pass (75/75), earlab_ui_test pass.
- 7a003d5: earlab_items_test pass, transport_test pass.

Not re-run after 904b41b: layout_test and pageerrors_test (the change after them is one CSS line hiding the floating Stop in the looper at ≤ 760 px, and two text/guard edits). Not tested anywhere: real phones, iOS Safari (a locked iPhone may still pause the loop), listening by ear.
