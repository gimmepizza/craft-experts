---
id: ANI-DLG
title: Dialogue, lip sync and the face
skillset: animation
summary: Animating speech and facial performance, covering accents, mouth shapes, jaw, eyes, blinks and darts, and the order of face passes.
open_when: ["starting a dialogue shot", "lip sync looks flappy, late or mechanical", "faces change too often or snap back to neutral", "timing blinks and eye darts", "a face reads dead in close-up"]
related: [acting-and-performance.md, timing-and-spacing.md, stop-motion-performance.md, ../sound-design/dialogue.md, ../performance-and-voice/README.md]
---

# Dialogue, lip sync and the face

Dialogue animation is acting to a fixed track. The track tells you how something is said, and the animation has to show why.
Good lip sync matches the sounds. Great dialogue animation reads with the sound off, puts gestures on the accents of the thought, and lets the eyes carry the subtext.

## Tier 1 · Master principles

### ANI-DLG-01 · Make the shot read with the sound off
**Rule:** Before polishing, check that the shot reads from gesture and face alone. Treat lip sync as the last layer.
**Why:** Peter Nagy calls reading silent a big test in animation. If the shot only reads with sound, the acting is missing and the mouth is doing the work.
**Apply:** Play the blocking pass muted for someone who hasn't heard the clip and ask what the character wants.
**Source:** Peter Nagy, 11 Second Club winner interview (Oct 2009), [link](https://11secondclub.com/resources/interviews/october09/) · community
**See also:** ANI-ACT-01

### ANI-DLG-02 · Put the gestures on the accents of the thought, not on every word
**Rule:** Find the accents in the line and plan key poses on them. Treat the small gestures tied to the phrasing as keys too.
**Why:** Thumbnails should show the poses that match the line's accents. Matt Shepherd plans the overall actions around the dialogue's accents before refining anything. Matt Meyer treats phrasing gestures as key poses.
**Apply:** Mark the accents on the waveform. Every accent gets either a key or a deliberate hold, and anything between accents is transition.
**Source:** Alexander Williams, *Using live action reference for animation*, Animation Apprentice (Oct 2020), [link](http://animationapprentice.blogspot.com/2020/10/using-live-action-reference-for.html) · community; Matt Shepherd, 11 Second Club winner interview (May 2009), [link](https://11secondclub.com/resources/interviews/may09/) · community; Matt Meyer (Feb 2009), [link](https://11secondclub.com/resources/interviews/february09/) · community

### ANI-DLG-03 · Don't pose every syllable
**Rule:** Hit the mouth shapes the ear actually notices and blend between them. Skip the rest.
**Why:** A shape on every syllable chatters, and speech reads as rhythm and key shapes, not as a sequence of phonemes.
**Apply:** Scrub the lip sync with sound. If the mouth changes shape more than about every 2 frames for long stretches, cut shapes.
**Source:** *Lip Sync Animation Tips*, Pluralsight (19 Nov 2013), [link](https://www.pluralsight.com/resources/blog/software-development/proven-tips-animating-believable-lip-sync) · community

### ANI-DLG-04 · Lead the sound by a frame or two
**Rule:** Open the jaw 1 to 2 frames before the sound is heard, and land body accents slightly before the beat rather than on it.
**Why:** Viewers perceive sync better when the picture leads the audio a little. Shepherd passes on Sean Sexton's advice to hit the beats "before and not directly on".
**Apply:** Shift the accent keys 1 to 2 frames earlier and compare both versions with sound.
**Source:** Pluralsight (as ANI-DLG-03) · community; Matt Shepherd citing Sean Sexton (as ANI-DLG-02) · community
**See also:** ANI-TIM-17

### ANI-DLG-05 · Listen until you hear how it's said, not what's said
**Rule:** Loop the track many times before animating. Find its mood and its highs and lows, and follow how it is delivered rather than what the words mean.
**Why:** Kevin Rucker closes his eyes and tries to feel what the voice actor feels. Shepherd listens for the highs and lows to emphasise.
**Apply:** Write the line out with the stressed words in capitals and the breaths marked before you thumbnail.
**Source:** Kevin Rucker, 11 Second Club winner interview (Mar 2008), [link](https://11secondclub.com/resources/interviews/march08/) · community; Matt Shepherd (as ANI-DLG-02) · community
**See also:** ../sound-design/dialogue.md

## Tier 2 · Advanced technique

### ANI-DLG-06 · Hold vowels and expressions longer than feels natural
**Rule:** Hold vowels, consonants and expressions longer, and resist snapping back to a default face after a smile, frown or gasp.
**Why:** Alexander Williams sees the "default face" problem in lip sync too: shapes held too briefly before a return to neutral.
**Apply:** Find every return to the neutral mouth and delay it unless the line forces it.
**Source:** Alexander Williams, *Why animators should hold their poses*, Animation Apprentice (Aug 2025), [link](https://animationapprentice.blogspot.com/2025/08/why-animators-should-hold-their-poses.html) · community
**See also:** ANI-TIM-06

### ANI-DLG-07 · Hold the closed shapes for B, M and P
**Rule:** Hold the lips closed for a couple of frames on B, M and P instead of blending through them.
**Why:** If the lips never fully close, words like "but" read wrong.
**Apply:** Search the track for plosives and check that each one has at least two closed frames.
**Source:** Pluralsight (as ANI-DLG-03) · community

### ANI-DLG-08 · Let the jaw carry the rhythm, at a smaller size than you'd guess
**Rule:** Drive the speech rhythm from the jaw, but keep its opening smaller than instinct says. Check the amount against reference.
**Why:** Real speech moves the jaw much less than beginners expect. Jason Martinsen's advice, via Shepherd, is to reinforce the jaw movement, so the rhythm reads in the jaw even when the opening is small.
**Apply:** Animate the jaw pass alone first, then reduce its amplitude until it matches your own reference.
**Source:** Pluralsight (as ANI-DLG-03) · community; Jason Martinsen via Matt Shepherd (as ANI-DLG-02) · community

### ANI-DLG-09 · Move the mouth in a circular path, not straight open and shut
**Rule:** Let the corners and jaw travel in a loop through the shapes rather than flapping up and down.
**Why:** Shepherd aims for circular mouth motion and notes it is easy to forget under deadline. Straight open-shut motion reads as a puppet flap.
**Apply:** Turn on a motion trail on a mouth corner. It should trace loops, not a vertical line.
**Source:** Matt Shepherd (as ANI-DLG-02) · community

### ANI-DLG-10 · Push the shapes where the voice is loud
**Rule:** Mark the loudest moments in the audio and push the mouth shapes further there. Exaggerate W and O until they read, then pull back if needed.
**Why:** Matching effort to volume makes the voice seem to come from the body.
**Apply:** Overlay the waveform on the timeline and check that the widest shapes sit on its peaks.
**Source:** Pluralsight (as ANI-DLG-03) · community

### ANI-DLG-11 · Design the mouth set before you start, and stay on it
**Rule:** Decide the character's mouth shapes in advance and keep them consistent, rather than inventing whatever fits each frame.
**Why:** Shepherd found that improvised mouths drift off-model and make the character feel like a different person from shot to shot.
**Apply:** Build a mouth chart or pose library for the character and pull from it.
**Source:** Matt Shepherd (as ANI-DLG-02) · community
**See also:** ANI-SMP-09

### ANI-DLG-12 · Choose the order of the face passes on purpose
**Rule:** Most winners finish the body first and do the face after. Within the face, practice differs. Shepherd does lip sync last, after the brow and eye accents. Patrick Junghans does lip sync first, then eyes and brows, and syncs mid-process when head staging has to follow the words.
**Why:** Lip sync last keeps the attention on acting. Lip sync first locks the head motion that the dialogue drives.
**Apply:** If the head moves mostly with the words, sync early. If the acting is mostly in the eyes, sync last.
**Source:** Matt Shepherd (as ANI-DLG-02) · community; Patrick Junghans (Oct 2008), [link](https://11secondclub.com/resources/interviews/october08/) · community; Matt Meyer (as ANI-DLG-02) · community
**See also:** ANI-WRK-12

### ANI-DLG-13 · Use fewer facial keys, with brow and eye accents first
**Rule:** Key the main brow and eye accents first, then animate the quiet stretches straight ahead. Add blinks and eye darts during polish, and keep the number of facial changes low.
**Why:** Rex Fang found that big facial changes go unnoticed if the audience doesn't have time to read them.
**Apply:** Count the facial pose changes per second. If the face changes more often than the thought does, remove keys.
**Source:** Rex Fang, 11 Second Club winner interview (Dec 2008), [link](https://11secondclub.com/resources/interviews/december08/) · community; Matt Shepherd (as ANI-DLG-02) · community

### ANI-DLG-14 · Time blinks to their job
**Rule:** Regular blink: close over 2 frames, hold 1, open over 3. Fast or angry blink: 2 frames closing, 3 opening, no hold. Long blink after a big head turn or a change of thought: 3 closing, 2 held, 4 opening. Flirting bat: three-quarters closed in 1 frame, open over 2.
**Why:** Fast head turns almost always bring a blink, and a blink can mark a realisation. Each blink type says something different.
**Apply:** Label every blink in the shot with its purpose. Any blink with no purpose gets cut.
**Source:** *4 Blinks Every Animator Should Know*, Bloop Animation (30 Jun 2013), [link](https://www.bloopanimation.com/blinking-animation/) · community

### ANI-DLG-15 · Plan every blink for a still, menacing character
**Rule:** For a character whose power is stillness, plan each blink in advance and limit who touches the face.
**Why:** Will Becher says every blink the penguin Feathers McGraw does is relevant, and that animators love to move things. Over-animation kills menace.
**Apply:** Do a blink count per shot at the planning stage, and cut any blink without a thought behind it.
**Source:** Will Becher to Olivia Hingley, It's Nice That (16 Dec 2024), [link](https://www.itsnicethat.com/features/wallace-and-gromit-vengeance-most-fowl-animation-spotlight-161224) · verified
**See also:** ANI-ACT-06

### ANI-DLG-16 · Snap eye darts and let the lids follow
**Rule:** An eye dart takes about 2 to 3 frames, with roughly 80% of the travel in a single frame and a small settle. Add a lid follow afterwards, with the upper lid moving more than the lower. When the eyes go down, the lids follow down.
**Why:** Quick, frequent darts read as frantic or searching. Slow, hazy ones read as tired. Still, unblinking eyes read as not in control.
**Apply:** Choose the dart frequency from the character's state, not at random.
**Source:** *Animating the Eye Dart*, AnimSchool (Ricky Renna's facial class, 2022), [link](https://blog.animschool.edu/?p=17) · community

### ANI-DLG-17 · Let the eyes carry emotion even when the face can't move much
**Rule:** On rigid or limited faces (robots, masks, puppets), put the performance in eye searches, lids and small jaw shifts.
**Why:** In the Iron Giant's "souls don't die" scene, subtle eye searches and slight jaw shifts carried the emotion in a huge metal machine. Mark Whiting designed the face to emote through its eye shutters.
**Apply:** Test the face with the mouth locked. If it can't act, redesign the eyes before animating.
**Source:** *Making the Iron Giant Live*, Animation Obsessive (9 Nov 2026), [link](https://animationobsessive.substack.com/p/making-the-iron-giant-live) · secondary
**See also:** ANI-SMP-08

## Tier 3 · Fundamentals experts still slip on

### ANI-DLG-18 · Film yourself saying the line and step through it
**Rule:** Record yourself delivering the line and review it frame by frame to see the mouth, jaw and tongue on each word.
**Why:** Your memory of mouth shapes is wrong in predictable ways, mostly too much jaw and too many shapes.
**Apply:** Put the clip beside the shot camera view and compare the mouth on the accents only.
**Source:** Pluralsight (as ANI-DLG-03) · community

### ANI-DLG-19 · Make the listener's face respond to the line, not to the clock
**Rule:** Time the listener's facial reactions to specific words or ideas in the speaker's line, not at regular intervals.
**Why:** Patrick Junghans shows thought through small reactions, like a glance, that respond to the audio. Reactions on a timer read as idling.
**Apply:** Mark which word triggers each listener reaction. If you can't, the reaction is idle motion.
**Source:** Patrick Junghans (as ANI-DLG-12) · community
**See also:** ANI-ACT-09

## Self-check before you ship

- [ ] Does it read with the sound off?
- [ ] Are the key poses on the accents of the thought?
- [ ] Does the jaw lead the sound by 1 to 2 frames?
- [ ] Do B, M and P close for at least two frames?
- [ ] Is the mouth moving in loops, not flaps?
- [ ] Are faces held long enough, with no early snap to neutral?
- [ ] Does every blink and dart have a purpose?
- [ ] Do listener reactions respond to specific words?

## See also

- [Acting and performance](acting-and-performance.md), [Timing and spacing](timing-and-spacing.md), [Stop-motion performance](stop-motion-performance.md) for replacement mouths
- [Dialogue in sound design](../sound-design/dialogue.md), [Performance and voice](../performance-and-voice/README.md)
