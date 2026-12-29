---
id: MOT-TRN
title: Transitions and visual continuity
skillset: motion-design-and-vfx
summary: How to design transitions that carry meaning, preserve spatial logic and keep the eye and momentum continuous between scenes, states and shots.
open_when: ["linking scenes in a motion piece", "a transition feels like a gimmick", "morphs, match cuts or push-throughs", "UI or product state changes", "the eye gets lost between shots"]
related: [motion-principles.md, frame-design-and-layout.md, title-sequences.md, ../editing/README.md]
---

# Transitions and visual continuity

In time-based design, the change between two frames is where meaning lives. Good transitions are smooth; great ones explain how two things relate (becomes, contains, replaces, belongs to), keep the viewer oriented in space, and hand the eye and the momentum across the join. Editorial cutting craft lives in [../editing/README.md](../editing/README.md).

## Tier 1 · Master principles

### MOT-TRN-01 · Design the transitions first; they are the medium
**Rule:** Treat transitions as the primary design problem, not glue added after the scenes are done.
**Why:** Karin Fong calls transitions "the crux of designing with a time-based medium": the drama is in how things are revealed.
**Apply:** In boards, draw the change between frames, not just the frames. Budget the most time for the transitions that carry the concept.
**Source:** Karin Fong, Unequal Measure, 2020, [link](https://www.unequalmeasure.org/karin-fong-interview/) · verified

### MOT-TRN-02 · Every transition states a relationship
**Rule:** Choose the transition type by what it says: transformation means A becomes B; masking means the same content takes a new role; parenting means one thing belongs to another; a cut means they are separate.
**Why:** Willenskomer's principles show motion creating continuity, narrative and relationship; a transition that implies the wrong relationship confuses even when it looks slick.
**Apply:** Name the relationship between each pair of scenes before choosing the move.
**Source:** Issara Willenskomer, UX in Motion Manifesto, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified

### MOT-TRN-03 · Keep spatial logic: things leave the way they will return
**Rule:** Establish where off-screen spaces are and keep them consistent; elements should exit and re-enter along matching paths.
**Why:** Apple's fluid-interface team found consistent exit and entry paths build a stable mental map; breaking direction makes viewers feel lost.
**Apply:** Sketch a map of your piece's spaces (left is past, right is future, down is deeper) and stick to it.
**Source:** Apple, Designing Fluid Interfaces, WWDC18, [link](https://asciiwwdc.com/2018/sessions/803) · verified

### MOT-TRN-04 · Hint the destination early
**Rule:** Let a transition visibly grow from the start state toward the end state so the outcome feels predictable.
**Why:** Predictable transitions feel controlled and fluent; surprises should be chosen, not accidental.
**Apply:** In the first third of the transition, the end state's shape, colour or position should already be suggested.
**Source:** Apple, WWDC18 session 803, [link](https://asciiwwdc.com/2018/sessions/803) · verified

### MOT-TRN-05 · Use one image that is two things
**Rule:** The strongest transitions are visual puns: a shape that is the last image and the next at once.
**Why:** Fong favours optical illusions and images that read two ways; Clair's double exposures meld person and place.
**Apply:** Look for matching shapes between consecutive scenes (circle to eye to moon) and stage both scenes so the shape sits in the same screen position.
**Source:** Karin Fong, [link](https://www.unequalmeasure.org/karin-fong-interview/) · verified; Patrick Clair, True Detective, [link](https://www.artofthetitle.com/title/true-detective/) · verified

### MOT-TRN-06 · Carry momentum across the join
**Rule:** Match the speed and direction of motion leaving one scene with motion entering the next.
**Why:** A stop at the cut reads as a reset; continuous velocity reads as one thought.
**Apply:** In the graph editor, check that outgoing and incoming speeds are similar at the transition frame. Apple's springs hand a gesture's velocity to the animation that follows; using that idea across a cut is this library's own extension.
**Source:** Apple on velocity handoff, [link](https://asciiwwdc.com/2018/sessions/803) · verified
**See also:** MOT-PRN-06

### MOT-TRN-07 · Earn complex transitions; start editorial
**Rule:** Solve the sequence with simple editorial transitions first, then build complex ones only where they add meaning.
**Why:** Sander van Dijk's course teaches simple editorial transitions before complex, Blend Manifesto-style ones, and timing for impact. A reel of flashy transitions with no purpose is the classic junior tell.
**Apply:** Cut a version with straight cuts and dissolves. Add a designed transition only where the cut version loses the idea.
**Source:** Sander van Dijk, Advanced Motion Methods, [link](https://schoolofmotion.com/courses/advanced-motion-methods) · verified

## Tier 2 · Advanced technique

### MOT-TRN-08 · Hand the eye off
**Rule:** Place the point of interest at the end of one scene where the eye will find the point of interest of the next.
**Why:** You control the gaze in time; if the next read appears elsewhere, the viewer spends the first beat searching.
**Apply:** Overlay the last frame and first frame at 50 percent and check the two focal points line up or are joined by motion.
**Source:** Karin Fong on controlling the viewer's gaze, [link](https://www.unequalmeasure.org/karin-fong-interview/) · verified
**See also:** ../editing/README.md

### MOT-TRN-09 · Push through into a new space
**Rule:** Move the camera through an object (an eye, a window, a letter) to enter the next world.
**Why:** Daniel Kleinman framed Skyfall's titles as Bond's psyche by pushing through his iris; the push both transitions and states "we are going inside".
**Source:** James Bond: 50 Years of Main Title Design, [link](https://www.artofthetitle.com/feature/james-bond-50-years-of-main-title-design/) · verified

### MOT-TRN-10 · Choose the technique per morph
**Rule:** Pick 3D, hand animation or compositing for each morph on its own merits.
**Why:** On Good Books' Metamorphosis, Buck built only the book-to-flowers morph in 3D; other morphs were pencil tested and finished in 2D tools.
**Source:** Buck (Ryan Honey, Joshua Harvey), Motionographer, 2012, [link](https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/) · verified
**See also:** MOT-3DP-05

### MOT-TRN-11 · Plan transitions in a boardomatic
**Rule:** Time every transition in a boardomatic before animation, and revise there.
**Why:** Buck planned imagery and transitions scene by scene through storyboards and a boardomatic, revising some up to the end; fixing them in animation costs far more.
**Source:** Buck, [link](https://motionographer.com/2012/03/26/interview-buck-good-books-metamorphosis/) · verified
**See also:** MOT-WRK-01

### MOT-TRN-12 · Let colour carry the change
**Rule:** Use a palette shift as the transition itself when the change is of place, time or mood.
**Source:** Kuntzel + Deygas, Catch Me If You Can, [link](https://www.artofthetitle.com/title/catch-me-if-you-can/) · verified

### MOT-TRN-13 · Move between full frame and split screen
**Rule:** Treat splits and full frames as states you can transition between, not fixed layouts.
**Source:** Pablo Ferro, The Thomas Crown Affair, [link](https://www.artofthetitle.com/feature/pablo-ferro-a-career-retrospective-part-1/) · verified

### MOT-TRN-14 · Use optical artefacts as glue to the music
**Rule:** Glitches, flares and photographic distortions can stitch disparate shots and lock them to the music.
**Why:** Clair stitched True Detective with photographic distortion and optical glitches to emphasise the double exposures and meld animation with music.
**Apply:** Place artefacts on musical accents, not randomly, and keep them under the flash limit (MOT-PRN-19).
**Source:** Patrick Clair, [link](https://www.artofthetitle.com/title/true-detective/) · verified

### MOT-TRN-15 · Scale and dolly to show inside, behind and in front
**Rule:** Use zooms, dollies and scale changes to show that new content is inside or behind the old.
**Why:** Willenskomer's dolly-and-zoom and dimensionality principles show where objects come from and how spaces nest.
**Source:** Issara Willenskomer, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified

### MOT-TRN-16 · Keep context during overlays
**Rule:** When something opens over a scene, blur or dim the scene behind rather than cutting it away.
**Why:** Obscuration keeps the viewer oriented to where they came from.
**Source:** Issara Willenskomer, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified

### MOT-TRN-17 · Bigger transformations need more time
**Rule:** A container expanding to full screen needs longer than a small state change.
**Why:** Material uses about 400 ms for a button expanding to a sheet and 500 ms for a card going full screen, both on emphasized easing.
**Source:** Material Design 3, [link](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) · secondary

## Tier 3 · Fundamentals experts still slip on

### MOT-TRN-18 · Don't let motion contradict what the eye sees
**Rule:** Never move separate-looking things as a group, or grouped things separately.
**Source:** Issara Willenskomer, [link](https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto) · verified

### MOT-TRN-19 · If everything transitions, nothing does
**Rule:** Start simple and keep most changes plain, so the designed transitions stand out.
**Why:** Apple's motion lead advises starting simple and avoiding motion that gets in the way.
**Source:** Apple, WWDC18 session 803, [link](https://asciiwwdc.com/2018/sessions/803) · verified

### MOT-TRN-20 · Check the middle frames
**Rule:** Scrub transitions frame by frame: the half-way frames are where morphs and wipes look broken.
**Source:** Kyle Cooper, [link](https://reverttosaved.com/2009/03/26/from-the-archives-an-interview-with-kyle-cooper/) · verified

### MOT-TRN-21 · Vary transition rate with the music's phrasing
**Rule:** Speed transitions up and slow them down with the music rather than one per bar.
**Source:** Pablo Ferro, [link](https://www.artofthetitle.com/feature/pablo-ferro-a-career-retrospective-part-1/) · verified

## Self-check before you ship
- [ ] Can you name the relationship each transition states?
- [ ] Is off-screen space consistent through the piece?
- [ ] Does the end state appear early in each transition?
- [ ] Do focal points line up or move across the join?
- [ ] Is momentum continuous where the idea is continuous?
- [ ] Would a straight cut do the job just as well? If so, cut.
- [ ] Do half-way frames look designed?

## See also
- [motion-principles.md](motion-principles.md), [frame-design-and-layout.md](frame-design-and-layout.md), [title-sequences.md](title-sequences.md)
- Cutting and match cuts: [../editing/README.md](../editing/README.md)
