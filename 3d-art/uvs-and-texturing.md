---
id: 3DA-TEX
title: UVs, baking, texturing and surface storytelling
skillset: 3d-art
summary: Laying out UVs and texel density, baking cleanly, and texturing surfaces so wear, dirt and age tell a believable story at the distance they'll be seen.
open_when: ["unwrapping or packing UVs", "normal map bake artifacts", "texture looks procedural, tiled or generic", "adding wear, dirt and damage", "capturing photo or scan textures"]
related: [materials-and-lookdev.md, hard-surface.md, environment-art.md, procedural-and-real-time.md, topology-and-deformation.md]
---

# UVs, baking, texturing and surface storytelling

Textures are where an object's history becomes visible. The best texture artists ask what the object has been through and rebuild the natural processes that would have marked it, in layers, at the scale it will be seen. UVs and bakes are the plumbing that lets that story survive mip-maps, LODs and engines.

## Tier 1 · Master principles

### 3DA-TEX-01 · Decide what the object has been through, then texture that history
**Rule:** Write the object's story (age, use, environment, care) before texturing, and keep every mark consistent with it.
**Why:** Celia Hogan keeps thinking about an object's narrative so wear and blemishes show its history and character. Michel Kooper (PUBG) embeds story through prop, decal and VFX placement so players piece the scene together.
**Apply:** In one sentence: who used it, how, where, for how long. Then place wear where that use happens (handles, edges, contact points) and nowhere it couldn't.
**Source:** Celia Hogan, 80 Level, [link](https://80.lv/articles/building-hand-painted-projects-with-modern-tools) · secondary; Michel Kooper, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-TEX-02 · Observe the natural process and rebuild it
**Rule:** Study how rust forms, water stains run and debris collects, and reproduce the process rather than a generic grunge.
**Why:** Jacob Norris (Naughty Dog environment texture artist) studies how rust forms, water leaves stains and leaves pile in corners, then builds procedural techniques that mimic those effects.
**Apply:** For each wear type, find reference that shows where and why it happens (drip lines below bolts, rust in crevices, polish on handles) and mask accordingly.
**Source:** Jacob Norris, 80 Level (2016), [link](https://80.lv/articles/materials-sculpting-for-games-with-jacob-norris) · verified

### 3DA-TEX-03 · Build age from many subtle layers
**Rule:** Layer many low-opacity passes of dust, dirt and wear instead of one strong grunge.
**Why:** Chris Hodgson (Naughty Dog) builds age gradually with many subtle passes of light dust and dark dirt at low opacity, from the largest forms down to pores.
**Apply:** Cap each wear layer's opacity low and stack several of different scales. If one layer is obvious on its own, it is too strong.
**Source:** Chris Hodgson, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-TEX-04 · Get the base material right before any wear
**Rule:** Settle base colour, metalness and roughness values for each material before adding detail and damage.
**Why:** Enrico Tammekänd starts from mid-grey and the height map, and settles albedo before other maps. Wear on top of wrong base values just multiplies the error.
**Apply:** Check each base material in neutral lighting against measured ranges (3DA-MAT-03) before the first wear layer.
**Source:** Enrico Tammekänd, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Wes McDermott, *The PBR Guide Part 2*, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified

### 3DA-TEX-05 · Judge textures in context and at viewing distance
**Rule:** Evaluate textures on the real asset in a small scene at real distance, never only on a material ball.
**Why:** Eric Wiley (Blizzard) warns material balls hide tiling and distance problems; Alex Beddows builds a small scene to test tiling, distance readability and hierarchy; Ana Rodriguez judges materials in the engine where they live. Glauco Longhi plans how materials read from a distance.
**Apply:** Keep a test scene with the real lighting and camera distances. Check textures there at 100% and at gameplay distance before calling them done.
**Source:** Eric Wiley, Alex Beddows and Ana M Rodriguez, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Glauco Longhi, 80 Level (2016), [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified

## Tier 2 · Advanced technique

### 3DA-TEX-06 · Keep texel density consistent, with small deliberate boosts
**Rule:** Hold one texel density across an asset set, raise it modestly for hero parts, and pick values that map cleanly to trims and tiles.
**Why:** Polycount practitioners keep density uniform most of the time and give important parts roughly 25% more. A common third-person game value is 5.12 px/cm (a 2K texture over 4 m), with dimensions chosen to transfer to trims, such as 2 x 2 m.
**Apply:** Set density with a checker and a density tool before packing. Document the project value for the team.
**Source:** Polycount thread *Texel density from A to Z*, [link](https://polycount.com/discussion/236654/udim-texture-sets-texel-density-what-is-it-and-why-is-it-analysis-from-a-to-z) · community; 80 Level, *Post-Apocalyptic Metro*, [link](https://80.lv/articles/making-a-post-apocalyptic-metro-in-substance-3ds-max-marmoset) · community
**See also:** 3DA-PRO-10

### 3DA-TEX-07 · Fear stretching more than seams
**Rule:** Accept extra seams to get flat, even UVs in key areas, and hide seams along natural breaks and away from main views.
**Why:** Blender Studio's UV guide says stretching and uneven texel density are bigger problems than seams; Polycount advice is not to minimise seams so far that texturing suffers.
**Apply:** Turn on area and angle stretch overlays and fix anything beyond green. Put seams on material breaks, hard edges and the side away from camera.
**Source:** Blender Studio, *A UV Unwrapping Guide*, [link](https://studio.blender.org/blog/a-uv-unwrapping-guide/) · secondary; Polycount, *Help needed with UVW Unwrapping*, [link](https://polycount.com/discussion/128149/help-needed-with-uvw-unwrapping) · community

### 3DA-TEX-08 · Split UVs at every hard edge on baked assets
**Rule:** Wherever the low-poly has a hard edge or smoothing split, make a UV seam.
**Why:** The Polycount wiki: split the UVs for every hard edge for tangent-space bakes; otherwise you get gradients and seams along the split.
**Apply:** Use the DCC's "seams from hard edges" or "flatten by smoothing group" before packing.
**Source:** Polycount wiki, *Normal map*, [link](https://wiki.polycount.com/wiki/Normal_map) · community

### 3DA-TEX-09 · Straighten shells and align them to the pixel grid
**Rule:** Straighten UV shell borders and align panels horizontally or vertically.
**Why:** Straight shell edges reduce visible seams on generated LODs and aliasing at lower mips; aligned panels let decals and graphic lines follow the pixel grid (Polycount wiki and threads).
**Apply:** Straighten long thin strips (cables, trims, rims) even at slight distortion cost. Orient islands upright and group related parts.
**Source:** Polycount wiki, *Texture Coordinates*, [link](https://wiki.polycount.com/wiki/Texture_Coordinates) · community; Polycount AAA hero prop breakdown, [link](https://polycount.com/discussion/237029/breakdown-of-the-aaa-pipeline-for-game-ready-realistic-hero-props) · community

### 3DA-TEX-10 · Pad for the smallest mip, not the full-size texture
**Rule:** Leave enough padding between shells that they don't bleed at low mip levels.
**Why:** Each mip level averages neighbouring pixels (four into one), so shells that look separated at full size bleed into each other at distance.
**Apply:** Use the project's padding table for each texture size, and preview the texture at its lowest mips before signing off.
**Source:** Polycount thread, [link](https://polycount.com/discussion/145561/looking-for-uv-unwrapping-packing-critique) · community; Polycount wiki, [link](https://wiki.polycount.com/wiki/Texture_Coordinates) · community

### 3DA-TEX-11 · Size sculpted detail for the bake
**Rule:** Judge every sculpted detail against the object's size and final texture resolution, and remove what turns sub-pixel.
**Why:** Longhi found details that look great up close in the sculpt often become noise when baked at 2K or 4K and seen from distance. Hodgson leaves out detail that ends up sub-pixel in engine.
**Apply:** Test-bake at final resolution and view at real distance before finishing the sculpt. Exaggerate or simplify small forms until they read.
**Source:** Longhi, [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified; Hodgson, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified
**See also:** 3DA-HSM-14

### 3DA-TEX-12 · Bake hygiene: cage, explode, match shapes
**Rule:** Use an enclosing cage, separate intersecting parts for the bake, and keep low and high shapes close.
**Why:** The Polycount wiki: nearby or interpenetrating parts capture each other's surfaces unless exploded; waviness usually comes from mismatched low and high shapes, which subdividing or adjusting the low-poly reduces.
**Apply:** Explode by a fixed offset (or use bake groups), bake, then move parts back. Fix wavy lines in the low-poly, not by painting the normal map.
**Source:** Polycount wiki, *Normal map*, [link](https://wiki.polycount.com/wiki/Normal_map) · community

### 3DA-TEX-13 · Strip low frequencies from grunge so it tiles
**Rule:** Treat default grunge maps as raw material, remove their low-frequency blotches, and warp noise to follow form.
**Why:** Hodgson filters low frequencies out of default grunge because it tiles poorly; Beddows warps noise so it responds to underlying shapes instead of sitting flat.
**Apply:** High-pass or frequency-split grunge before use, and drive its placement with curvature, AO or height (Hodgson uses AO even on inverted height).
**Source:** Hodgson and Beddows, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-TEX-14 · Hand-paint what generators can't know
**Rule:** Use generators and smart masks for broad breakup, then hand-paint the storytelling marks and organic surfaces.
**Why:** Longhi hand-paints organic materials from scratch, and combines generators with hand painting for cloth and metal. Generators don't know where a hand grips or rain runs.
**Apply:** After the procedural pass, do a manual pass for every story mark in your object's history (3DA-TEX-01).
**Source:** Longhi, [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified

### 3DA-TEX-15 · Capture photo and scan sources calibrated
**Rule:** Shoot texture and scan sources with a scale reference, colour checker, custom white balance and cross-polarised light.
**Why:** Grzegorz Baran (Ubisoft Reflections) uses rulers and a colour checker for calibration, matches white balance to the light, and cross-polarises to remove glare, treating photogrammetry as one tool among many.
**Apply:** Never derive albedo from an unpolarised, uncalibrated photo; it bakes in light and specular.
**Source:** Grzegorz Baran, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-TEX-16 · Don't bake maps for a model that's still changing
**Rule:** While a model is still changing, texture with procedural or material-based methods; bake only once it's locked.
**Why:** Luiz Kruel (SideFX) suggests the material approach for models that change a lot, so you iterate without re-baking; once the model is locked and maps are baked, image-based processing is faster.
**Apply:** Ask "is this mesh locked?" before every bake. If not, use triplanar or procedural masks for now.
**Source:** Luiz Kruel, 80 Level (2018), [link](https://80.lv/articles/utilizing-procedural-toolkit-for-gamedev) · secondary

## Tier 3 · Fundamentals experts still slip on

### 3DA-TEX-17 · Lay UVs out for the next artist
**Rule:** Orient islands upright, group related parts, and prefer a manual layout for hero assets.
**Why:** The Polycount wiki notes manual layouts are still preferred in practice and read as production experience in a portfolio.
**Apply:** Put the front of a part at the top of its island and group parts by material.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Texture_Coordinates) · community

### 3DA-TEX-18 · Use the right checker for each check
**Rule:** Use a large checker for gross distortion, a fine grid for small distortion, circles to see stretch, and letters to find flipped islands.
**Why:** Each pattern reveals a different error; a single checker misses flips and subtle stretch (Polycount wiki).
**Apply:** Keep a set of checker maps and cycle through them before packing.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Texture_Coordinates) · community

### 3DA-TEX-19 · Know which pipeline you're in
**Rule:** Use UDIMs and unique high-resolution maps for film; use tiling, trims, atlases and shared textures for games.
**Why:** James Lucas (Epic) contrasts UDIM-heavy VFX assets with games' "more with less"; the Polycount wiki notes UDIMs are not a game workflow. The pipelines are converging, but memory budgets still differ.
**Apply:** Confirm the target (offline film, real-time game, real-time film) before unwrapping.
**Source:** James Lucas, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Polycount wiki, [link](https://wiki.polycount.com/wiki/Texture_Coordinates) · community

## Self-check before you ship

- [ ] Can you state the object's history, and does every mark agree with it?
- [ ] Is wear built from several subtle layers, placed where use and weather would put it?
- [ ] Were base values checked before any wear?
- [ ] Has it been judged in a real scene at real distance, not on a ball?
- [ ] Is texel density consistent and documented, with seams hidden and stretching fixed?
- [ ] Are hard edges split in UVs, shells straightened and padding safe at low mips?
- [ ] Does sculpted detail survive the bake at final resolution?

## See also

- [materials-and-lookdev.md](materials-and-lookdev.md), [environment-art.md](environment-art.md), [procedural-and-real-time.md](procedural-and-real-time.md)
- [../visual-art/edges-texture-finish.md](../visual-art/edges-texture-finish.md), [../production-design/set-dressing-and-props.md](../production-design/set-dressing-and-props.md)
