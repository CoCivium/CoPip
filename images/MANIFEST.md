# Image manifest: *Things You Need To Know* (edition 1.14)

Design rule 22. Six plates the book still needs, specified so another model (ChatGPT first) can render them later. Draft only: nothing here is placed in the book yet.

## Rules for every plate in this book (read first)

- **Child safety comes first.** No child is ever alone with an adult who isn't clearly their own grown-up or a grown-up in charge of a public group. Nothing romantic, between anyone. No child in bed, bath, swimwear or any state of undress. No phones or screens showing faces, chats or locations. No real places, school names, uniforms with crests, or house numbers.
- **House style.** Pen-and-ink look: wobbly double ink lines, cross-hatching, no gradients. Palette ink `#2b2118`, paper `#f3ead6`, wash `#d9c7a0`, nothing else. A double, wobbly-ink frame. Generic round-headed figures with dot eyes, as in plates 42 to 54. Animals simple and friendly.
- **Honesty.** The book says its pictures were drawn by computer code, and never calls them hand-drawn. A plate rendered by an image model **must not ship** until Appendix A says, in plain words, which plates were made with an AI image tool and which by code. The other route is to redraw the plate in `plates/make_plates.py` and keep the "drawn by code" line true. Either way, never write "hand-drawn", "illustrated by" or an artist's name.
- **Authorship.** No artist credit and no signature in the image. The book's only author name is A. Zoic.
- **Size.** 2048 × 2048 for plates inside the book. Scenario pairs are delivered as two separate files that share a composition, so they read as twins.
- **No text in the image** except the short word labels on Pip's maps, in a plain serif, all lower case.

## The plates

### K1. Wick lights the kitchen (storylet *Wick*)
- **Purpose:** the storylets have only one picture (Moss). Wick is the gentlest of them and reads well on a phone.
- **Chapter:** Storylets, *Wick*, after "filled the whole kitchen with warm gold light".
- **Grammar:** a single scene, no staff.
- **Label:** *Plate 55. Small lights matter most.*
- **Palette and mood:** house palette. Dark kitchen hatched densely; the candle's glow left as bare paper. Warm, safe, a little cosy.
- **What to avoid:** visible flame touching anything; a child holding the match (a grown-up's hand holds it); anything scary in the dark; brand-name torches.
- **Size:** 2048 × 2048.
- **Alt text:** "A short, bent candle burning on a kitchen table in a power cut, a family's faces glowing round it, a dead torch lying on its side."

### K2 and K3. The Magic Bus, and the puddle (storylet *The Magic Bus*), a scenario pair
- **Purpose:** the storylet's turn is a before-and-after; a twin pair shows it without words.
- **Chapter:** Storylets, *The Magic Bus*. K2 at the start; K3 after "they'd invented a whole game about puddle-countries".
- **Grammar:** a scenario pair with a twin. The same row of children appears in both. In K2 each wears a headset and sits apart, with one small "mute" button glowing. In K3 they stand on the pavement in the rain, headsets off, two of them laughing at a puddle shaped like a country.
- **Labels:** K2 *Plate 56. Everybody somewhere else.* K3 *Plate 57. Nobody muted.*
- **Palette and mood:** house palette. K2 tidy, quiet and a little lonely (lots of white space between figures). K3 rainy, busy, warm.
- **What to avoid:** realistic VR hardware or brands; any suggestion that the two laughing children are a couple (they are classmates; draw them as part of a group of three or four); no adult strangers at the stop. A bus driver can be visible through the bus window.
- **Size:** 2048 × 2048 each.
- **Alt text:** K2 "Children sitting apart on a floating school bus, each in a headset, one small mute button glowing." K3 "The same children standing at a bus stop in the rain, headsets off, laughing at a puddle shaped like a map."

### K4. Burr sits down, not too close (storylet *Burr Says Hi*)
- **Purpose:** the friends chapter's storylet has no picture; this one carries its last line.
- **Chapter:** Storylets, *Burr Says Hi*, last paragraph.
- **Grammar:** a single scene, no staff.
- **Label:** *Plate 58. Be the one who asks.*
- **Palette and mood:** house palette; dusk, soft. Hopeful.
- **What to avoid:** cartoon-film styling or any likeness to a known hedgehog character; human figures.
- **Size:** 2048 × 2048.
- **Alt text:** "A small hedgehog sitting a little way from a log, where another hedgehog is curled in a ball with two big eyes peeking out; an older hedgehog watches from a grassy bank."

### K5. Pip's map: getting help (Hypothesis 33)
- **Purpose:** the first Pip's map drawn as a staff, so the kids' maps share the grown-up relagram grammar. It shows that getting help is a loop that closes.
- **Chapter:** Part Three, Hypothesis 33, after "Getting help *is* the help."
- **Grammar:** a CoRelagram staff of three lines, labelled at the left "me", "helper on the phone" and "help coming". Events are small circles on the lines: on "me", *get safe*, then *call*, then *say where*, then *stay on the line*; on "helper on the phone", *answer* and *tell me what to do*; on "help coming", *on the way* and *here*. Short vertical crossings join each call-and-answer pair. The staff ends in a **double bar**, because the loop closes: help arrives. No snap.
- **Label:** *Plate 59. Pip's map: a loop that closes.*
- **Palette and mood:** house palette; calm and clear, like plates 46 and 47.
- **What to avoid:** any real emergency number in the picture (numbers differ by country, and the text gives them); sirens, injuries or blood; a frightened child.
- **Size:** 2048 × 2048.
- **Alt text:** "Pip's map drawn as three lines like a music staff, labelled me, helper on the phone and help coming, with steps joined across the lines, ending in a double bar."

### K6. Lag opens the floor (storylet *Lag the Glitch*)
- **Purpose:** the gaming storylet; a picture boys and girls who love games will stop on.
- **Chapter:** Storylets, *Lag the Glitch*, after "a secret level, full of floating islands".
- **Grammar:** a single scene, no staff.
- **Label:** *Plate 60. Sometimes the glitch is the door.*
- **Palette and mood:** house palette only (no neon), with the pixels done as tiny hatched squares. Wonder.
- **What to avoid:** any existing game's look, logo or character; weapons; scoreboards.
- **Size:** 2048 × 2048.
- **Alt text:** "A small flickering square in the corner of a game level, with a hole in the floor beneath it opening onto floating islands and an upside-down waterfall."

## After rendering
1. Check each image against "What to avoid" and the safety rules above, at phone size.
2. Decide the honesty route (Appendix A line, or redraw in code) before placing any plate.
3. Add each plate to `plates/README.md`, with its alt text, and run the integrity checks (every image resolves; every caption number matches its file).
