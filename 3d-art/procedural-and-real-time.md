---
id: 3DA-PRO
title: Procedural and real-time workflows
skillset: 3d-art
summary: Using Houdini, Blender Geometry Nodes and engine tools so rules serve art direction, and building assets that work in real-time engines such as Unreal (Nanite, Lumen, trims, modular content).
open_when: ["building a procedural generator or tool", "procedural output looks random or computer-made", "deciding what to automate vs hand-place", "preparing assets for Unreal Nanite or Lumen", "planning trim sheets and shared materials"]
related: [environment-art.md, uvs-and-texturing.md, hard-surface.md, materials-and-lookdev.md, ../motion-design-and-vfx/3d-and-procedural-motion.md]
---

# Procedural and real-time workflows

Proceduralism is not random noise; it is art direction written as rules. Anastasia Opara, Embark and SideFX teams show the same pattern: analyse reference into rules and hierarchy, let the system and the art direction shape each other, and always leave a door for the artist's hand. Real-time work adds a second discipline: build so the engine's lighting, streaming and memory systems can do their job.

## Tier 1 · Master principles

### 3DA-PRO-01 · Turn reference into rules, dependencies and hierarchy
**Rule:** Before building a generator, break the reference into rules and patterns, map which elements depend on which, and keep a strict hierarchy.
**Why:** Anastasia Opara (SEED, Embark, *Tiny Glade*) treats buildings as rule sets: some elements enable others (a window supports a frame or overhang), and minor elements must never drive the whole, as a chimney shouldn't decide where the house goes. She calls proceduralism a language for seeing the world through rules.
**Apply:** Draw the dependency tree on paper (mass, then openings, then trims, then dressing) before opening Houdini or Geometry Nodes.
**Source:** Anastasia Opara, 80 Level (2016), [link](https://80.lv/articles/realistic-procedural-architecture-for-games) · verified; Opara, *Creativity of Rules and Patterns*, GDC 2018 / SideFX, [link](https://www.sidefx.com/learn/talks/creativity-of-rules-and-patterns/) · secondary

### 3DA-PRO-02 · Let art direction and the system shape each other
**Rule:** Develop the look and the procedural system together in a feedback loop, not the system after the look is frozen.
**Why:** On SEED's *PICA PICA*, three artists in under two months used Houdini from co-creating the art direction through to final levels; Opara answers the fear of losing control over the outcome with a feedback loop between art direction and system. At Embark, the maps team's "what if we could" requests drove many of the best tool features.
**Apply:** Show generator output in art reviews from week one. Treat every art note as either a rule change or a new control.
**Source:** Opara, CEDEC 2018 *Functional Symbiosis of Art Direction and Proceduralism*, [link](https://www.slideshare.net/DICEStudio/cedec-2018-functional-symbiosis-of-art-direction-and-proceduralism) · secondary; Adrian Björkerud, SideFX (2026), [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified

### 3DA-PRO-03 · Always leave a manual override
**Rule:** Give artists direct, non-destructive edits on top of procedural output, stored so they survive regeneration.
**Why:** Embark's THE FINALS toolset added a Manual Module node for cases where rules lacked precision, and stored viewport edits non-destructively in world space so they survived geometry updates. SideFX's *Dawning* team mixed hand-crafted terrain into the procedural heightfield. Mohamad Salame: proceduralism can be as art-directable as you want.
**Apply:** For every generator, provide at least one override path (paint mask, manual placement, per-instance edit) and test that it survives a full rebuild.
**Source:** Björkerud, [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified; Nikola Damjanov, befores & afters (2021), [link](https://beforesandafters.com/2021/01/30/inside-the-latest-sidefx-houdini-demo-project-the-dawning/) · verified; Mohamad Salame, Experience Points, [link](https://www.exp-points.com/mohammad-salame-learning-houdini-as-an-environment-artist) · secondary
**See also:** 3DA-ENV-15

### 3DA-PRO-04 · Layer randomness on rules; never let it replace them
**Rule:** Get the rule structure right first, then add controlled offsets and variation on top.
**Why:** Opara adds life by slightly offsetting and rotating modules once core relationships hold, and warns that viewers read repetition instantly while small departures from real-world norms look "computer-made".
**Apply:** Turn all randomness off and check the result reads as designed. Then add variation in small, bounded amounts, studying what "normal" looks like in reference.
**Source:** Opara, [link](https://80.lv/articles/realistic-procedural-architecture-for-games) · verified

### 3DA-PRO-05 · Build tools inside a real production
**Rule:** Develop and test tools on an actual piece of work, shipping early versions to the artists who'll use them.
**Why:** Ton Roosendaal founded Blender Institute in 2007 to explore "production driven development" through short films, combining creative and technical talent; Blender's open movies drove its features. Embark shipped usable tools early and refined them with users.
**Apply:** Never build a generator without a target shot or level. Put a rough version in an artist's hands within days.
**Source:** Ton Roosendaal, FOSDEM 2020 interview, [link](https://archive.fosdem.org/2020/interviews/ton-roosendaal/) · verified; Björkerud, [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified

## Tier 2 · Advanced technique

### 3DA-PRO-06 · Make toolsets modular, not monolithic
**Rule:** Build generators as interoperable pieces, one per element, that artists choose and combine.
**Why:** Embark's Building Creator is a set of feature nodes (walls, floors, roofs, windows) rather than one rigid generator, with modules split into visual mesh, boolean cutter and sockets that spawn engine detail, so openings can take any profile.
**Apply:** If a tool has more than about a dozen exposed parameters, split it into nodes that each own one decision.
**Source:** Björkerud, [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified

### 3DA-PRO-07 · Broad strokes first; order of operations is design
**Rule:** Generate general forms first and add specifics only once the overall shape works; plan the order of operations around what artists will want to change.
**Why:** Opara compares the first stage to very wide, general brush strokes. Beatriz Maicas notes the order of a procedural model matters because it decides which components and parameters can be modified.
**Apply:** Sketch the node graph's stages before building. Put the decisions most likely to change earliest and expose them.
**Source:** Opara, [link](https://80.lv/articles/realistic-procedural-architecture-for-games) · verified; Beatriz Maicas, 80 Level, [link](https://80.lv/articles/006sdf-building-a-procedural-structure-in-houdini) · community

### 3DA-PRO-08 · Keep the whole graph re-runnable, and use real data where it fits
**Rule:** Keep the pipeline non-linear and rebuildable end to end, and pull in scan or satellite data where it already matches the look.
**Why:** On *The Dawning*, non-linear iteration let the team change rig weights, terrain variants and rock scatter without starting over; distant mountains and deserts came from scan data via MapBox where it matched.
**Apply:** Test a full rebuild from source weekly. For background landforms, check real elevation data before sculpting by hand.
**Source:** Fianna Wong and Nikola Damjanov, befores & afters, [link](https://beforesandafters.com/2021/01/30/inside-the-latest-sidefx-houdini-demo-project-the-dawning/) · verified

### 3DA-PRO-09 · Use Geometry Nodes for dressing and keep shading procedural
**Rule:** In Blender productions, use Geometry Nodes for set dressing, scattering and pattern decisions, and keep shaders procedural where possible.
**Why:** Simon Thommes (Blender Studio lead tech artist) keeps his shading as procedural as possible; on *Sprite Fright*, Geometry Nodes helped with set dressing, foliage distribution and choosing moss patterns.
**Apply:** Build scatter and dressing as node-group assets with a few exposed controls, so set dressers can reuse them without opening the graph.
**Source:** Simon Thommes, Blender Studio blog, [link](https://studio.blender.org/blog/one-thing-ive-learned-from-sprite-fright-shading-edition/) · secondary; Thommes, BCON 2022, [link](https://conference.blender.org/2022/presentations/1688/) · secondary

### 3DA-PRO-10 · Plan trim sheets before modelling
**Rule:** Design trim sheets and atlases up front from the concept's surface widths, then model and unwrap to fit them.
**Why:** Trims reverse the usual workflow: textures first, unwrapping last, with islands rescaled slightly without dropping texel density. Pierre Fleau (Rockstar) plans trim and atlas sheets to save memory and makes pre-mapped example modules so the team doesn't build unusable pieces.
**Apply:** Measure recurring widths in the concept (panels, mouldings, pipes) and lay out trims to those widths at project texel density (for example a 2K trim over 4 m).
**Source:** Pierre Fleau, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Emilia Aaltonen, *Efficient Texturing Techniques for Game Environment Art*, [link](https://www.theseus.fi/bitstream/handle/10024/747824/Aaltonen_Emilia.pdf?sequence=3&isAllowed=y) · community; 80 Level, *Creating a Cryo Lab in UE4*, [link](https://origin.80.lv/articles/creating-a-cryo-lab-in-ue4/) · community

### 3DA-PRO-11 · Spend unique texture memory only on heroes
**Rule:** Cover most real-time content with tileables, trims, decals and vertex blending, and reserve unique 1:1 textures for hero assets.
**Why:** Vaccaro (Naughty Dog) calls texture memory a major bottleneck and maps many props onto shared tiling materials; Fleau keeps most textures tileable with decals and unique UVs for detail.
**Apply:** Tag every asset hero, mid or background, with a texture budget per tag, before production.
**Source:** Anthony Vaccaro, 80 Level, [link](https://80.lv/articles/environment-art-tips-from-anthony-vaccaro) · verified; Fleau, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified
**See also:** 3DA-ENV-11, 3DA-HSM-13

### 3DA-PRO-12 · Nanite: model the detail, but check the edges and materials
**Rule:** In Unreal, enable Nanite broadly and use real high-poly detail instead of baked normals, while checking hard-edge shading and staying within supported materials.
**Why:** Epic recommends Nanite wherever supported and suggests using high-poly detail rather than baking it into normal maps; tangents are derived per pixel, which can show discontinuities at edges; only opaque and masked materials are supported; World Position Offset should be clamped; disable lightmap UV generation if you don't bake lighting.
**Apply:** Inspect faceted and hard-edged Nanite meshes under grazing light. Keep translucent parts as separate non-Nanite meshes.
**Source:** Epic Games, *Nanite Virtualized Geometry*, [link](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) · verified

### 3DA-PRO-13 · Build for Lumen: thick, closed, modular
**Rule:** Give walls real thickness, use closed meshes, split large spaces into modular pieces, and don't rely on small emissive meshes as lights.
**Why:** Epic's Lumen notes: walls under about 10 cm can leak with software ray tracing; thin or one-sided surfaces get poor distance fields; whole rooms or mountains as one mesh cause self-occlusion artifacts; small emissives are culled and light inconsistently.
**Apply:** Check the Mesh Distance Field and Surface Cache views on every new kit piece; pink surface-cache areas won't bounce light.
**Source:** Epic Games, *Lumen Technical Details*, [link](https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine) · verified
**See also:** 3DA-ENV-08

## Tier 3 · Fundamentals experts still slip on

### 3DA-PRO-14 · Check for an existing tool first
**Rule:** Before building a tool, look for one that already solves the problem.
**Why:** Ben Wilson (Ubisoft Stockholm) checks for existing tools, such as a Houdini asset, before starting from scratch; time saved goes to the art.
**Apply:** Spend thirty minutes searching studio libraries, SideFX Labs and add-ons before writing a new graph.
**Source:** Ben Wilson, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

### 3DA-PRO-15 · Name things in the domain's own vocabulary
**Rule:** Name nodes, parameters and modules with the real terms of the thing being built.
**Why:** Embark replaced early loose naming with correct architectural terms; clear names help artists and designers use the tool without asking its author.
**Apply:** Review parameter names with a non-technical artist. Rename anything they can't explain.
**Source:** Björkerud, [link](https://www.sidefx.com/community/making-the-procedural-buildings-of-the-finals-using-houdini/) · verified

### 3DA-PRO-16 · Keep shader cost visible
**Rule:** Watch shader complexity and material count while building blend-heavy real-time materials.
**Why:** Artists layering tileables, unique masks, baked data and vertex painting keep shader complexity in the green by checking it continuously; Javier Perez keeps material counts low while preserving blend fidelity.
**Apply:** Check the shader complexity view after each new layer, not at the end.
**Source:** 80 Level, *Abandoned Mediterranean House*, [link](https://80.lv/articles/building-an-abandoned-the-last-of-us-inspired-mediterranean-house-with-custom-materials) · community; Javier Perez, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified

## Self-check before you ship

- [ ] Is there a written rule and dependency hierarchy behind the generator?
- [ ] Has art direction been reviewing generator output from the start?
- [ ] Can an artist override any result, and does the override survive a rebuild?
- [ ] With randomness off, does the output read as designed?
- [ ] Is the tool modular, well named, and being used on a real shot or level?
- [ ] Are trims and texture budgets planned, with unique textures only on heroes?
- [ ] Do Nanite meshes shade cleanly at hard edges and use supported materials?
- [ ] Do kit pieces pass Lumen's distance-field and surface-cache checks?

## See also

- [environment-art.md](environment-art.md), [uvs-and-texturing.md](uvs-and-texturing.md), [hard-surface.md](hard-surface.md)
- [../motion-design-and-vfx/3d-and-procedural-motion.md](../motion-design-and-vfx/3d-and-procedural-motion.md) for procedural motion and noise
