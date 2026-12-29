---
id: COL-SKN
title: Skin tones
skillset: colour-grading
summary: Getting faces right: setting skin through balance and light, broad tools before keys, faces and eyes, and when off-line skin is the right call.
open_when: ["skin looks grey, green, orange or plastic", "client says the skin tones look off", "keying faces is tempting", "a stylised look is fighting faces"]
related: [contrast-and-tonality.md, colour-harmony-and-palettes.md, matching-and-continuity.md, ../cinematography/README.md]
---

# Skin tones
Audiences calibrate the whole frame against faces. Great colourists set skin through the light and the global balance, keep secondaries for last, protect eyes and faces before backgrounds, and treat "wrong" skin as a story choice, not an accident.

## Tier 1 · Master principles

### COL-SKN-01 · Set skin with the balance, then grade the world around it
**Rule:** Use the primary balance to place skin, and solve other colour problems around it, not on it.
**Why:** Walter Volpatto never uses secondaries for skin, on the assumption that the DP put a light there for a reason. His fixes are usually a log offset or white balance, and the rest of the image is graded around the skin. Paul Ensby treats skin as each scene's first reference: he would rather set the shot's tone using the skin.
**Apply:** If skin looks wrong, fix the balance, not the face. If balancing skin breaks the background, grade the background.
**Source:** Volpatto, *The Master*, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified; Paul Ensby, *Romeo & Juliet*, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified

### COL-SKN-02 · Reach for broad tools before qualifiers
**Rule:** Neutralise with primaries, then hue curves, and key only as a last resort, broad and soft.
**Why:** Cullen Kelly's order: neutralise the cast (add green gain against magenta), then Custom or Hue vs Hue curves, then a soft HSL key starting on luminance only. Set ranges by hand, because eyedropper keys come out too narrow, and qualifiers add noise. Steven Bodner prefers windows to keys because heavy keying makes an image feel too perfect. Volpatto: isolated skin secondaries look artificial.
**Apply:** If you key skin, widen and soften until the key edge is invisible in motion.
**Source:** Kelly, "5 Tips for Perfect Skin Tones" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified; Bodner, *True Detective*, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified

### COL-SKN-03 · "The skin looks off" is usually a feeling note
**Rule:** Ask how the client wants the person to feel before you "correct" anything.
**Why:** Kelly: the only time skin is objectively wrong is when colour management is broken. Otherwise the note is about mood (healthy, tired, warm, cold), and correcting toward the scope can make it worse.
**Apply:** Rule out the transform, then ask a feeling question ("warmer and healthier, or more tired?").
**Source:** Kelly, "8 Strategies for Client Notes" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified
**See also:** COL-CLB-06

### COL-SKN-04 · Treat skin as a memory colour judged against preference
**Rule:** Grade skin, sky and foliage to what audiences expect and prefer, not to measured accuracy.
**Why:** Alexis Van Hurkman gives memory colours (skin, skies, foliage) their own chapter of the *Color Correction Handbook*, drawing on research into audience preferences. RK Color notes viewers spot these first, and that sensors often render greens far more vivid than the eye does. Chris Wright puts memory colours first when building LUTs.
**Apply:** Check skin, sky and greenery on every look before signing off. Tame sensor greens early.
**Source:** Van Hurkman, *Color Correction Handbook* 2nd ed. (2013), Peachpit, [link](https://www.peachpit.com/store/color-correction-handbook-professional-techniques-for-9780321929662) · secondary; RK Color, "Look Building", [link](https://www.rkcolor.com/blog/tools-for-look-building/) · community; LGG, "Look Development Advice", [link](https://www.liftgammagain.com/forum/index.php?threads/look-development-advice.19390/) · community

### COL-SKN-05 · Faces carry the shot: protect eyes before backgrounds
**Rule:** Spend secondary effort on eyes and faces first. Viewers look there.
**Why:** On *Fury Road*, Eric Whipp rotoscoped eyes individually for extra contrast and sharpness. Peter Doyle sharpened the lead's eyes on *The Theory of Everything*. Bodner occasionally sharpens eyes and softens backgrounds. In the Lowepost Sonnenfeld thread, Joseph Bicknell names skin and eyes as what matter most.
**Apply:** Subtle eye lift or sharpen with a soft tracked window. If anyone notices it, it's too much.
**Source:** Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified; FilmLight, Peter Doyle, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified; Lowepost Sonnenfeld thread, [link](https://lowepost.com/forums/topic/502-stefan-sonnenfeld/) · community

## Tier 2 · Advanced technique

### COL-SKN-06 · Check skin on the vectorscope after the output transform
**Rule:** Isolate clean, well-lit skin and read it against the skin-tone line as a check, not a target.
**Why:** Kelly draws a circular window on forehead or cheek (no hair, eyes, mouth or background), turns on highlight mode, and reads the skin indicator. In a colour-managed tree the check goes after the output transform. Charles Haine: the line is a reference, not a strict target.
**Apply:** Keep a disabled "skin check" node at the end of your template.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified; Haine, "When to Use Color Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

### COL-SKN-07 · Pull skin into a family with split-toning
**Rule:** Cool the shadows and warm the upper mids so the range where skin lives leans toward skin hue.
**Why:** Kelly builds this on a greyscale ramp with unlinked curves. Red and green points near the top, kept at a ratio that tracks the skin line, and blue and green near the bottom. It nudges skin consistently without isolating it.
**Apply:** Save it as one reusable node and apply it at timeline level, or on a group.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified

### COL-SKN-08 · Build a hue "bumper" around the skin line
**Rule:** Compress neighbouring hues toward skin so drifting faces can't stray far.
**Why:** Kelly uses a ColorChecker and Hue vs Hue to pull orange-yellow slightly toward the line and push the far side back, tightening the skin range across shots.
**Apply:** Small moves only. Check that oranges in wardrobe or props haven't turned to skin.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified

### COL-SKN-09 · Put colour and density back into grey digital skin, and remove green without going magenta
**Rule:** Digital skin often reads flat and grey. Add warmth and density in small steps, and take out green carefully.
**Why:** Simona Cristea finds digital cameras make skin grey and flat. A golden look depends on the balance of yellows and reds, and pulling green must not push skin magenta. Juan Melara notes that a plain colour space transform into a print emulation leaves skin monotone with little colour separation, which negative emulation fixes.
**Apply:** Build the look gradually and check skin at every node. If a print LUT flattens faces, fix the input, not the face.
**Source:** Simona Cristea, "Legacy" case study, Lowepost, [link](https://lowepost.com/casestudies/cristiano-ronaldo-legacy-r41/) · verified; Juan Melara, "Print Film Emulation in 2021", [link](https://juanmelara.com.au/blog/print-film-emulation-luts-for-download) · verified
**See also:** COL-FLM-02

### COL-SKN-10 · Separate skin from the background by working the background
**Rule:** When faces need to pop, cool, darken or desaturate the surround instead of pushing the face.
**Why:** On *The Boys*, Siggy Ferstl paired a cool green background with warmer foreground skin using a depth map. On *Creed II*, Mitch Paulson keyed the backgrounds darker without touching the fighters' skin. On *Superman*, Sonnenfeld's grade protected skin as environments cooled.
**Apply:** Key or depth-matte the background (easier and more stable than the face), and leave skin on the primary.
**Source:** Company 3 on Ferstl, [link](https://www.company3.com/siggy-ferstl-the-boys-final-season/) · secondary; Frame.io, Mitch Paulson (2019), [link](https://blog.frame.io/2019/03/04/mitch-paulson-efilm/) · verified; People of Post on Sonnenfeld, [link](https://peopleofpost.com/image-craft/color-grading/stefan-sonnenfelds-grade-superman/) · secondary

### COL-SKN-11 · Restrain saturation in skin highlights, especially in HDR
**Rule:** Keep the brightest skin less saturated than the mids.
**Why:** Bicknell reads restrained highlights, especially on skin, as part of the Sonnenfeld look. Dado Valentic warns that oversaturated skin looks unnatural in HDR. A Lum vs Sat taper handles both.
**Apply:** Check foreheads and cheekbones in the brightest shots of each scene.
**Source:** Lowepost Sonnenfeld thread, [link](https://lowepost.com/forums/topic/502-stefan-sonnenfeld/) · community; TV Technology on Valentic, [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary
**See also:** COL-TON-11

### COL-SKN-12 · Use the DP's lighting on the face as the colour cue
**Rule:** Read the key and fill colour on the face and build from it rather than neutralising it.
**Why:** On *Mulan*, Mandy Walker's slightly cooler shadow side of faces gave Natasha Leonnet the foundation for the grade. Neutralising it would have thrown away the depth.
**Apply:** Before balancing, note whether the fill side is meant to be cooler or warmer than the key, and keep that relationship.
**Source:** postPerspective on Leonnet's *Mulan*, [link](https://postperspective.com/live-action-mulan-enhancing-storytelling-with-color/) · secondary

### COL-SKN-13 · Red drives perceived saturation, and causes QC trouble
**Rule:** Change red first when the note is "more" or "less" colour, and watch it at QC.
**Why:** Kelly: adding red raises perceived saturation and removing it lowers it, because viewers are so sensitive to skin. Haine flags bright saturated reds and oranges as a frequent QC failure.
**Apply:** For a "more colour" note, try a small red push before global saturation. Then check reds against gamut limits.
**Source:** Kelly, "8 Strategies" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified; Haine, "Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

## Tier 3 · Fundamentals experts still slip on

### COL-SKN-14 · Fix colour management before blaming skin
**Rule:** Confirm every clip has the right input transform before you grade a face.
**Why:** Kelly calls a colour-managed transform "the best single thing you can do" for skin. A wrong input breaks the whole shot, and skin shows it first.
**Apply:** When one camera's skin always looks off, check its input tag before grading it.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified

### COL-SKN-15 · Keep beauty work invisible
**Rule:** Do beauty fixes with soft, tracked, minimal corrections, then stop.
**Why:** Bodner kept beauty to occasional eye sharpening. Ensby uses soft windows or small contrast lifts around the eyes. Whipp tracked and smoothed blemishes. Paulson does small touch-ups in the grade rather than sending shots to VFX.
**Apply:** Toggle the beauty node at full speed. If the face looks retouched, back off.
**Source:** Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified; Ensby, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified; Frame.io, Paulson (2019), [link](https://blog.frame.io/2019/03/04/mitch-paulson-efilm/) · verified

### COL-SKN-16 · Let skin go off-line on purpose, not by accident
**Rule:** Off-line skin is valid when the story asks for it. Decide it per scene.
**Why:** Kelly lists sickly, pallid or intoxicated characters and colour washes as reasons to leave the line. Cristea accepts cooler skin under blue light if it still looks natural. Whipp's *Fury Road* nights are about 95% blue. Jason Myres: decide per shot whether skin goes with the grade or is held out.
**Apply:** Write "skin held" or "skin goes with grade" on each scene in your colour bible.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified; Cristea, Lowepost, [link](https://lowepost.com/casestudies/cristiano-ronaldo-legacy-r41/) · verified; LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community

### COL-SKN-17 · Don't let the scope override the face
**Rule:** If the face looks right in context, leave it, even if the trace is off the line.
**Why:** Kelly warns against paint-by-numbers skin. Lighting, wardrobe bounce and story all move skin legitimately.
**Apply:** Make the final skin call full-screen, in motion, after the scope check.
**Source:** Kelly, "5 Tips for Skin" (2020), [link](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/) · verified

## Self-check before you ship
- [ ] Is skin placed by the balance, with no skin keys that a primary could replace?
- [ ] Is colour management verified on every camera before skin was judged?
- [ ] Do skin, sky and foliage read as their memory colours (or off on purpose)?
- [ ] Are eyes and faces the clearest thing in frame where the story needs them?
- [ ] Are skin highlights restrained, especially in HDR?
- [ ] Is any beauty work invisible at full speed?
- [ ] Do leads' faces match across reels? (see COL-MAT-07)

## See also
- [matching-and-continuity.md](matching-and-continuity.md), [colour-harmony-and-palettes.md](colour-harmony-and-palettes.md), [contrast-and-tonality.md](contrast-and-tonality.md)
- Lighting faces on set: [../cinematography/README.md](../cinematography/README.md)
