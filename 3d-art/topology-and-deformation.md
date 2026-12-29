---
id: 3DA-TOP
title: Topology and deformation
skillset: 3d-art
summary: Building edge flow that deforms well, subdivides cleanly and shades correctly, for film characters, game assets and sculpt bases, and handing it off to rigging.
open_when: ["retopologising a sculpt", "a character pinches or collapses when posed", "planning face loops for blendshapes", "deciding poly budget and density", "subdivision dimples or shading artifacts"]
related: [sculpting-and-anatomy.md, character-art.md, hard-surface.md, uvs-and-texturing.md, ../animation/README.md]
---

# Topology and deformation

Topology is the invisible craft that decides whether a model moves, subdivides and shades well. The term "edge loop" itself was coined by Bay Raitt in 1999 to describe loops that mimic the muscles beneath them. Great topology is planned around motion and silhouette; good topology is merely clean.

## Tier 1 · Master principles

### 3DA-TOP-01 · Make the loops mimic the muscles and the motion
**Rule:** Route edge loops along the muscle structure and the direction of movement, so moving a loop is like moving the muscle under it.
**Why:** Raitt and Minter call defining a topology of such edge loops the key: well-matched loops give more realistic movement, contour and silhouette. On faces this means loops following the orbicularis oculi around the eyes and orbicularis oris around the mouth.
**Apply:** Before retopologising, draw the main loops on the sculpt (eyes, mouth, nasolabial fold, shoulders, hips) and build the mesh along them.
**Source:** Bay Raitt and Greg Minter, *Digital Sculpture Techniques* (1999), [link](http://www.theminters.com/misc/articles/derived-surfaces/index.htm) · verified; Wikipedia, *Edge loop*, [link](https://en.wikipedia.org/wiki/Edge_loop) · secondary

### 3DA-TOP-02 · Spend your care where it deforms most
**Rule:** Concentrate loop planning and density at hips, shoulders and armpits, mouth corners and cheeks, knees, elbows and hands.
**Why:** The Polycount wiki's core rule is that topology is most important where the model deforms most; elsewhere you can be economical.
**Apply:** Mark high-deformation zones in colour on the sculpt. Budget polygons there first and simplify rigid areas.
**Source:** Polycount wiki, *Topology*, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-03 · Pose it to the extremes before you commit
**Rule:** Test the mesh through its full range of motion before UVs, textures or polish.
**Why:** Raitt and Minter push limbs fully up, out and back to expose shearing and intersecting faces around joints: the control mesh must accommodate a full range of motion. Face-rigging studios likewise test squint, lid slide and brow volume before sign-off.
**Apply:** Apply a quick auto-rig or bend deformers and pose the extreme cases. Fix flow before any downstream work.
**Source:** Raitt and Minter, [link](http://www.theminters.com/misc/articles/derived-surfaces/index.htm) · verified; Mimic Productions, *Facial Rigging*, [link](https://www.mimicproductions.com/post/facial-rigging-the-art-and-science-of-character-animation) · community
**See also:** 3DA-SCU-09

### 3DA-TOP-04 · Add geometry where it flexes well, not where it breaks
**Rule:** When a joint misbehaves, reroute the flow rather than adding loops at the problem spot.
**Why:** Raitt and Minter warn that geometry added where joints misbehave often breaks further in animation; add it where the mesh flexes correctly and contributes to silhouette and contour.
**Apply:** Before inserting a loop, ask whether it fixes the deformation or just hides it in one pose. Test the next pose.
**Source:** Raitt and Minter, [link](http://www.theminters.com/misc/articles/derived-surfaces/index.htm) · verified

### 3DA-TOP-05 · Agree topology with rigging early, then freeze it
**Rule:** Hand riggers a deformation-tested mesh early and avoid topology changes once weighting starts.
**Why:** Changing topology after rigging begins breaks skin weights and blendshapes; Skyers (Warframe) builds a rigged proxy early to test in-game before polishing.
**Apply:** Do a rigging review on the retopo before UVs. Lock vertex order once blendshape work begins.
**Source:** *Topology for Animation*, 3D Modeling Service, [link](https://3dmodelingservice.com/topology-tips-for-animation/) · community; Michael Skyers, 80 Level, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified

## Tier 2 · Advanced technique

### 3DA-TOP-06 · Hide poles in flat, rigid areas
**Rule:** Place poles (vertices with other than four edges) where the surface is flat and doesn't deform.
**Why:** Poles cause dimples or bumps on subdivided surfaces and distort under deformation (Polycount wiki).
**Apply:** Move poles off mouth corners and joint creases onto cheeks, back of the skull, flat chest areas or panel centres.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-07 · Build complete loops around eyes and mouth
**Rule:** Give eyes and mouth complete concentric loops, balanced top to bottom, with at least two loops leaving each lip corner.
**Why:** Polycount's face topology breakdown says faces need many more complete loops around mouth and eyes because skin motion comes first; balanced counts above and below the eye help smiles and frowns. Too few loops at the lip corner make the mouth look cut.
**Apply:** Count loops above and below the eye; route two loops out of each mouth corner into the cheek; move the resulting poles onto the cheek.
**Source:** Polycount, *Face Topology Breakdown Guide*, [link](https://polycount.com/discussion/comment/1367984) · community; Thundercloud Studio, ArtStation, [link](https://www.artstation.com/blogs/thundercloudstudio/AgRyn/modeling-guide-to-face-topology) · community

### 3DA-TOP-08 · Keep the control mesh light
**Rule:** Build the lightest cage that holds the forms and let subdivision supply resolution.
**Why:** Raitt and Minter's characters used low-resolution control meshes (they cite 500-1000 polygons as typical then) that stayed light enough to manipulate freely; density comes from smoothing.
**Apply:** Before adding a loop, try sliding existing ones. Delete any loop that changes neither silhouette nor deformation.
**Source:** Raitt and Minter, [link](http://www.theminters.com/misc/articles/derived-surfaces/index.htm) · verified

### 3DA-TOP-09 · Don't add loops everywhere "to be safe"
**Rule:** Add density only where deformation or silhouette demands it.
**Why:** Extra loops slow rigging and real-time performance without fixing bad flow; density should match the camera distance (close-up film characters need far more facial loops than background game characters).
**Apply:** Set the budget by camera distance and platform first, then allocate it to deformation zones.
**Source:** 3D Modeling Service, [link](https://3dmodelingservice.com/topology-tips-for-animation/) · community; Polycount face topology thread, [link](https://polycount.com/discussion/comment/1367984) · community

### 3DA-TOP-10 · Let correctives and blendshapes do what topology can't
**Rule:** Plan joints for the jaw, eyes and broad volume, blendshapes for subtle expression, and correctives for combinations that break.
**Why:** Even ideal topology and careful weighting break under some expression combinations; correctives are the intended fix, not a sign of failure.
**Apply:** List the expression combinations the shot needs and test them in pairs. Budget corrective shapes for the failures.
**Source:** Mimic Productions, [link](https://www.mimicproductions.com/post/facial-rigging-the-art-and-science-of-character-animation) · community

### 3DA-TOP-11 · Make sharp edges by pinching the cage
**Rule:** Get crisp creases by bringing control edges closer together, not by adding random cuts.
**Why:** Raitt and Minter explain the derived surface passes near the midpoint of control faces; pinching edges closer keeps the result sharp. Subdivision highlights every deficiency, so placement matters (Polycount).
**Apply:** For a crease (eyelid edge, nail, lip line), add one tight supporting loop on each side and slide them in until it holds.
**Source:** Raitt and Minter, [link](http://www.theminters.com/misc/articles/derived-surfaces/index.htm) · verified; Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-12 · Game meshes: every edge must earn its place
**Rule:** In low-poly game meshes, triangles are fine, but each edge should serve silhouette, deformation or shading.
**Why:** The Polycount wiki: don't spend polygons that don't contribute to silhouette; add them where surfaces curve; minimise abrupt vertex normal changes; plan UV seams with the topology.
**Apply:** Review the low-poly in silhouette and with a lit shader. Remove edges that change neither.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community
**See also:** 3DA-TEX-08

### 3DA-TOP-13 · Sculpt bases want even quads
**Rule:** Give meshes meant for sculpting evenly sized, mostly quad faces.
**Why:** Uneven density and triangles pinch when subdivided and sculpted (Polycount wiki).
**Apply:** Relax the base before subdividing. Check that faces are near-square in the areas you'll sculpt most.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-14 · Triangulate before baking and export
**Rule:** Triangulate the low-poly (or lock triangulation) before baking and keep it identical in the engine.
**Why:** The Polycount wiki recommends triangulating before mirroring to avoid shading errors; differing triangulation between baker and engine shifts normals.
**Apply:** Triangulate in your DCC, bake from that mesh, and export the same mesh.
**Source:** Polycount wiki, *Normal map*, [link](https://wiki.polycount.com/wiki/Normal_map) · community

## Tier 3 · Fundamentals experts still slip on

### 3DA-TOP-15 · Retopologise from a resolved sculpt
**Rule:** Retopo from a low subdivision level of the sculpt or from a base mesh, then cut or collapse loops to adjust detail.
**Why:** The Polycount wiki describes starting from the sculpt's second subdivision level or a base mesh as a practical alternative to retopo from scratch.
**Apply:** Keep a clean base in the sculpt's history so retopology isn't a full rebuild.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-16 · Clean up non-manifold geometry every time
**Rule:** Remove T-vertices, doubled and flipped faces, hidden internal faces, gaps and floating vertices.
**Why:** These errors break subdivision, bakes and engines, and they creep in during retopo and merges.
**Apply:** Run cleanup and a normals check before every handoff.
**Source:** Polycount wiki, [link](https://wiki.polycount.com/wiki/Topology) · community

### 3DA-TOP-17 · Learn from production wireframes
**Rule:** Study published production topology (Polycount face and body pages, studio wireframes) before inventing your own.
**Why:** The Polycount topology pages collect breakdowns from studio artists (Naughty Dog, Digic, Gears of War) and name hands-on repetition and mistakes as the main way topology is learned.
**Apply:** Before retopologising a new body part, find two production wireframes of it and copy their loop logic, not their vertex count.
**Source:** Polycount wiki, *FaceTopology*, [link](https://wiki.polycount.com/wiki/FaceTopology) · community

## Self-check before you ship

- [ ] Do the main loops follow muscle and motion around eyes, mouth, shoulders and hips?
- [ ] Has the mesh been posed through its extreme range?
- [ ] Are poles in flat, rigid areas?
- [ ] Is density set by camera distance and platform, not by caution?
- [ ] Has rigging reviewed it before UVs, and is vertex order now frozen?
- [ ] For game meshes, does every edge serve silhouette, deformation or shading?
- [ ] Is it triangulated consistently for bake and engine, and free of non-manifold errors?

## See also

- [sculpting-and-anatomy.md](sculpting-and-anatomy.md), [character-art.md](character-art.md), [hard-surface.md](hard-surface.md), [uvs-and-texturing.md](uvs-and-texturing.md)
- [../animation/README.md](../animation/README.md) for rigging and animating
