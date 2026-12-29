---
id: 3DA-MAT
title: Materials and look development
skillset: 3d-art
summary: Building physically plausible, art-directable materials and validating them in a calibrated lookdev setup so assets hold up in every shot, including skin, metals, liquids and material blending.
open_when: ["setting up a lookdev turntable", "a material looks plastic, CG or wrong in some lights", "PBR values and metalness questions", "skin shading", "every shot needs a material tweak"]
related: [uvs-and-texturing.md, lighting.md, rendering-and-colour.md, stylised-and-photoreal.md, character-art.md, ../colour-grading/look-development.md]
---

# Materials and look development

Look development is where an asset's surface is made true once, so lighting never has to cheat for it. Masters calibrate against measured values and real references, test under several lights, and fix problems in the material rather than per shot. Physically based doesn't mean artless: the roughness map is where the story lives.

## Tier 1 · Master principles

### 3DA-MAT-01 · Fix it in the material, not in every shot
**Rule:** When the same tweak (more spec, less SSS, extra light) is needed shot after shot, fix the asset upstream.
**Why:** Christophe Brejon: if specular, subsurface or indirect needs tweaking on every shot, the problem is the surfacing, not the lights. Arvid Schneider (Image Engine) calls per-object light linking a symptom of upstream problems like albedo too dark or roughness wrong; linking more than about 10% of shots means the asset is wrong.
**Apply:** Log every per-shot material fix. Any fix that appears in three shots goes back to lookdev.
**Source:** Christophe Brejon, *CG Cinematography* ch. 5, [link](https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/) · verified; Arvid Schneider, CG Lounge (2026), [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified

### 3DA-MAT-02 · Validate under several calibrated lights, then in the shot
**Rule:** Test every asset under harsh sun, overcast and neutral studio light with grey and chrome spheres and a colour chart in frame, then check it in real shot lighting.
**Why:** Schneider: if an asset only looks right under one setup, the values are wrong; sun exposes roughness, terminator and SSS problems, overcast exposes albedo. Neutral turntables can still hide failures that appear in scene lighting.
**Apply:** Build a lookdev scene with a calibrated neutral HDRI, a 3:1 or 4:1 key-to-fill, an 18% grey sphere, chrome sphere and Macbeth chart. Record all values.
**Source:** Schneider, [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified; Vancouver Film School, *Look Dev Artist*, [link](https://vfs.edu/content/look-dev-artist) · secondary

### 3DA-MAT-03 · Keep albedo inside measured ranges and free of lighting
**Rule:** Keep non-metal albedo roughly between 30-50 and 240 sRGB, with no baked shadows or highlights.
**Why:** Wes McDermott's *PBR Guide* derives these limits from measured data and lists baked lighting and too-dark or too-bright albedo among the commonest mistakes. Brejon lists non-physical albedo as a "bad trick" that makes lighting fight the asset.
**Apply:** Run a PBR validation pass on every material. Treat any albedo below 30 sRGB (except raw metal in spec/gloss) as an error unless it's deliberate.
**Source:** Wes McDermott, *The PBR Guide Part 2* (Adobe), [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified; Brejon ch. 7, [link](https://chrisbrejon.com/cg-cinematography/chapter-7-lighting-techniques/) · verified

### 3DA-MAT-04 · Put the story in the roughness map
**Rule:** Spend your artistic effort on roughness (or gloss) variation: it carries a surface's history and condition.
**Why:** McDermott calls roughness the most artistic map, the place to show a surface's history. Andrew Price notes real surfaces vary, some areas shinier or more bumped than others.
**Apply:** Check the roughness map alone in greyscale. If it is one flat value or a single grunge, add use patterns: polish on contact points, dust in recesses, smudges on glass.
**Source:** McDermott, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified; Andrew Price, Blender Guru, [link](https://www.blenderguru.com/posts/achieving-photorealism-in-blender) · verified

### 3DA-MAT-05 · For skin, get the specular right and let albedo carry the colour
**Rule:** Calibrate subsurface to ground truth first, drive skin tone variation mainly through albedo, and spend most effort on specular response.
**Why:** On Pixar's *Soul*, Junyi Ling's team tuned SSS to ground truth before asset work and let albedo carry colour differences; Alex Marino called specular accuracy 80% of the work. DP Ian Megibben found darker skin depends more on specular for shape, while lighter skin is shaped mainly by diffuse.
**Apply:** Lock SSS settings across the cast, vary albedo per character, and review spec breakup, roughness and sheen on the darkest and lightest skin in the same lighting.
**Source:** Junyi Ling, Alex Marino and Ian Megibben, RenderMan *Cinematography with Soul*, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified
**See also:** 3DA-LGT-13

## Tier 2 · Advanced technique

### 3DA-MAT-06 · Keep metalness binary and treat coatings as dielectric
**Rule:** Use metalness 0 or 1 for raw materials; treat rust, oxide and paint as non-metal; use greys only for thin dielectric layers like dirt on metal.
**Why:** McDermott: raw metal sits around 235-255 sRGB in the metallic map; rust and paint are dielectric; marking dirt or rust as raw metal is a common error.
**Apply:** View the metallic map alone. Anything mid-grey must be explained by a thin coating; anything rusted must be black.
**Source:** McDermott, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified

### 3DA-MAT-07 · Use measured reflectance, and don't zero the specular
**Rule:** Keep raw metal reflectance at 70-100% (about 180-255 sRGB) from measured values, and leave dielectric F0 near 4% unless you know the IOR.
**Why:** McDermott: dielectrics reflect roughly 2-5%, liquids 2-4%, gemstones 5-17%; metal reflectance below 70% is a common mistake. Price's viewers report he treats turning specular down as "forbidden" for realism.
**Apply:** Use a measured chart (Lagarde's metal charts are cited by the PBR guide) for metals. To make something less shiny, raise roughness rather than lowering specular.
**Source:** McDermott, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified; Andrew Price, *The Secrets of Photorealism* (BCON 2022), viewer notes, [link](https://community.gamedev.tv/t/photorealism-by-blender-guru-andrew-price-at-the-blender-conference/213763) · community

### 3DA-MAT-08 · Start simple, then add masks
**Rule:** Begin every material with only the core maps (colour, roughness, bump, displacement), and export utility masks after the base works.
**Why:** Johnny Fehr's RenderMan making-of starts as simple as possible and only adds utility masks once a solid base exists; complexity on a wrong base is wasted.
**Apply:** Get the material right under the lookdev rig with four maps or fewer before building any mask network.
**Source:** Johnny Fehr, RenderMan *Making of Brachur*, [link](https://renderman.pixar.com/making-of-brachur) · secondary

### 3DA-MAT-09 · Avoid gratuitous specular; let reflections show the sources
**Rule:** Don't add highlights for sparkle; let reflection of real or environment sources shape the surface.
**Why:** Calahan notes specular highlights are a cheat and gratuitous ones look plastic, while environment maps often convey light sources more convincingly.
**Apply:** Replace isolated spec-only lights with area lights or emissive cards that appear in reflections where the set would have them.
**Source:** Sharon Calahan, *Storytelling Through Lighting*, SIGGRAPH '96, [link](https://archive.org/stream/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics/Pixel_Cinematography_-_A_Lighting_Approach_for_Computer_Graphics_djvu.txt) · verified

### 3DA-MAT-10 · Use the standard shader and document the values
**Rule:** Build on the show's standard shading model (OpenPBR, Standard Surface, or the mandated one) with no custom hacks, and write the lookdev values down.
**Why:** Schneider requires standard shaders, one display transform for all reviews, and documented key intensity, fill ratio, HDRI rotation and camera, so results are reproducible across artists.
**Apply:** Keep a lookdev sheet per asset: shader, maps, key values and lighting setup used for approval.
**Source:** Schneider, [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified

### 3DA-MAT-11 · Blend materials with height and vertex data, keep counts low
**Rule:** Mix materials using height information, vertex colour or alpha, decals and trims rather than unique textures everywhere.
**Why:** Jonathan Benainous (Naughty Dog) recommends height-based blends and vertex-alpha variation; Javier Perez keeps material counts low while preserving blend fidelity; Brian Recktenwald uses displacement so transitions fade naturally through geometry.
**Apply:** Give each tiling material a height map built for blending, and test the blend at the edges where two materials meet.
**Source:** Jonathan Benainous and Javier Perez, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Brian Recktenwald, 80 Level, [link](https://80.lv/articles/crafting-incredible-materials-for-games) · secondary

### 3DA-MAT-12 · Shade in the scene, not in isolation
**Rule:** Develop looks in shot or scene context wherever the renderer allows interactive preview.
**Why:** Fast interactive renderers let artists shade objects in the context of their scenes and get approval with a perceptually matching final; Pixar's Harsh Agrawal notes faster iteration lets lookdev focus on art and experiment more.
**Apply:** After turntable approval, check the asset in two real shots (the widest and the closest) before calling lookdev final.
**Source:** fxguide, *Pixar RenderMan lookdev and XPU*, [link](https://www.fxguide.com/fxfeatured/pixar-renderman-lookdev-and-xpu/) · secondary; Harsh Agrawal, RenderMan, [link](https://renderman.pixar.com/featured-artists/harsh-agrawal) · secondary

### 3DA-MAT-13 · Test lookdev on the real prop, with in-engine blends
**Rule:** Present and test materials on a real prop or environment piece, including the vertex-blend variants used in engine.
**Why:** Tammekänd shows multiple presets that can be vertex blended in engine and presents on a real prop, not just a sphere; spheres can't show scale, tiling or blending.
**Apply:** For every material delivered, include one real-asset render and one blend test.
**Source:** Tammekänd, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified
**See also:** 3DA-PRE-03

## Tier 3 · Fundamentals experts still slip on

### 3DA-MAT-14 · AO belongs in its own channel, with a real-time exception
**Rule:** Keep ambient occlusion out of albedo and supply it separately; if you add some to colour or roughness for flat-lit readability, do it knowingly.
**Why:** McDermott: AO is a separate channel that affects diffuse only. Derk Elshof (Ubisoft Massive) adds AO to both colour and roughness so materials stay readable in flat lighting. The first view is physically correct; the second serves game cases where GI is weak.
**Apply:** Default to a separate AO map. Only bake AO into colour for assets that will sit in flat or unshadowed lighting, and keep it subtle.
**Source:** McDermott, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified; Derk Elshof, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-MAT-15 · Watch metal edges at low texel density
**Rule:** Give metal-to-dielectric transitions enough texel density, or expect white or black fringes.
**Why:** McDermott: low density causes white fringes in metal/roughness and black fringes in specular/glossiness at metal edges.
**Apply:** Inspect chipped-paint edges at the lowest mip the asset will use.
**Source:** McDermott, [link](https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2) · verified

### 3DA-MAT-16 · Do lookdev through the show's view transform
**Rule:** Judge materials only through the same display transform lighting and comp will use.
**Why:** Brejon: colour management affects albedo values, light exposure and lookdev, and everyone touching the look should share one display transform. A material tuned under a different view will shift downstream.
**Apply:** Confirm the OCIO config and view before the first lookdev render.
**Source:** Brejon ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified
**See also:** 3DA-RND-03

## Self-check before you ship

- [ ] Does it look right under sun, overcast and studio, with grey, chrome and chart matching reference?
- [ ] Is albedo in measured range with no baked light?
- [ ] Is the metallic map binary except for thin coatings?
- [ ] Does the roughness map tell the surface's story?
- [ ] Are skin SSS values shared across the cast, with spec carefully tuned?
- [ ] Has it been checked in a real shot and through the show's view transform?
- [ ] Are lookdev values written down?

## See also

- [uvs-and-texturing.md](uvs-and-texturing.md), [lighting.md](lighting.md), [rendering-and-colour.md](rendering-and-colour.md), [character-art.md](character-art.md)
- [../colour-grading/look-development.md](../colour-grading/look-development.md) for the grading meaning of "look"
