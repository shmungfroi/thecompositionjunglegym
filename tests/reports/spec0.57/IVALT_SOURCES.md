# IVALT, IVEXPL and IVTRAIL wording: sources (0.57, IV7, L143)

Web search and fetch were available in this build session (14 Dec 2026), so the lines below are sourced. Every sentence in `index.html`
is my own paraphrase: nothing is copied. Pages were read through a fetch tool that returns a summary with short quotes (some from
stored copies dated Sep to Dec 2026), not the full page text. Music facts (same semitones, different letter distance, same pitch classes)
were not taken from sources: they are verified with music21 in `tests/interval_names_test.py` (check d).

## Sources (codes as in the comment above `IVALT` in index.html)
| Code | Source | Used for |
|---|---|---|
| W-IV | Wikipedia, "Interval (music)" | number counts letter names/staff positions incl. both ends; quality not found by semitones alone; C–F♯ / C–G♭ both 6 semitones; every interval has enharmonic equivalents (e.g. A2 for m3); doubly augmented/diminished intervals are rare and occur only in chromatic contexts |
| W-EH | Wikipedia, "Enharmonic equivalence" | enharmonic notes (F♯/G♭) and intervals (C–F♯ vs C–G♭); notation depends on the note's role in the harmony and on readability |
| W-A2 | Wikipedia, "Augmented second" | A2 between degrees 6 and 7 of harmonic minor (F–G♯ in A minor); enharmonic to m3 in equal temperament |
| W-TT | Wikipedia, "Tritone" | F–B (A4, degrees 4–7) and B–F (d5) both in C major; A4 resolves outward to a 6th, d5 inward to a 3rd; "three whole tones" |
| W-ST | Wikipedia, "Semitone" | chromatic semitone = augmented unison (same letter, one alteration); occurs in melodies moving by semitones and on the way to chromatic chords |
| W-D4 | Wikipedia, "Diminished fourth" | d4 in C harmonic minor between B and E♭; enharmonic to M3 |
| W-A3 | Wikipedia, "Augmented third" | C–E♯ is an A3, 5 semitones, enharmonic to P4 |
| W-D3 | Wikipedia, "Diminished third" | d3 enharmonic to M2; found inside augmented 6th chords (German sixth, C♯–E♭) |
| W-D6 | Wikipedia, "Diminished sixth" | A♯–F is a d6, 7 semitones, enharmonic to P5 |
| W-AT | Wikipedia, "Augmented triad" | C–E–G♯: augmented 5th, top note raised a semitone |
| W-D7 | Wikipedia, "Diminished seventh chord" | the chord has a d7 above its root; d7 enharmonic to M6; G♯dim7 = G♯–B–D–F |
| W-A6 | Wikipedia, "Augmented sixth chord" | A6 between ♭6 and ♯4 (A♭–F♯ in C), resolving outward by semitone to an octave |
| W-D8 | Wikipedia, "Diminished octave" | C♯4–C5 and C4–C♭5 are d8, 11 semitones, enharmonic to M7 |
| W-A7 | Wikipedia, "Augmented seventh" | C–B♯ is an A7, enharmonic to the octave |
| W-TK | Wikipedia, "Theoretical key" | key signatures with double sharps or flats are extremely rare |
| MMT | mymusictheory.com, "Double sharps, flats and enharmonics" | double sharps are common in minor keys with many sharps; double flats mostly in modulating or chromatic passages |
| W-MC | Wikipedia, "Major chord" | major chord = major 3rd + minor 3rd on top (perfect 5th outside) |
| W-KS | Wikipedia, "Key signature" | sharps/flats at the start of the staff apply through the piece; key signatures add sharps/flats in circle-of-fifths order |

## Line by line
| Entry | Line | Sources | Status |
|---|---|---|---|
| m2 / A1 `when` | note to same letter with a sharp or flat, melody creeping by semitones | W-ST | sourced |
| M2 / d3 `when` | mainly inside augmented 6th chords, C♯ up to E♭ | W-D3 | sourced (the word "mainly" is my judgement: the page names this one home and no other) |
| M2 / d3 `reason` | needs E double flat; key signatures almost never contain one; very chromatic passages | W-TK, MMT, W-IV | sourced |
| m3 / A2 `when` | degrees 6–7 of harmonic minor, F–G♯ in A minor; "strained, exotic sound" | W-A2 | sourced, except "strained, exotic" (my words; the app's existing hmin text already says "exotic") |
| M3 / d4 `when` | harmonic minor, raised 7th up to 3rd, B–E♭ in C minor | W-D4 | sourced |
| P4 / A3 `when` | C up to E♯, letters C D E, same 5 semitones as C–F | W-A3, W-IV | sourced |
| A4 / d5 `when` | both in the major scale, fa–ti = A4, ti–fa = d5; name depends on bottom note and where notes move | W-TT, W-EH | sourced |
| IVEXPL `a4move` | A4 opens out to a 6th, d5 closes in to a 3rd ("usually") | W-TT | sourced |
| IVEXPL `nick` | tritone, three whole tones | W-TT | sourced |
| P5 / d6 `when` | only when a chromatic line forces letters apart, A♯ up to F | W-D6 (example) | example sourced; "only when a chromatic line forces" is my inference, partly backed by W-IV/MMT on chromatic contexts |
| P5 / d6 `reason` | needs A double flat; key signatures almost never; very chromatic passages | W-TK, MMT | sourced |
| P5 / AA4 `when`, `reason` | C up to F double sharp, almost never seen; doubly augmented only in very chromatic music | W-IV | sourced |
| m6 / A5 `when` | outer notes of the augmented chord C–E–G♯, top note raised a semitone | W-AT | sourced |
| M6 / d7 `when` | outer notes of a diminished 7th chord, G♯ up to F in A minor | W-D7 | sourced |
| M6 / d7 `reason` | needs B double flat from C; from G♯ it is the everyday sound of the diminished 7th chord | W-D7, W-TK | sourced; **see the conflict note below** |
| m7 / A6 `when` | outer notes of an augmented 6th chord, A♭ up to F♯, pull apart a semitone each to an octave | W-A6 | sourced |
| M7 / d8 `when` | same letter back with a different sharp or flat, C♯ up to the C above | W-D8 | sourced (example only) |
| P8 / A7 `when` | C up to B♯ lands on the same key as the C an octave above; "a spelling puzzle more than a sound to look for" | W-A7 | example sourced; the "puzzle" framing is my judgement |
| `how` ratings | common / uncommon / rare | L142 + music21 | **rule, not a source:** rare = needs a double sharp or flat from C (L142's list); uncommon = needs one sharp or flat from C and appears in specific spots; common = sourced everyday use (A1, A2, d5, A5, A6). None of the pages rates frequency, so 'common' vs 'uncommon' is my judgement |
| ivSpellInfo step 1 | count letter names, both ends | W-IV | sourced |
| ivSpellInfo step 2 | count semitones on the keyboard; with the number, gives the quality | W-IV | sourced |
| ivSpellInfo step 3 | same keys, letters change the name | W-EH, W-IV | sourced |
| IVTRAIL chord | major chord = major 3rd with a minor 3rd on top | W-MC | sourced |
| IVTRAIL enharmonic | F♯ and G♭, enharmonic notes | W-EH | sourced |
| IVTRAIL keysig | sharps or flats at the start of each line, so not written on every note | W-KS | sourced |
| IVTRAIL circle | key signatures in order, one sharp or flat added per step | W-KS | sourced |
| IVTRAIL notation | read any interval straight off the stave | none | **unsourced draft** (a summary line, no factual claim beyond the previous four) |

## Conflict to put to Justin (not resolved here)
L142 lists d7 among the rare spellings, and the build follows it (`how:'rare'`, because from C it needs B double flat). But the
diminished 7th is not rare in music: G♯ up to F in A minor (the diminished 7th chord) needs no double accidental (W-D7). The `when` and
`reason` lines say this plainly, and `ivAlt()` returns `dbl:false` from G♯, so the UI can show the rare reason only when a double
accidental is really needed. Recommendation: rate d7 'common' (or show the rare label only when `dbl` is true). Justin's call.

## Fix pass after IC_057 (15 Dec 2026, self-check)
No new sources were fetched. Every changed line was re-worded from the sources above and checked with music21 and my own knowledge
(tests/interval_names_test.py checks m, n, o). The table above describes the 14 Dec wording; where it differs, this table wins.

| Entry | New wording (paraphrase) | Sources | Status |
|---|---|---|---|
| IVRARE | double sign moves a note two semitones; "music almost never needs one" (was "a key signature almost never contains one"); names the start note and the doubled note actually drawn (S1) | W-TK, MMT | sourced |
| every IVALT `when` (S5) | one plain lead line: "a 3rd squeezed down to two semitones, such as C♯ up to E♭" etc. | W-IV (number from letters, quality from semitones) + each entry's own source | sourced; sizes checked with music21 |
| every IVALT `ctx` (S5) | the scale or chord context moved here from the old `when`, unchanged in substance | as the old `when` rows above | sourced |
| M2 / d3 `ctx` (C5) | "most often met when the notes of an augmented 6th chord are turned upside down" (was "mainly inside augmented 6th chords") | W-D3, W-A6 (d3 is the inversion of A6) | sourced |
| m3 / A2 `ctx` (S6) | "tense, stretched sound" (was "strained, exotic") | W-A2 | wording is my own; "exotic" removed |
| A4 / d5 `when` (S4) | the name follows the letters; composers choose the spelling that shows where the notes go next; F♯ rises to G, G♭ falls to F | W-TT, W-EH | sourced |
| P5 / d6 `ctx` (C5) | "met only in very chromatic writing" (was "forced apart") | W-D6, W-IV | sourced |
| M6 / d7 | the rare `reason` was deleted (d7 is 'common'; the neutral double-sign line covers its double flat, S2) | n/a | removed |
| IVEXPL dblFlat / dblSharp (S2) | a double flat lowers a note two semitones; a double sharp raises it two | MMT | sourced |
| IVEXPL step 2 (M1) | reference sizes: unison 0, 4th 5, 5th 7, octave 12 (perfect); 2nd 2/1, 3rd 4/3, 6th 9/8, 7th 11/10 (major/minor); one more = augmented ("stretched"), one fewer = diminished ("squeezed"), two more = doubly augmented | W-IV | sourced; every count from music21 |
| IVEXPL a4move (C3) | from the notes shown: the A4 spelling's notes move apart a semitone each to a 6th; the d5 spelling's notes move together to a 3rd | W-TT | sourced; each move and result checked with music21 for every start pad |
| IVEXPL nick (C2) | "three whole tones (six semitones)" | W-TT | sourced |
| IVEXPL unavailable (C4) | "would need three sharps or flats on one note" | n/a (engine fact) | checked with music21 |
