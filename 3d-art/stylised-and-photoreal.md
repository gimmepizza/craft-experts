---
id: 3DA-STY
title: Stylised versus photoreal
skillset: 3d-art
summary: Choosing and executing a look anywhere from photoreal to fully graphic: believability over accuracy, which physical rules to keep or break, and the specific techniques behind Spider-Verse, Arcane, Guilty Gear Xrd, Overwatch and Pixar.
open_when: ["defining a project's look", "a stylised piece still looks like generic CG", "photoreal work feels lifeless", "NPR, toon or painterly rendering", "deciding frame rate, motion blur or linework for a style"]
related: [form-and-shape.md, materials-and-lookdev.md, lighting.md, rendering-and-colour.md, ../visual-art/style-and-voice.md, ../animation/README.md]
---

# Stylised versus photoreal

Photoreal and stylised are not opposites but choices about which rules of the real world to keep. Pixar keeps physics as a tether and bends it for story; Spider-Verse and Arcane broke the CG pipeline on purpose so 3D would read as hand-made. The failure in both directions is the same: defaults. Great work makes every departure from (or adherence to) reality deliberate.

## Tier 1 · Master principles

### 3DA-STY-01 · Aim for believable, not accurate
**Rule:** Judge a look by whether the audience believes and can follow the world, not by physical accuracy.
**Why:** Feinberg: Pixar is "trying to create a believable world"; physics gives a relatable anchor, but accuracy is bent wherever story needs (exaggerated underwater visibility on *Finding Nemo*). Brejon relays Rob Legato's *Lion King* point that a physically accurate sun isn't necessarily artistically right, and a light-box night sky felt more real to Jon Favreau.
**Apply:** In review, ask "do we believe it and does it serve the story?" before "is it correct?". Treat accuracy as a tool, not the goal.
**Source:** Danielle Feinberg, TED (2015), [link](https://singjupost.com/the-magic-ingredient-that-brings-pixar-movies-to-life-danielle-feinberg-transcript/) · verified; Christophe Brejon, *CG Cinematography* ch. 6-7, [link](https://chrisbrejon.com/cg-cinematography/chapter-7-lighting-techniques/) · verified
**See also:** 3DA-LGT-02

### 3DA-STY-02 · To stylise, break the renderer completely
**Rule:** If the goal is a non-photographic look, change the pipeline at the root rather than adding filters on top of a photoreal render.
**Why:** Christos Obretenov (Spider-Verse look development) says photoreal path tracers make it hard to break out "unless you completely break it". Danny Dimian (Imageworks VFX supervisor) turned "if it's not broke, don't fix it" into "if it's not broke, break it". On *Cursed*, Ashe Daniel fought PBR instincts to deconstruct the 3D for a 2D look.
**Apply:** List every photographic cue in your render (motion blur, smooth gradients, DOF, contact shadows, specular) and decide for each: keep, replace with a graphic equivalent, or remove.
**Source:** Christos Obretenov, befores & afters (2023), [link](https://beforesandafters.com/2023/07/21/stylization-a-state-of-play/) · verified; Danny Dimian, Cartoon Brew, [link](https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html) · verified; Ashe Daniel, RenderMan *Cursed*, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified

### 3DA-STY-03 · Make it look made by people
**Rule:** Hand-craft textures, effects and imperfections so the world feels authored rather than simulated.
**Why:** Arnold Tsang says Overwatch hand-crafted everything from textures to effects so the world felt made by people rather than simulated by computers, choosing painterly over the shiny perfection tools default to. Arcane's Alexis Wanneroy credits its scratchy, hand-painted textures for a look that won't age like many 3D styles.
**Apply:** Identify where tools are producing perfect gradients, clean edges and uniform noise, and replace them with authored marks.
**Source:** Arnold Tsang, Cook & Becker, [link](https://www.cookandbecker.com/en/article/378/designing-overwatch.html) · verified; Alexis Wanneroy, AWN, [link](https://www.awn.com/animationworld/unveiling-arcane-conversation-pascal-charrue-and-alexis-wanneroy) · secondary

### 3DA-STY-04 · Choose which rules bend, and keep the rest physical
**Rule:** Decide per element what stays physically based and what is stylised, and stay consistent.
**Why:** Feinberg let colour flex for mood while keeping light behaviour grounded. Obretenov suggests keeping the path tracer for light and shadow and applying illustrative treatments on top. On *Soul*, Megibben kept lights physically grounded even in a stylised world.
**Apply:** Write a style bible table: element (light transport, shadows, materials, edges, motion, camera) by treatment (physical, pushed, graphic). Enforce it in reviews.
**Source:** Feinberg, [link](https://singjupost.com/the-magic-ingredient-that-brings-pixar-movies-to-life-danielle-feinberg-transcript/) · verified; Obretenov, [link](https://beforesandafters.com/2023/07/21/stylization-a-state-of-play/) · verified; Ian Megibben, RenderMan, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified

## Tier 2 · Advanced technique

### 3DA-STY-05 · Control the normals with intention
**Rule:** Hand-edit or paint vertex normals so toon and painterly shading falls in designed shapes.
**Why:** Junya Motomura (Arc System Works) made "Control the Normals with intention" a principle of Guilty Gear Xrd, editing face normals so they looked good from any light angle. On *Cursed*, Andrea Mamessier Degrange painted tree normals to flatten trunks and leaves.
**Apply:** On a cel-shaded face, set a single light and rotate it; adjust normals until the shadow shape always matches a drawn version.
**Source:** Junya Motomura, GDC 2015, [link](https://www.gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The) and handout, [link](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) · secondary; Andrea Mamessier Degrange, RenderMan *Cursed*, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified

### 3DA-STY-06 · Store shading intent in vertex data
**Rule:** Use vertex colours and extra channels to force areas lit or shadowed and to control line weight.
**Why:** Guilty Gear Xrd relied on vertex normals, colours and UVs, often finding vertex colour better than textures, to keep some areas from ever getting light and to control outline properties. *Cursed* baked character shadows and stopped them casting onto environments so the base read as illustration.
**Apply:** Define a vertex-channel convention for the project (for example, shadow bias, outline width) and document it for every modeller.
**Source:** Motomura, [link](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf) · secondary; Ashe Daniel, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified

### 3DA-STY-07 · Match motion to the style: steps, not blur
**Rule:** For graphic looks, consider animating on twos or limited frames and replacing motion blur with drawn motion cues.
**Why:** Spider-Verse animated mostly on twos and dropped motion blur for drawn motion lines and streaked backgrounds (Dimian). Guilty Gear Xrd tried full animation and found it looked too 3D. *Cursed* ran characters at 12 fps with a 24 fps camera, which caused sliding that comp had to fix.
**Apply:** Test a shot at ones, twos and mixed, with and without blur, before locking the style. If the camera and characters run at different rates, plan for sliding.
**Source:** Dimian, [link](https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html) · verified; Motomura, [link](https://www.arcsystemworks.com/guilty-gear-xrds-art-style-the-x-factor-between-2d-and-3d-talk-from-gdc-2015-is-now-available-online/) · secondary; RenderMan *Cursed*, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified
**See also:** ../animation/README.md

### 3DA-STY-08 · Replace photographic cues with graphic equivalents
**Rule:** Translate gradients, focus and shadow into the visual language of your reference medium.
**Why:** Imageworks avoided smooth gradations in favour of halftone dots, hatched shadows varying thin to thick, and misaligned colour offsets in place of depth of field, borrowing from comic printing (Dimian).
**Apply:** For each cue listed in 3DA-STY-02, find how the reference medium (print, paint, ink) shows it and build that.
**Source:** Dimian, [link](https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html) · verified

### 3DA-STY-09 · Build linework that knows the camera
**Rule:** Treat lines as animatable elements tied to the view, not as textures glued to the surface.
**Why:** Spider-Verse face lines were 3D geometry rigged for animators; on *Across the Spider-Verse*, Imageworks built tools because lines stuck to geometry end up in the wrong place when a character turns. Michael Lasker describes a dedicated inking team.
**Apply:** Decide early which lines are surface (seams, tattoos) and which are view-dependent (contours, expression lines), and give the second kind animation controls.
**Source:** Dimian, [link](https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html) · verified; befores & afters (2024), [link](https://beforesandafters.com/2024/01/10/giving-spider-man-across-the-spider-verse-that-crucial-hand-made-quality/) · secondary; Michael Lasker, befores & afters (2023), [link](https://beforesandafters.com/2023/06/28/this-was-the-first-cg-animated-movie-ive-ever-heard-of-that-actually-had-a-dedicated-inking-team/) · secondary

### 3DA-STY-10 · Paint light and shade into the textures for painterly looks
**Rule:** For a painted look, paint highlights, shadows and brushwork into textures and backgrounds, and hand-draw effects.
**Why:** Fortiche's Arcane characters and sets are built in 3D and finished with hand-painted textures and 2D effects; reports describe painted highlights and shadows instead of relying on CG light, and director of animation Barthélémy Maunoury says backgrounds were hand-painted and FX mainly 2D.
**Apply:** Light simply, then paint the light shapes you want into textures; check they still read as the camera moves.
**Source:** Fortiche, *The Art and Making of Arcane*, [link](https://forticheprod.com/blog/the-art-and-making-of-arcane-artbook-arcane/) · secondary; Barthélémy Maunoury via 8forty, [link](https://8forty.ca/2022/01/19/arcane-3d-animation-with-hand-drawn-backgrounds/) · secondary; RedShark News, [link](https://www.redsharknews.com/why-netflixs-arcane-looks-so-good-how-fortiche-ramped-up-the-animation-pipeline) · secondary

### 3DA-STY-11 · Rebuild the image in layers in comp
**Rule:** Render minimal lighting with rich passes, then rebuild light, glow and grain in comp, layering depth like traditional animation.
**Why:** On *Cursed*, Margaux Deculty limited scene lighting and rebuilt it with AOVs, LPEs and a shadow pass; Alisson Pigerol rendered foreground, midground and background separately, and found random scatter in comp broke parallax.
**Apply:** Plan AOVs before rendering. Keep depth layers' relative motion consistent with the 3D camera.
**Source:** Margaux Deculty and Alisson Pigerol, RenderMan *Cursed*, [link](https://renderman.pixar.com/stories/crafting-the-style-of-cursed) · verified

### 3DA-STY-12 · Mix styles inside one image by story need
**Rule:** Consider giving different lights, depth zones or story beats their own treatment.
**Why:** Obretenov suggests line work in the extreme foreground, painterly backgrounds and a photoreal focus area, lights with their own styles (hatching only where they hit), and a character's shadow turning illustrative to show mood.
**Apply:** Pick one story beat where the style shifts, and design the shift as carefully as a lighting change.
**Source:** Obretenov, [link](https://beforesandafters.com/2023/07/21/stylization-a-state-of-play/) · verified

### 3DA-STY-13 · Demand art-directable controls from stylised tools
**Rule:** Insist that stylisation tools expose specific, local controls (thicken this line, soften that stroke), not just global sliders.
**Why:** Obretenov stresses that stylised tools need adjustable controls so artists can revise results; some effects must be built in-render and can't be done in comp.
**Apply:** Before adopting an NPR shader, try three typical director notes on it. If you can't address them locally, the tool isn't ready.
**Source:** Obretenov, [link](https://beforesandafters.com/2023/07/21/stylization-a-state-of-play/) · verified

## Tier 3 · Fundamentals experts still slip on

### 3DA-STY-14 · Stylisation still needs readability
**Rule:** Keep stylised characters and spaces identifiable at a glance in the real viewing conditions.
**Why:** Overwatch's style was built on immediate identifiability in battle and a distinct palette per hero (Petras); stylisation that hurts readability fails the audience whatever its charm.
**Apply:** Run the silhouette and thumbnail tests (3DA-FRM-03) on stylised work exactly as you would on realistic work.
**Source:** Bill Petras, Cook & Becker, [link](https://www.cookandbecker.com/en/article/378/designing-overwatch.html) · verified

### 3DA-STY-15 · Lock the style with a visual target before production
**Rule:** Build one fully finished target asset or shot that defines the style before scaling up.
**Why:** Overwatch used Torbjörn as its art target, the first hero modelled (Tsang). Spider-Verse ran "look of picture" tests before production (Obretenov). One finished target settles debates that style guides can't.
**Apply:** Finish one asset or shot to final, get it approved, and review every later piece side by side with it.
**Source:** Arnold Tsang, Kotaku, [link](https://kotaku.com/without-torbjorn-overwatch-wouldnt-be-overwatch-1792919785) · secondary; Obretenov, [link](https://beforesandafters.com/2023/07/21/stylization-a-state-of-play/) · verified

### 3DA-STY-16 · Realistic light helps stylised forms too
**Rule:** Don't assume cartoon shapes need cartoon lighting; test grounded light on stylised designs.
**Why:** Pixar pairs stylised characters with physically grounded light (Megibben on *Soul*), and Price holds up *Toy Story 4* as photoreal craft applied to toys. Viewers of his talk noted even cartoons look better with realistic lighting.
**Apply:** Render a stylised character under a physical rig and under a stylised rig; choose deliberately.
**Source:** Megibben, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified; Andrew Price, *The Secrets of Photorealism*, viewer notes, [link](https://community.gamedev.tv/t/photorealism-by-blender-guru-andrew-price-at-the-blender-conference/213763) · community

## Self-check before you ship

- [ ] Is the style judged by believability and story, not accuracy alone?
- [ ] Is there a written table of which rules stay physical and which are stylised?
- [ ] Have photographic defaults (blur, gradients, DOF) been kept, replaced or removed on purpose?
- [ ] Do edited normals or vertex data make shading fall in designed shapes?
- [ ] Is linework tied to the camera where it needs to be?
- [ ] Does the motion cadence match the style, with camera and character rates planned?
- [ ] Is there one approved target asset or shot everything is compared against?
- [ ] Does the stylised work still pass silhouette and thumbnail tests?

## See also

- [form-and-shape.md](form-and-shape.md), [materials-and-lookdev.md](materials-and-lookdev.md), [lighting.md](lighting.md), [rendering-and-colour.md](rendering-and-colour.md)
- [../visual-art/style-and-voice.md](../visual-art/style-and-voice.md), [../animation/README.md](../animation/README.md), [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md)
