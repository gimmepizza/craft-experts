---
id: ANI-PHY
title: Weight, physics and overlap
skillset: animation
summary: Making bodies, creatures and effects feel heavy, driven and physically consistent, from frame counts and arcs to overlap and world rules.
open_when: ["a character feels floaty or weightless", "overlap looks uniform or rubbery", "animating quadrupeds, riders or falls", "effects (smoke, debris) look generic", "deciding how real the physics should be"]
related: [timing-and-spacing.md, principles.md, posing-and-appeal.md, loops-and-short-form.md, ../motion-design-and-vfx/motion-principles.md]
---

# Weight, physics and overlap

Weight is the first thing an audience believes or doesn't.
Good animation gets the mechanics right. Great animation sets a physical rule for the world, shows which part drives and which follows, and shows mass through timing as much as through shape.

## Tier 1 · Master principles

### ANI-PHY-01 · Sell weight through how many frames a move takes, not through the poses
**Rule:** Keep the poses and change the frame count to change the weight. Heavy objects take longer to start, fall and stop.
**Why:** Czech puppet animator Břetislav Pojar's exercise: a puppet and a tree falling pass through the same angles, and only the frames given to each make one heavy and the other light.
**Apply:** Retime one fall with identical key poses at two frame counts and compare them before you touch the poses.
**Source:** Břetislav Pojar (2004 Czech TV interview) via *The Life and Films of Břetislav Pojar*, Stop Motion Magazine (22 Dec 2026), [link](https://stopmotionmagazine.com/bretislav-pojar-life-czech-puppet-animation/) · secondary
**See also:** ANI-TIM-03, ANI-PRI-09

### ANI-PHY-02 · Give the world consistent physical rules, and break into realism on purpose
**Rule:** Decide the physics of the world, which doesn't have to be real physics, and apply it everywhere. Switch to realistic physics only for beats meant to unsettle or humanise.
**Why:** In Miyazaki's films Totoro's nose jiggles from a water droplet, yet a dropped bowl in *Spirited Away* falls realistically to make the moment ominous. Effort reads more clearly in a comical heap of objects than in one heavy object.
**Apply:** Write the world's physics in one line and list the few moments that deliberately break into realism.
**Source:** kViN, *The Weight of Hayao Miyazaki and Ghibli*, Sakuga Blog (6 Nov 2023), [link](https://blog.sakugabooru.com/2023/11/06/the-weight-of-hayao-miyazaki-and-ghibli-the-boy-and-the-heron-how-do-you-live/) · secondary
**See also:** ANI-PRI-04, ANI-STG-09

### ANI-PHY-03 · Separate drivers from followers, and delay each follower by its own amount
**Rule:** List which parts drive and which follow (head then braids, torso then arms, body then shadow edge), and stagger them by different frame counts, not one uniform overlap.
**Why:** Separate delays make cause and effect readable and turn mass into something you can see. This is central to Mitsuo Iso's and Yasunori Miyazawa's animation.
**Apply:** Write the overlap order and delay in frames per part on the sheet. If every follower lags by the same amount, vary them.
**Source:** yohan, *Animation Study: Mitsuo Iso*, Sakuga Blog (1 Dec 2026), [link](https://blog.sakugabooru.com/2026/12/01/animation-study-mitsuo-iso-how-the-world-comes-into-view/) · secondary; *Animation Study: Yasunori Miyazawa*, Sakuga Blog (20 Dec 2026), [link](https://blog.sakugabooru.com/2026/12/20/animation-study-yasunori-miyazawa-when-the-body-moves-first/) · secondary

### ANI-PHY-04 · Animate the carrier first, then make the passenger respond
**Rule:** When one body moves another (horse and rider, vehicle and passenger, a character holding a prop), finish the carrier's motion first and animate the passenger as a reaction to it.
**Why:** Ere Santos animated Spirit first and then had Lucky respond to the horse's movement, in an 11-second, five-character shot. Animating both at once hides the cause.
**Apply:** Lock the carrier's curves before keying the passenger, and check the passenger's lag against the carrier's accents.
**Source:** Ere Santos, *How an animator made a challenging shot look easy*, Cartoon Brew (16 Jan 2022), [link](https://www.cartoonbrew.com/animators/how-an-animator-made-a-challenging-shot-look-easy-212482.html) · community

## Tier 2 · Advanced technique

### ANI-PHY-05 · Pull follow-through back toward the centre of mass
**Rule:** After the body stops, loose parts keep going and are then pulled back toward the centre of mass. Soft, fleshy parts move more independently than bony ones. Drag the parts that lag for a few frames.
**Why:** Follow-through that simply decays in place reads as floating. The pull back toward the mass is what ties the parts to the body.
**Apply:** Track one loose part (an ear, a tail) and check that its settle heads back toward the body.
**Source:** *Twelve basic principles of animation*, Wikipedia, [link](https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation) · secondary
**See also:** ANI-PRI-06

### ANI-PHY-06 · Check arcs on the head and spine first, and fix them by redistributing keys
**Rule:** Track arcs on the head and spine before the hands, since subtle layered motion hides breaks there. Fix a pop by nudging existing keys onto the path, not by adding more. Living things move in arcs, mechanical things in straight lines, and faster arcs flatten.
**Why:** Jean-Luc Delhougne finds that a motion that "feels wrong" is often a broken arc waiting to be cleaned up.
**Apply:** Turn on motion trails for head, chest and hips. Step through and smooth any direction change that isn't motivated.
**Source:** Jean-Luc Delhougne, *Blocking Plus Workflow: Arcs*, AnimSchool (15 Aug 2025), [link](https://blog.animschool.edu/2025/08/15/blocking-plus-workflow-arcs/) · community; Wikipedia (as ANI-PHY-05) · secondary

### ANI-PHY-07 · Build weight in refinement: overlap, bounce and compression
**Rule:** Once the keys carry the weight, add it in refinement: overlaps, secondary motion, small bounces and cushions compressing under load.
**Why:** Matt Meyer treats key poses as the foundation of weight and builds the rest through these layers.
**Apply:** On every contact (a foot, a seat, a hand on a table), check for compression and a small rebound.
**Source:** Matt Meyer, 11 Second Club winner interview (Feb 2009), [link](https://11secondclub.com/resources/interviews/february09/) · community
**See also:** ANI-TIM-21

### ANI-PHY-08 · Match front and back strides in quadrupeds
**Rule:** Front and back legs must cover the same ground distance. Treat each leg pair as an offset biped walk. The pelvis drops on contact, the rear hips bounce more than the chest, and the chest twists toward the lead paw while the hips counter-rotate.
**Why:** If stride lengths differ, the body stretches and contracts "like an accordion" (Raymond Schlitter). Wolves go from contact to passing in about two frames, so timing is critical.
**Apply:** Measure the foot slide per frame for front and back pairs. They should match exactly. Study the *Balto* pencil tests.
**Source:** Raymond Schlitter, *Pixelblog 25: Motion Cycles*, SLYNYRD (Jan 2020), [link](https://www.slynyrd.com/blog/2020/1/23/pixelblog-25-motion-cycles) · verified; Daniel Paul, *Animating a Quadruped*, AnimSchool (22 Jul 2025), [link](https://blog.animschool.edu/2025/07/22/animating-a-quadruped/) · community

### ANI-PHY-09 · Choose run strides for weight, age and mood, and keep comparing with reality
**Rule:** A 4-frame stride reads light and fast. A 6-frame stride on twos with three poses reads heavy and powerful. Squeezing airborne frames into an 8-frame stride costs essential poses and weakens the power.
**Why:** Miyazaki treats run patterns as a base for variation and warns that a fixed pattern gives dull, dry movement.
**Apply:** Choose the stride from the character's age, mood and load, then compare the pattern against reference again and again.
**Source:** Hayao Miyazaki (1980 essay) in *Hayao Miyazaki on Running*, Animation Obsessive (24 Mar 2023), [link](https://animationobsessive.substack.com/p/hayao-miyazaki-on-running) · secondary
**See also:** ANI-LOP-16

### ANI-PHY-10 · Delay the legs when the body drops, and break joints to keep the path
**Rule:** When the body drops, delay the legs slightly so the figure doesn't move as one unit. Break a joint (a knee bending past its limit for a frame) if that keeps the limb on its arc.
**Why:** A body that moves rigidly as one piece reads as a prop. Ales Mav broke leg joints so the whole limb followed the intended path in a fall.
**Apply:** Track the feet and hips during a fall or sit. If they arrive together, offset the legs by 1 to 3 frames.
**Source:** Ales Mav, 11 Second Club winner interview (Jul 2009), [link](https://11secondclub.com/resources/interviews/july09/) · community

### ANI-PHY-11 · In stylised work, stretch the inbetweens to exaggerate arcs and drag
**Rule:** Use stretched and squashed inbetweens to push an arc and add drag, especially in stylised shots.
**Why:** Bart Bossaert uses stretch-and-squash inbetweens to exaggerate arcs and add drag, so speed reads without extra frames.
**Apply:** On the fastest inbetween of a swing, stretch along the arc and check that the volume returns by the next key.
**Source:** Bart Bossaert, 11 Second Club winner interview (Apr 2009), [link](https://11secondclub.com/resources/interviews/april09/) · community
**See also:** ANI-STY-06

### ANI-PHY-12 · Anchor contacts so planted feet and hands never slide
**Rule:** Pin planted feet and hands with IK or constraints, and check them frame by frame.
**Why:** A sliding contact breaks weight faster than any other error, and the audience feels it even when it can't name it.
**Apply:** Put a locator on each planted contact and watch for drift in the shot camera.
**Source:** *How to Fix Stiff 3D Character Animation*, Bloop Animation, [link](https://www.bloopanimation.com/how-to-fix-stiff-3d-character-animation/) · community
**See also:** ANI-POS-15

### ANI-PHY-13 · Give effects their own physics: mass or fragments, contour or shadow
**Rule:** Decide on purpose whether debris moves as one mass or as separate fragments, and animate smoke contours and shadow shapes as separate passes.
**Why:** Massing debris (Iso) or delineating each fragment (Takashi Nakamura) is a signature choice. Inoue learned to animate smoke contours and shadows separately by watching Iso.
**Apply:** Specify the debris and smoke treatment for the whole show in the style guide, so effects animators match.
**Source:** yohan (as ANI-PHY-03) · secondary
**See also:** ../motion-design-and-vfx/README.md

## Tier 3 · Fundamentals experts still slip on

### ANI-PHY-14 · Shoot physical reference with real weight
**Rule:** When you film reference for lifting, pushing or carrying, use props with real weight or a partner who can push back. Don't mime it.
**Why:** Mimed effort has the wrong mechanics, and the animation inherits them.
**Apply:** If the reference performer isn't straining, reshoot with something heavy.
**Source:** Timothy Suarez, *What Makes Good Reference*, AnimSchool (6 Jun 2025), [link](https://blog.animschool.edu/2025/06/06/what-makes-good-reference/) · community
**See also:** ANI-WRK-07

### ANI-PHY-15 · Keep practising walks, because small changes alter their feel
**Rule:** Treat the walk as a formula that has to be personalised. Practise simple subjects and walks between shots.
**Why:** Bossaert notes that walks have a formula, but small changes alter their whole feel, and that is where character lives.
**Apply:** Change one parameter (heel strike, head bob, arm swing) per test and note the attitude it gives.
**Source:** Bart Bossaert (as ANI-PHY-11) · community
**See also:** ANI-LOP-15

### ANI-PHY-16 · In polish, look for breathing and weight shifts
**Rule:** In the polish pass, check that standing and sitting characters breathe and shift weight.
**Why:** Muhammad Irfan Farooq's polish check: "Don't forget to look for breathing and weight shifts." Without them, still characters turn into statues.
**Apply:** Watch the held sections only and make sure each has at least a breath.
**Source:** Muhammad Irfan Farooq, AnimSchool interview (7 Sep 2013), [link](https://blog.animschool.edu/2013/09/07/animschool-interview-muhammad-irfan-farooq/) · community
**See also:** ANI-ACT-06

## Self-check before you ship

- [ ] Would retiming alone make this heavier or lighter, and have I tried it?
- [ ] Is the world's physics rule written down, and does this shot obey it?
- [ ] Do followers lag by different amounts?
- [ ] Is the carrier animated before the passenger?
- [ ] Are head, chest and hip arcs clean?
- [ ] Does every contact compress and stay planted?
- [ ] For quadrupeds, do front and back strides match?
- [ ] Do held characters breathe?

## See also

- [Timing and spacing](timing-and-spacing.md), [Principles](principles.md), [Loops and short form](loops-and-short-form.md)
- [Motion principles](../motion-design-and-vfx/motion-principles.md)
