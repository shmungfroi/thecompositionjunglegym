# Spec 0.57: one name per interval (Keys room, Intervals & Aural Gym tab)

Approved by Justin 14 Dec 2026 21:34 ("1 ... 2 yes. 3 yes ... 4 not sure yet, flag ... 5 yes. 6 confirmed").
Branch `057-interval-names`, cut from `main`, which already carries 0.56 (checked 14 Dec: main HEAD 6d9aa95 "0.56: song row ..."; the footer reads 0.56). This build is 0.57.

## Aim
This tab is where students first hear, see and understand intervals. Each sound gets ONE commonly accepted name, using only the
quality words perfect / major / minor / augmented / diminished. Other names for the same sound are taught in one place, with notation.

## Rules (approved)
1. **One row per sound, 12 rows:** m2, M2, m3, M3, P4, A4, P5, m6, M6, m7, M7, P8 ("perfect octave").
2. **"Perfect" stays** for 4th, 5th and octave (no other prefix exists for them).
3. **The 6-semitone interval is the one place both spellings show:** "augmented 4th (A4)" with "(d5)" in parentheses,
   plus a pill "Learn why the same interval is called different things". "Tritone" appears only inside the explainer as a nickname.
4. **A2, A5, d7, A6 and d5 leave the picker, the Gym chips and the feedback.** They become spelling alternatives inside the explainer
   (this overrides L117 steps 5, 6, 11 for these rows; Justin: "3 yes").
5. **Explainer** (presentation form to be chosen by Justin, see options sent 14 Dec): the number counts letter names, the quality counts
   semitones; same keys, different spelling by key, chord or direction; alternative spelling shown from the same start note on stave
   and keyboard; a button plays both to prove they sound identical.
6. **Hear it three ways:** Up, Down, Together in the Intervals tab. "Melodic" (one after the other) and "Harmonic" (together) named, one plain line each.
7. **Aural Gym:** same single names on the chips (6-semitone chip = A4); feedback names the interval once.
8. **Compound intervals (the nine planned in L117)** follow the same one-name rule when built.

## Held (flag to return to)
- **OQ-IV1: ladders and climbs.** Ladder framework section 8 rung 5 ("A4 and d5 spelled apart") and OQ20 item F (climb 13 interval names)
  still use the old names. Justin: "not sure yet, flag this to come back to when we get to ladders and climbs." Do NOT change them in 0.57.

## Test plan
- Each semitone distance (1..12) has exactly one row in the picker; names use only allowed words.
- Every alternative spelling checked with music21: same semitones, different letter distance, same pitch classes.
- Gym chips unique; no "Tritone" chip; feedback uses single names.
- Update suites that read `IVS` (unit, spelling, content_lint, earlab_items, ordering and the others that grep A2/d5/tritone); run touched suites, one full gate, one independent check after merge.
