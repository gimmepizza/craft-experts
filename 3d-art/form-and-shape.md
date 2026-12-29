---
id: 3DA-FRM
title: Form, silhouette and shape design in 3D
skillset: 3d-art
summary: How great 3D artists design the read of a model (primary and secondary shapes, silhouette, shape language, value structure, rest areas) before any surface detail.
open_when: ["a model looks busy but weak", "a character or prop doesn't read at a glance", "choosing shape language for a design", "deciding where detail goes", "blockout review"]
related: [hard-surface.md, sculpting-and-anatomy.md, character-art.md, environment-art.md, stylised-and-photoreal.md, ../visual-art/shape-and-character-design.md, ../visual-art/composition.md]
---

# Form, silhouette and shape design in 3D

Every discipline in 3D, from mech design to portrait sculpting, agrees on one order: big shapes, then medium, then small. Great work reads in a fraction of a second from its primary forms and value structure; good work only reads once you lean in and inspect the detail.

## Tier 1 · Master principles

### 3DA-FRM-01 · Spend most of the effort on primary and secondary shapes
**Rule:** Make the major forms read before adding surface detail, and budget most of your time there.
**Why:** Michael Skyers (Warframe) says first impressions depend on strong primary and secondary shapes, and spends roughly 70-80% of effort making the major forms pop. Bulgarov's most common critique is artists who obsess over surface detail while shapes don't flow. Vaccaro (Naughty Dog) adds that weak main shapes stay weak however much detail you add.
**Apply:** At blockout review, hide or turn off all tertiary detail. If the model is not already appealing as a set of plain volumes, keep working there.
**Source:** Michael Skyers, 80 Level (2026), [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified; Vitaly Bulgarov, CG Channel (2013), [link](https://www.cgchannel.com/2013/09/10-questions-for-ace-mech-creator-vitaly-bulgarov/) · secondary; Anthony Vaccaro, 80 Level (2016), [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified
**See also:** 3DA-HSM-02, 3DA-SCU-01

### 3DA-FRM-02 · Let theme choose the shape language, then push it everywhere
**Rule:** Decide what the subject is about, pick the shapes that say it, and carry them through the whole design, props included.
**Why:** On *Up*, art director Ricky Nierva's "simplexity" made stubborn Carl a box and hopeful Russell and Ellie round, and the motifs carried into furniture, balloons and buttons. Skyers gives playful themes rounder, frillier forms and sinister ones harder, spikier shapes. Arnold Tsang wants everything in a design to say something about the hero.
**Apply:** Write the theme in two words, then list three shapes that express it. Check that the costume, props and set echo them.
**Source:** Pete Docter and Ricky Nierva on *Up*, AWN, [link](https://www.awn.com/animationworld/going-simplexity) and TIME (2009), [link](https://content.time.com/time/quotes/0,26174,1896685,00.html) · secondary; Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified; Arnold Tsang, Kotaku, [link](https://kotaku.com/without-torbjorn-overwatch-wouldnt-be-overwatch-1792919785) · secondary
**See also:** ../visual-art/shape-and-character-design.md

### 3DA-FRM-03 · Make the silhouette unique in its cast and readable in motion
**Rule:** Test each silhouette against every other character or asset it will appear with, at the speed and distance it will be seen.
**Why:** Overwatch's Bill Petras says heroes had to be immediately identifiable mid-battle, so designers checked whether a silhouette resembled an existing hero. Skyers notes players see characters while running and jumping, and a modern silhouette must tell an individual story, not just "hero". On *Cursed*, with flat shading, the silhouette had to carry the emotion.
**Apply:** Render all cast silhouettes in flat black side by side and at thumbnail size. If two can be confused, change a primary shape, not a texture.
**Source:** Bill Petras and Arnold Tsang, Cook & Becker, [link](https://www.cookandbecker.com/en/article/378/designing-overwatch.html) · verified; Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified; Marion Boitelle, RenderMan *Cursed*, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified

### 3DA-FRM-04 · Vary scale and leave rest areas
**Rule:** Build every form from a mix of big, medium and small shapes, and keep large quiet areas so the dense ones read.
**Why:** Uniform detail is noise. Hard-surface teachers suggest about 70% rest to 30% concentrated detail, and the *Lost and Found* artist deliberately built areas of rest beside dense clusters. Jihoon Kim (343 Industries) limits the number of shape types so the scene stays readable.
**Apply:** Squint at a render. If detail is evenly spread, group it into a few clusters near the focal area and simplify everything else.
**Source:** Blender Bros, *Hard Surface Visual Design Principles*, [link](https://s3.amazonaws.com/kajabi-storefronts-production/file-uploads/sites/173317/themes/2153141327/downloads/07cb0c-c647-f26f-4d53-c61b3dfaf4ba_Design_Principles_PDF.pdf) · community; *Lost and Found* breakdown, BlenderNation (2019), [link](https://www.blendernation.com/2019/01/14/behind-the-scenes-lost-and-found/) · community; Jihoon Kim, 80 Level, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified
**See also:** 3DA-HSM-03, 3DA-ENV-02

### 3DA-FRM-05 · Model the value structure, don't paint it on later
**Rule:** Decide where the darks and lights fall while modelling, using recesses and projections, before texture or lighting.
**Why:** Jihoon Kim says value should be set in the modelling pass, not by the texture: push faces in for shadow, pull forms out for bright, detailed areas. Kieran Goodson credits light and dark structure with about 90% of a piece's direction and form. Calahan adds that higher contrast advances and lower contrast recedes.
**Apply:** Render in flat grey clay under the intended key. If the image has no clear value pattern yet, change geometry until it does.
**Source:** Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified; Kieran Goodson, 80 Level, [link](https://80.lv/articles/001agt-004adk-3d-environment-design-symbols-breakdown) · community; Sharon Calahan, *Storytelling Through Lighting*, SIGGRAPH '96 course notes, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified
**See also:** ../visual-art/value-and-light.md

## Tier 2 · Advanced technique

### 3DA-FRM-06 · Judge form with the colour and detail switched off
**Rule:** Review shape on a neutral clay or matcap, squinted or in greyscale, and toggle to pure silhouette often.
**Why:** Gleb Alexandrov starts lighting on clay because colour and texture distract, and squints or views in black and white to see pools of value. Billy Lord (Arkane) binds a key to flip between a lit matcap and a flat silhouette to check forms from many angles.
**Apply:** Set up a hotkey or viewport preset for silhouette and one for flat grey. Use both at every milestone, from at least three camera angles.
**Source:** Gleb Alexandrov, Creative Shrimp (2014), [link](https://www.creativeshrimp.com/light-texture-tutorial-1-lighting-book.html) · verified; Billy Lord, 80 Level, [link](https://80.lv/articles/studying-character-art-silhouette-and-contrast) · community

### 3DA-FRM-07 · Put the smallest, densest detail at the focal point
**Rule:** Grade detail density toward the area you want seen first.
**Why:** The eye associates small detail with importance (Jihoon Kim), and Kim moves from big, shallow forms to small, deep ones as the eye approaches the focal point. Vaccaro warns against filling every inch with detail: clump it and leave negative space so the eye can rest.
**Apply:** Mark the focal point on a paint-over. Remove detail that sits far from it unless it serves function or scale.
**Source:** Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified; Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified

### 3DA-FRM-08 · Let shapes flow into each other
**Rule:** Run the edges of major shapes along a few continuous lines of movement rather than stacking unrelated parts.
**Why:** Bulgarov ranks clean shape flow above surface detail on complex models. Goodson used dynamic symmetry and leading lines to set everything from terrain angles to rock tilt so all of it pointed to the focal point.
**Apply:** Draw three flow lines over a screenshot. Every major part should start, end or ride along one of them.
**Source:** Bulgarov, [link](https://www.cgchannel.com/2013/09/10-questions-for-ace-mech-creator-vitaly-bulgarov/) · secondary; Goodson, [link](https://80.lv/articles/001agt-004adk-3d-environment-design-symbols-breakdown) · community

### 3DA-FRM-09 · Use detail size to set scale
**Rule:** Choose the size of the smallest details to tell the viewer how big the object is.
**Why:** Hard-surface artists save small details for last because they convey scale; bevel width likewise tells the viewer what material and size they are looking at. Wrong-sized bolts or panel lines make a tank read as a toy.
**Apply:** Place a human-scale reference (door, hand, figure) beside the model and size rivets, seams and bevels against it.
**Source:** 80 Level, *Learning Hard-surface Modeling and Rendering*, [link](https://80.lv/articles/learing-hardsurface-modeling-and-rendering) · community; 80 Level, *Tools and Tips for Hard-Surface Modeling in Blender 2.8*, [link](https://80.lv/articles/tools-and-tips-for-hard-surface-modeling-in-blender-2-8) · community
**See also:** 3DA-HSM-11

### 3DA-FRM-10 · Give the eye one unlike element
**Rule:** Create emphasis with one shape, value or colour that breaks the pattern around it.
**Why:** Calahan notes a single unlike element among many draws attention. Goodson builds focal points from something unusual against sameness; Jihoon Kim reserves circular or closed shapes for focal points because they are rare in nature.
**Apply:** If the hero shape uses the same language as its surroundings, change its shape family (round among angular, vertical among horizontal).
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified

### 3DA-FRM-11 · Block colour and material zones at the shape stage
**Rule:** Assign flat colours or material IDs during blockout to test how parts divide, and keep one material dominant.
**Why:** Blender Studio's Julien Kaspar assigns coloured materials during design blocking to see how parts fit together. Hard-surface artists use roughly a 70-30 split, with one main material covering most of the surface.
**Apply:** Use three flat colours at most on a blockout: main, secondary, accent. If the read collapses without texture, fix the zone shapes.
**Source:** Julien Kaspar, Blender Studio *Realistic Character Workflow*, [link](https://studio.blender.org/training/realistic-human-research/design-sculpting/) · secondary; 80 Level, [link](https://80.lv/articles/learing-hardsurface-modeling-and-rendering) · community

## Tier 3 · Fundamentals experts still slip on

### 3DA-FRM-12 · Don't rush the blockout
**Rule:** Stay at low resolution until proportion, silhouette and balance are right.
**Why:** Konstantin Gdalevich calls the blockout the foundation of the sculpt and says to take your time. Kaspar works at the lowest resolution possible and raises it slowly to force detail later. Julia Pishtar (Gameloft) finds clear, bold shapes first.
**Apply:** Set a rule: no subdivision level or detail brush until a blockout review passes from front, side, three-quarter and back.
**Source:** Konstantin Gdalevich, 80 Level (2019), [link](https://80.lv/articles/003qxl-004adk-character-cloth-production-tips) · community; Julien Kaspar, Blender Studio, [link](https://studio.blender.org/training/blender-fundamentals-45-lts/basic-sculpting/) · secondary; Julia Pishtar, 80 Level, [link](https://80.lv/articles/sculpting-stylized-characters-tips-from-julia-pishtar) · community

### 3DA-FRM-13 · Get proportion and scale from measurement
**Rule:** Build to measured real-world dimensions and check proportions numerically.
**Why:** Andrew Price calls scale one of the most overlooked parts of modelling: get proportions wrong and you have failed before lighting starts. Scott Eaton sees proportion errors as the root of most figure failures.
**Apply:** Check dimensions in the viewport against reference measurements. For figures, check head counts and landmark ratios before refining.
**Source:** Andrew Price, Blender Guru, [link](https://www.blenderguru.com/posts/achieving-photorealism-in-blender) · verified; Scott Eaton (2012), [link](https://scott-eaton.com/2012/zbrush-figure-sculpture) · verified

### 3DA-FRM-14 · Never fix a weak form with detail
**Rule:** When a model looks dull, change its big shapes before adding greebles, wrinkles or texture.
**Why:** Detail added to a weak form multiplies noise without fixing the read (Vaccaro, Bulgarov). Eaton warns students who jump to muscle detail forget the construction that holds the figure together.
**Apply:** Before adding any detail pass, write down which primary shape it supports. If you can't, don't add it.
**Source:** Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Eaton, [link](https://scott-eaton.com/2012/zbrush-figure-sculpture) · verified

### 3DA-FRM-15 · Check forms from the angles the camera will use
**Rule:** Evaluate shape from the actual camera height, lens and distance, not just from a flattering three-quarter.
**Why:** Brejon reminds lighters that composition and camera come before light. A form that reads from eye level can collapse from a game's high camera or a long lens.
**Apply:** Save the real gameplay or shot cameras in the file and review the blockout through them first.
**Source:** Christophe Brejon, *CG Cinematography* ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified

## Self-check before you ship

- [ ] With detail hidden, do the primary and secondary shapes alone make an appealing, readable object?
- [ ] Is the silhouette distinct from every other asset it appears with, at thumbnail size?
- [ ] Does the shape language express the theme, and do props and set echo it?
- [ ] Are there clear rest areas, with detail clustered near the focal point?
- [ ] Does a flat grey clay render already show a deliberate value pattern?
- [ ] Is there one unlike element that pulls the eye where it should go?
- [ ] Are scale cues (bevels, fasteners, seams) sized against a human reference?
- [ ] Have you reviewed it through the real camera, not just a hero angle?

## See also

- [hard-surface.md](hard-surface.md), [sculpting-and-anatomy.md](sculpting-and-anatomy.md), [character-art.md](character-art.md), [stylised-and-photoreal.md](stylised-and-photoreal.md)
- [../visual-art/shape-and-character-design.md](../visual-art/shape-and-character-design.md), [../visual-art/composition.md](../visual-art/composition.md), [../visual-art/value-and-light.md](../visual-art/value-and-light.md)
