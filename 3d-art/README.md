---
id: 3DA
title: 3D art
skillset: 3d-art
summary: Hub for CG art craft in film, animation, games and stills, from form, sculpting and topology through texturing, lookdev, lighting and colour to environments, characters, procedural and real-time work and presentation, drawn from 100 artists and teachers.
open_when: ["modelling, sculpting or retopologising any asset", "texturing, shading or lookdev", "lighting or rendering a CG shot or still", "building a game or film environment or character", "choosing a stylised or photoreal look", "building procedural or Unreal content", "preparing a portfolio piece or giving critique"]
related: [../animation/README.md, ../motion-design-and-vfx/README.md, ../visual-art/README.md, ../craft-and-making/README.md, ../cinematography/README.md, ../colour-grading/README.md, ../production-design/README.md]
---

# 3D art

Craft guidance for CG artists working at a professional level: what Pixar, Imageworks and Fortiche lighters, Naughty Dog and Blizzard artists, sculpting teachers and technical artists say decides whether a 3D piece reads, holds up and ships. Beginner tool use is skipped unless experts still get it wrong.

## Scope

**Here:** hard-surface and organic modelling, digital sculpting and anatomy, topology for deformation, UVs, baking and texturing, materials and lookdev, CG lighting, rendering and colour management, environment art, character art, stylised versus photoreal looks, procedural work (Houdini, Geometry Nodes) and real-time (Unreal), presenting and critiquing a 3D piece.

**Not here:**
- Animating in 3D, rigging for performance: [../animation/README.md](../animation/README.md)
- 3D motion graphics, compositing and VFX integration: [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md)
- Drawing, painting, colour and composition fundamentals: [../visual-art/README.md](../visual-art/README.md)
- Physical sculpture and making: [../craft-and-making/README.md](../craft-and-making/README.md)
- Live-action lighting and grading: [../cinematography/README.md](../cinematography/README.md), [../colour-grading/README.md](../colour-grading/README.md)

## The rules that matter most

1. **Get the primary and secondary shapes right before any detail; most of the read lives there.** [3DA-FRM-01](form-and-shape.md#3da-frm-01--spend-most-of-the-effort-on-primary-and-secondary-shapes)
2. **Make the silhouette unique in its cast and readable in motion.** [3DA-FRM-03](form-and-shape.md#3da-frm-03--make-the-silhouette-unique-in-its-cast-and-readable-in-motion)
3. **Design hard surfaces from how the real thing is built and works.** [3DA-HSM-01](hard-surface.md#3da-hsm-01--start-from-how-a-real-thing-is-built-and-operates)
4. **Sculpt construction and proportion before muscles and skin.** [3DA-SCU-01](sculpting-and-anatomy.md#3da-scu-01--construction-and-proportion-before-muscles)
5. **Make edge loops follow muscle and motion, then pose to the extremes before committing.** [3DA-TOP-01](topology-and-deformation.md#3da-top-01--make-the-loops-mimic-the-muscles-and-the-motion), [3DA-TOP-03](topology-and-deformation.md#3da-top-03--pose-it-to-the-extremes-before-you-commit)
6. **Texture the object's history, and judge it in context at viewing distance.** [3DA-TEX-01](uvs-and-texturing.md#3da-tex-01--decide-what-the-object-has-been-through-then-texture-that-history), [3DA-TEX-05](uvs-and-texturing.md#3da-tex-05--judge-textures-in-context-and-at-viewing-distance)
7. **Fix it in the material, not in every shot, and validate under several calibrated lights.** [3DA-MAT-01](materials-and-lookdev.md#3da-mat-01--fix-it-in-the-material-not-in-every-shot), [3DA-MAT-02](materials-and-lookdev.md#3da-mat-02--validate-under-several-calibrated-lights-then-in-the-shot)
8. **Light to tell the story and lead the eye fast.** [3DA-LGT-01](lighting.md#3da-lgt-01--light-to-tell-the-story-and-lead-the-eye-fast)
9. **Use physics as a tether and bend it on purpose; aim for believable, not accurate.** [3DA-LGT-02](lighting.md#3da-lgt-02--use-physics-as-a-tether-and-bend-it-on-purpose), [3DA-STY-01](stylised-and-photoreal.md#3da-sty-01--aim-for-believable-not-accurate)
10. **Decide colour management before anything else, and never light through a plain sRGB curve.** [3DA-RND-01](rendering-and-colour.md#3da-rnd-01--decide-colour-management-before-anything-else), [3DA-RND-02](rendering-and-colour.md#3da-rnd-02--never-light-through-a-plain-srgb-curve)
11. **In environments, set composition and camera before polish, and leave negative space.** [3DA-ENV-01](environment-art.md#3da-env-01--composition-and-camera-before-polish), [3DA-ENV-02](environment-art.md#3da-env-02--leave-negative-space-and-clump-the-detail)
12. **To stylise, break the renderer completely rather than nudging a photoreal one.** [3DA-STY-02](stylised-and-photoreal.md#3da-sty-02--to-stylise-break-the-renderer-completely)
13. **Let art direction and the procedural system shape each other, and always leave a manual override.** [3DA-PRO-02](procedural-and-real-time.md#3da-pro-02--let-art-direction-and-the-system-shape-each-other), [3DA-PRO-03](procedural-and-real-time.md#3da-pro-03--always-leave-a-manual-override)
14. **Finish often, and show the construction, not only the beauty shot.** [3DA-PRE-01](presentation-and-critique.md#3da-pre-01--make-and-finish-something-often), [3DA-PRE-03](presentation-and-critique.md#3da-pre-03--show-the-construction-not-only-the-beauty)

## Avenues

| File | Code | Tips | Open when |
|---|---|---|---|
| [form-and-shape.md](form-and-shape.md) | FRM | 15 | A model is busy but weak, doesn't read, or needs shape language |
| [hard-surface.md](hard-surface.md) | HSM | 17 | Designing mechs, vehicles, weapons or props; subd, boolean or mid-poly choices |
| [sculpting-and-anatomy.md](sculpting-and-anatomy.md) | SCU | 16 | Sculpting a figure, head or creature; deciding when to add detail |
| [topology-and-deformation.md](topology-and-deformation.md) | TOP | 17 | Retopology, face loops, poly budgets, pinching in poses |
| [uvs-and-texturing.md](uvs-and-texturing.md) | TEX | 19 | Unwrapping, baking, texel density, wear and surface storytelling |
| [materials-and-lookdev.md](materials-and-lookdev.md) | MAT | 16 | Lookdev turntables, PBR values, plastic or CG-looking materials |
| [lighting.md](lighting.md) | LGT | 21 | Lighting a shot, sequence or still; flat or overlit renders; dead eyes |
| [rendering-and-colour.md](rendering-and-colour.md) | RND | 18 | View transforms (Filmic, AgX, ACES), noise, denoising, HDRIs |
| [environment-art.md](environment-art.md) | ENV | 18 | Busy or directionless environments, modular kits, set dressing |
| [character-art.md](character-art.md) | CHR | 15 | Game or film characters, likeness, eyes, hair, costume |
| [stylised-and-photoreal.md](stylised-and-photoreal.md) | STY | 16 | Defining a look; NPR, toon or painterly; lifeless photoreal |
| [procedural-and-real-time.md](procedural-and-real-time.md) | PRO | 16 | Houdini or Geometry Nodes generators, Unreal, Nanite and Lumen, budgets |
| [presentation-and-critique.md](presentation-and-critique.md) | PRE | 17 | Portfolio images, turntables, breakdowns, dailies notes, practice |

221 tips in all. There are 13 avenues, one more than the usual ceiling, because form and shape, topology, and stylisation each drew enough distinct expert advice that merging them would have buried it.

## How to use this skillset

- Open only the avenues the job needs. Tip IDs (`3DA-XXX-nn`) are stable; grep for them across files.
- Start from FRM for any "it doesn't read" problem, whatever the asset; most later fixes in TEX, MAT and LGT fail on a weak form.
- Where experts disagree, the tip keeps both views and says when each applies: light linking for rims ([3DA-LGT-10](lighting.md)), AO in albedo ([3DA-MAT-14](materials-and-lookdev.md)), live versus applied booleans ([3DA-HSM-07](hard-surface.md)), hand-sculpted skin versus scan reprojection ([3DA-SCU-10](sculpting-and-anatomy.md)), turntables versus interactive viewers ([3DA-PRE-09](presentation-and-critique.md)), AgX saturation ([3DA-RND-07](rendering-and-colour.md)).
- For a review pass, run the "Self-check before you ship" list at the end of each relevant avenue.
- Source labels: **verified** (primary interview, talk, book chapter or documentation read), **secondary** (trade press, talk summaries, search-reported), **community** (forums, wikis, practitioner breakdowns).

## People and sources

- [people.md](people.md): about 100 lighters, lookdev artists, sculptors, modellers, environment and character artists and teachers, with the avenues that cite them.
- [sources/README.md](sources/README.md): all 143 sources with confidence labels, split into film and Blender, and games, sculpting and modelling.

## Known gaps

- No primary interview could be read for Ian Hubert, Zack Petroc, Ryan Kingslien, Kris Costa or Rafael Grassetti; their tips rest on summaries and relays.
- Tor Frick's own modelling method is thin; most of it comes via features rather than his words.
- Jeremy Birn's book was seen only as a sample in search results, and GDC, CEDEC and Valve PDFs (*Team Fortress 2* shading) could not be read.
- Weta and ILM lookdev is covered mainly through relays in Brejon's *CG Cinematography* and one Image Engine lighter, not studio interviews.
- Polycount, Blender Studio and ArtStation pages were partly blocked; Reddit and Stack Exchange were not used.
- Ton Roosendaal appears only on production-driven development, not on craft.
