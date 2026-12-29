---
id: ANI-SMS
title: Stop-motion shooting, rigs and other frame-by-frame media
skillset: animation
summary: Keeping light, power, camera and passes consistent across thousands of frames, plus cut-out, object animation and pixilation craft.
open_when: ["stop-motion footage flickers", "planning motion control, rigs or clean plates", "combining puppets with live action", "shooting cut-out, paper or object animation", "pixilation"]
related: [stop-motion-performance.md, ../cinematography/macro-and-miniature.md, ../cinematography/lighting.md, ../production-design/stop-motion-and-tabletop-sets.md, ../motion-design-and-vfx/compositing-and-integration.md, ../sound-design/animation-and-miniatures.md]
---

# Stop-motion shooting, rigs and other frame-by-frame media

A stop-motion shot is a lighting and camera setup that has to stay identical for days while someone works inside it.
Good shoots avoid flicker. Great ones plan for animator access, make every repeatable element programmable, and shoot the passes VFX will need before the set is struck.
Lighting and lenses as such are in [cinematography](../cinematography/macro-and-miniature.md), and set design is in [production design](../production-design/stop-motion-and-tabletop-sets.md).

## Tier 1 · Master principles

### ANI-SMS-01 · Choose camera placement knowing what each angle costs to animate
**Rule:** Storyboard the whole film, and before locking a board, estimate how long each candidate angle will take to animate.
**Why:** Ray Harryhausen found that camera placement alone could decide whether a shot took one day or ten.
**Apply:** For each board, compare days for two alternative angles and pick the cheaper one unless the expensive one is the point.
**Source:** Ray Harryhausen, *Ray Harryhausen Talks About His Cinematic Magic*, American Cinematographer (Jun 1981), [link](https://theasc.com/article/ray-harryhausen-talks-about-his-cinematic-magic/) · verified

### ANI-SMS-02 · Remove flicker at its sources before animating
**Rule:** Eliminate window light, unstable power, light bouncing off the animator's bright clothing, very short exposures, monitor glow during capture, and auto-aperture lenses.
**Why:** Dragonframe notes a 1/100 s exposure flickers more than a 1 s exposure, and an aperture that reopens between frames changes the exposure.
**Apply:** Shoot 50 frames of the empty, lit set and play them back before the first pose. Use capture blackout to darken the screen during exposure.
**Source:** Dragonframe, *How to reduce flicker*, [link](https://www.dragonframe.com/ufaqs/how-to-reduce-flicker-what-are-possible-sources-of-flicker/) · verified

### ANI-SMS-03 · Regulate the power and never switch practicals straight to full
**Rule:** Regulate mains voltage to the stage, run practical bulbs under-driven, and bring lamps up gradually.
**Why:** On *The Nightmare Before Christmas* the mains swung between 95 and 125 volts, so stages were held within a volt of 117. Pete Kozachik ran mini bulbs at 100 volts with a quarter CTB gel to correct colour, and never switched them on full to avoid thermal shock.
**Apply:** Put current-sensing alarms on groups of lamps, and match a replacement bulb's brightness to earlier frames.
**Source:** Pete Kozachik, *Stop Motion Without Compromise*, American Cinematographer (Dec 1993), [link](https://theasc.com/article/nightmare-before-christmas/) · verified

### ANI-SMS-04 · Build animator access into the set and lens choice
**Rule:** Favour wider lenses (about 17 to 24 mm, sometimes 15 mm) and design access in: trap doors, flying lights, shooting into mirrors.
**Why:** Animator access sets the pace of a stop-motion shoot, and short lenses leave working room.
**Apply:** Before lighting, have the animator do a reach test into the set with the lens in place.
**Source:** Pete Kozachik (as ANI-SMS-03) · verified
**See also:** ../cinematography/lenses.md

### ANI-SMS-05 · In object animation, know the ending before you shoot and make the sound yourself
**Rule:** Spend more time thinking than shooting, record your own foley with the real props, and print replacements for objects that can't really be cut.
**Why:** PES says sound "sells" a hard object as soft food. His jalapeño (a Christmas bulb) needed printed, painted replacements, and live video feedback helped him refine complex moves.
**Apply:** Have a rough cut with sound by about three-quarters of the way through the edit.
**Source:** PES to Benjamin Wheelock, Salon (10 Feb 2013), [link](https://www.salon.com/2013/02/10/pes_i_worked_on_this_for_years/) · verified
**See also:** ../sound-design/animation-and-miniatures.md

### ANI-SMS-06 · Treat the script as a starting point and leave room for the material
**Rule:** Leave unscripted time on set for discoveries with the objects and materials, and plan for the script to change while the sets are built.
**Why:** Jan Švankmajer says filming awakens unplanned images, and he grounds the surreal in real, touched objects. The Brothers Quay treat texts as a basis, and say the script grows and evolves as the décor is built.
**Apply:** Schedule a rewrite after the set build and an exploration day per sequence.
**Source:** *Jan Švankmajer*, Wikipedia, [link](https://en.wikipedia.org/wiki/Jan_%C5%A0vankmajer) · secondary; *Brothers Quay*, Wikipedia, [link](https://en.wikipedia.org/wiki/Brothers_Quay) · secondary

## Tier 2 · Advanced technique

### ANI-SMS-07 · Program camera moves from frame counts and marks, then vary the speed
**Rule:** Build motion-control moves from exact frame counts and the animator's marks, refine them with filmed run-throughs, and vary the speed so the move doesn't look canned.
**Why:** Mechanically even moves look robotic next to hand animation. Aardman's earlier answer was home-made trackers and geared heads with marked scales for repeatable moves.
**Apply:** Watch the move at speed with a stand-in before the animator commits.
**Source:** Pete Kozachik (as ANI-SMS-03) · verified; Dave Alex Riddett to Jeff Bond, American Cinematographer (16 Jan 2025), [link](https://theasc.com/article/wallace-gromit-vengeance-most-fowl/) · verified
**See also:** ../cinematography/camera-movement.md

### ANI-SMS-08 · Automate any per-frame sequence of passes
**Rule:** When each frame needs several exposures or passes, program the sequence in the capture software and lock it against manual changes.
**Why:** One accidental double exposure can ruin days of animation, so Kozachik wrote software to run each frame's exposure sequence.
**Apply:** Extend the checklist for multi-pass shots and have a second person confirm the pass list on frame one.
**Source:** Pete Kozachik (as ANI-SMS-03) · verified

### ANI-SMS-09 · Drive lighting effects from the capture software so they repeat exactly
**Rule:** Program flickers, candles and signs as preset patterns that replay identically for every pass.
**Why:** Riddett's candle was three computer-controlled LEDs on thin wires, alternating so shadows moved. Because the pattern was preset, it could be repeated for camera moves and rig-removal plates.
**Apply:** Shoot the clean pass and confirm it lines up frame for frame with the hero pass.
**Source:** Dave Alex Riddett (as ANI-SMS-07) · verified

### ANI-SMS-10 · Keep rig shadows off animated objects
**Rule:** Place lights so rigs never throw shadows onto puppets or props that move, and shoot rigged characters against greenscreen where possible.
**Why:** A rig shadow on a puppet becomes a hand-painted fix. Riddett: we can't be throwing shadows of the rigs over other animated objects.
**Apply:** Before the shot, flag every rig and check its shadow at the extreme positions of the move.
**Source:** Dave Alex Riddett (as ANI-SMS-07) · verified

### ANI-SMS-11 · Pull mattes in camera with front-lit and back-lit passes
**Rule:** To key small puppets without bluescreen, shoot a front-light pass and a back-light pass for every frame with DMX lighting, and use physical set edges as natural occluders.
**Why:** *Marcel the Shell with Shoes On* built its alpha mattes this way, changing the lighting for each of a frame's exposures.
**Apply:** Check that the matte pass registers exactly with the beauty pass on frame one.
**Source:** Eric Adkins in Joe Fordham, *Small Wonder*, American Cinematographer (25 Jul 2022), [link](https://theasc.com/article/marcel-the-shell-with-shoes-on/) · verified

### ANI-SMS-12 · Shoot the clean plate before you strike anything
**Rule:** For moving camera with animated characters, shoot the animated pass, remove everything that moves, and repeat the identical move as a clean plate.
**Why:** The clean plate is what lets VFX remove rigs and disturbances later.
**Apply:** Don't strike the set until the clean pass has been checked for registration against the hero pass.
**Source:** Will Becher, *CEEA Talks: Aardman's 50th* (6 Aug 2025), [link](https://ceeanimation.eu/news/ceea-talks-celebrating-aardmans-50th-anniversary-the-ee-as-in-cheese/) · secondary
**See also:** ../motion-design-and-vfx/compositing-and-integration.md

### ANI-SMS-13 · Prefer in-camera projection for light effects, advanced with the puppet
**Rule:** Project light effects onto the set with a miniature projector and advance the projected animation frame by frame with the puppet.
**Why:** *Vengeance Most Fowl* projected code onto a puppet and back-projected sparks onto translucent backdrops, which gave real interaction and natural defocus for free.
**Apply:** Sync projector frames to capture through the software or a manual advance list.
**Source:** Dave Alex Riddett (as ANI-SMS-07) · verified; Will Becher (as ANI-SMS-12) · secondary

### ANI-SMS-14 · For tiny characters in real spaces, fake the imperfections of a real camera
**Rule:** Shoot a stand-in pass and a clean plate, have the focus puller roll through focus, and add slight handheld bobble or moving light.
**Why:** Controlled imperfection reads as real camera work. Bianca Cline found flickering or moving light more realistic. At 12-inch focus distances, depth of field is very shallow even at T8.
**Apply:** Compare a locked-off take with a bobbled take side by side.
**Source:** Bianca Cline (as ANI-SMS-11) · verified
**See also:** ../cinematography/macro-and-miniature.md

### ANI-SMS-15 · Get real motion blur when the fastest action needs it
**Rule:** For true blur, use go-motion (a rod puppet on motors that record hand-animated moves and replay them during the exposure), or low-tech versions: Vaseline on glass, bumping the puppet during the exposure, or moving the table.
**Why:** Phil Tippett's go-motion made the *Dragonslayer* dragon move during each exposure rather than between them, which removed the strobing.
**Apply:** Test the blur method on the fastest action and compare it with blur added in post.
**Source:** *Go motion*, Wikipedia, [link](https://en.wikipedia.org/wiki/Go_motion) · secondary

### ANI-SMS-16 · When combining with live-action plates, rebuild the plate's light on the miniature
**Rule:** Read the key-light direction off the plate, keep lighting diagrams during the plate shoot, and filter until the colour matches. Avoid wide lenses when re-photographing rear projection, and flash plates to lift their blacks.
**Why:** Harryhausen's creatures matched the footage only when the plate's key direction and colour were reproduced. Wide lenses show the projector hot spot.
**Apply:** Hold a grey ball and the puppet in frame and check both against the plate's corners and centre before animating.
**Source:** Ray Harryhausen (as ANI-SMS-01) · verified
**See also:** ../motion-design-and-vfx/compositing-and-integration.md

### ANI-SMS-17 · Design the actors' eyelines before the plate shoot
**Rule:** Give actors eyeline sketches and physical markers (poles, cardboard cutouts), shoot a stand-in movement reference, then a clean plate of the actor reacting to nothing.
**Why:** Actors are effectively shadowboxing, so eyelines and timing have to be designed in advance.
**Apply:** Record the creature's distance from camera relative to the actors for every setup.
**Source:** Ray Harryhausen (as ANI-SMS-01) · verified

### ANI-SMS-18 · With rear-screen compositing, keep actors behind or beside the puppet
**Rule:** Stage the action so actors don't cross in front of the puppet, and bring in a full-size prop when they must.
**Why:** On *RoboCop* the ED-209 was rear-screen composited in the Harryhausen manner, which ruled out action in front of the puppet.
**Apply:** Check every board for foreground crossings before choosing the method.
**Source:** Ron Magid, *Tried-and-True Style for RoboCop*, American Cinematographer (Jul 1988), [link](https://theasc.com/article/robocop-tippett-animation/) · secondary

### ANI-SMS-19 · Drive digital effects from filmed physical reference
**Rule:** Shoot a practical test of any effect before writing the CG brief, so the digital work stays on-model with the stop motion.
**Why:** For *Wildwood*'s ivy, Laika filmed wires pulled from miniature trees at 240 fps and played the footage backwards, instead of simulating from scratch.
**Apply:** Attach the practical test to the VFX brief as the look target.
**Source:** Steve Emerson to Jamie Lang, Cartoon Brew (14 Oct 2026), [link](https://www.cartoonbrew.com/events/wildwood-steve-emersson-view-conference-267874.html) · secondary

### ANI-SMS-20 · For cut-out silhouettes, hinge every limb and light from below
**Rule:** Cut each limb as a separate piece from black card and thin lead, join them with wire hinges, and light from underneath the glass so the hinges disappear. Cut the backgrounds from layered transparent paper so the frame shares one style.
**Why:** This is how Lotte Reiniger built her figures for *The Adventures of Prince Achmed*.
**Apply:** At the shooting exposure, check that no hinge shows in silhouette.
**Source:** Lotte Reiniger, *Scissors Make Films*, Sight and Sound (Spring 1936, BFI web 2020), [link](https://www.bfi.org.uk/sight-and-sound/features/scissors-make-films-lotte-reiniger-creating-her-magical-animations/) · verified

### ANI-SMS-21 · For music-driven cut-out, measure the score before cutting a figure
**Rule:** Record and measure the soundtrack first, work out the number of shots from its musical length, then plan how far each figure moves per frame.
**Why:** Reiniger timed her animation to a pre-measured score.
**Apply:** Build the exposure sheet from bar counts before you cut any figures.
**Source:** Lotte Reiniger (as ANI-SMS-20) · verified
**See also:** ANI-LOP-23

### ANI-SMS-22 · Build depth and atmosphere from planes you can move
**Rule:** Split characters and backgrounds across glass planes. Put changing textures (sand, soap, paint) on a lower plane, and get atmosphere from diffusing layers whose distance you vary.
**Why:** Berthold Bartosch said that with soap one can do everything. Yuri Norstein's fog in *Hedgehog in the Fog* is tracing paper: close over the hedgehog it's nearly invisible, and moved toward the camera it makes him disappear.
**Apply:** In digital compositing, animate a diffusion layer's depth rather than its opacity.
**Source:** *The Adventures of Prince Achmed*, Wikipedia, [link](https://en.wikipedia.org/wiki/The_Adventures_of_Prince_Achmed) · secondary; *A Guide to Yuri Norstein*, Animation Obsessive (10 May 2021), [link](https://animationobsessive.substack.com/p/a-guide-to-yuri-norstein-hedgehog) · secondary

### ANI-SMS-23 · Choose objects whose shape and colour rhyme with what they stand for
**Rule:** In object animation, pick familiar objects whose shape and colour echo the thing they replace, and make the transformation the gag.
**Why:** PES likes taking familiar objects and transforming them. *Fresh Guacamole* cuts a baseball into dice and uses a grenade for an avocado.
**Apply:** Sketch the substitution chain before shooting and check that each swap reads in a single frame.
**Source:** PES, Glimmer blog interview (c. 2024), [link](https://glimmer.io/blog/go-inside-the-mind-of-pes-the-stop-motion-animator-making-ordinary-objects-extraordinary/) · verified

### ANI-SMS-24 · In pixilation, keep the shifts that show the human hand
**Rule:** Keep unintended shifts between frames rather than cleaning them all up, and choose a photographic look (black and white, grain, flash) that suits a medium made of photographs.
**Why:** Simón Bucher's line is "Embrace the error". The shifts show human handling.
**Apply:** Reshoot a pixilation frame only when a shift reads as a mistake rather than as texture.
**Source:** Simón Bucher to Jamie Lang, Cartoon Brew (14 Sep 2026), [link](https://www.cartoonbrew.com/stop-motion/denominacion-de-origen-simon-bucher-pixilation-266505.html) · secondary
**See also:** ANI-SMP-01

## Tier 3 · Fundamentals experts still slip on

### ANI-SMS-25 · Downsize lamps and lean on long exposures
**Rule:** Use smaller globes (for example 1K instead of 2K) and make up the light with long exposures and wider stops.
**Why:** Smaller globes cut power draw and stage heat, and heat makes puppets and sets drift. Stop motion can take long exposures that live action can't.
**Apply:** Log stage temperature through the day alongside any drift you see in puppets or sets.
**Source:** Pete Kozachik (as ANI-SMS-03) · verified

### ANI-SMS-26 · Check the full-resolution capture, not the live view
**Rule:** Compare high-resolution captures with live view early and often. When the set is too dark for live view, use a bash light that switches off before capture.
**Why:** Exposure, focus and framing differ between live view and the stills.
**Apply:** Compare the first full-resolution frame with live view at 100% zoom before you animate.
**Source:** Dragonframe, *FAQ*, [link](https://www.dragonframe.com/faq/) · verified

### ANI-SMS-27 · Light small eyes for a catch-light
**Rule:** Use small, controllable profile lamps with shutters and gobos scaled to the puppets, and make sure the key catches the eyes.
**Why:** A beady-eyed character dies without a catch-light, and full-size film lamps are too coarse at this scale.
**Apply:** Check the catch-light through the hero lens at the character's key head angles.
**Source:** Dave Alex Riddett (as ANI-SMS-07) · verified
**See also:** ../cinematography/lighting.md

## Self-check before you ship

- [ ] Did a 50-frame empty-set test show no flicker?
- [ ] Is the power regulated, and are practicals under-driven?
- [ ] Can the animator reach everything with the lens in place?
- [ ] Are light effects and camera moves programmed to repeat exactly?
- [ ] Are rig shadows clear of animated objects?
- [ ] Have the clean plates and matte passes been shot and checked before striking?
- [ ] For plates, does the miniature's light match the plate's key and colour?
- [ ] For cut-out work, are the hinges invisible at the shooting exposure?

## See also

- [Stop-motion performance](stop-motion-performance.md)
- [Macro and miniature](../cinematography/macro-and-miniature.md), [Lighting](../cinematography/lighting.md), [Stop-motion and tabletop sets](../production-design/stop-motion-and-tabletop-sets.md)
- [Compositing and integration](../motion-design-and-vfx/compositing-and-integration.md), [Sound for animation](../sound-design/animation-and-miniatures.md)
