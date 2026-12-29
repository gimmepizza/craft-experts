---
id: 3DA-HSM
title: Hard-surface modelling and design
skillset: 3d-art
summary: Designing and building mechanical, architectural and manufactured objects that look functional, heavy and well made, from blockout and booleans to support loops, bevels, mid-poly and bake prep.
open_when: ["designing a mech, vehicle, weapon or prop", "subdivision smoothing artifacts", "choosing booleans vs subd vs mid-poly", "a hard-surface model looks fake or toy-like", "building a kitbash library"]
related: [form-and-shape.md, topology-and-deformation.md, uvs-and-texturing.md, procedural-and-real-time.md, ../production-design/set-dressing-and-props.md]
---

# Hard-surface modelling and design

Hard-surface work is industrial design first and modelling second. The masters start from how a thing is built and operates, get its big shapes flowing, and only then worry about topology. The difference between great and good is believability: each part looks like it was manufactured, bolted on and used.

## Tier 1 · Master principles

### 3DA-HSM-01 · Start from how a real thing is built and operates
**Rule:** Base every design on functioning technology and answer how it is built, how it works, what makes it useful and what could be improved.
**Why:** Vitaly Bulgarov (Terminator, StarCraft 2 and real robot designs) treats any working object, past or present, as the starting point for futuristic design, and keeps studying function even for entertainment work. Fans describe Tor Frick's designs as layered so each part seems to work.
**Apply:** Before modelling, write a one-line function for every major part (hinge, intake, actuator, mount). Cut or redesign parts that have none.
**Source:** Vitaly Bulgarov, Gnomon Workshop interview, [link](https://thegnomonworkshop.com/blog/vitaly-bulgarov/) · verified; Bulgarov, New Atlas, [link](https://newatlas.com/vitaly-bulgarov-interview-giant-korean-mech-suit/47100/) · secondary; *Tor Frick: Styling the Unknown*, Futurpunk, [link](https://futurpunkstudio.wixsite.com/futurpunk/post/tor-frick-styling-the-unknown) · community

### 3DA-HSM-02 · Shape flow and a clean overall form beat surface detail
**Rule:** Make the big shapes flow and the overall design clean before any panel lines or greebles.
**Why:** Bulgarov names two common mistakes: being detail-oriented while ignoring how shapes flow, and designing a cool look for its own sake instead of serving function and authenticity.
**Apply:** Render the model as one flat colour with no bevels or detail. If it isn't already a convincing object, the detail won't save it.
**Source:** Bulgarov, CG Channel (2013), [link](https://www.cgchannel.com/2013/09/10-questions-for-ace-mech-creator-vitaly-bulgarov/) · secondary
**See also:** 3DA-FRM-01

### 3DA-HSM-03 · Cluster detail and leave rest areas
**Rule:** Divide big volumes into sections, then add detail in dense clusters separated by plain surfaces.
**Why:** Homogeneous detail is boring. The *Lost and Found* artist blocks big volumes, divides them, then deliberately creates areas of rest and dense detail, noting that functional details and cosmetic ones both matter but aren't interchangeable. Teachers summarise it as about 70% rest to 30% detail.
**Apply:** Mark rest areas on a screenshot before detailing. Protect them from greebles, and keep functional details near where function happens (joints, ports, mounts).
**Source:** *Lost and Found*, BlenderNation (2019), [link](https://www.blendernation.com/2019/01/14/behind-the-scenes-lost-and-found/) · community; Blender Bros, [link](https://s3.amazonaws.com/kajabi-storefronts-production/file-uploads/sites/173317/themes/2153141327/downloads/07cb0c-c647-f26f-4d53-c61b3dfaf4ba_Design_Principles_PDF.pdf) · community

### 3DA-HSM-04 · Reuse a hardware vocabulary like real manufacturers do
**Rule:** Build a library of generic parts and surface details and reuse them across a family of designs.
**Why:** Bulgarov notes that real military vehicles share hooks, attachments and hardware across tanks and helicopters, so a reused library adds authenticity as well as speed. He began his library around 2007, and on StarCraft 2 real tank details went onto a sci-fi siege tank. Jama Jurabaev stresses a well-prepared asset library for fast keyframes.
**Apply:** Keep a kitbash file of fasteners, hinges, vents and cable ends at consistent real scale. Reuse the same few families across one design so it reads as one maker's product.
**Source:** Bulgarov, *Black Phoenix* blog (2013), [link](http://vitalybulgarov.blogspot.com/2013/03/black-phoenix-project.html) · secondary; Bulgarov, [link](https://thegnomonworkshop.com/blog/vitaly-bulgarov/) · verified; Jama Jurabaev, Gnomon, [link](https://thegnomonworkshop.com/blog/creating-keyframe-illustrations-for-film/) · verified

### 3DA-HSM-05 · Make heavy things look heavy
**Rule:** Give massive objects solid, wide masses rather than a skeletal frame of thin parts.
**Why:** On the Korean mech suit, Bulgarov's hard part was keeping the solid look we expect from a heavy figure while the real machine stayed light, so he chose a wider design for visual weight.
**Apply:** Compare the area of solid masses to open framework in silhouette. If it looks like scaffolding, merge parts into larger plates and widen the base.
**Source:** Bulgarov, New Atlas, [link](https://newatlas.com/vitaly-bulgarov-interview-giant-korean-mech-suit/47100/) · secondary

## Tier 2 · Advanced technique

### 3DA-HSM-06 · Block out every major shape at real scale first
**Rule:** Block out all primary shapes at real-world scale with snapping before adding any support geometry.
**Why:** FrankPolygon's widely used Polycount write-ups show that settled forms make support loop placement and topology routing much easier.
**Apply:** Set scene units, snap to grid, and model primitives for every major part. Review proportion before any bevel.
**Source:** FrankPolygon, Polycount sketchbook, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community

### 3DA-HSM-07 · Explore non-destructively, commit destructively
**Rule:** Keep booleans live while designing, then apply and clean them once the shape is decided.
**Why:** Tor Frick uses procedural and non-destructive boolean tools to explore designs fast, aiming to blur concept and production art. FrankPolygon warns against overcomplicated unapplied boolean stacks in production, and Bulgarov uses "dirty" booleans and knife cuts to get shapes quickly.
**Apply:** Use live booleans until design sign-off. Then apply, clean n-gons around the cuts, and route support geometry.
**Source:** Tor Frick, Foundry feature *Design Without Limits*, [link](https://www.magzter.com/stories/6242/370063/5d779cafc0773) · secondary; FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community; Bulgarov, [link](http://vitalybulgarov.blogspot.com/2013/03/black-phoenix-project.html) · secondary

### 3DA-HSM-08 · Put support loops at shape boundaries, simplify the flats
**Rule:** Spend support edges where shapes change, and let flat areas absorb topology changes.
**Why:** FrankPolygon: loops around shape boundaries hold the forms; flat areas tolerate poles, triangles and terminations without visible artifacts.
**Apply:** Route any messy topology into flat panels. Keep curved areas and their edges clean and evenly spaced.
**Source:** FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community

### 3DA-HSM-09 · Match segment counts where curved shapes meet
**Rule:** Choose cylinder segment counts so intersecting geometry lands between existing segments.
**Why:** Matching adjacent geometry matters more than using a conventional even number; mismatches force pinching where shapes join.
**Apply:** Before cutting a pipe into a cylinder, count where the intersection's edges will land and adjust segments on both parts.
**Source:** FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community

### 3DA-HSM-10 · Fix smoothing by fixing spacing, not by adding density
**Rule:** When subdivision shows wobbles, even out segment spacing and stop support loops pulling curved walls before adding geometry.
**Why:** FrankPolygon finds most artifacts come from uneven spacing and support loops distorting cylinder walls, not low density. Minor artifacts out of view are often acceptable.
**Apply:** Check curvature with a reflective matcap. Fix the worst artifacts in camera view and accept small ones elsewhere.
**Source:** FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community

### 3DA-HSM-11 · Use consistent, deliberate bevel widths
**Rule:** Generate support edges with bevel modifiers for consistent widths, and choose width to match material and scale.
**Why:** Bevel modifiers give even, adjustable edge widths faster than sliding loops by hand (FrankPolygon). Bevel width signals material: crisp machined metal versus soft cast or moulded parts.
**Apply:** Define two or three bevel widths per asset (sharp, medium, soft) by material, and apply them consistently.
**Source:** FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community; 80 Level, [link](https://80.lv/articles/tools-and-tips-for-hard-surface-modeling-in-blender-2-8) · community
**See also:** 3DA-FRM-09

### 3DA-HSM-12 · Don't trust creases across a pipeline
**Rule:** Use holding edges rather than crease weights when a model must move between applications, and test the full pipeline early.
**Why:** The Polycount wiki warns crease weights usually only work inside the original package, so intent can be lost on export.
**Apply:** Export a test asset through every tool it will touch (sculpt, bake, engine, renderer) before committing to creases.
**Source:** Polycount wiki, *Subdivision Surface Modeling*, [link](https://wiki.polycount.com/wiki/Subdivision_Surface_Modeling) · community

### 3DA-HSM-13 · Choose mid-poly when the bake isn't buying anything
**Rule:** For many real-time assets, model a mid-poly mesh with bevels and face-weighted normals instead of a high-to-low bake.
**Why:** Studios such as Angelic use mid-poly to avoid building every mesh twice; weighted normals give clean shading and connected UV shells give better texel density. The Polycount wiki notes the cost: bevels add long thin triangles that can hurt performance.
**Apply:** Use mid-poly for large, simple, tiling-textured or trim-sheet assets. Keep high-to-low bakes for small, dense or organic detail.
**Source:** Malte Resenberger-Loosmann, 80 Level, [link](https://80.lv/articles/creating-assets-within-the-mid-poly-workflow-in-ue5) · community; Polycount wiki, *Face weighted normals*, [link](https://wiki.polycount.com/wiki/Face_weighted_normals) · community
**See also:** 3DA-PRO-11

### 3DA-HSM-14 · Build high and low from one base, and tune details for the bake
**Rule:** Derive both high-poly and low-poly from one editable base, and simplify or slightly exaggerate small details so they bake cleanly.
**Why:** FrankPolygon reports large time savings from one shared base. Tiny details often turn to noise at the final texture size, so they need to be sized for the bake.
**Apply:** Keep the base in a non-destructive state. Test-bake early at final resolution and adjust detail size before polishing.
**Source:** FrankPolygon, [link](https://forums.polycount.com/discussion/221392/sketchbook-frank-polygon/p1) · community
**See also:** 3DA-TEX-11

### 3DA-HSM-15 · For concept models, work dirty and communicate
**Rule:** When the model serves a concept or keyframe, prioritise speed and clarity of the idea over clean topology.
**Why:** Jurabaev puts creative efficiency ahead of technical perfection and uses time limits to sharpen communication; at Lucasfilm, concept teams project renders onto planes or grab lighter kitbash pieces because hero assets are too heavy to iterate with.
**Apply:** Decide at the start whether a model is for concept or production. For concept, allow intersecting parts, booleans and paint-overs; never let cleanliness slow the idea.
**Source:** Jurabaev, Gnomon, [link](https://thegnomonworkshop.com/blog/creating-keyframe-illustrations-for-film/) · verified; LightBox Expo Star Wars panel, Laughing Place, [link](https://www.laughingplace.com/entertainment/art-of-star-wars-lucasfilm-design-panel/) · secondary

## Tier 3 · Fundamentals experts still slip on

### 3DA-HSM-16 · Time-box each step
**Rule:** Break a model into small steps, set a timer for each, and log how long unfamiliar tasks take.
**Why:** Bulgarov uses timers and a stopwatch to learn how long tasks really take and to spot approaches that turn into time sinks.
**Apply:** Note start and end times for blockout, booleans, cleanup and bake prep on your next asset; compare with the next one.
**Source:** Bulgarov, [link](https://thegnomonworkshop.com/blog/vitaly-bulgarov/) · verified

### 3DA-HSM-17 · Keep geometry clean enough to survive downstream
**Rule:** Remove T-vertices, doubled or flipped faces, hidden internal faces and stray vertices before handing off.
**Why:** The Polycount wiki lists these as the errors that break bakes, shading and engines, and they are easy to leave behind after boolean work.
**Apply:** Run a mesh-cleanup and non-manifold check after every applied boolean and before export.
**Source:** Polycount wiki, *Topology*, [link](https://wiki.polycount.com/wiki/Topology) · community

## Self-check before you ship

- [ ] Can you state the function of every major part?
- [ ] Does the flat, detail-free version already read as a convincing object?
- [ ] Is detail clustered, with protected rest areas?
- [ ] Does the hardware vocabulary look like one manufacturer's?
- [ ] Do heavy objects read as solid mass, not scaffolding?
- [ ] Are bevel widths consistent per material, and scale cues sized to a human?
- [ ] Is smoothing clean in camera view, with spacing fixed before density added?
- [ ] Have you test-exported and test-baked through the real pipeline?

## See also

- [form-and-shape.md](form-and-shape.md), [topology-and-deformation.md](topology-and-deformation.md), [uvs-and-texturing.md](uvs-and-texturing.md), [procedural-and-real-time.md](procedural-and-real-time.md)
- [../production-design/set-dressing-and-props.md](../production-design/set-dressing-and-props.md), [../craft-and-making/README.md](../craft-and-making/README.md)
