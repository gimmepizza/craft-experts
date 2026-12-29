---
id: COL-PIP
title: Grade structure, nodes and colour management
skillset: colour-grading
summary: Scene-referred pipelines, fixed node trees, where each operation lives, RCM vs CST vs ACES, LUTs vs transforms, and carrying grades as metadata.
open_when: ["setting up a project or template", "a control behaves strangely", "mixing cameras, VFX or vendors", "choosing RCM, CSTs or ACES", "deciding whether to trust a LUT"]
related: [look-development.md, matching-and-continuity.md, hdr-sdr-and-delivery.md, film-emulation-and-texture.md, ../motion-design-and-vfx/README.md]
---

# Grade structure, nodes and colour management
Structure is what lets a grade survive notes, versions, vendors and months. Great colourists use a fixed, readable tree, one visible place for colour management, a scene-referred working space, and LUTs only where their limits don't hurt.

## Tier 1 · Master principles

### COL-PIP-01 · Grade scene-referred in a wide space, and convert to display last
**Rule:** Bring footage into a wide, log or linear working space, grade there, and apply the display transform at the very end.
**Why:** Cullen Kelly notes colour timers always worked scene-referred, so adjustments behave photographically and an underexposed scene can come back with one move. Converting early with an unadjustable LUT limits every later choice. One wide-range grade can feed every output.
**Apply:** In Resolve, use DaVinci Wide Gamut/Intermediate for the timeline, with timeline working luminance at a custom 10,000 nits so nothing clips before the output. Tone-map only on the output.
**Source:** Kelly, "5 Lessons From the Celluloid Era" (2020), [link](https://blog.frame.io/2020/11/16/color-grading-lessons-from-celluloid-film/) · verified; Kelly, "Why You Should Care About HDR" (2020), [link](https://blog.frame.io/2020/10/12/5-reasons-to-care-about-hdr/) · verified; Kelly, "RCM or CSTs?" (2024), [link](https://blog.frame.io/2024/10/07/should-you-use-resolve-color-management-or-color-space-transforms-csts/) · verified

### COL-PIP-02 · Use a fixed, simple node structure on every shot
**Rule:** Apply one template to every shot before creative work, keep it as small as the job allows, and build it the same way every time.
**Why:** Walter Volpatto's fixed tree enforces discipline, lets him reopen a shot months later and understand it, and frees his attention for the image when the room is full. Kelly's current template is five nodes (Prime, Balance, Saturation, plus two secondary placeholders). People who worked with Stefan Sonnenfeld say he uses very few nodes.
**Apply:** Name the nodes. If a shot needs a new node, add it in a fixed slot, never at random.
**Source:** Jonny Elwyn on Volpatto's tree, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary; Kelly, "A New Approach to Grading Color in Resolve" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Lowepost Sonnenfeld thread, [link](https://lowepost.com/forums/topic/502-stefan-sonnenfeld/) · community

### COL-PIP-03 · Put each job at the right level: group pre-clip, clip, timeline
**Rule:** Input transforms per camera at group pre-clip, shot grading at clip, look and output transform at timeline.
**Why:** Kelly assigns same-camera footage to a group with the input transform at Group Pre-Clip and the output and shared look at Timeline. Leaving transforms on individual clips defeats grouping. Volpatto keeps the main look in the timeline node, per-scene HDR mapping in the post-group, and global HDR mapping in the timeline.
**Apply:** Audit a random shot: it should show exactly one input and one output transform, and neither at clip level.
**Source:** Kelly, "A New Approach" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Kelly, "RCM or CSTs?" (2024), [link](https://blog.frame.io/2024/10/07/should-you-use-resolve-color-management-or-color-space-transforms-csts/) · verified; Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-PIP-04 · Choose a colour-management framework, then commit
**Rule:** Pick RCM, CSTs or ACES on your footage at the start and don't switch mid-grade.
**Why:** Kelly: RCM uses CSTs under the hood, so set up properly they give the same image. The choice is about visibility; he prefers CST nodes to see every step. ACES is a quick, solid start; RCM may have your camera's input or simply look better. Switching midway is the worst thing you can do.
**Apply:** Test the candidates on your own footage and judge by eye. Write the choice into the project notes.
**Source:** Kelly, "RCM vs ACES" (2024), [link](https://blog.frame.io/2024/02/12/davinci-resolve-color-management-vs-aces-which-should-you-choose/) · verified; Kelly, "RCM or CSTs?" (2024), [link](https://blog.frame.io/2024/10/07/should-you-use-resolve-color-management-or-color-space-transforms-csts/) · verified

### COL-PIP-05 · Know where LUTs break, and use transforms where it matters
**Rule:** Treat LUTs as fixed tables with no knowledge of the image. Prefer maths-based transforms for technical conversions.
**Why:** Charles Haine: LUTs band when the source has more bit depth than the table, clip out-of-gamut colour (often discovered only when you try to recover it), and apply the same maths whatever the shot. Transforms compute from the actual data at full precision.
**Apply:** Use CSTs or the colour-management system for log-to-display. Keep LUTs for creative looks you have tested on a sequence.
**Source:** Haine, "LUTs vs Transforms" (2020), [link](https://blog.frame.io/2020/04/27/luts-vs-transforms/) · verified

## Tier 2 · Advanced technique

### COL-PIP-06 · Give each node the colour space its job needs
**Rule:** Set node colour space and composite mode per operation instead of grading everything in one space.
**Why:** Kelly makes balance and exposure moves in linear, where they spread evenly, and contrast and look moves in log, where they feel like vision. His Prime node uses a Luminosity composite so tone moves don't shift colour. His Saturation node runs in HSV on channel 2. Blur before grain runs in linear gamma.
**Apply:** Label each node with its space (LIN, LOG, HSV) so collaborators can read the tree.
**Source:** Kelly, "Log vs. Linear" (2024), [link](https://blog.frame.io/2024/08/05/when-should-you-color-grade-in-log-linear/) · verified; Kelly, "A New Approach" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Kelly, "Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified

### COL-PIP-07 · Keep input and output transforms single and explicit
**Rule:** Every clip gets exactly one input transform and one output transform.
**Why:** Kelly warns against mixing RCM and CSTs. Mixed-camera RCM timelines need manual input tagging. In YRGB mode, Project Settings colour-space dropdowns change metadata, not the image. On CST outputs, enable Forward OOTF going from a large space to a display space, and Inverse for the reverse.
**Apply:** When a clip looks doubly contrasty or washed out, count its transforms.
**Source:** Kelly, "RCM or CSTs?" (2024), [link](https://blog.frame.io/2024/10/07/should-you-use-resolve-color-management-or-color-space-transforms-csts/) · verified

### COL-PIP-08 · Turn on gamut compression for neon, LED and saturated sources
**Rule:** In ACES, enable reference gamut compression project-wide rather than fixing tearing colours shot by shot.
**Why:** Kelly shows cameras capturing colours outside ACES' working gamut that clip or tear on light tubes, cyans and saturated blues and magentas. Before ACES 1.3 this needed a workaround per clip.
**Apply:** Check the vectorscope before and after. Don't confuse a wrong input transform, which makes the whole shot look wrong, with localised gamut clipping.
**Source:** Kelly, "ACES 1.3" (2023), [link](https://blog.frame.io/2023/06/26/aces-1-3-color-gamut-compression/) · verified

### COL-PIP-09 · When a control misbehaves, check the pipeline upstream
**Rule:** Diagnose input tags, project settings, show LUT and transforms before blaming a tool.
**Why:** Jason Myres: "Controls don't break, the workflow breaks." Kelly uses Bypass Color Management on a clip to see whether an artefact comes from the source or from the colour setup.
**Apply:** Bypass CM, then disable the look, then disable nodes one at a time from the top.
**Source:** LGG, "Blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/blacks.19837/) · community; Kelly, "ACES 1.3" (2023), [link](https://blog.frame.io/2023/06/26/aces-1-3-color-gamut-compression/) · verified

### COL-PIP-10 · Keep primaries and secondaries on separate branches
**Rule:** Put windows, keys and tracking on their own branch so primary changes don't break them, and the reverse.
**Why:** Kelly's template has a bottom branch for secondaries combined through a parallel layer mixer. Eric Whipp kept every change on its own layer in Baselight so each could be adjusted or disabled alone.
**Apply:** Never put a qualifier in your balance node.
**Source:** Kelly, "A New Approach" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified

### COL-PIP-11 · Order operations: tone, saturation, hue, secondaries, texture
**Rule:** Work broad to narrow, and save keys, masks, tracking and grain for last.
**Why:** Chris Wright's order: black point, white point, gamma/exposure, saturation, hue, secondaries, then grain and bloom, with hue rotations last because they're the most delicate. Dermot Shane builds a base from exposure, contrast, pivot and saturation, and keys only after the scene looks are agreed.
**Apply:** If you're keying in the first ten minutes on a shot, your base is probably wrong.
**Source:** LGG, "Look Development Advice", [link](https://www.liftgammagain.com/forum/index.php?threads/look-development-advice.19390/) · community; LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community

### COL-PIP-12 · Carry grades as metadata, not baked pixels
**Rule:** Pass looks between set, dailies, VFX, editorial and DI as LUTs, CDLs and grade files, never as baked renders.
**Why:** On *Disclaimer*, Peter Doyle passed near-final grades as BLG files to VFX and editorial so they stayed adjustable. Dado Valentic conforms the colour metadata alongside picture and sound. Steve Yedlin notes non-destructive files alone don't carry intent; a show LUT and CDLs do. Andrea Chlebak wants dailies and DI colourists sharing LUTs and grades.
**Apply:** Agree the metadata format with editorial before the shoot.
**Source:** postPerspective on Doyle, [link](https://postperspective.com/colorist-peter-doyle-creating-past-and-present-for-disclaimer/) · secondary; TV Technology on Valentic, [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary; Yedlin, Display Prep FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified; FilmLight, Chlebak, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/andrea_chlebak.php) · verified

### COL-PIP-13 · Monitor in the deliverable's real colour space
**Rule:** Set the timeline and monitoring to match the master you're making.
**Why:** Volpatto's timeline settings are Rec.709/2.4 for TV, P3 D65/2.6 for cinema and P3 PQ for HDR. Asa Shoul views theatrical work in XYZ so the DCP holds no surprises. Doyle monitors in XYZ to render without extra conversions.
**Apply:** Write the target space on the session sheet and confirm the monitor input matches it.
**Source:** Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary; FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; FilmLight, Doyle, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified

### COL-PIP-14 · Use a difference view to see what NR and detail tools remove
**Rule:** Check noise reduction, blur and sharpening with an A/B difference view, not by eye alone.
**Why:** Charles Haine shows that in Resolve's A/B mode the residue is what the tool removes. Once it shows recognisable picture structure, you are removing detail too.
**Apply:** Back off NR until the difference view shows only noise.
**Source:** Haine, "See the Invisible with A/B Mode" (2023), [link](https://blog.frame.io/2023/04/19/davinci-resolve-ab-mode/) · verified

### COL-PIP-15 · Never make decisions through a viewer LUT
**Rule:** Viewer LUTs and laptop transforms are for convenience. Grade on a calibrated reference fed by a dedicated output.
**Why:** Kelly uses a macOS viewing transform only for laptop viewing and calls it unsuitable for critical work. His mixed-delivery guidance adds a controlled room, ambient light dimmer than the display and matched to its white point, and regular recalibration.
**Apply:** If you must work on a laptop, recheck everything on the reference before delivery.
**Source:** Kelly, "A New Approach" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Kelly, "Grading for Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified

## Tier 3 · Fundamentals experts still slip on

### COL-PIP-16 · Label nodes, version looks, keep stills
**Rule:** Label every node, number every exported LUT, and save a still per version.
**Why:** Kelly does this so a tree stays readable later and a bad change can be rolled back. He also keeps the technical transform in its own clean node, with creative work upstream of it.
**Apply:** Name LUT exports as show_v03 and keep a change note beside each.
**Source:** Kelly, "Build Your Own LUTs" (2020), [link](https://blog.frame.io/2020/07/27/building-your-own-luts-how-and-why/) · verified

### COL-PIP-17 · Test the pipeline on a varied sequence before it touches the show
**Rule:** Prove the colour pipeline and any LUT on many shots and lighting conditions first.
**Why:** Haine's warning is "a single shot tests naught." Kelly tests LUTs on footage covering the real contrast range and palette, and tests RCM against ACES on his own footage.
**Apply:** Keep a stress-test reel: night, day, neon, skin variety, overexposed sky.
**Source:** Haine, "LUTs vs Transforms" (2020), [link](https://blog.frame.io/2020/04/27/luts-vs-transforms/) · verified; Kelly, "Build Your Own LUTs" (2020), [link](https://blog.frame.io/2020/07/27/building-your-own-luts-how-and-why/) · verified

## Self-check before you ship
- [ ] Is the working space scene-referred, with display conversion only at the end?
- [ ] Does every shot have one input and one output transform, at the right level?
- [ ] Is the node tree the same template everywhere, with labelled nodes?
- [ ] Are secondaries on their own branch?
- [ ] Is the colour-management choice written down, and unchanged since day one?
- [ ] Are grades passed to VFX and editorial as metadata?
- [ ] Was the monitor in the master's real colour space for every decision?

## See also
- [hdr-sdr-and-delivery.md](hdr-sdr-and-delivery.md), [look-development.md](look-development.md), [matching-and-continuity.md](matching-and-continuity.md)
- VFX pipelines: [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md)
