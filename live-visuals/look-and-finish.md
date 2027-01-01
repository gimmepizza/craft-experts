---
id: LIV-LOK
title: Look and finish
skillset: live-visuals
summary: Getting real-time graphics past the demo look with material, restraint, variation and final polish.
open_when: ["generative visuals look like a tutorial", "feedback loops turn grey or blow out", "choosing a visual direction for a live piece"]
related: [response-and-interaction.md, ../colour-grading/README.md, ../motion-design-and-vfx/3d-and-procedural-motion.md]
---

# Look and finish

Real-time tools make movement easy and identity hard. Most of the work is choosing.

## Tier 1 · Master principles

### LIV-LOK-01 · Show it the frames you love
**Rule:** Pick reference frames by eye and work from those, not from averages of a style.
**Why:** Trujillo Ramirez found that measuring 1,871 frames gave effects that were accurate and wrong. Hand-picked screenshots fixed it.
**Apply:** Collect five frames. Say what each has in common before building.
**Source:** Mauricio Trujillo Ramirez, *Yousuke* write-up (2026), [link](https://github.com/ConejoCapital/Yousuke) · verified

### LIV-LOK-02 · Go past the tutorial
**Rule:** Take a known technique a step further, or fuse it with another.
**Why:** Tschepe advises against stopping at a copied result.
**Apply:** Name the one thing your version has that the original lacks.
**Source:** Bileam Tschepe (elekktronaut), Derivative interview, [link](https://derivative.ca/community-post/bileam-tschepe-teaching-and-learning-touchdesigner/65419) · verified

### LIV-LOK-03 · Treat data and systems as material
**Rule:** Push and pull the system toward an idea, rather than displaying it.
**Why:** Dawes uses data as a starting form, not as something to visualise.
**Apply:** Hide the explanation. Does it still hold interest?
**Source:** Brendan Dawes, Derivative interview, [link](https://derivative.ca/community-post/becoming-something-else-brendan-dawes-play-systems-and-touchdesigner/74585) · verified

## Tier 2 · Advanced technique

### LIV-LOK-04 · Make good accidents repeatable
**Rule:** Use fixed seeds, and save settings as presets while exploring.
**Why:** Dawes seeds each piece so any result can be regenerated exactly.
**Apply:** If you cannot return to yesterday's look in a minute, fix that first.
**Source:** Brendan Dawes, Derivative interview, [link](https://derivative.ca/community-post/becoming-something-else-brendan-dawes-play-systems-and-touchdesigner/74585) · verified

### LIV-LOK-05 · Limit the palette and the parts
**Rule:** Use fixed colours and simple building blocks as constraints.
**Why:** Dawes lets seeds, set palettes and simple forms shape each result.
**Apply:** Remove one hue and one effect. Keep them out if nobody misses them.
**Source:** Brendan Dawes, Derivative interview, [link](https://derivative.ca/community-post/becoming-something-else-brendan-dawes-play-systems-and-touchdesigner/74585) · verified

### LIV-LOK-06 · Ask for light, not glow
**Rule:** Name the light, shadow, palette and saturation limits you want.
**Why:** Ishii's first AI-built version was evenly bright with no shadows. Direction about shadow depth and restrained colour turned it round.
**Apply:** Describe where the darkest part of the frame is.
**Source:** イシイキヨコ (toricosha), note.com (2026), [link](https://note.com/toricosha/n/nf63b88356bdf) · verified

### LIV-LOK-07 · Keep feedback in floating point
**Rule:** Use 16 or 32-bit float for trails and simulations, with matching resolution through the loop.
**Why:** Derivative's own skills warn that 8-bit clamps values and that mismatched loops corrupt quietly.
**Apply:** Let a trail fade fully. Any grey residue means precision is too low.
**Source:** Derivative, TDMCP documentation and skills, [link](https://github.com/TouchDesigner/TDMCP) · verified; satoruhiga, touchdesigner-skill operator notes, [link](https://github.com/satoruhiga/touchdesigner-skill) · community

## Tier 3 · Fundamentals experts still slip on

### LIV-LOK-08 · Correct for the shape of the screen
**Rule:** Account for aspect ratio in every shader.
**Why:** Coordinates run 0 to 1 on both sides, so circles become ovals.
**Apply:** Draw a circle first.
**Source:** Roberto Cabezas H, audiovisual-production-skills, [link](https://github.com/rheadsh/audiovisual-production-skills) · community

### LIV-LOK-09 · Keep enjoying the simple thing
**Rule:** Get one basic technique right before stacking effects.
**Why:** Tschepe says a well-made simple network still excites him.
**Apply:** Mute every effect but one. Is it worth watching?
**Source:** Bileam Tschepe (elekktronaut), Derivative interview, [link](https://derivative.ca/community-post/bileam-tschepe-teaching-and-learning-touchdesigner/65419) · verified

## Self-check before you ship

- [ ] Could you recognise this among ten noise-and-feedback demos?
- [ ] Is there a real dark and a real light?
- [ ] Can you return to a saved look exactly?
- [ ] Do trails fade cleanly?
- [ ] Was it judged at the size and distance people will see it?

## See also

- [response-and-interaction.md](response-and-interaction.md)
- [colour-grading](../colour-grading/README.md)
- [3d-and-procedural-motion.md](../motion-design-and-vfx/3d-and-procedural-motion.md)
