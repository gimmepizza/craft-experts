---
id: 3DA-ENV
title: Environment art and composition
skillset: 3d-art
summary: Designing and building 3D environments for games, film and stills: composition, focal hierarchy, negative space, colour and value zoning, modular kits, reuse, scale and gameplay readability.
open_when: ["an environment feels busy, flat or directionless", "building a modular kit", "levels feel repetitive or 'modular'", "placing focal points and leading lines", "balancing visual richness with gameplay"]
related: [form-and-shape.md, lighting.md, uvs-and-texturing.md, procedural-and-real-time.md, ../production-design/world-building.md, ../visual-art/composition.md]
---

# Environment art and composition

Environment art is composition at the scale of a world. Masters at Naughty Dog, Bethesda and 343 Industries design the eye's path first (focal hierarchy, negative space, value and colour zones) and build kits and materials that make a small team's work feel bespoke. The difference between great and good is restraint: knowing where nothing should happen.

## Tier 1 · Master principles

### 3DA-ENV-01 · Composition and camera before polish
**Rule:** Lock the composition, camera and value plan before detailing assets.
**Why:** Jacob Norris (Naughty Dog) notes strong composition, lighting and mood lift good work, while a weak camera angle or light can ruin a strong model or texture. Brejon: lighting rarely fixes a weak layout.
**Apply:** For each key view, make a grey blockout and a quick paint-over of values and focal point. Get it approved before modelling hero assets.
**Source:** Jacob Norris, 80 Level (2016), [link](https://80.lv/articles/materials-sculpting-for-games-with-jacob-norris) · verified; Christophe Brejon, *CG Cinematography* ch. 6, [link](https://chrisbrejon.com/cg-cinematography/chapter-6-lighting-principles/) · verified
**See also:** ../visual-art/composition.md

### 3DA-ENV-02 · Leave negative space and clump the detail
**Rule:** Keep broad quiet areas, group props into clumps of varied size and spacing, and never fill every inch.
**Why:** Anthony Vaccaro (Naughty Dog) clumps assets and leaves negative space so the eye can rest, varying clump size and spacing so it doesn't read as even noise. Jihoon Kim (343 Industries) says broad open spaces are the only way to make characters stand out.
**Apply:** Squint at the view. If detail is evenly distributed, remove a third of the props and regroup the rest around the focal and secondary points.
**Source:** Anthony Vaccaro, 80 Level (2016), [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Jihoon Kim, 80 Level, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified
**See also:** 3DA-FRM-04

### 3DA-ENV-03 · Build a focal hierarchy: one big read, then supporting beats
**Rule:** Give each space one unmissable focal area, built around light and contrast, then a few smaller secondary points.
**Why:** One UE4 environment artist builds one big, bright area the player can't miss, lights around it, then adds secondary focal points with smaller roles. Another puts the focal point in the midground and makes it the area of most contrast.
**Apply:** Rank three points of interest per view. Check that contrast, detail and light follow that ranking.
**Source:** 80 Level, *Medieval Environment Design with UE4*, [link](https://80.lv/articles/medieval-environment-design-with-ue4) · community; 80 Level, *Crafting Grand Well-Balanced Environments*, [link](https://80.lv/articles/001agt-crafting-grand-well-balanced-environments) · community

### 3DA-ENV-04 · Neutral surfaces, a few accents, colour identity per area
**Rule:** Keep most textures near neutral mid-values, group similar colours in large areas, and give each area its own colour identity.
**Why:** Jihoon Kim uses mostly neutral mid-grey textures with a few accent colours so lighting sets the mood. Vaccaro groups similar colours in large solid areas, says "less is more" in nature scenes, and gives each area a distinct identity from the concept team's colour keys.
**Apply:** Desaturate the view: it should still read. Then check that accent colour appears only where you want attention.
**Source:** Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified; Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified

### 3DA-ENV-05 · In games, gameplay leads and art supports
**Rule:** Design with level designers from blockout, and favour readability over richness where players must act.
**Why:** Vaccaro: gameplay comes first; combat spaces need clear shapes while dense detail suits exploration. Embark's procedural buildings for THE FINALS fixed a ground-floor layout so unfamiliar buildings stayed readable.
**Apply:** Mark each space as combat, traversal or exploration, and set a detail budget for each. Remove props that snag movement (Embark removed furniture that caught sprinting players).
**Source:** Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Adrian Björkerud, SideFX (2026), [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified

## Tier 2 · Advanced technique

### 3DA-ENV-06 · Guide the eye with leading lines and shape families
**Rule:** Use terrain flow, rock angles, paths and repeating shape families to point at objectives, and reserve unusual shapes for focal points.
**Why:** Vaccaro uses rivers, rock angles and faint trails as leading lines and pulls distant landmarks closer when sightlines are lost. Jihoon Kim runs rectangular language through less important areas and saves circular or closed shapes for focal points.
**Apply:** Draw arrows on a screenshot along every strong line. Most should end at an objective or focal point.
**Source:** Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified

### 3DA-ENV-07 · Pace with horizontals and verticals
**Rule:** Use horizontal shapes in fast areas and vertical shapes where players should slow down or notice something.
**Why:** Jihoon Kim plans this with designers after blockout so architecture supports the level's pace; another artist relies on verticals to support grand compositions.
**Apply:** Map the level's intended pace, then check that vertical emphasis lands at the slow beats.
**Source:** Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified; 80 Level, [link](https://80.lv/articles/001agt-crafting-grand-well-balanced-environments) · community

### 3DA-ENV-08 · Design modular kits around a footprint and standard sizes
**Rule:** Define units, standard doorframes, minimum widths and a footprint; make every sub-kit a multiple of them; use large grid snaps; don't tile on all six axes.
**Why:** Joel Burgess and Nate Purkeypile's Skyrim talk: two kit artists and eight level designers built 400+ cells from seven kits. Kits that tile on every axis become very complex to build and use; a separate vertical sub-kit is usually better. Standard doors let designers move between kits.
**Apply:** Write the kit spec (units, footprint, door sizes, snap) before modelling. Graybox the most-used sub-kit first and focus on function.
**Source:** Joel Burgess, *Skyrim's Modular Level Design* GDC 2013 transcript, [link](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html) · secondary; The Level Design Book, *Modular kit design*, [link](https://book.leveldesignbook.com/process/blockout/metrics/modular) · secondary

### 3DA-ENV-09 · Make one finished piece, then stress-test the kit
**Rule:** Bring one module to visual final before building the whole kit, and stress-test with loopback, stack and gap tests.
**Why:** Burgess builds one "visually final" piece early; he has designers test likely and unlikely cases: does a loop of pieces re-align, do floors stack with real thickness, is there enough glue for off-angle cave and interior builds? Kit artist and designer should talk daily.
**Apply:** Ask a designer to build three test layouts in a day. Fix any piece that fails to loop, stack or join.
**Source:** Burgess, [link](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html) · secondary; The Level Design Book, [link](https://book.leveldesignbook.com/process/blockout/metrics/modular) · secondary

### 3DA-ENV-10 · Fight the modular look with cheap variation
**Rule:** Break repetition with texture variants, vertex blending, decals and added assets, not new geometry.
**Why:** Burgess warns modular levels often feel modular, and notes texture variation is cheap because the geometry needn't be retested. Vaccaro and Norris break tiling with vertex blending, decals and dressing.
**Apply:** For every module, plan two material variants and a vertex-blend layer (moss, grime, damage). Hide module seams under trims or props.
**Source:** Burgess, [link](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html) · secondary; Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Norris, [link](https://80.lv/articles/materials-sculpting-for-games-with-jacob-norris) · verified

### 3DA-ENV-11 · Reuse materials across many assets
**Rule:** Build a library of tiling materials first and map many simple assets onto them.
**Why:** Vaccaro models a wrought-iron gate low-poly on a shared tiling metal that also covers fences, drains and poles, because texture memory is a major bottleneck. Norris builds materials before models so UVs and texturing go fast.
**Apply:** Before modelling a prop, ask which existing material it can use. Give unique 1:1 textures only to hero assets.
**Source:** Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Norris, [link](https://80.lv/articles/materials-sculpting-for-games-with-jacob-norris) · verified
**See also:** 3DA-PRO-11

### 3DA-ENV-12 · Density over scale
**Rule:** Make each street, room or clearing richer before making the world bigger.
**Why:** Tor Frick's Neon Giant, about 20 veterans, built NO LAW's city around "Density Over Scale": how much detail, reactivity and gameplay fits each street, not sheer size.
**Apply:** When scope grows, cut area before cutting density in the spaces players will see most.
**Source:** Tor Frick, Unreal Fest 2026 via Games Press, [link](https://www.gamespress.com/Neon-Giant-Reveals-How-a-Small-Veteran-Team-Built-NO-LAW-s-Dense-Open-) · verified

### 3DA-ENV-13 · Fake the far, build the near
**Rule:** Use photos, projections and simple cards for what the camera only sees from afar; model real geometry where light and players interact.
**Why:** Ian Hubert's worldbuilding talk shows single photographs recreating reality on simple geometry; Lucasfilm concept artists project renders onto planes to stay light. Jihoon Kim notes real geometry gives better shadows and AO than normal or height maps, so spend it near the camera. Anastasia Opara skips detail the camera never sees up close.
**Apply:** Divide the scene into near, mid and far bands, and choose geometry, displacement or projected cards per band.
**Source:** Ian Hubert, Blender Conference 2019 via BlenderNation, [link](https://www.blendernation.com/2019/10/25/blender-conference-2019-impressions-day-1-thursday-october-24th/) · secondary; Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified; Anastasia Opara, 80 Level (2016), [link](https://80.lv/articles/realistic-procedural-architecture-for-games) · verified

### 3DA-ENV-14 · Layer depth: foreground, midground, background, atmosphere
**Rule:** Build every key view in distinct depth layers and separate them with value and atmosphere.
**Why:** Environment artists break each shot into foreground, midground and background. Calahan notes lower contrast recedes and softened shadows imply atmospheric diffusion; Brejon uses volumetrics as cheap depth.
**Apply:** Check each layer's value range in greyscale: background lighter and lower in contrast unless the story needs otherwise.
**Source:** 80 Level, [link](https://80.lv/articles/001agt-crafting-grand-well-balanced-environments) · community; Sharon Calahan, SIGGRAPH '96, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified

### 3DA-ENV-15 · Mix procedural bases with hand-placed hero craft
**Rule:** Generate terrain and dressing procedurally to fit the camera, then hand-craft shot-specific detail where the eye lands.
**Why:** On SideFX's *The Dawning*, Nikola Damjanov fitted coarse terrain proxies to the cameras, then projected hand-built cracked ground into a new heightfield and mixed it with the procedural base to get the benefits of both; distant mountains came from scan data.
**Apply:** Let procedural systems carry coverage; spend manual hours only in the camera's focal zones.
**Source:** Nikola Damjanov, befores & afters (2021), [link](https://beforesandafters.com/2021/01/30/inside-the-latest-sidefx-houdini-demo-project-the-dawning/) · verified
**See also:** 3DA-PRO-03

## Tier 3 · Fundamentals experts still slip on

### 3DA-ENV-16 · Keep blockouts rough and play them
**Rule:** Keep blockouts crude, and walk them as a player before any art pass.
**Why:** Vaccaro: layout and flow change once art arrives, so playtest the blockout for fun, readability and navigation; weak main shapes stay weak whatever detail you add.
**Apply:** Do a timed walkthrough of every blockout with a designer, noting where you got lost or bored.
**Source:** Vaccaro, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified

### 3DA-ENV-17 · Anchor scale with human measurements
**Rule:** Build to human scale with standard door, stair and ceiling sizes and keep a scale figure in the scene.
**Why:** Burgess's kits use standard doorframes and human-scale units; Price calls scale one of the most overlooked parts of modelling; Jurabaev keeps human-scale reference in concept scenes.
**Apply:** Drop a 1.8 m figure into every view before review.
**Source:** Burgess via The Level Design Book, [link](https://book.leveldesignbook.com/process/blockout/metrics/modular) · secondary; Andrew Price, [link](https://www.blenderguru.com/posts/achieving-photorealism-in-blender) · verified

### 3DA-ENV-18 · Avoid pure black and pure white
**Rule:** Keep values off the extremes except at the one place that should pull the eye.
**Why:** Jihoon Kim avoids pure black or white because they pull the eye away from focal points; he aims for roughly 30% dark to 70% mid and bright, with major spaces brighter than minor ones.
**Apply:** Check the histogram. Clip only at the focal light source or story beat.
**Source:** Jihoon Kim, [link](https://80.lv/articles/environment-done-right-geometry-space-light) · verified

## Self-check before you ship

- [ ] Was composition approved in greyscale before polish?
- [ ] Is there clear negative space, with detail clumped at varied sizes?
- [ ] Does each view have one unmissable focal point and ranked secondaries?
- [ ] Does it read desaturated, with accents only where attention should go?
- [ ] Do leading lines point to objectives, and does readability win in combat spaces?
- [ ] Does the kit loop, stack and join, and are modules disguised with cheap variation?
- [ ] Is detail spent near the camera, with far layers faked and separated by atmosphere?
- [ ] Is a human-scale figure in every review?

## See also

- [form-and-shape.md](form-and-shape.md), [lighting.md](lighting.md), [uvs-and-texturing.md](uvs-and-texturing.md), [procedural-and-real-time.md](procedural-and-real-time.md)
- [../production-design/world-building.md](../production-design/world-building.md), [../production-design/sets-and-locations.md](../production-design/sets-and-locations.md), [../visual-art/composition.md](../visual-art/composition.md)
