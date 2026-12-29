---
id: MOT-PRN
title: Motion principles for design (easing, curves, timing)
skillset: motion-design-and-vfx
summary: How masters shape easing, curves, offsets, springs and timing so graphic motion feels intentional rather than preset.
open_when: ["motion feels generic or 'template'", "tuning curves in the graph editor", "choosing durations and easing for a brand or UI", "overshoot or bounce looks wrong", "timing graphics to music"]
related: [transitions-and-continuity.md, typography-and-on-screen-text.md, 3d-and-procedural-motion.md, workflow-and-templates.md, ../animation/README.md]
---

# Motion principles for design (easing, curves, timing)

Graphic motion has no character acting to hide behind: the curve is the performance. Good work eases; great work gives each move a reason, a hierarchy and a voice, and keeps momentum alive between keyframes instead of stopping at every one.

## Tier 1 · Master principles

### MOT-PRN-01 · Finish every hero move in the graph editor, not with a preset
**Rule:** Treat Easy Ease and plugin presets as a first pass only; shape the curves of every move that matters by hand.
**Why:** Presets give every move the same symmetric personality, which is what makes motion read as template. Hand-shaped curves are where taste shows.
**Apply:** Block with presets, then open the graph editor on hero moves and make the handles asymmetric to suit the action. If a piece looks generic, check whether any curve was ever touched.
**Source:** Joey Korenman calls presets a place to start before the curve editor, [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified; Ben Marriott says giving up easing plugins for months and working only in the graph editor was his biggest skill jump, [link](https://elements.envato.com/learn/ben-marriott) · verified; Korenman calls curve plugins a "time-saver, not a crutch", [link](https://schoolofmotion.com/blog/flow-after-effects) · verified
**See also:** MOT-WRK-09

### MOT-PRN-02 · One hero per beat; offset everything else from it
**Rule:** Decide which element leads each moment, animate it first, and stagger the supporting elements after it.
**Why:** Offset and delay tell viewers which things are separate and which matter more. Moving everything at once flattens hierarchy, and grouping things in motion that look separate tells the eye something false.
**Apply:** Mark the hero on your animatic. Offset secondary layers by a few frames and judge the cascade at speed. If two objects move together, they should belong together.
**Source:** Issara Willenskomer, UX in Motion Manifesto (offset and delay; parenting), [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified; Sander van Dijk teaches a hero element driving the animation, per a student write-up, [link](https://www.behance.net/gallery/93185211/Advanced-Motion-Methods) · community
**See also:** MOT-LAY-02, MOT-TRN-02

### MOT-PRN-03 · Time to the music before you animate a single key
**Rule:** Build an animatic on the final (or temp) track first and let the music set the structure, hits and holds.
**Why:** Rhythm is the skeleton of motion design; retiming finished animation to music is slow and it shows.
**Apply:** Mark beats and phrases on the timeline, place holds on phrase ends, and vary the cut and move rate with the music rather than hitting every beat. Try more than one temp track: the same picture plays very differently.
**Source:** Sander van Dijk, Advanced Motion Methods (animatic first, animation structured around music), [link](https://schoolofmotion.com/courses/advanced-motion-methods) · verified; Pablo Ferro synced colour changes and cuts to music, speeding up and slowing beats, [link](https://www.artofthetitle.com/feature/pablo-ferro-a-career-retrospective-part-1/) · verified; Karin Fong on testing several temp tracks, [link](https://www.commarts.com/columns/appetizing-the-audience) · verified
**See also:** MOT-TTL-07, ../sound-design/README.md

### MOT-PRN-04 · Easing carries period, genre and brand: choose it like a typeface
**Rule:** Pick the character of your easing (snappy, sliding, floaty, mechanical) to fit the world, and keep it consistent.
**Why:** A modern "snap and lock" ease can date a period piece as surely as the wrong font; easing that clashes with the brand breaks the viewer's expectation.
**Apply:** Write the motion voice in a sentence ("smooth, sliding, optical-era") before animating. On Stranger Things the team dropped a snappy locking-in move as too modern for 1983 and used smoother slides.
**Source:** Michelle Dougherty and team, Stranger Things, Art of the Title, [link](https://www.artofthetitle.com/title/stranger-things/) · verified; Willenskomer on easing misaligned with brand, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified
**See also:** MOT-WRK-03, MOT-TYP-06

### MOT-PRN-05 · Overshoot must be earned by the energy of the move
**Rule:** Start with no overshoot (fully damped) and add bounce only when the motion carries real momentum or the bounce means something.
**Why:** Springy settles on everything distract and cheapen; bounce reads as a property of the object's energy, so unearned bounce looks like a preset.
**Apply:** Tune with two ideas, damping (overshoot) and response (speed), not duration. A thrown or flicked element may wobble; a title card arriving gently should not.
**Source:** Apple, Designing Fluid Interfaces, WWDC18 session 803 (start at full damping, bounce only with momentum), [link](https://asciiwwdc.com/2018/sessions/803) · verified; Nathan Gitter on converting damping/response to stiffness, [link](https://medium.com/@nathangitter/building-fluid-interfaces-ios-swift-9732bb934bf5) · community
**See also:** MOT-PRN-14

### MOT-PRN-06 · Don't let speed drop to zero at every keyframe
**Rule:** Where one move flows into another, keep velocity through the middle key; only let speed hit zero where you want a real stop.
**Why:** Stopping at every key gives robotic, stop-start motion. Carrying speed through gives tension into an overshoot and continuity between moves.
**Apply:** In the speed graph, check middle keys: is the speed zero there by accident? Use roving or continuous keys, or pull the speed up so it only reaches zero at the end.
**Source:** Joey Korenman keeps speed from hitting zero until the end to add tension to overshoots, [link](https://schoolofmotion.com/blog/flow-after-effects) · verified; Apple on handing velocity from one motion to the next, [link](https://asciiwwdc.com/2018/sessions/803) · verified
**See also:** MOT-TRN-06

## Tier 2 · Advanced technique

### MOT-PRN-07 · Read the value graph for shape, the speed graph for curved paths
**Rule:** Shape timing in the value graph (steepness is speed, flat is still) with separated dimensions; switch to the speed graph when the layer moves on a curved spatial path.
**Why:** Separated dimensions let X and Y ease independently; on curved paths, editing the value graph can distort the path, while the speed graph changes timing only.
**Apply:** Separate dimensions for most UI-style moves. For arcs, keep dimensions joined and tune speed. Inverted curves give a quick pop and a slow settle.
**Source:** Joey Korenman, [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified and [link](https://schoolofmotion.com/blog/flow-after-effects) · verified; Olaf Motion on speed vs value graph use, [link](https://olafmotion.com/motion-knowledge/speed-graph-vs-value-graph-after-effects/) · community

### MOT-PRN-08 · Scale duration to the size of the change; exit faster than you enter
**Rule:** Small state changes get short durations, large spatial transforms longer ones; elements entering decelerate, elements leaving accelerate and take less time.
**Why:** Viewers need time to follow big changes but not to watch something leave. Material's system runs from 50 ms for tiny changes to about 1 s for ambient moves.
**Apply:** Build a duration ladder (short, medium, long) and assign by distance and area. Material pairs, for example, about 400 ms decelerate for enter with about 200 ms accelerate for exit.
**Source:** Material Design 3, Easing and duration tokens, [link](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) · secondary; pairings from a Material reference, [link](https://github.com/hamen/material-3-skill/blob/master/skills/material-3/SKILL.md) · community
**See also:** MOT-WRK-03

### MOT-PRN-09 · Very short moves can't afford a slow start
**Rule:** For moves under about 100 ms (or 3 frames at 30 fps), use a fast-starting curve or none at all.
**Why:** A heavy ease-in eats most of a tiny duration, so the response feels late and sluggish.
**Apply:** Reserve dramatic curves for moves long enough to show them; for micro-feedback, start fast and ease out.
**Source:** Material 3 guidance as summarised in third-party docs (emphasized easing feels sluggish at 50 to 100 ms), [link](https://github.com/hamen/material-3-skill/blob/master/skills/material-3/SKILL.md) · community

### MOT-PRN-10 · Bounces accelerate into impact and lose height and time each rebound
**Rule:** A falling object speeds up and stops sharply on contact; never ease into the floor. Each rebound is lower and shorter than the last.
**Why:** An ease at the contact point reads as a soft, floaty surface and kills weight.
**Apply:** Make the curve steep into each contact and eased at each peak. Roughly halve height per bounce with proportionally fewer frames; a short hang at the peak adds cartoon exaggeration.
**Source:** Joey Korenman, [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified

### MOT-PRN-11 · Use the fewest keyframes that give the motion
**Rule:** Get the move with as few keys as possible and do the rest with curve handles.
**Why:** Fewer keys are faster to revise when the client or the music changes, and they give smoother interpolation.
**Apply:** Before adding a key to fix a bump, try the handles. Delete keys that only repeat what the curve already does.
**Source:** Joey Korenman, [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified

### MOT-PRN-12 · Retime footage itself as a mood tool
**Rule:** Consider extreme slowdowns of live footage (to 10 to 20 percent) for a dreamlike, floating quality, and accept some interpolation artefacts if they fit.
**Why:** Patrick Clair used this on True Detective to get a slow, floaty mood; the artefacts that would look cheap elsewhere suited the haunted tone.
**Apply:** Test optical-flow and frame-blend retimes; pick by mood, not by cleanliness.
**Source:** Patrick Clair, True Detective, Art of the Title, [link](https://www.artofthetitle.com/title/true-detective/) · verified

### MOT-PRN-13 · Linear is a deliberate choice, not a default
**Rule:** Ease almost everything that starts or stops on screen; use linear only for constant-rate motion such as mechanisms, rolls, loops or moves that begin and end off screen.
**Where experts differ:** Willenskomer's UX rule is to ease always; constant-rate motion is a distinct flavour in Penner's equations. Ease where a start or stop is seen; go linear where the eye should feel a steady machine or an endless loop.
**Apply:** On loops, check the seam: an ease at the loop point shows as a visible breath.
**Source:** Issara Willenskomer, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified; Robert Penner, Motion, Tweening, and Easing (2002), [link](https://robertpenner.com/easing/penner_chapter7_tweening.pdf) · secondary

### MOT-PRN-14 · For interactive motion, respond on the input frame and stay interruptible
**Rule:** In UI or interactive pieces, begin the response immediately, keep content attached to the finger during drags, and let any animation be redirected mid-flight.
**Why:** Viewers feel even small latency; fixed-duration animations can't respond to new input, springs can.
**Apply:** Prefer springs over timed tweens; project a flick's momentum to where it is heading; use soft rubber-banding at boundaries.
**Source:** Apple, Designing Fluid Interfaces, WWDC18 session 803, [link](https://asciiwwdc.com/2018/sessions/803) · verified

### MOT-PRN-15 · Copy curves to keep a family consistent
**Rule:** Once a curve is right, copy its handles to related keys or save it as a preset so the whole piece shares one motion family.
**Why:** Slightly different curves on related elements read as sloppiness, not variety.
**Apply:** Save two or three house curves per project. Apply them by selecting key pairs, then hand-tune only the hero.
**Source:** Joey Korenman (copying handles; applying one curve to many keys), [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified and [link](https://schoolofmotion.com/blog/flow-after-effects) · verified

## Tier 3 · Fundamentals experts still slip on

### MOT-PRN-16 · Too slow reads mushy, too fast reads broken
**Rule:** Check every duration against both failure modes; motion that is mistimed in either direction pulls attention away from the message.
**Apply:** Watch at real speed on the target screen, not scrubbing. If you notice the motion itself, it is probably too slow; if you miss what changed, too fast.
**Source:** Issara Willenskomer, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified

### MOT-PRN-17 · Know your curve families
**Rule:** In-out easing reads most natural; quadratic is "normal" easing; cubic, quartic, quintic and exponential get progressively snappier and more designed.
**Apply:** When coding motion (expressions, p5, web), pick a named curve on purpose rather than the library default.
**Source:** Robert Penner, Motion, Tweening, and Easing (2002), [link](https://robertpenner.com/easing/penner_chapter7_tweening.pdf) · secondary; Zeh Fernando on the equations' adoption, [link](https://zehfernando.com/2006/robert-penner-updates-his-easing-equations-page/) · secondary

### MOT-PRN-18 · Most principles are spacing problems
**Rule:** Anticipation, overshoot, follow-through and arcs all come down to where the object is on each frame; fix spacing before adding more principles.
**Apply:** For a big move, add a small counter-move before it and let secondary parts settle after the hero. Move along arcs, not straight lines, when the object is organic.
**Source:** Thomas and Johnston's principles applied to motion design, [link](https://motioncircles.com/knowledge/the-12-principles-of-animation-applied-to-motion-design/) · community; School of Motion Animation Bootcamp syllabus, [link](https://schoolofmotion.com/courses/animation-bootcamp) · secondary
**See also:** ../animation/README.md

### MOT-PRN-19 · Never flash more than three times a second over a large area
**Rule:** Keep flashes (including strobing transitions, glitches and saturated red flicker) at three or fewer per second, or below the size and contrast thresholds.
**Why:** It is the WCAG threshold for seizure risk; broadcasters run similar checks.
**Apply:** Check strobes, glitch cuts and beat-synced flashes. If in doubt, run a Harding or PEAT analysis before delivery.
**Source:** W3C, WCAG 2.2 Understanding SC 2.3.1, [link](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) · verified

### MOT-PRN-20 · Judge motion by replaying it, not by staring at curves
**Rule:** The graph is a diagnostic, not the goal; replay at full speed many times and fix what you feel.
**Apply:** Loop the section, watch without looking at the graph, then use curve vocabulary ("too much ease-out on the arrival") to give and take notes.
**Source:** Joey Korenman, [link](https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects) · verified

## Self-check before you ship
- [ ] Has every hero move been hand-shaped, not left on a preset?
- [ ] Is there one clear lead element per beat, with others offset?
- [ ] Was timing built on the music in an animatic first?
- [ ] Does the easing voice fit the period, genre and brand, and is it consistent?
- [ ] Is every overshoot earned by momentum?
- [ ] Do durations scale with the size of change, with exits shorter than entrances?
- [ ] Are there accidental stops at middle keyframes?
- [ ] Does any flash or strobe exceed three per second?

## See also
- [transitions-and-continuity.md](transitions-and-continuity.md), [typography-and-on-screen-text.md](typography-and-on-screen-text.md), [3d-and-procedural-motion.md](3d-and-procedural-motion.md)
- Character acting and the full animation principles: [../animation/README.md](../animation/README.md)
- Music and sound for timing: [../sound-design/README.md](../sound-design/README.md)
