---
id: MOT-3DP
title: 3D and procedural motion
skillset: motion-design-and-vfx
summary: Using 3D, simulation, noise and shaping functions in motion design so procedural and CG motion has intent, physical logic and a designed look.
open_when: ["procedural or noise-driven animation looks random", "mechanical or physical objects in motion", "deciding 3D vs 2.5D vs 2D", "stylising CG for motion design", "building loops or generative pieces"]
related: [motion-principles.md, compositing-and-integration.md, vfx-for-story.md, workflow-and-templates.md, ../3d-art/README.md]
---

# 3D and procedural motion

Procedure is cheap; intent is not. Great procedural and 3D motion design starts from a design goal, gives systems internal logic the eye can believe, shapes raw signals into motion with character, and uses CG as a means, often finished by hand or projected onto simpler forms. Modelling, texturing and render craft live in [../3d-art/README.md](../3d-art/README.md).

## Tier 1 · Master principles

### MOT-3DP-01 · Noise is a tool, not a style
**Rule:** Decide what a procedural signal should express before wiring noise or random values into a property.
**Why:** Daniel Shiffman cautions against using Perlin noise for every design decision: noise values are just numbers that can drive anything, and motion without intent looks like a screensaver.
**Apply:** Write the intent ("breathing", "nervous", "drifting crowd") and choose the signal, speed and range to match it.
**Source:** Daniel Shiffman, *The Nature of Code*, Randomness, [link](https://natureofcode.com/random/) · verified

### MOT-3DP-02 · Smooth noise for organic motion; uniform random reads as jitter
**Rule:** Drive organic drift with coherent noise sampled in small steps over time, not with fresh random values each frame.
**Why:** Uniform randomness jumps between unrelated values; natural systems change gradually, so neighbouring noise values sit close together. Larger time steps skip through the noise and look choppy.
**Apply:** In expressions, use low-frequency wiggle or noise with small time increments; raise frequency only for intended nervousness.
**Source:** Daniel Shiffman, [link](https://natureofcode.com/random/) · verified

### MOT-3DP-03 · Shape raw signals with functions before using them
**Rule:** Remap time and noise through shaping functions (impulses for hits, pulses for bumps, gain for contrast, smooth steps for settles) to give procedural motion character.
**Why:** Inigo Quilez collects such functions because procedural work is mostly about modifying signals until they behave as needed; a raw sine or noise rarely has the right envelope.
**Apply:** Use a fast-rise, slow-decay impulse for audio-reactive hits instead of a linear ramp; use gain to make a cycle linger at its extremes.
**Source:** Inigo Quilez, "Useful little functions", [link](https://iquilezles.org/articles/functions/) · verified
**See also:** MOT-PRN-17

### MOT-3DP-04 · Mechanisms need internal logic
**Rule:** If parts turn, slide or unfold, make them plausibly drive each other; the eye checks cause and effect.
**Why:** Game of Thrones' map cogs follow internal logic, inspired by Leonardo's machines, and the world was made to feel like a physical object of wood, metal and leather.
**Apply:** Rig gear ratios and linkages with expressions so one driver moves all; avoid decorative parts spinning on their own.
**Source:** Angus Wall, Rob Feng, Kirk Shintani (Elastic), Art of the Title, [link](https://www.artofthetitle.com/title/game-of-thrones/) · verified

### MOT-3DP-05 · Use 3D as a means, finish in another medium
**Rule:** Consider using CG for timing, reference or base motion and finishing by hand, in stop-motion or in 2D.
**Why:** Buck animated a spot fully in 3D for exact timing, then laser-cut and stop-motioned real pieces against that previs; on Good Books they used 3D and hair dynamics as reference and bases for drawn lines.
**Apply:** Ask what the 3D is for: if only timing and perspective, render grey and draw or shoot over it.
**Source:** Buck via Motion Array, [link](https://motionarray.com/learn/motion-design/industry-spotlight-buck/) · secondary; Buck, Motionographer, 2012, [link](https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/) · verified

### MOT-3DP-06 · Break the CG look on purpose
**Rule:** For designed rather than photoreal work, mix CG hero elements with illustrated textures, drawn-over frames and paint.
**Why:** Buck's beetle-and-goat scene used CG elements with illustrated textures, drawn over and finished with paint texture in comp.
**Source:** Buck, [link](https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/) · verified

### MOT-3DP-07 · Be fluent in design and technology
**Rule:** Keep both muscles strong: procedural tools reward people who can art-direct and build the system.
**Why:** Entagma's founders argue designers should be fluent in design and technology; procedural setups built without a design eye produce technically clever, visually generic work.
**Source:** Entagma (Manuel Casasola Merkle, Moritz), About, [link](https://entagma.com/about/) · verified

## Tier 2 · Advanced technique

### MOT-3DP-08 · Gaussian distributions for natural variation
**Rule:** When scattering sizes, delays or colours, use a normal distribution around a mean rather than a uniform range.
**Why:** Real populations cluster near an average with rare outliers; uniform ranges look evenly fake.
**Apply:** Set mean and standard deviation per attribute; allow a few outliers for life.
**Source:** Daniel Shiffman, [link](https://natureofcode.com/random/) · verified

### MOT-3DP-09 · Octaves set detail: fewer for drift, more for shimmer
**Rule:** Control noise detail (octaves) to match the scale of motion: low for big slow movement, higher for fine surface activity.
**Source:** Daniel Shiffman on noiseDetail, [link](https://natureofcode.com/random/) · verified

### MOT-3DP-10 · Sine pulses for breathing loops
**Rule:** Use sine-based pulses to give loops a natural, breathing flow, then shape them.
**Source:** Sander van Dijk, per Advanced Motion Methods coverage, [link](https://www.behance.net/gallery/93185211/Advanced-Motion-Methods) · community

### MOT-3DP-11 · Ratio-based timing systems
**Rule:** Consider deriving timing and layout intervals from ratios (golden ratio, root two) to give complex pieces an underlying order.
**Why:** Van Dijk's students report learning to time visual and audio elements with mathematical ratios.
**Source:** Deanna Reilly on Advanced Motion Methods, [link](https://www.behance.net/gallery/93185211/Advanced-Motion-Methods) · community

### MOT-3DP-12 · 2.5D projection before full 3D
**Rule:** When the camera moves slowly, project photos or paintings onto rough geometry instead of modelling everything.
**Why:** Clair built True Detective's scenes from low-poly geometry with projected images and painted details and slow virtual cameras.
**Source:** Patrick Clair, [link](https://www.artofthetitle.com/title/true-detective/) · verified
**See also:** MOT-CMP-16

### MOT-3DP-13 · Rebuild real objects from reference and sync to real performance
**Rule:** Model hero objects from photo and video reference, and drive their animation from recordings of the real thing.
**Why:** On Westworld, Clair's team recreated the player piano in 3D from reference and matched the keys to video of the composer's team playing.
**Source:** Patrick Clair, Westworld, [link](https://www.artofthetitle.com/title/westworld/) · verified

### MOT-3DP-14 · Give the scene one motivated light logic
**Rule:** Light CG motion pieces from a source that exists in the world of the piece.
**Why:** Game of Thrones placed its world inside a sphere lit by a central sun, so every shot shares one believable light.
**Source:** Game of Thrones, [link](https://www.artofthetitle.com/title/game-of-thrones/) · verified
**See also:** ../3d-art/README.md

### MOT-3DP-15 · Fine detail sells scale and materiality
**Rule:** Add small physical cues (dust motes, wear, tiny secondary motion) to make CG feel like a real object at a real scale.
**Source:** Game of Thrones, [link](https://www.artofthetitle.com/title/game-of-thrones/) · verified

### MOT-3DP-16 · Simulate what carries story; fake the rest
**Rule:** Put simulation effort where it pays visually or narratively; skip it where audiences won't feel the difference.
**Why:** Godzilla Minus One skipped muscle simulation and performance capture but its strong water simulations earned expanded ocean sequences.
**Source:** Godzilla Minus One, Wikipedia, [link](https://en.wikipedia.org/wiki/Godzilla_Minus_One) · secondary

### MOT-3DP-17 · Pick the tool per stage
**Rule:** Build the pipeline from the best tool at each stage (sculpt, model, layout, render, comp) rather than one package for everything.
**Why:** Westworld moved through ZBrush, Maya, Cinema 4D, After Effects and GPU rendering in Octane; Godzilla Minus One used Houdini, Maya, Nuke, ZBrush and Redshift.
**Source:** Westworld, [link](https://www.artofthetitle.com/title/westworld/) · verified; Godzilla Minus One, Wikipedia, [link](https://en.wikipedia.org/wiki/Godzilla_Minus_One) · secondary

## Tier 3 · Fundamentals experts still slip on

### MOT-3DP-18 · Iterate fast: render cheap until the motion is right
**Rule:** Approve motion in fast renders or viewport playblasts; only then spend on final quality.
**Why:** GPU render farms let Westworld's team iterate; heavy renders on unapproved motion waste the schedule.
**Source:** Westworld (Octane on GPU farms), [link](https://www.artofthetitle.com/title/westworld/) · verified

### MOT-3DP-19 · Light CG with captured light when it must sit in footage
**Rule:** Use HDR image-based lighting from the set for any CG that has to integrate with plates.
**Source:** Paul Debevec, [link](https://www.pauldebevec.com/Research/IBL/) · verified
**See also:** MOT-CMP-03

### MOT-3DP-20 · Practise in small, finished daily pieces
**Rule:** Build 3D range through frequent, finished small pieces, focusing on one tool or skill per period.
**Why:** Beeple's Everydays, begun in 2007, focused on a different skill or tool in different years (Illustrator in 2012, Cinema 4D in 2015); his free VJ loops were downloaded millions of times.
**Source:** Beeple, Wikipedia, [link](https://en.wikipedia.org/wiki/Beeple) · secondary

## Self-check before you ship
- [ ] Can you state what each procedural signal expresses?
- [ ] Is organic motion smooth noise, not per-frame random?
- [ ] Are raw signals shaped (impulse, pulse, gain) to have character?
- [ ] Do mechanisms drive each other plausibly?
- [ ] Is the 3D doing only what 3D must, with 2.5D or 2D elsewhere?
- [ ] Is there one motivated light logic?
- [ ] Was motion approved before expensive renders?

## See also
- [motion-principles.md](motion-principles.md), [compositing-and-integration.md](compositing-and-integration.md), [workflow-and-templates.md](workflow-and-templates.md)
- Modelling, lookdev, lighting, rendering: [../3d-art/README.md](../3d-art/README.md); generative still art: [../visual-art/README.md](../visual-art/README.md)
