# Mock-up notes: lean Intervals & Aural Gym tab (spec 0.57, IV11)

Mock-up only. `index.html` and the tests are untouched. Files here: `before.png` (current tab, 1280 px, A4 chosen),
`mockup.html` (one static file, no outside hosts), `after_A4.png`, `after_m3.png`, `after_P5.png` (1280 px), `after_A4_phone.png` (390 px).
Open `mockup.html` and use the three small buttons in the dashed strip at the top (or click A4, m3, P5 in the picker; `#m3` / `#P5` in the address also work).

## (a) What changed, and why

Clutter removed
- **Five cards became one.** Picker, interval, keyboard, strip and songs now sit on the page, parted by a single hairline and space. Only the Aural gym keeps a card, because it is a different activity (a quiz) from the reading around it.
- **Card corner flourishes (green and pink) removed**, with the inset stave box, the tinted "consonance" quote bar, and the box around each YouTube link.
- **Picker: 17 banded rows became one row of 12**, smallest to largest (m2 to P8). The "New at level 1 / Ahead of you" bands, the level rail and the dividers are replaced by one small numeral on intervals from a later level, plus one line saying so. The picker drops from about 560 px tall to about 240 px.
- **Start-note pads** lose their raised key look and gradients: plain letters, a gold ring on the chosen one.
- **Facts: five rows became four short columns.** "Number" moved into step 1 of the explainer, where it is taught. "Quality" is already in the name. The tritone sentence moved into step 2 (the only place "tritone" appears).
- **Keyboard** is two octaves, flat ivory, no gradient. The second key is no longer violet: both notes are marked by a labelled dot.
- **Song starters** drop the bracketed source notes from view (song, artist, year, where are kept; up and down groups kept).

Hierarchy
- One loud thing: the interval name at 62 px in Poiret One across the full width. Everything else is 13 to 23 px.
- Gold all-caps letter-spaced card labels ("THE INTERVAL", "SEE IT, HEAR IT") became sentence-case Poiret One headings in ivory.
- Type scale cut to 13 / 15 / 16 / 20 / 23 / 62 px, two weights of Outfit (400, 600).
- The Gym score sits top right of its card: one larger number, a muted line under it.

Spacing
- Two columns instead of three stacked bands: reading and explainer on the left (max about 670 px, lines under 70 characters), Gym and songs on the right (400 px), 64 px between.
- 26 to 34 px above and below each section; 4 px gaps inside control rows.

Colour
- On screen: black, ivory, two golds, one muted ivory-brown. Green, pink and violet are gone from this tab.
- Gold means "chosen" or "act here" (ring on selection, the one filled button, link underline, play glyph). Gold-hi is kept for the interval name and the focus ring.

Content (per the approved spec)
- 12 single names, P8 as "perfect octave"; only A4 shows "(d5)" and the pill.
- Up / Down / Together, with one plain line each for melodic and harmonic.
- "Same sound, other spelling" strip under the stave: m3 with A2; P5 with d6 and doubly augmented 4th and a plain reason they are rare; A4 with d5.
- Three-step fold-out, open only for A4. Steps use note names and the keyboard only (no "key", no "circle of fifths").
- "Where this leads": closed, five numbered plain-word lines with a link look.
- Gym: tabs, 12 chips, A4 chip reads A4, no Tritone chip, feedback names the interval once.

## (b) Tokens and components used; deviations from the skill

Used (values match `shmungfroi-design` tokens.md; names are the app's own from `index.html` line 8)
- `--ink #0b0906` (page), `--panel #12100b` (Gym card), `--line #2a2418` (hairlines), `--gold #c9a24a`, `--goldhi #f0d48a`, `--ivory #ece2c8`, `--muted #9c927c`. Added the two family values the app does not name yet: `--line2 #5c5240` (rule2), `--ivory2 #d9cfb6` (ink2).
- Type: Poiret One (display, 400 only) and Outfit (text), the two the app loads; embedded as base64 woff2. Tabular numbers. Nothing under 12 px.
- Radii 6 / 12 / 999 px. Hairline instead of shadow. No gradients, no blur, no emoji.
- Components: card (Gym only), chip (answer chips), one primary button per view ("Next interval"), sentence-case labels, 2 px gold-hi `:focus-visible` ring, number-diamond trace (the skill's `trace-dark.svg`, 600 px tile, offset 190 px 115 px), brand block with "a Shmungfroi instrument", reduced-motion and print rules.
- Notation: rendered by the app's own engine (VexFlow 4.2.3 Bravura build) and saved as static SVG; keyboards drawn as SVG from data. Lit keys: dark dot on ivory 15.4:1, gold-hi dot on black 13.7:1 (skill asks 3:1).

Deliberate deviations (for Justin to accept or reject)
1. **Trace opacity .07, skill says .17.** With the cards gone, text sits straight on the trace and the 2s and 3s compete with it at .17.
2. **Selected state is a gold ring without the "✓ "** on start pads and the 12 interval cells (a tick would shift a 12-cell row). Up/Down/Together and the right-answer chip do carry the tick. The ring is a shape change, not colour alone.
3. **App variable names, not the shared layer.** `shmungfroi-1.0.css` is not inlined, because the brief said to use the app's variables and the app has not moved to the shared layer.
4. **Dark only.** The app has no light theme; none drawn.
5. **Name.** The page says "The Jungle Gym" (the brief's name). The skill's table still says "The Composition Lab". One of the two needs updating.
6. **Picker order** is by size, not by level band. This is a teaching choice as well as a visual one.
7. **Second key colour** (violet in the app) dropped. Violet is the family's "secondary function" colour and this is not a harmony diagram.

## (c) Honest gaps

- **Wording is draft.** The "when each is used" lines, the three steps and the "why so rare" sentence are mine and not yet checked against sources (IV7 requires that in the build). The enharmonic pairs were checked by arithmetic only (same semitone count, different letter count), not with music21.
- **"Key signature" appears once**, in the P5 "why so rare" line, glossed in plain words, because the brief asked for that reason. Steps 1 to 3 do not use it.
- **"harmonic minor" and "E harmonic minor"** appear in the m3 strip. A true beginner may not know the term; it could link to Scales.
- **The trail's chord examples** (D7 holds F♯ and C; C minor; C major and power chord) are plain theory, not sourced songs. Links go nowhere in the mock-up.
- **Song notes hidden.** The data's note for both A4 songs says "tritone up"; that word should not show outside the explainer, so the build needs a decision (hide notes, or reword the data).
- **Static only.** No sound, no working start pads, Up/Down/Together, Gym answers or microphone. Only A4, m3 and P5 are drawn; other picker cells do nothing. Gym numbers (7 of 10) and the "Sing it back" meter are sample values. Wrong-answer and empty-score states are not drawn.
- **Shell is a stand-in.** Top bar and left rail are simplified text (no icons, search, level menu, Stop). The syllabus chips, kicker and intro line above the tabs are left out to keep the frame quiet; they are not part of this proposal.
- **Level-empty bands (IV9), compound intervals and the 1100 / 1440 px screenshots (IV11's test line)** are not shown. Checked widths: 1280 and 390 px only.
- **Phone:** no bottom tab bar drawn; the three room tabs scroll sideways (the third is cut off at first sight). The keyboard switches to one octave so the dots stay readable.
- **Accidentals in running text** (♯ ♭) fall back to a system font, as in the live app, so they will look slightly different per device. Double flat and double sharp are written in words in text and as real glyphs on the staves.
- **before.png** was taken offline: Outfit, Poiret One and VexFlow were served from local npm copies of the same versions, since the page's own hosts were not reachable.
- No independent check has been run; this is a self-check.

## (d) Design checker

`check_design.py mockup.html --lab composition`: **22 PASS, 1 FAIL, 6 WARN.**
- FAIL: "Page title uses the approved name". The checker expects "The Composition Lab"; the mock-up uses "The Jungle Gym" as briefed (deviation 5). Explained, not fixed.
- WARN: no shared-layer marker; no `light-dark()`; no `data-theme` (deviations 3, 4). Token names differ (`--ink` is the page colour in this app). Old name "jungle gym" (same as the FAIL). "Shouting capitals" is the catalogue number BWV in a song title.
- Passed, among others: fonts, no monospace, no retired colours, all colours in the family, no gradients, trace present, contrast, 44 px buttons, text 12 px or larger, focus, reduced motion, print, no AI-look tells.

Checked by hand
- Contrast on page / card: ivory 15.4 / 14.7, ivory2 12.8 / 12.3, muted 6.5 / 6.2, gold 8.3, black on gold button 8.3 (all above 4.5:1).
- Phone (390 px): no sideways page scroll; every visible button, link, label and summary measures 44 px or taller (scripted).
- Desktop (1280 px): no sideways scroll; fonts loaded from the file; no page errors; no outside requests.
- Looked at all five screenshots over three rounds. Fixed along the way: trace too strong, Poiret "1" unreadable as a step number, P5 captions wrapping badly, phone keyboard too small, ledger line through middle C too faint.
