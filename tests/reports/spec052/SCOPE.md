# Spec for 0.52: approved parts of the 0.50 audit register (L138, L140)

Source of truth for rows: `REGISTER_AUDIT_050.md` (same folder; lane reports in `../audit_050/LANE_*.md` hold the exact wording where a row says "Lane E has the text"). Justin approved batches A5, A7, A8 on 7 Dec (L138). A3, A4 (R27-R40, R12-R16) are HELD. A6 waits on his answers to the register questions: do NOT touch it.

Standing rules: students appear only as codes. Australian terms first. Strict common-practice theory kept distinct from jazz/popular/modal. No student-facing change may look AI-generated. Do not change the Level 1-7 description lines (L133). Do not rename rooms or "climb" (L139 rename is batch A6, not built). A step is not done until its report lists every row as Done / Not done / Skipped with a reason.

## Batch A5, text (builder: Fable). Branch `052-a5`
BUILD: R41 R42 R43 R44 R45 R46 R47 R49 R50 R51 R52 R54 R55 R56 R59 R60 R61 R63 R64 R65 R66 R67 R68 R69 R70 R71 R72 R74 R75
SKIP (needs Justin or a source check): R48 (Q7), R53 (Q8), R57 and R58 (source check pending), R62 (Q12), R73 (wait for relay R010).
Also: extend `content_lint`/`terms_test` per each row's regression test where the row names one.

## Batch A7, Ear Lab content (builder: Opus). Branch `052-a7`
BUILD: R97 R98 R100 R101 R102 R103 R104 R105 R107; R99 = label the blind-analysis rungs honestly only (no new excerpts yet).
SKIP: R106 (interval/Sing-it-back rungs: its own batch), R108 (Q9). Keep each rung's item counts at or above the depth-test floors in the register.

## Batch A8, Analysis accuracy (builder: Opus). Branch `052-a8`
BUILD: R109 R110 R111 R112 R115 R116 R118; plus Justin's tick (L140): K. 331 Var. III bar 12 (vii°7/V - V) accepts both answers in blind analysis, like the four V-of-V items.
SKIP: R113 and R114 (already logged, Batch 1), R117 (edition not checked).
R110 follows Q10 option A (L138): label both ways; the blind items accept both.

## Method (build-method skill)
1. Work only on your own branch (made from `052-base`); commit and push at each stage (`git -c push.negotiate=true push -u origin BRANCH`; on HTTP 429 wait 5 s and retry once).
2. Check your own output against this spec item by item before handing over; list gaps.
3. Run only the suites your change touches (full run_all happens once at the merge gate). Record each suite's result against the commit.
4. Report to `tests/reports/spec052/REPORT_<batch>.md` (rows Done/Not done/Skipped, suites run, anything not tested). Do not edit STATUS.md or the decision log; the main session does.
