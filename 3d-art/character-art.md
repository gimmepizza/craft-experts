---
id: 3DA-CHR
title: Character art
skillset: 3d-art
summary: Making 3D characters for games and film that read, feel alive and survive production: costume design, eyes, faces and likeness, skin across a cast, hair and grooms, cloth, and the handoff to rigging.
open_when: ["building a game or film character", "a character looks lifeless or generic", "likeness sculpting", "hair cards or grooms", "costume and cloth decisions", "skin tones across a diverse cast"]
related: [sculpting-and-anatomy.md, form-and-shape.md, topology-and-deformation.md, materials-and-lookdev.md, lighting.md, ../production-design/costume.md, ../animation/README.md]
---

# Character art

A 3D character is design, sculpture, costume, grooming and shading that must all survive rigging, lighting and the camera. Masters at Santa Monica Studio, Digital Extremes and Pixar make the character's identity legible first, obsess over eyes and skin, and test in context long before polish. The gap between great and good is life: whether we believe someone is in there.

## Tier 1 · Master principles

### 3DA-CHR-01 · Ground the costume, keep the design iconic
**Rule:** Make materials, stitching and construction believable, but don't let realism flatten an iconic design.
**Why:** Rafael Grassetti (God of War art director) describes balancing realism and interesting design as what makes God of War characters iconic: costumes must be grounded, but not so much that it becomes overly limiting.
**Apply:** For each costume piece, decide how it's made and fastened in reality, then exaggerate its shape for read. Cut realistic details that blur the silhouette.
**Source:** Rafael Grassetti, PlayStation Blog (2022), [link](https://blog.playstation.com/2022/10/20/from-concept-art-to-cosplay-creating-kratos-and-atreus-new-looks-for-god-of-war-ragnarok/) · secondary
**See also:** ../production-design/costume.md

### 3DA-CHR-02 · Give each character its own palette and material identity
**Rule:** Design colour and signature materials as part of the character, distinct across the cast.
**Why:** Overwatch gave each hero its own palette to build identity and readability (Cook & Becker). Skyers spent several attempts across colours and lighting to make Follie's iridescent ink work, because signature materials carry the theme.
**Apply:** Lay out the cast's palettes side by side. If two share a dominant hue and value, change one. Test signature materials under every lighting condition they'll appear in.
**Source:** Bill Petras and Arnold Tsang, Cook & Becker, [link](https://www.cookandbecker.com/en/article/378/designing-overwatch.html) · verified; Michael Skyers, 80 Level (2026), [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified

### 3DA-CHR-03 · The eyes make or break the character
**Rule:** Model, shade and light the eyes first and review them in close-up before anything else is final.
**Why:** Danielle Feinberg's team found WALL-E looked glassy until light revealed the aperture blades in his lenses, which gave him a soul. Longhi makes sure the eyes are well lit in realtime portraits; Kris Costa hand-sculpts eyes and iterates for months.
**Apply:** Do an eyes-only close-up review: wetness, lid thickness, caruncle, iris depth and a motivated catchlight (3DA-LGT-13).
**Source:** Danielle Feinberg, TED (2015), [link](https://singjupost.com/the-magic-ingredient-that-brings-pixar-movies-to-life-danielle-feinberg-transcript/) · verified; Glauco Longhi, 80 Level (2016), [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified; 80 Level on Costa's method, [link](https://80.lv/articles/001agt-002mrs-004adk-crafting-a-western-self-portrait) · community

### 3DA-CHR-04 · Test in context early, and as a lineup
**Rule:** Get a rigged proxy into the game or shot early, and review characters together rather than one at a time.
**Why:** Skyers builds a rigged proxy to test in-game and develop effects before polishing the sculpt. Julien Kaspar (Blender Studio) reviews progress by comparing the entire lineup, not individual characters.
**Apply:** Put a rough, skinned version in the real camera and lighting in the first week. Hold lineup reviews with every character at the same scale.
**Source:** Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified; Julien Kaspar, Blender Studio blog, [link](https://studio.blender.org/blog/sprite-fright-sculpting-advice-for-production/) · secondary

### 3DA-CHR-05 · Find the focal elements and refine those
**Rule:** Identify the two or three elements that define the character and spend your refinement time there.
**Why:** Skyers' advice to character artists is to identify the focal elements and refine them, and not to get lost in details before the primary forms are secured.
**Apply:** Mark the focal elements on the concept. Track hours: most finishing time should go to them.
**Source:** Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified
**See also:** 3DA-FRM-01

## Tier 2 · Advanced technique

### 3DA-CHR-06 · Blend references into an original face, and act it out
**Rule:** Build original faces from many references rather than one, and test expressions on yourself in a mirror.
**Why:** Longhi used as many references as he could, taking features from Iggy Pop and combining several portraits for the expression; he keeps a mirror nearby to feel the expression as if he were making it.
**Apply:** Collect at least five faces per character and note which feature comes from which. Pull the expression on your own face before sculpting it.
**Source:** Longhi, [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified

### 3DA-CHR-07 · For likeness, match the camera before the face
**Rule:** Use telephoto reference, set the viewport field of view to match, and measure features against it.
**Why:** Likeness sculptors recommend photos at roughly 70-150 mm because short lenses distort the face, avoiding softly lit or retouched images, and matching ZBrush's angle of view (around 20 instead of the default 50). Harsher shadows reveal secondary shapes; the eye still needs training, and measuring is the common check.
**Apply:** Find EXIF focal lengths where possible, match the viewport, overlay the reference at low opacity, and measure landmark distances.
**Source:** *Tips and Tricks: Sculpting Likeness*, hossimo, [link](https://hossimo.com/tutorial/tips-and-tricks-on-sculpting-likeness/) · community; *Learning to sculpt faces*, Medium, [link](https://medium.com/@skarkkai/learning-to-sculpt-faces-a8596a49ca0f) · community

### 3DA-CHR-08 · Every face has its own skin flow
**Rule:** Observe and follow the subject's own pore direction and wrinkle pattern rather than stamping a generic skin.
**Why:** Artists following Costa's hand-made approach note that every face has skin flow as individual as fingerprints, and build pore layers one at a time with variations.
**Apply:** Map skin flow lines on the sculpt from reference before detailing, and orient pore alphas along them.
**Source:** The Rookies, *Achieving Realistic Skin Details With Manual Sculpting*, [link](https://discover.therookies.co/2021/10/12/achieving-realistic-skin-details-with-manual-sculpting-in-zbrush/) · community
**See also:** 3DA-SCU-10

### 3DA-CHR-09 · Test skin across the whole cast, with outside eyes
**Rule:** Develop skin shading on the full range of skin tones together, and bring in people who know how those tones should look on screen.
**Why:** Pixar brought in cinematographer Bradford Young on *Soul*; Alex Marino says it was important not to over-accentuate racial caricatures, and Junyi Ling says the consultations better informed shading and lighting setups.
**Apply:** Review every skin tone in the same lighting at each milestone. Invite a reviewer with expertise in filming that skin.
**Source:** Alex Marino and Junyi Ling, RenderMan *Cinematography with Soul*, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified
**See also:** 3DA-MAT-05, 3DA-LGT-14

### 3DA-CHR-10 · Groom so the backlight works
**Rule:** Set hair density and groom shape so the silhouette reads in backlight.
**Why:** On *Soul*, backlighting was the baseline for silhouetting hair and garments; Jonathan Hoffman says Dorothea's dense hair had to be groomed right or the backlighting didn't work.
**Apply:** Review every groom with a single strong backlight on black. Fix holes, clumps and flat edges there first.
**Source:** Jonathan Hoffman, RenderMan *Cinematography with Soul*, [link](https://renderman.pixar.com/stories/cinematography-with-soul) · verified

### 3DA-CHR-11 · Build real-time hair in layers from opaque to wispy
**Rule:** Start hair cards with an opaque base for coverage and flow, then add progressively less opaque breakup layers and loose strands.
**Why:** Real-time hair artists block structure with dense, near-opaque scalp cards, then add one or two lighter layers, bake AO into card vertices per layer for depth, and keep budgets around 4K-20K triangles, turning flyaways off at the first LOD.
**Apply:** Check the hair in engine after each layer, not only in the DCC.
**Source:** 80 Level, *Tips & Tricks on Hair for Games*, [link](https://80.lv/articles/tips-tricks-on-hair-for-games) · community; Mariza Torska, ArtStation, [link](https://www.artstation.com/blogs/marizatorska/40NN/real-time-hair-creation-workflow) · community

### 3DA-CHR-12 · Use the right cloth tool, within gameplay constraints
**Rule:** Use cloth simulation tools where they're faster than sculpting, and design cloth so physics never breaks customisation or play.
**Why:** James Ritossa (343 Industries) and Alex Beddows use Marvelous Designer when it's faster than other tools. Skyers says cloth physics is often the hardest part of a Warframe because dynamic cloth must not interfere with players' attachments and colours.
**Apply:** Simulate base folds, then sculpt the design folds that tell the story. Test cloth with every attachment slot filled.
**Source:** James Ritossa and Alex Beddows, Experience Points, [link](https://www.exp-points.com/asking-the-masters-material-art) · verified; Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified

### 3DA-CHR-13 · Sculpt high, retopo low, and test bakes for animation early
**Rule:** Finish forms in the high-poly, build the low-poly from it, and run test bakes on the rigged mesh before final polish.
**Why:** Longhi sculpts the high-poly first and retopologises; Skyers creates low-poly meshes and test bakes for the technical animation team before polishing the high-poly.
**Apply:** Do a rough bake on the first retopo and pose it. Fix normal-map stretching at joints before adding final detail.
**Source:** Longhi, [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified; Skyers, [link](https://80.lv/articles/warframe-character-artist-on-designing-follie-and-evolving-silhouettes) · verified

## Tier 3 · Fundamentals experts still slip on

### 3DA-CHR-14 · Gather unusual anatomy references
**Rule:** Collect references beyond ideal bodies (very thin people, the elderly, mummified remains) for interesting, believable forms.
**Why:** Longhi started from a low-res body base and gathered unusual anatomy references, including very thin people and mummies, to find interesting forms for a necromancer.
**Apply:** For each character, find references from real people whose bodies match the role, not from other 3D characters.
**Source:** Longhi, [link](https://80.lv/articles/the-making-of-bloody-necromancer) · verified

### 3DA-CHR-15 · Kill intersections before anyone sees them
**Rule:** Check hair cards, cloth and accessories for intersections through the full animation set.
**Why:** Real-time hair artists warn that physics on cards leads to intersections that break the illusion instantly; the same is true of cloth and armour clipping.
**Apply:** Play the full animation set with physics on and note every clip. Fix with collision shapes, card trimming or design changes.
**Source:** 80 Level, [link](https://80.lv/articles/tips-tricks-on-hair-for-games) · community

## Self-check before you ship

- [ ] Is the costume believable in construction yet bold in shape?
- [ ] Does the character have its own palette and a tested signature material?
- [ ] Do the eyes hold up in an extreme close-up with a motivated catchlight?
- [ ] Has a rigged proxy been tested in the real camera, and the lineup reviewed together?
- [ ] Were refinement hours spent on the focal elements?
- [ ] Has every skin tone been reviewed in the same lighting, with expert eyes?
- [ ] Does the groom silhouette survive a single backlight?
- [ ] Are hair, cloth and accessories intersection-free across all animations?

## See also

- [sculpting-and-anatomy.md](sculpting-and-anatomy.md), [form-and-shape.md](form-and-shape.md), [topology-and-deformation.md](topology-and-deformation.md), [materials-and-lookdev.md](materials-and-lookdev.md)
- [../production-design/costume.md](../production-design/costume.md), [../production-design/hair-makeup-prosthetics.md](../production-design/hair-makeup-prosthetics.md), [../animation/README.md](../animation/README.md)
