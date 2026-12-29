---
id: MOT-CMP
title: Compositing and integration (light, edges, grain, lens, depth)
skillset: motion-design-and-vfx
summary: How compositors make elements from different sources look shot together: light, black levels, edges, grain, lens behaviour, depth and atmosphere.
open_when: ["a CG or keyed element looks pasted on", "matching black levels or colour between layers", "edges, halos or spill problems", "grain and lens matching", "planning AOVs or deep data for a comp"]
related: [vfx-for-story.md, 3d-and-procedural-motion.md, typography-and-on-screen-text.md, ../colour-grading/README.md, ../3d-art/README.md, ../photography/README.md]
---

# Compositing and integration

The test of a composite is simple: everything must look as if it was photographed at the same moment, under the same light, through the same camera. Good comps fix the matte; great comps think like a cinematographer about light, lens and atmosphere, and check their work with tools that expose lies. Grading lives in [../colour-grading/README.md](../colour-grading/README.md); CG look development in [../3d-art/README.md](../3d-art/README.md).

## Tier 1 · Master principles

### MOT-CMP-01 · Same moment, same light, same camera
**Rule:** Judge every composite against one standard: could all these elements have been shot together, under this light, with this camera?
**Why:** Steve Wright states this as compositing's ultimate artistic objective. It turns vague notes ("looks off") into checkable questions about light, lens and time.
**Apply:** For each element, list its light direction, softness, colour, black level, grain, defocus and motion blur, and compare to the plate.
**Source:** Steve Wright, *Digital Compositing for Film and Video*, 5th ed., via preview excerpt, [link](https://www.routledge.com/Digital-Compositing-for-Film-and-Video-Production-Workflows-and-Techniques/Wright/p/book/9781032417998) · secondary

### MOT-CMP-02 · Learn to see before you learn the tool
**Rule:** Train your eye on real photography and the real world; your comps can only be as good as your observation.
**Why:** Ron Brinkmann gives a whole chapter to "Learning to See" and how cameras, not eyes, record the world. Hugo Guerra calls photography the most important core skill for a compositing eye. Dennis Muren credits years of observing the physical world for his virtual work.
**Apply:** Shoot your own reference with a real camera and lenses for any hard shot: how light wraps a face, how focus falls off.
**Source:** Ron Brinkmann, *The Art and Science of Digital Compositing*, [link](https://shop.elsevier.com/books/the-art-and-science-of-digital-compositing/brinkmann/978-0-12-370638-6) · secondary; Hugo Guerra, School of Motion Podcast, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified and fxphd, [link](https://www.fxphd.com/fxblog/prof-profile-hugo-guerra/) · secondary; Dennis Muren, Wikipedia, [link](https://en.wikipedia.org/wiki/Dennis_Muren) · secondary

### MOT-CMP-03 · Light is the integration
**Rule:** Match the plate's light direction, quality and colour first, and add interactive light from your element onto the plate.
**Why:** Mismatched light is the commonest giveaway; perfect edges can't save an element lit from the wrong side. Wright's workflows cover matching the light space and adding interactive lighting; Debevec's image-based lighting exists to light CG with the plate's own captured light.
**Apply:** Capture or rebuild the set's lighting (HDRI where possible), then add bounce, glints and shadows from the element onto its surroundings.
**Source:** Steve Wright, book contents, [link](https://www.routledge.com/Digital-Compositing-for-Film-and-Video-Production-Workflows-and-Techniques/Wright/p/book/9781032417998) · secondary; Paul Debevec, image-based lighting, [link](https://www.pauldebevec.com/Research/IBL/) · verified
**See also:** MOT-VFX-09

### MOT-CMP-04 · Match blacks first, then whites, then midtones
**Rule:** Set the element's black point to the plate's darkest shadows, then its white point, then the midtones.
**Why:** Blacks are where mismatches show first; in a dark plate, a foreground with lifted or crushed shadows looks pasted on. Wright demonstrates moving the element's blacks to the plate's code values.
**Apply:** Sample the darkest true shadow in the plate and the element; match them, then highlights, then gamma.
**Source:** Steve Wright, *Compositing Visual Effects* excerpt, (the copy read online looked unofficial, so not linked) · secondary

### MOT-CMP-05 · Gamma-slam every composite
**Rule:** Push the viewer gamma to extremes (very dark and very bright) to expose mismatched blacks, midtones and edges.
**Why:** Wright says gamma slamming should be done on every composite: problems invisible at normal display jump out at the extremes, and a grade downstream will expose them anyway.
**Apply:** Slam to about 0.2 and to a high value; also view single channels. Fix anything that separates.
**Source:** Steve Wright, (the copy read online looked unofficial, so not linked) · secondary

### MOT-CMP-06 · The lens is a character: copy its flaws
**Rule:** Match lens distortion, chromatic aberration at the edges, bokeh shape and depth-of-field falloff of the actual lens.
**Why:** Guerra points to these small optical details as what CG rarely gets right, and the last bit of realism.
**Apply:** Shoot or obtain lens grids, sample real bokeh shapes, and defocus from a depth pass with lens-like kernels rather than a Gaussian blur.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified

### MOT-CMP-07 · Judge the image, not the method
**Rule:** Use whatever gets a convincing result; the audience only sees pixels.
**Why:** Guerra says result matters over process or software. Stranger Things' veteran Dan Perri warned against overdoing optical effects: restraint is part of the result.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified; Stranger Things, [link](https://www.artofthetitle.com/title/stranger-things/) · verified

## Tier 2 · Advanced technique

### MOT-CMP-08 · Grain: manage it, apply it last, keep it uniform
**Rule:** Match grain or sensor noise per channel on every added element; when you must degrain, do the comp on the clean plate and regrain the whole frame at the end.
**Why:** Wright notes degraining softens the picture (blur or median filters especially), so do it only when needed. A clean CG element in a grainy plate is an instant tell.
**Apply:** Compare grain at 200 percent on flat areas of plate and element; regrain after all lens effects.
**Source:** Steve Wright, (the copy read online looked unofficial, so not linked) · secondary; Jon Gress on matching grain and video noise, [link](https://www.oreilly.com/library/view/digital-visual-effects/9780133812664/ch06.html) · secondary; Advids, [link](https://advids.co/insights/compositing-techniques-integrating-3d-elements-into-2d-environments-and-vice-versa) · community

### MOT-CMP-09 · Diagnose edges by type
**Rule:** Name the edge problem (discoloured, dark, hard, chewy, sizzling, lost hair detail) and fix each with its own tool, outside the core matte if needed.
**Why:** Wright lists these as problems a keyer often can't fix by itself; treating edges separately from the core matte gives control.
**Apply:** Build core matte, edge matte and hair or detail passes separately; spill-suppress and colour-correct edges on their own.
**Source:** Steve Wright, (the copy read online looked unofficial, so not linked) · secondary; Advids edge-integration levels, [link](https://advids.co/insights/compositing-techniques-integrating-3d-elements-into-2d-environments-and-vice-versa) · community

### MOT-CMP-10 · Light wrap should come from real light, and less than you think
**Rule:** Wrap the background's light onto the foreground edges only where the background is bright and in the direction of that light, then dial it back.
**Why:** Uniform wrap reads as a glow outline. One practitioner rule: dial in until it looks right, then reduce by half.
**Apply:** Drive wrap from a blurred, masked background; check it against the plate's real light sources.
**Source:** Advids, [link](https://advids.co/insights/compositing-techniques-integrating-3d-elements-into-2d-environments-and-vice-versa) · community; Jon Gress on procedural light wraps, [link](https://www.oreilly.com/library/view/digital-visual-effects/9780133812664/ch06.html) · secondary

### MOT-CMP-11 · Kill old-background halos, then regrain
**Rule:** When an actor shot against a bright sky goes onto a darker background, clamp the bright fringe at the edges, and regrain the treated edge.
**Why:** The original bright back-light leaves a halo that wrap and keying can't hide. Clamping strips grain, so the edge must be regrained.
**Source:** Rich Frazer, "(sl)Edge Hammer", credited to Traian Constantinescu (MPC), Nukepedia, [link](https://www.nukepedia.com/knowledge/general-tutorials/written-tutorials/sledge-hammer-to-treat-light-wrap/) · community

### MOT-CMP-12 · Render the passes you will need
**Rule:** Ask for depth, position, normals, specular and object IDs; use depth for haze and defocus, specular for bloom, IDs for targeted grading.
**Why:** Guerra says to render as many passes as possible: they turn comp from a fix into a lighting and lensing stage.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified; VIEW Conference workshop on AOV correction, [link](https://www.viewconference.it/article/181/compositing-nuke) · secondary

### MOT-CMP-13 · Put air between things
**Rule:** Add depth-driven atmosphere (haze, fog, lifted blacks with distance) so elements sit in the same air as the plate.
**Why:** Distant objects in real plates lose contrast and shift colour; a CG element at full contrast floats in front.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified

### MOT-CMP-14 · Match the motion blur
**Rule:** Match the plate's shutter: blur length and direction on CG and tracked elements must equal what the camera recorded.
**Why:** Sharp elements in a blurred plate, or the reverse, break the "same camera" test instantly.
**Source:** Steve Wright, book contents (managing motion blur), [link](https://www.routledge.com/Digital-Compositing-for-Film-and-Video-Production-Workflows-and-Techniques/Wright/p/book/9781032417998) · secondary

### MOT-CMP-15 · Grade the comp to direct the eye, like a DP lights a set
**Rule:** After the element matches, use selective light and colour to guide attention, as a cinematographer would.
**Why:** Guerra describes the DP lifting a little light on a gun or into an actor's eyes; the comp is where that last shaping happens.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified
**See also:** ../colour-grading/README.md

### MOT-CMP-16 · Project photos onto rough geometry for 2.5D moves
**Rule:** For slow camera moves, project photographs onto low-poly geometry and paint fixes, instead of building full CG.
**Why:** Clair turned photos into 3D scenes this way for True Detective; Panic Room mapped high-resolution photography onto 3D models of New York.
**Source:** Patrick Clair, [link](https://www.artofthetitle.com/title/true-detective/) · verified; Panic Room, [link](https://www.artofthetitle.com/title/panic-room/) · verified

### MOT-CMP-17 · Use deep compositing for volumes, and budget for it
**Rule:** When elements must sit inside smoke, cloud or crowds, consider deep data instead of holdout mattes and re-renders.
**Why:** Deep images store many samples per pixel, so placement inside volumes needs no re-render; but frames can reach hundreds of megabytes and strain storage and network.
**Source:** Mike Seymour, "The Art of Deep Compositing", fxguide, 2014, [link](https://www.fxguide.com/fxfeatured/the-art-of-deep-compositing/) · verified

### MOT-CMP-18 · Shoot chaotic phenomena for real
**Rule:** For fluids, smoke, fire and organic textures, shoot practical elements where possible and comp them in.
**Why:** Douglas Trumbull favoured photographing real chemical reactions and paint in water, and valued the accidents that happen in front of the lens.
**Source:** Douglas Trumbull, Wikipedia, [link](https://en.wikipedia.org/wiki/Douglas_Trumbull) · secondary; Boardwalk Empire practical tank work, [link](https://www.artofthetitle.com/title/boardwalk-empire/) · verified

### MOT-CMP-19 · Stabilise the subject and move the world
**Rule:** When a subject's micro-motion fights the comp, stabilise it and animate the background around it instead.
**Why:** On Boardwalk Empire, Buscemi's eye movement was stabilised and the background moved around him.
**Source:** Boardwalk Empire, [link](https://www.artofthetitle.com/title/boardwalk-empire/) · verified

### MOT-CMP-20 · Use optical flaws as glue, sparingly
**Rule:** A shared layer of real grain, gate weave, halation or glitch can unify disparate sources; keep it below the threshold of notice.
**Source:** Stranger Things (scanned 35mm grain; Dan Perri's restraint), [link](https://www.artofthetitle.com/title/stranger-things/) · verified; Patrick Clair (optical glitches), [link](https://www.artofthetitle.com/title/true-detective/) · verified

## Tier 3 · Fundamentals experts still slip on

### MOT-CMP-21 · Perspective comes from camera distance, not focal length
**Rule:** Match where the camera stood for plate and element; a longer lens only magnifies, distance creates compression.
**Why:** Mixing elements shot from different distances gives perspective that no scaling fixes.
**Source:** Ron Brinkmann's book as cited on DVinfo, [link](https://www.dvinfo.net/forum/techniques-independent-production/143861-how-effect-done.html) · community

### MOT-CMP-22 · Know what your numbers mean
**Rule:** Understand pixels, bit depth, gamma, linear light and float ranges; don't guess what a node does.
**Apply:** Rebuild familiar After Effects effects (glow, lens blur) as node trees to learn what they really do.
**Source:** Hugo Guerra, [link](https://schoolofmotion.com/blog/fire-without-smoke-compositing-pro-tips-with-hugo-guerra) · verified

### MOT-CMP-23 · Fix it in the matte before you fix it in the grade
**Rule:** Solve discoloured edges and spill with dedicated spill suppression and edge colour work, not by grading the whole element.
**Source:** Steve Wright, book contents (advanced spill suppression, fixing discoloured edges), [link](https://www.routledge.com/Digital-Compositing-for-Film-and-Video-Production-Workflows-and-Techniques/Wright/p/book/9781032417998) · secondary

## Self-check before you ship
- [ ] Could every element have been shot at the same moment, light and camera?
- [ ] Do blacks, whites and midtones match? Did you gamma-slam?
- [ ] Is light direction, softness and colour consistent, with interactive light added?
- [ ] Do grain, defocus and motion blur match the plate?
- [ ] Are edges free of halos, sizzle and spill?
- [ ] Does atmosphere increase with distance?
- [ ] Are lens distortion and aberration applied to CG too?
- [ ] Is any stylistic distress below the threshold of notice?

## See also
- [vfx-for-story.md](vfx-for-story.md), [3d-and-procedural-motion.md](3d-and-procedural-motion.md)
- Grading the final image: [../colour-grading/README.md](../colour-grading/README.md); CG lighting and lookdev: [../3d-art/README.md](../3d-art/README.md); light and lenses: [../photography/README.md](../photography/README.md)
