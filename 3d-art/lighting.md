---
id: 3DA-LGT
title: CG lighting
skillset: 3d-art
summary: Lighting CG shots and stills for story, from master lighting a set to shot and character lighting, as taught by Pixar, DreamWorks, Animal Logic and VFX lighters.
open_when: ["lighting a shot, sequence or still", "a render looks flat, overlit or CG", "character faces or eyes feel dead", "deciding between cheats and physical lighting", "light rig propagation across shots"]
related: [materials-and-lookdev.md, rendering-and-colour.md, environment-art.md, stylised-and-photoreal.md, ../cinematography/lighting.md, ../visual-art/value-and-light.md]
---

# CG lighting

CG lighting inherits cinematography's goals but none of its free physics: in CG, bounce, contact shadow and motivation have to be chosen. Great CG lighting starts from story (where should the eye go, what should we feel) and uses physics as a tether, bending only what the story needs. Good lighting is merely correct.

## Tier 1 · Master principles

### 3DA-LGT-01 · Light to tell the story and lead the eye fast
**Rule:** Decide what the audience must see and feel in the shot, then light so the eye lands there first.
**Why:** Sharon Calahan (Pixar, *Toy Story* lighting supervisor) says lighting's main job is storytelling; shots are often brief, so lighting must lead the eye quickly. Brejon adds that light and shadow should reveal or hide characters as the narrative needs.
**Apply:** Write a one-line intent per shot ("we notice the letter before she does"). After lighting, show it for two seconds to someone and ask where they looked.
**Source:** Sharon Calahan, *Storytelling Through Lighting*, SIGGRAPH '96 course notes, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Christophe Brejon, *CG Cinematography* ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified

### 3DA-LGT-02 · Use physics as a tether, and bend it on purpose
**Rule:** Keep the world physically recognisable, then deliberately break the rules that block the story.
**Why:** Danielle Feinberg (Pixar DP) says unlimited freedom creates chaos and physics keeps a world relatable; on *Finding Nemo* colour stayed flexible (Sydney harbour pushed green for sadness) and water visibility was exaggerated so we could follow the turtles. Calahan notes physically correct light is often not dramatic enough.
**Apply:** List which elements must stay physical (decay, shadow direction, sky colour logic) and which you are bending for story. Bend those boldly; leave the rest alone.
**Source:** Danielle Feinberg, TED (2015) transcript, [link](https://singjupost.com/the-magic-ingredient-that-brings-pixar-movies-to-life-danielle-feinberg-transcript/) · verified; Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified
**See also:** 3DA-STY-01

### 3DA-LGT-03 · Light each shot for its camera; continuity is flexible
**Rule:** Adapt key, sun and rim to each camera angle while keeping the sequence's visual idea consistent.
**Why:** Brejon relays Craig Welsh (Animal Logic): better to break continuity than have an ugly shot. Dave Walvoord says audiences forgive light-direction inconsistency; on *The Lion King* the sun moved nearly every shot. Matthias Menz criticises reusing one static rig across a sequence.
**Apply:** Propagate the master rig, then re-angle key and rim per shot. Check the cut in sequence for mood consistency, not light positions.
**Source:** Brejon ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified (quotes relayed, secondary)

### 3DA-LGT-04 · Put the strongest contrast where the eye should go
**Rule:** Make the focal point the area of highest value contrast and remove competing contrast elsewhere.
**Why:** Calahan: emphasis comes from contrast in value, colour, shape, texture or motion, and higher contrast advances in space. Brejon credits Calahan with the trick of a bright surface like a sheet of paper behind a face to pull focus. Price: give the subject more light than its surroundings.
**Apply:** Squint at the frame. If the brightest or most contrasted patch isn't the subject, darken it or add a brighter element behind the subject.
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Brejon ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified; Andrew Price, Blender Guru, [link](https://www.blenderguru.com/posts/6-tips-for-better-lighting) · verified

### 3DA-LGT-05 · One dominant source, one dominant shadow
**Rule:** Establish a clear key with one shadow direction, and don't give rim and key equal strength.
**Why:** Calahan aims for one dominant shadow plus contact shadows rather than many competing ones. Brejon relays Grant Freckelton (*Lego Batman*): with too many equally intense lights you can't pick one; Barbara Meyers had him cut a rim to restore balance. Multiple shadow directions on a face are a common fault.
**Apply:** Solo the key: the shot should already read. Every other light should be at least a stop under it unless motivated.
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Brejon ch. 6 and 8.5, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-5-character-lighting/) · verified

## Tier 2 · Advanced technique

### 3DA-LGT-06 · Give every light one job, and prove it
**Rule:** Assign each light a single purpose and test lights one at a time.
**Why:** Calahan: bounce and ambient aren't free in CG, so every light needs a clear purpose and no light should do two jobs. Brejon toggles between all-on and one-at-a-time to catch duplicates, and relays Anthony Cabula's test: turn off the sun and the scene should still read as an overcast day.
**Apply:** Name lights by role (key_sun, fill_sky, bounce_floor). Delete any light whose solo render you can't justify.
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Brejon ch. 5, [link](https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/) · verified

### 3DA-LGT-07 · Light the world, not the frame
**Rule:** Light the whole set first with big sources outside it, then refine for camera.
**Why:** Aymeric Montouchet (DP, *Detroit: Become Human*) observes pros place large, powerful lights outside the set while students put small lights inside and burn the characters. Thierry Noblet's panoramic render of the whole environment checks no area was missed.
**Apply:** Render a 360 or overhead view of the set before shot lighting. Fix dark or hot zones at the master level.
**Source:** Brejon ch. 5, [link](https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/) · verified (Montouchet and Noblet relayed, secondary)

### 3DA-LGT-08 · Sky first, then sun, then bounce
**Rule:** Build exteriors by rendering the sky illumination alone, then adding the sun, then any bounce.
**Why:** Jeremy Birn (Pixar lighting TD, *Digital Lighting and Rendering*) recommends test-rendering the sky with the sun hidden before combining, and a single dome light as usually the best sky. Bounce lights brighten undersides and usually shouldn't emit specular.
**Apply:** Save three renders (sky, sun, bounce) and balance them like layers before tweaking anything else.
**Source:** Jeremy Birn, *Digital Lighting and Rendering* 3rd ed., Pearson sample, [link](https://ptgmedia.pearsoncmg.com/images/9780321928986/samplepages/0321928989.pdf) · secondary

### 3DA-LGT-09 · Don't cheat the falloff; use distance for depth
**Rule:** Keep quadratic decay, and move lights closer or farther to shape depth.
**Why:** Brejon quotes Montouchet: the one thing not to cheat in CG is quadratic decay. Walvoord notes natural falloff adds depth; a close light separates planes, a distant one compresses space. Schneider also warns against decay overrides.
**Apply:** If a light needs a falloff override to work, reposition or resize it instead.
**Source:** Brejon ch. 7, [link](https://chrisbrejon.com/cg-cinematography/chapter-7-lighting-techniques/) · verified; Arvid Schneider, CG Lounge, [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified

### 3DA-LGT-10 · Shape with blockers first; link lights sparingly
**Rule:** Control spill with flags, blockers and barn doors; use light linking only for specific, reviewed needs.
**Why:** Weta's *War for the Planet of the Apes* lighters used CG black flags instead of linking (Schneider, via Brejon). Schneider calls frequent linking a symptom of asset problems. Brejon still uses linking for character rims after review, starting with lights that affect everything.
**Apply:** Default to physical shaping. If you link, note why, and keep it to rims, eye lights or emergency fixes.
**Source:** Schneider, [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified; Brejon ch. 7, [link](https://chrisbrejon.com/cg-cinematography/chapter-7-lighting-techniques/) · verified
**See also:** 3DA-MAT-01

### 3DA-LGT-11 · Light upstage: put the camera on the shadow side
**Rule:** Place the key on the far side of the subject so the camera sees into the shadow side.
**Why:** Gleb Alexandrov's reverse-key technique gives stronger edge separation and sculpted shadows. Brejon recommends lighting upstage relative to camera and admires keeping the sun behind the subject.
**Apply:** On a flat portrait, swing the key past 90 degrees from camera and add only enough fill to hold the shadow side.
**Source:** Gleb Alexandrov, Creative Shrimp, [link](https://www.creativeshrimp.com/reverse-key-lighting-tutorial.html) · secondary; Brejon ch. 8.5, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-5-character-lighting/) · verified

### 3DA-LGT-12 · Break up flat light with texture and implied sources
**Rule:** Use gobos, cookies and textured lights to add pattern and suggest off-screen worlds.
**Why:** Alexandrov treats light as a subject that can overlay form with pattern and relieve monotony; Price notes light "throw" implies something outside the frame.
**Apply:** Add one motivated pattern (window frame, foliage, blinds) across a large plain surface and keep the subject in a clean pool.
**Source:** Alexandrov (2014), [link](https://www.creativeshrimp.com/light-texture-tutorial-1-lighting-book.html) · verified; Price, [link](https://www.blenderguru.com/posts/6-tips-for-better-lighting) · verified

### 3DA-LGT-13 · Give eyes life with catchlights from real sources
**Rule:** Make sure eyes catch a highlight from a motivated source, and use its size and sharpness for mood.
**Why:** Feinberg's team gave WALL-E a soul by letting a light leak into his lenses to reveal the aperture blades. Brejon relays Kalsy and Menz: eyes need a highlight unless the character is dead; sharp highlights read as anger, large soft ones as thought. Brejon prefers catchlights from the lit set or HDR over dedicated eye lights.
**Apply:** Check every close-up for a catchlight. If missing, brighten a set element in the reflection before adding an eye-only light.
**Source:** Feinberg, [link](https://singjupost.com/the-magic-ingredient-that-brings-pixar-movies-to-life-danielle-feinberg-transcript/) · verified; Brejon ch. 8.5, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-5-character-lighting/) · verified

### 3DA-LGT-14 · Shape darker skin with specular, and don't overlight it
**Rule:** Light dark skin tones with controlled specular for shape, avoiding the overexposure that diffuse-only shaping causes.
**Why:** On *Soul*, Ian Megibben found darker skin was often overlit by up to three-quarters of a stop with traditional diffuse shaping; specular had to carry the form. They tested skin under setups emulating films like *Selma* and kept lights physical with blockers.
**Apply:** Review your darkest-skinned character first, and add large soft spec sources before adding diffuse fill.
**Source:** Ian Megibben, RenderMan *Cinematography with Soul*, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified

### 3DA-LGT-15 · Warm key, cool fill, coloured light from visible practicals
**Rule:** Use warm-cool contrast for naturalism, and justify strongly coloured light with a source we can see.
**Why:** Calahan: naturalistic light pairs warm key with cool fill, with contrast growing toward dusk; strongly coloured light works best when it seems to come from a visible practical. Price suggests Kelvin temperatures for real-world colour.
**Apply:** Set light colours in Kelvin. Put any saturated light's source in frame or clearly implied.
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified; Price, [link](https://www.blenderguru.com/posts/6-tips-for-better-lighting) · verified

### 3DA-LGT-16 · Use atmosphere for depth, judged in the final merge
**Rule:** Let beauty lights drive volumetrics, keep density restrained, and judge the volume in the composite.
**Why:** Brejon uses volumetrics as cheap depth and to hide issues, prefers cold volumes against a warm sun, and relays Victor Pajot: volume passes look good on black, so the merge is the real test.
**Apply:** If fog darkens the beauty, lower density or raise its colour, not the key.
**Source:** Brejon ch. 7 and 8, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-shot-lighting/) · verified

### 3DA-LGT-17 · Rough to fine: light early, paint keys, prove the rig
**Rule:** Involve lighting early with quick pre-lights or painted keys, approve a master, then propagate.
**Why:** Calahan argues lighting designed earlier contributes more to story. On *Soul*, layout pre-lighting shaped sequences and the art department painted final keys; Freckelton gave notes as paint-overs of exposure and colour that lighters matched.
**Apply:** Paint or block a colour key per sequence before lighting shots; light widest shots first and get the master approved.
**Source:** Megibben, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified; Brejon ch. 5, [link](https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/) · verified

## Tier 3 · Fundamentals experts still slip on

### 3DA-LGT-18 · Don't overlight, and don't hide the subject in the dark
**Rule:** Keep shadows to give form, but keep the subject readable even in night scenes.
**Why:** Price lists lighting everything as a top mistake because it removes the shadows that give form, and over-dark night scenes as another.
**Apply:** Check the histogram and a squint view: there should be real darks, and the subject's key features should never sit in them.
**Source:** Price, [link](https://www.blenderguru.com/posts/6-tips-for-better-lighting) · verified

### 3DA-LGT-19 · Move the shadow, not the object, to fix tangents
**Rule:** When a shadow or light edge just touches another edge, move the light or shadow.
**Why:** Calahan flags tangents as distracting and recommends adjusting the light, and using a shadow edge to tie an isolated element back to its group.
**Apply:** Scan the frame edges and silhouettes for near-touching lines and nudge the light that creates them.
**Source:** Calahan, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified

### 3DA-LGT-20 · Light on clay before the final surfaces
**Rule:** Start lighting on a neutral clay override, then switch to final materials.
**Why:** Alexandrov almost always starts lighting on clay because colour and texture distract from the shapes light makes.
**Apply:** Get the value design working on clay; then any change with materials on is a surfacing issue to raise with lookdev.
**Source:** Alexandrov (2014), [link](https://www.creativeshrimp.com/light-texture-tutorial-1-lighting-book.html) · verified

### 3DA-LGT-21 · Composition first; light can't rescue a broken layout
**Rule:** Check framing and staging before lighting, and flag layout problems instead of lighting around them.
**Why:** Brejon puts composition before lighting because lighting rarely fixes a weak layout, though Calahan notes good light can lift a weaker composition.
**Apply:** Do a flat-lit framing review. If the shot doesn't work there, raise it with layout first.
**Source:** Brejon ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified

## Self-check before you ship

- [ ] Can you state what the eye should see first, and does a two-second viewing confirm it?
- [ ] Which rules did you bend for story, and is everything else physically consistent?
- [ ] Is there one dominant source and shadow direction?
- [ ] Does every light have one named job, and does the sun-off test still read?
- [ ] Is falloff physical, with spill shaped by blockers rather than links?
- [ ] Do eyes carry motivated catchlights?
- [ ] Have darker skin tones been checked for overexposure?
- [ ] Does it work on clay and in sequence with neighbouring shots?

## See also

- [materials-and-lookdev.md](materials-and-lookdev.md), [rendering-and-colour.md](rendering-and-colour.md), [environment-art.md](environment-art.md), [character-art.md](character-art.md)
- [../cinematography/lighting.md](../cinematography/lighting.md), [../visual-art/value-and-light.md](../visual-art/value-and-light.md)
