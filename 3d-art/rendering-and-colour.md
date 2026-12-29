---
id: 3DA-RND
title: Rendering, colour management and image quality
skillset: 3d-art
summary: Getting from a lit scene to a clean, filmic final image: scene-linear workflow, view transforms, exposure, HDR lighting, sampling and denoising, passes, camera effects and output.
open_when: ["renders look clipped, plasticky or 'CG'", "choosing a view transform (sRGB, Filmic, AgX, ACES)", "noise, fireflies or denoiser smearing", "deciding what to fix in render vs comp", "setting output formats"]
related: [lighting.md, materials-and-lookdev.md, stylised-and-photoreal.md, ../colour-grading/grade-structure-and-colour-management.md, ../motion-design-and-vfx/compositing-and-integration.md]
---

# Rendering, colour management and image quality

Most "CG look" problems are not modelling or lighting problems but image-formation problems: scene light pushed through a display curve that was never meant for it. Masters decide colour management first, render scene-linear, view through a tone-mapping transform, and keep the image's light ratios intact through to output. Then they spend samples where the eye will look.

## Tier 1 · Master principles

### 3DA-RND-01 · Decide colour management before anything else
**Rule:** Choose the working space and view transform at the start of a project; render scene-linear and always view through a tone-mapping transform.
**Why:** Brejon: the colour management choice affects albedo values, light exposure and lookdev. He relays Jeremy Selan (*Cinematic Color*): never view scene-linear images without an S-shaped view transform; Doug Walker (Autodesk): a simple gamma leaves low contrast and clipped highlights.
**Apply:** Lock the OCIO config, view and look before lookdev begins. Note them in the project brief.
**Source:** Christophe Brejon, *CG Cinematography* ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified
**See also:** ../colour-grading/grade-structure-and-colour-management.md

### 3DA-RND-02 · Never light through a plain sRGB curve
**Rule:** Don't use the sRGB transfer function as your render view; it forces you to fake the lighting.
**Why:** Troy Sobotka, author of Filmic Blender, says the sRGB OETF view "should be avoided at all costs for CGI work": it was built to describe displays, not render scene light, so it clips everything above display white. Brejon notes that without tone mapping artists compensate by hand, sometimes with rigs of around 50 lights. Andrew Price called Filmic the secret ingredient of photorealism for this reason.
**Apply:** In Blender use AgX (the default since 4.0, replacing Filmic) or the show's ACES view; elsewhere use the studio's filmic or ACES output transform. Re-light any scene built under plain sRGB.
**Source:** Troy Sobotka, *filmic-blender* README, [link](https://github.com/sobotka/filmic-blender) · verified; Brejon ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified; Andrew Price, Blender Guru, [link](https://andrew-price-a9bl.squarespace.com/tutorials/secret-ingredient-photorealism) · secondary; Blender 4.0 release notes, [link](https://developer.blender.org/docs/release_notes/4.0/color_management/) · secondary

### 3DA-RND-03 · One display transform for every department
**Rule:** Make surfacing, FX, lighting and comp all review through the same display transform and monitors calibrated to it.
**Why:** Brejon: everyone touching the look should share one display transform via OCIO, and test assets under both a neutral view and the show view. Schneider requires the same ACES output or show LUT for all reviews.
**Apply:** Ship the OCIO config with the project. Check every reviewer's viewer settings at kickoff.
**Source:** Brejon ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified; Arvid Schneider, CG Lounge, [link](https://cglounge.studio/journal/light-linking-lookdev-standards) · verified

### 3DA-RND-04 · Light with real dynamic range
**Rule:** Use true HDR environment captures with unclipped light sources, and keep scene values physically plausible.
**Why:** Paul Debevec's light probes record incoming light at a point as omnidirectional HDR, bracketed because real light spans huge ranges (his probes run from about 500:1 to 200,000:1). His 1998 *Rendering with Natural Light* was lit entirely this way. A clipped, low-range panorama can't carry the sun's energy.
**Apply:** Check an HDRI's peak values before use. If the sun is clipped, remove it and add a directional sun matched in angle and colour.
**Source:** Paul Debevec, *Light Probe Image Gallery*, [link](https://www.pauldebevec.com/Probes/) · verified; Debevec, *Rendering with Natural Light* (1998), [link](https://www.pauldebevec.com/RNL/) · verified

### 3DA-RND-05 · Fix persistent problems in render, use comp for the last mile
**Rule:** Send recurring issues back to surfacing and lighting; use compositing for quick notes, tests and continuity.
**Why:** Brejon: comp suits last-minute notes and continuity because it's fast, but persistent problems belong upstream, and lighting and comp should move in the same direction. He relays Alex Fry (Animal Logic): the more you cheat, the more it will feel cheated.
**Apply:** If a comp fix repeats across shots, file it as an asset or rig fix and remove the comp patch when it lands.
**Source:** Brejon ch. 9, [link](https://chrisbrejon.com/cg-cinematography/chapter-9-compositing/) · verified

## Tier 2 · Advanced technique

### 3DA-RND-06 · Check exposure with false colour and stop tests
**Rule:** Judge exposure with a false-colour view and by pushing the image several stops either way.
**Why:** Sobotka's False Colour look maps scene values to a heat map around middle grey, showing which areas clip and how much latitude remains. Brejon relays a QC habit of shifting exposure five stops and adjusting gamma to check what the range holds.
**Apply:** Before final, view false colour: skin and key surfaces near middle grey to +2, only real light sources clipping. Then push ±5 stops to look for hidden banding and crushed detail.
**Source:** Sobotka, [link](https://github.com/sobotka/filmic-blender) · verified; Brejon ch. 9, [link](https://chrisbrejon.com/cg-cinematography/chapter-9-compositing/) · verified

### 3DA-RND-07 · Let bright saturated colour roll to white
**Rule:** Use a view transform that desaturates and compresses intense colours toward white, as cameras do.
**Why:** Filmic added gamut compression so bright, saturated colours blend instead of some areas looking overexposed while others linger. Blender's 4.0 notes say AgX handles over-exposed colour better, with bright colours going toward white like real cameras. Critics note AgX can look less saturated, so grade for saturation rather than fight the transform.
**Apply:** Test a scene with saturated emissives and coloured lights. If they skew to odd hues or flat blobs, change the view transform, not the lights.
**Source:** Sobotka, [link](https://github.com/sobotka/filmic-blender) · verified; Blender 4.0 notes, [link](https://developer.blender.org/docs/release_notes/4.0/color_management/) · secondary; CG Meerkat, *Who Needs a Tonemapper?*, [link](https://cgmeerkat.gumroad.com/p/who-needs-a-tonemapper) · community

### 3DA-RND-08 · Clamp indirect for fireflies, never the image's colour ratios
**Rule:** Clamp indirect samples to tame fireflies, but avoid clamping highlights or AA so low that colour ratios break.
**Why:** Brejon clamps indirect GI (his lowest around 10) and tests AA clamps per scene, but warns that clamping highlights throws away the ratio between red, green and blue, so a warm bloom turns desaturated.
**Apply:** Raise clamp values until fireflies return, then step back. Check that warm highlights stay warm after clamping.
**Source:** Brejon ch. 1 and 9, [link](https://chrisbrejon.com/cg-cinematography/chapter-9-compositing/) · verified

### 3DA-RND-09 · Use scene-referred operations in comp
**Rule:** Grade and blend renders with scene-referred tools; avoid display-referred controls and blend modes on linear EXRs.
**Why:** Sobotka warns that Lift/Gamma/Gain and most Photoshop-style blend modes (Overlay, Screen) are display-referred and break on scene-referred renders; he recommends ASC CDL controls instead.
**Apply:** Use exposure, CDL slope/offset/power and additive or multiply merges on linear data. Do display-referred finishing only after the view transform.
**Source:** Sobotka, [link](https://github.com/sobotka/filmic-blender) · verified
**See also:** ../motion-design-and-vfx/compositing-and-integration.md

### 3DA-RND-10 · Iterate with passes, then carry values back
**Rule:** Use AOVs and light path expressions to rebalance quickly in comp, then copy the chosen values back into the render.
**Why:** Brejon tests light colour and exposure through LPEs in Nuke in real time, then copies final values back to the renderer, so the final frame comes from a physically consistent render.
**Apply:** Render per-light or per-lobe LPEs for look tests. Once approved, bake the changes into lights and re-render.
**Source:** Brejon ch. 8 and 9, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-shot-lighting/) · verified

### 3DA-RND-11 · Denoise with guides, and never trust a single frame
**Rule:** Feed the denoiser albedo and normal passes, find the lowest clean sample count on the hardest frame, and check results in motion.
**Why:** Practitioners report denoisers oversmooth hair, foliage and thin wires first and can't recover detail that was never sampled; frame-by-frame denoisers like Open Image Denoise are not temporally stable, so low samples flicker.
**Apply:** Render the hardest frame at three or four sample counts with final denoise settings, pick the lowest that holds detail at 100%, add margin, then play 10-20 frames. Use animated seeds and temporal denoising for sequences.
**Source:** Super Renders Farm, *Blender Denoise Too Smooth?*, [link](https://superrendersfarm.com/article/blender-denoise-too-smooth) · community; iRender, *Cycles Denoising for Animation*, [link](https://irendering.net/blender-cycles-denoising-animation-oidn-optix/) · community

### 3DA-RND-12 · Test sampling on consecutive frames before propagating
**Rule:** Approve sampling and noise on at least three consecutive frames before rolling settings to a sequence.
**Why:** Brejon tests sampling on three consecutive frames because noise and flicker only show over time.
**Apply:** Make three-frame noise tests part of the master-rig approval.
**Source:** Brejon ch. 5, [link](https://chrisbrejon.com/cg-cinematography/chapter-5-master-lighting/) · verified

### 3DA-RND-13 · Add camera flaws sparingly, from photographic reference
**Rule:** Use lens distortion, chromatic aberration, flare and depth of field only as much as matching real photographs justifies.
**Why:** Price: professional photos usually remove chromatic aberration and distortion, flares are overused, and too much depth of field makes a scene look like a miniature. Brejon also warns heavy DOF gives a tilt-shift look.
**Apply:** Put a real photo of a similar subject beside your render and match its flaws, no more.
**Source:** Andrew Price, Blender Guru, [link](https://www.blenderguru.com/posts/achieving-photorealism-in-blender) · verified; Brejon ch. 8, [link](https://chrisbrejon.com/cg-cinematography/chapter-8-shot-lighting/) · verified

### 3DA-RND-14 · Apply lens effects globally and consistently
**Rule:** Run glow and lens effects as one node over the whole image, without masks or per-shot tweaks.
**Why:** On *Lego Batman*, Alex Fry's lens node was applied linearly to the whole image; Brejon adds that if a shot lacks glow or flare, the lighting probably lacks energy.
**Apply:** Build one lens gizmo for the show. If a shot needs more glow, raise the light, not the glow.
**Source:** Brejon ch. 9, [link](https://chrisbrejon.com/cg-cinematography/chapter-9-compositing/) · verified

### 3DA-RND-15 · Move the virtual camera like a physical one
**Rule:** Give CG cameras the lenses, motion limits and framing a real crew could achieve.
**Why:** Price's BCON 2022 talk holds *Toy Story 4* up as getting photorealism right partly through camera behaviour: anamorphic bokeh, no impossible whip-arounds, action framed like aerial footage.
**Apply:** Before animating a camera, decide what rig would shoot it (dolly, crane, drone, handheld) and keep its moves within that.
**Source:** Andrew Price, *The Secrets of Photorealism* (BCON 2022), [link](https://www.youtube.com/watch?v=Z8AAX-ENWvQ) and summary, [link](https://note.com/zerodot/n/n213e1a1c608b) · secondary

### 3DA-RND-16 · Render darker, then expose up for control
**Rule:** For real-time portraits and stills, set exposure a stop or two below the final and bring it back in post.
**Why:** Longhi renders realtime portraits about one or two stops under the final so specular, reflections, shadows and highlights are easier to control before finishing.
**Apply:** Lock a lower working exposure, then do the final lift in one place (camera exposure or grade) so all elements move together.
**Source:** Glauco Longhi, 80 Level (2016), [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified

## Tier 3 · Fundamentals experts still slip on

### 3DA-RND-17 · Know that "linear" is not a colour space
**Rule:** Specify primaries, white point and transfer function when naming a working space.
**Why:** Brejon: linear is a transfer function; a colour space also needs primaries and a white point. Working scene-linear doesn't remove gamut limits.
**Apply:** Write the full name ("ACEScg", "Linear Rec.709/sRGB primaries") in file names and briefs.
**Source:** Brejon ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified

### 3DA-RND-18 · Output half-float EXR, full float for data
**Rule:** Write beauty and lighting AOVs as 16-bit half-float EXR, and depth or position data as 32-bit.
**Why:** Brejon recommends half float for images, 32-bit for data AOVs, and DWAB compression, which often makes EXRs lighter than TGA, TIF or PNG.
**Apply:** Set this as the studio default so no one renders 8-bit for comp.
**Source:** Brejon ch. 1, [link](https://chrisbrejon.com/cg-cinematography/chapter-1-color-management/) · verified

## Self-check before you ship

- [ ] Is the working space and view transform locked and shared with every department?
- [ ] Was it lit and reviewed through a tone-mapping view, never plain sRGB?
- [ ] Does false colour show key surfaces in range and only true sources clipping?
- [ ] Do saturated highlights roll off cleanly without hue skews?
- [ ] Are clamps and denoising preserving colour ratios and fine detail, checked in motion?
- [ ] Are comp fixes temporary, with recurring ones sent upstream?
- [ ] Are camera flaws and lens effects matched to photographic reference and applied globally?
- [ ] Is output half-float EXR with data in full float?

## See also

- [lighting.md](lighting.md), [materials-and-lookdev.md](materials-and-lookdev.md), [stylised-and-photoreal.md](stylised-and-photoreal.md)
- [../colour-grading/grade-structure-and-colour-management.md](../colour-grading/grade-structure-and-colour-management.md), [../motion-design-and-vfx/compositing-and-integration.md](../motion-design-and-vfx/compositing-and-integration.md)
