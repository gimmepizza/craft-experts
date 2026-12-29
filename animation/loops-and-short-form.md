---
id: ANI-LOP
title: Loops, cycles and short-form animation
skillset: animation
summary: Building seamless loops and cycles, micro-moment GIFs, music-locked loops and very short films, plus export limits for GIF and phones.
open_when: ["making a looping GIF or social clip", "a loop has a visible seam or hitch", "building walk, run or idle cycles", "timing a loop to music", "making a very short film", "exporting animation for phones or GIF"]
related: [timing-and-spacing.md, weight-and-physics.md, ../short-form-video/README.md, ../short-form-video/hooks.md, ../directing-and-storytelling/short-stories-under-a-minute.md, ../motion-design-and-vfx/README.md]
---

# Loops, cycles and short-form animation

A loop is judged at its seam and a short at its idea. Both are watched many times, so every flaw repeats.
Good loops don't hitch. Great loops have no first frame, close through a deliberate device, and move only what the idea needs.
Hooks, platforms and retention are in [short-form video](../short-form-video/README.md). Procedural motion-design technique is in [motion design](../motion-design-and-vfx/README.md).

## Tier 1 · Master principles

### ANI-LOP-01 · Build the loop so any frame could be the first
**Rule:** Make a "perfect loop" with no frame that reads as a start or a reset.
**Why:** Feeds and GIF viewers often start mid-loop, so there is no guaranteed frame one. Rebecca Mock's ideal is the perfect loop.
**Apply:** Start playback from three random frames. If any of them feels like a beginning, the seam is still there.
**Source:** Rebecca Mock (ICON9 workshop) via Sara Barnes, *How to get more from GIFs*, Creative Bloq (21 Nov 2016), [link](https://www.creativebloq.com/how-to/get-more-from-gifs) · secondary

### ANI-LOP-02 · Fix a bad seam in the motion, never with a flash or glitch
**Rule:** If you're reaching for a transition effect at the wrap, re-time or re-space the last 4 to 6 frames into frame 0 instead.
**Why:** Dave Whyte (Bees & Bombs) used glitch effects early on to hide loops that didn't quite work, and came to see that a perfect loop just fits the form better.
**Apply:** Delete any effect that sits only on the wrap frames and solve the motion.
**Source:** Dave Whyte, interview, Motion Art Journal (c. 2019, read via search excerpt), [link](https://the-art-of-animated-gifs.tumblr.com/post/183903030520/interview-with-dave-whyte-of-bees-and-bombs) · secondary

### ANI-LOP-03 · Never show the wrap pose twice
**Rule:** Drive the loop with a time value from 0 to 1 and don't render t = 1, which is the same as frame 0. In a drawn or keyed timeline, use the closing key to inbetween into the wrap, then delete it.
**Why:** If both the first and last frames are rendered, that pose plays twice and you get a visible hitch.
**Apply:** Frames rendered should equal the loop length, with t = frame / N.
**Source:** Etienne Jacob, *Making a first gif with Processing*, bleuje.com (28 Nov 2020), [link](https://bleuje.com/tutorial1/) · verified

### ANI-LOP-04 · Choose the loop's closing device on purpose
**Rule:** Pick how the loop closes: there and back again, a closed path, figure and ground swapping, a 3D form passing through a flat view, or a "strange loop" that ends in a state resembling the start but larger or smaller.
**Why:** Each device closes in a different way. Strange loops, such as an Escher staircase or scaling squares, are the basis of infinite-zoom loops.
**Apply:** For an infinite zoom, end on a frame that contains a scaled copy of the opening. For a transformation, pass through a silhouette or flat view where one form can hand over to the next.
**Source:** Craig S. Kaplan, *Mathematical Animated GIFs*, Isohedral (9 Dec 2019), [link](https://isohedral.ca/mathematical-animated-gifs/) · verified

### ANI-LOP-05 · Move only one or two things
**Rule:** In a micro-moment loop, animate only one or two elements, and make sure each motion furthers the main idea.
**Why:** Rebecca Mock: in life usually only one or two things are moving. Google Doodles art director Erich Nagler says motion has to further the main concept.
**Apply:** List every moving element and cut until each one carries meaning.
**Source:** Susan Hodara, *When to Give an Illustration Legs*, Communication Arts, [link](https://www.commarts.com/columns/when-to-give-an-illustration-legs) · secondary
**See also:** ANI-STG-02

### ANI-LOP-06 · Don't animate away an image's ambiguity
**Rule:** Before animating an illustration, ask what the motion would reveal, and whether it should be revealed.
**Why:** Françoise Mouly's example is a figure in mid-air whose path is unclear, where "you are better off not knowing". Motion settles the question a still leaves open.
**Apply:** If the power of the image is the unresolved moment, animate the surroundings, not the subject.
**Source:** Françoise Mouly in Susan Hodara (as ANI-LOP-05) · secondary

### ANI-LOP-07 · In a short, put the concept ahead of polish
**Rule:** Lock the concept and timing before spending time on finish, and finish the piece even if you doubt it.
**Why:** Kirsten Lepore: visual inconsistencies or rough animation are easily forgiven if the piece works conceptually. A short is remembered for its idea.
**Apply:** Show a rough animatic. If the idea doesn't land in rough form, polish won't save it.
**Source:** Kirsten Lepore, interview, Booooooom (1 Oct 2012), [link](https://www.booooooom.com/2012/10/01/kirsten-lepore-interview/) · verified
**See also:** ../directing-and-storytelling/short-stories-under-a-minute.md

## Tier 2 · Advanced technique

### ANI-LOP-08 · Make every sub-cycle divide the master loop
**Rule:** Choose master lengths with many divisors (24, 48, 72, 96, 120 frames) and give each sub-cycle (blink, tail, flag, background car) a length that divides evenly into it. Use different divisors (8, 12, 24) to make parts feel independent.
**Why:** A sub-cycle that doesn't divide evenly breaks at the wrap. Raymond Schlitter runs a 4-frame car inside a 96-frame loop.
**Apply:** Write the master length and every sub-cycle length on the sheet and check the division.
**Source:** Raymond Schlitter, *Pixelblog 23: Parallax Scrolling*, SLYNYRD (Nov 2019), [link](https://www.slynyrd.com/blog/2019/11/12/pixelblog-23-parallax-scrolling) · verified

### ANI-LOP-09 · Stagger finished loops like building blocks so nothing resets together
**Rule:** Treat each finished short loop as a block. Duplicate, scale, rotate and reposition the copies, and offset them in time so they don't start together.
**Why:** With blocks resetting at different moments, there is no single reset for the eye to catch. Ori Toor draws 24-frame loops (2 s at 12 fps) and builds pieces from two or three of them, sometimes multiplied many times.
**Apply:** Check the timeline for any frame where several blocks restart at once, and shift one.
**Source:** Ori Toor, *In Focus: Ori Toor's pro-tips*, Inky Goodness (read via search excerpt), [link](https://inkygoodness.com/features/in-focus-ori-toor-pro-tips/) · secondary; Dustin Driver, *Loopism*, dustindriver.com (12 Jan 2017), [link](https://dustindriver.com/loopism-illustrator-and-animator-ori-toor/) · secondary

### ANI-LOP-10 · Offset one periodic motion by position instead of animating many motions
**Rule:** Take one simple motion that loops and shift its phase by position (grid, radial, spiral, noise field) across many copies: feathers, crowds, petals.
**Why:** As long as the base motion is periodic, any phase offset still loops perfectly, and the offsets build complex waves. Etienne Jacob: you can use any offset function and it will loop perfectly.
**Apply:** Check the base cycle loops on its own before you multiply it.
**Source:** Anna Haensch, *Bees and Bombs*, AMS Blog on Math Blogs (13 Nov 2017), [link](https://blogs.ams.org/blogonmathblogs/2017/11/13/bees-and-bombs/) · secondary; Etienne Jacob, *Loop from periodic function and offset*, bleuje.com, [link](https://bleuje.com/tutorial2/) · verified

### ANI-LOP-11 · For conveyor and march-past loops, let each element take its neighbour's place
**Rule:** Over one loop, move each element exactly into the next element's position and state, so nothing has to travel home.
**Why:** A loop that seems to go forward forever closes because every element has taken its neighbour's state. Any element whose start and end states differ will pop.
**Apply:** Put the unavoidable pop off-screen or behind an occluder at the boundary.
**Source:** Etienne Jacob, *Replacement technique*, bleuje.com (28 Nov 2020), [link](https://bleuje.com/tutorial4/) · verified

### ANI-LOP-12 · Make random wobble loop by sampling noise around a circle
**Rule:** For jitter, drift or camera shake inside a loop, sample noise along a circle rather than a straight line.
**Why:** A circular path through 2D noise returns to where it started, giving smooth randomness that repeats. The circle's radius sets the amount of variation.
**Apply:** Replace drifting noise modifiers on secondary motion with circular noise sampling.
**Source:** Etienne Jacob, *Noise loop*, bleuje.com, [link](https://bleuje.com/tutorial3/) · verified

### ANI-LOP-13 · Scrub across the wrap, and wrap motion blur too
**Rule:** Check the seam by scrubbing back and forth across it, not just by playing. If you add motion blur from averaged subframes, wrap their time values so the blur on the seam frame crosses the boundary.
**Why:** At playback speed your eye forgives small spacing jumps. Blur that stops at the loop boundary changes look on exactly one frame and gives the seam away.
**Apply:** Make a test clip of the last 6 frames plus the first 6 and step through it.
**Source:** Etienne Jacob on Dave Whyte's template, *Motion blur template*, bleuje.com (7 Jan 2023), [link](https://bleuje.com/tutorial6/) · verified

### ANI-LOP-14 · Animate a cycle one body part at a time across all its frames
**Rule:** Do legs first across the whole cycle, then arms, head, then the whole-body bob. For wings, animate the wings before the body bob.
**Why:** Working part by part keeps each part's arc and spacing consistent around the cycle. Uneven motion energy between frames is what makes a cycle look weak.
**Apply:** Lock the leg pass across the whole cycle before touching the torso, and play each layer alone in the loop.
**Source:** Raymond Schlitter, *Pixelblog 25: Motion Cycles*, SLYNYRD (Jan 2020), [link](https://www.slynyrd.com/blog/2020/1/23/pixelblog-25-motion-cycles) · verified
**See also:** ANI-PHY-08

### ANI-LOP-15 · Give a walk's bob a triangle-like wave, and redraw asymmetric details
**Rule:** Avoid a pure sine bob. When you mirror the second half of a walk from the first, redraw anything asymmetric (a dress slit, a sidearm) rather than flipping it.
**Why:** A perfect sine bob reads as mechanical, and flipped asymmetric details break continuity at the half-cycle. Schlitter's frame guide: 8 frames for fluid, 6 as a middle ground, 4 for essentials only.
**Apply:** Plot the head height across the cycle and check its shape.
**Source:** Raymond Schlitter, *Pixelblog 50: Human Walk Cycle*, SLYNYRD (May 2024), [link](https://www.slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle) · verified
**See also:** ANI-PHY-15

### ANI-LOP-16 · When cutting cycle frames, drop the recoil first and keep the cycle time
**Rule:** To shorten a run cycle, drop the recoil frame first (8 to 6), then the high point (6 to 4), and lengthen each hold so the total cycle time stays fixed.
**Why:** Removing frames without retiming changes the run's speed and energy. Schlitter goes from 80 ms per frame at 8 frames to 160 ms at 4, and finds 6 frames gives a nice gallop.
**Apply:** After cutting, test several playback speeds, since frame duration changes the energy a lot.
**Source:** Raymond Schlitter, *Pixelblog 8: Intro to Animation*, SLYNYRD (Aug 2018), [link](https://www.slynyrd.com/blog/2018/8/19/pixelblog-8-intro-to-animation) · verified
**See also:** ANI-PHY-09

### ANI-LOP-17 · In loops, trust strong keys and clean every stray mark
**Rule:** Prefer strong keys to extra inbetweens, and clean every orphan mark before export.
**Why:** Too many inbetweens make loops sluggish, and anything that repeats gets noticed. Schlitter: a single misplaced pixel in a looping animation is obvious.
**Apply:** Play the loop at least 20 times while watching one region at a time.
**Source:** Raymond Schlitter (as ANI-LOP-16) · verified

### ANI-LOP-18 · Keep GIF loops short, and split them into uneven sections
**Rule:** Keep most GIF loops at 3 seconds or under, and divide the loop into uneven sub-sections (for example 1 s, 0.5 s, 1.5 s).
**Why:** Uneven internal sections stop a short loop feeling metronomic.
**Apply:** Use guides to line up the parts that must meet exactly at the wrap.
**Source:** James Curran, summarised in *WOW James Curran*, Medium (@mojun.design, read via search excerpt), [link](https://medium.com/@mojun.design/wow-james-curran-7fd97eb20557) · community

### ANI-LOP-19 · Find loop ideas in the repetition around you
**Rule:** Look for loops in real repetition: escalators, waves, traffic, crowds. Go to the place and let the idea come there.
**Why:** James Curran often had no specific idea until he had visited a place during his daily GIF projects.
**Apply:** Keep a backup list of ideas, but prefer the one you observed that day.
**Source:** James Curran, *NYC Gifathon*, Motionographer (3 Dec 2015), [link](https://motionographer.com/2015/12/03/nyc-gifathon-30-days-of-animated-gifs-by-james-curran/) · verified

### ANI-LOP-20 · Choose moments that are deceptively simple to animate, and study the light for real
**Rule:** Pick moments where very few drawings carry the illusion, such as a blinking light that is one frame switched on and off. For tricky light or shadow motion, set up a small scene with the right lighting and study it.
**Why:** Mock's quiet editorial GIFs put the effort into the image, not the drawing count, and she lit small desk setups to understand shadow movement.
**Apply:** Before animating light, film a 10-second phone reference of a similar setup.
**Source:** Andrew Beaujon, *How Rebecca Mock creates quiet GIFs*, Poynter (27 Nov 2012), [link](https://www.poynter.org/reporting-editing/2012/how-brooklyn-artist-rebecca-mock-creates-quiet-gifs/) · verified

### ANI-LOP-21 · Let the pause last a bit longer
**Rule:** Add one or two hold frames before a loop's main action, and test whether it reads better.
**Why:** Mock: the space between two actions can imply a lot. In short loops, a hold is cheap storytelling.
**Apply:** Make an A/B version with and without the extra hold and watch each ten times.
**Source:** Rebecca Mock (as ANI-LOP-01) · secondary
**See also:** ANI-TIM-06

### ANI-LOP-22 · Loop steam and flicker with a tiling strip at constant speed
**Rule:** Draw a rough-edged strip, copy its rough edge to the top so it tiles, mask it to the flame or steam shape, and move it upward at constant speed by exactly one tile height per loop.
**Why:** A tiling pattern moving at constant speed has no seam.
**Apply:** Check that the scroll distance equals the tile height exactly.
**Source:** Rebecca Mock (as ANI-LOP-01) · secondary

### ANI-LOP-23 · Lock loop length to whole beats
**Rule:** Frames per beat = fps × 60 / BPM. Choose a tempo and frame rate that give a whole number. At 24 fps, 80, 90, 96, 120 and 144 BPM work (18, 16, 15, 12, 10 frames per beat). 100 and 128 BPM don't.
**Why:** If frames per beat isn't a whole number, the accents drift off the beat. TraceLoops uses 24 frames at 12 fps: 2 seconds, or 4 beats at 120 BPM.
**Apply:** Do the arithmetic before picking the track or the loop length.
**Source:** Matthias Brown (TraceLoops), *Featured Artist Interview*, Cuttle blog (11 Mar 2024), [link](https://cuttle.xyz/blog/featured-artist-interview-traceloops) · verified (frame maths derived)
**See also:** ANI-TIM-17, ../music/README.md

### ANI-LOP-24 · Map steady percussion to shape changes first
**Rule:** Turn kicks and other steady percussive sounds into motion first. Give fast, busy sounds like hi-hats texture or colour changes instead of shape changes.
**Why:** One clear event per beat reads. Rapid sounds turned into shapes become mush.
**Apply:** List the instruments and give each a visual channel. TraceLoops capped one piece at five instruments, so five loops at once.
**Source:** Matthias Brown (as ANI-LOP-23) · verified

### ANI-LOP-25 · In physical replacement loops, lock everything down and register every frame
**Rule:** Use an overhead mount, macro lens, remote shutter and fixed lights, and number each frame with registration holes pinned to a board.
**Why:** Any shift in camera or light shows as a jump at the seam.
**Apply:** Plan each loop to its material budget (Brown fits a loop on four sheets) and colour-code groups of six frames so the order is obvious.
**Source:** Matthias Brown (as ANI-LOP-23) · verified
**See also:** ANI-SMS-02

### ANI-LOP-26 · Leave out dialogue in shorts meant to travel, and cut favourite shots first
**Rule:** Tell the short through acting, colour and light rather than words, and spend runtime only where the story needs it.
**Why:** Domee Shi made *Bao* wordless so it would work across languages, and at 8 minutes she had to be economical even with food shots. Lepore says language can sometimes be limiting.
**Apply:** In the animatic, cut any shot you love that doesn't move the story and see whether anyone misses it.
**Source:** *Bao (film)*, Wikipedia, [link](https://en.wikipedia.org/wiki/Bao_%28film%29) · secondary; Kirsten Lepore to Ben Mitchell, Skwigly (22 Mar 2017), [link](https://www.skwigly.co.uk/kirsten-lepore-hi-stranger/) · verified

### ANI-LOP-27 · Make a phone version, not a shrunken desktop master
**Rule:** For phones, shorten the loop, keep the action in one place, and export separate files for mobile, tablet and desktop.
**Why:** Abbey Lossing cut loop length and kept the action in one room for small screens. Monica Racic (The New Yorker) calls file size against quality a delicate balance.
**Apply:** Watch the loop on a phone at arm's length before sign-off.
**Source:** Susan Hodara (as ANI-LOP-05) · secondary
**See also:** ../short-form-video/README.md

## Tier 3 · Fundamentals experts still slip on

### ANI-LOP-28 · Pick a GIF frame rate the format can store
**Rule:** GIF stores frame delays in hundredths of a second, so use 10, 20, 25 or 50 fps, or 12.5 instead of 12. Set the loop count to 0 (forever).
**Why:** 24 fps (4.17 hundredths) and 12 fps (8.33) can't be stored exactly and stutter or drift.
**Apply:** Time GIF-destined loops at 25 fps, or 12.5 fps for twos-style work.
**Source:** *GIF*, Wikipedia, [link](https://en.wikipedia.org/wiki/GIF) · secondary (delay maths derived)

### ANI-LOP-29 · Keep GIFs small: shared palette, no per-frame grain, then smaller dimensions
**Rule:** Use one shared palette, avoid dithering and texture that changes every frame, and when a file is still too large cut pixel dimensions first, then frame rate, then quality. Use video wherever the platform allows.
**Why:** GIF compresses by storing only changed pixels, so per-frame grain defeats it. The gifski author says reducing width helps the most.
**Apply:** Try a width of 320 to 480 px and 10 to 12.5 fps before degrading colour.
**Source:** Wikipedia (as ANI-LOP-28) · secondary; Kornel Lesiński, *gifski*, [link](https://gif.ski/) · verified

### ANI-LOP-30 · In pixel loops, scale by whole multiples and move by whole pixels
**Rule:** Scale only by integer multiples with nearest-neighbour resampling, and keep scroll speeds at whole pixels per frame (at least 1 px per frame, or 1 px every 2 frames).
**Why:** Speeds below a pixel per frame jitter, and non-integer scaling blurs the pixels.
**Apply:** Make the frame count equal the canvas width so a 1 px per frame layer closes in exactly one loop.
**Source:** Raymond Schlitter (as ANI-LOP-08) · verified

## Self-check before you ship

- [ ] Does any frame read as a start when playback begins there?
- [ ] Is the wrap pose shown only once?
- [ ] Do all sub-cycles divide the master length?
- [ ] Have I scrubbed across the seam?
- [ ] Is only what the idea needs moving?
- [ ] Is the loop length a whole number of beats, if it's set to music?
- [ ] Have I checked it on a phone at arm's length?
- [ ] Is the GIF frame rate one the format can store?

## See also

- [Timing and spacing](timing-and-spacing.md), [Weight and physics](weight-and-physics.md)
- [Short-form video](../short-form-video/README.md), [Hooks](../short-form-video/hooks.md), [Short stories under a minute](../directing-and-storytelling/short-stories-under-a-minute.md)
