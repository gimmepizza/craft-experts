---
id: COL
title: Colour grading
skillset: colour-grading
summary: Hub for colour correction and grading in post, from look development and tonality to skin, palettes, matching, pipelines, film emulation, HDR/SDR, web delivery and working with filmmakers.
open_when: ["grading or reviewing a grade", "building a look or show LUT", "setting up colour management", "delivering HDR, SDR or web masters", "giving or decoding colour notes"]
related: [../cinematography/README.md, ../editing/README.md, ../visual-art/README.md, ../short-form-video/README.md, ../motion-design-and-vfx/README.md]
---

# Colour grading
What working colourists and colour scientists teach about grading better: building a look as a system, shaping tone, protecting faces, organising colour, matching, keeping pipelines sane, emulating film, delivering to every screen, and working with the people whose images they are. Written for an AI helping an expert, so it skips basics unless experts still get them wrong.

**In scope:** correction and grading in post, look development, contrast, skin, palettes, matching, grade structure and colour management, LUTs, film emulation and texture, HDR/SDR and web delivery, collaboration and review.
**Not here:** lighting and colour decisions on set ([../cinematography/README.md](../cinematography/README.md)), colour theory in painting ([../visual-art/README.md](../visual-art/README.md)), cutting ([../editing/README.md](../editing/README.md)).

## Top rules
1. **Build the look as one global system before you touch shots.** Balance underneath it, and judge it across the whole film. [COL-LOOK-01](look-development.md)
2. **Be an author, not a shopper.** Know what every part of the look (tone, colour, rolloff, grain, halation) does. [COL-LOOK-02](look-development.md)
3. **Set the look in prep, with the DP, and put it on set.** The DI should refine it, not rescue it. [COL-LOOK-03](look-development.md)
4. **Grade scene-referred in a wide space and convert to display last.** [COL-PIP-01](grade-structure-and-colour-management.md)
5. **Exposure before contrast, judged on the key side of the face.** [COL-TON-01](contrast-and-tonality.md)
6. **Contrast is a shape.** Build it with toe and shoulder, and roll off highlights instead of pulling gain. [COL-TON-02](contrast-and-tonality.md), [COL-TON-04](contrast-and-tonality.md)
7. **Set skin with the balance and grade the world around it.** Skin keys come last. [COL-SKN-01](skin-tones.md)
8. **Separation before saturation, and saturation that adds density, not glow.** [COL-PAL-01](colour-harmony-and-palettes.md), [COL-PAL-05](colour-harmony-and-palettes.md)
9. **Match contextually: exposure and contrast first, colour last.** [COL-MAT-02](matching-and-continuity.md), [COL-MAT-03](matching-and-continuity.md)
10. **One fixed, simple node tree on every shot, and every transform at the right level.** [COL-PIP-02](grade-structure-and-colour-management.md), [COL-PIP-03](grade-structure-and-colour-management.md)
11. **Film emulation is a model, not a filter.** Emulate the negative before the print, and keep grain felt, not seen. [COL-FLM-02](film-emulation-and-texture.md), [COL-FLM-08](film-emulation-and-texture.md)
12. **Grade the widest master first and derive the rest. Extra HDR range is an option, not an obligation.** [COL-DEL-01](hdr-sdr-and-delivery.md), [COL-DEL-02](hdr-sdr-and-delivery.md)
13. **Grade to a standard, make deliberate web versions, and design gradients for the codec.** [COL-SOC-01](phones-and-social.md), [COL-SOC-04](phones-and-social.md)
14. **Translate feelings, not instructions.** Decode every note into intent before moving a control. [COL-CLB-02](collaboration-and-review.md), [COL-CLB-06](collaboration-and-review.md)
15. **Serve the story. Most grades should go unnoticed, and when unsure, do less.** [COL-TST-01](taste-and-restraint.md), [COL-TST-05](taste-and-restraint.md)

## Avenues
| File | Code | Covers | Open when |
|---|---|---|---|
| [look-development.md](look-development.md) | COL-LOOK | Look as a system, show LUTs, colour bible, separating worlds | starting a project; a look fails across shots |
| [contrast-and-tonality.md](contrast-and-tonality.md) | COL-TON | Exposure, curve shape, rolloff, blacks, local contrast | flat, harsh or "video" images; crushed or clipped notes |
| [skin-tones.md](skin-tones.md) | COL-SKN | Skin via balance, broad tools, eyes, off-line skin | faces look wrong; tempted to key skin |
| [colour-harmony-and-palettes.md](colour-harmony-and-palettes.md) | COL-PAL | Separation, simplified palettes, tinted blacks, hero colours, arcs | dull or garish colour; designing a palette |
| [matching-and-continuity.md](matching-and-continuity.md) | COL-MAT | Hero shots, mixed formats, long takes, episodic, VFX | shots don't cut together |
| [grade-structure-and-colour-management.md](grade-structure-and-colour-management.md) | COL-PIP | Scene-referred work, node trees, RCM/CST/ACES, LUTs vs transforms | project setup; controls misbehave |
| [film-emulation-and-texture.md](film-emulation-and-texture.md) | COL-FLM | Negative and print emulation, grain, halation, weave, texture | "make it look like film"; digital looks plastic |
| [hdr-sdr-and-delivery.md](hdr-sdr-and-delivery.md) | COL-DEL | HDR-first mastering, restraint, metadata, QC, remasters | HDR/SDR or multi-format delivery |
| [phones-and-social.md](phones-and-social.md) | COL-SOC | Web gamma, Mac/player quirks, compression, device review | YouTube, Vimeo, social; "looks washed out on my Mac" |
| [collaboration-and-review.md](collaboration-and-review.md) | COL-CLB | Early involvement, vocabulary, notes, rounds, sessions | prepping with filmmakers; vague or conflicting notes |
| [taste-and-restraint.md](taste-and-restraint.md) | COL-TST | Eye, reference study, simplicity, knowing when to stop | grade feels overcooked; building taste |

## Where experts disagree (kept inside the tips)
- Exposure and contrast inside a reusable look: COL-LOOK-04.
- Print LUT at full strength versus low-opacity flavour: COL-FLM-06.
- Grain set globally versus per shot: COL-FLM-09, COL-MAT-13.
- Web gamma 2.4 versus 2.2 versus Rec.709-A with a lift: COL-SOC-02.
- Uploading 4K versus HD to YouTube: COL-SOC-09.
- Whether film resolves less than digital: COL-FLM-13.
- Perceptual colour models (OKLAB and LAB) as truth: COL-PAL-13.

## People and sources
- [people.md](people.md): about 75 colourists, colour scientists, DPs, teachers and forum practitioners drawn on.
- [sources.md](sources.md): all 103 sources, labelled verified, secondary or community.

## Sibling skillsets
[../cinematography/README.md](../cinematography/README.md) · [../editing/README.md](../editing/README.md) · [../visual-art/README.md](../visual-art/README.md) · [../short-form-video/README.md](../short-form-video/README.md) · [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md) · [../directing-and-storytelling/README.md](../directing-and-storytelling/README.md)
