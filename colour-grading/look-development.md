---
id: COL-LOOK
title: Look development and intent
skillset: colour-grading
summary: Building a project's consistent visual signature as a system, ideally before the shoot, and keeping it tied to story intent.
open_when: ["starting a new project or show LUT", "a look works on one shot but not the film", "the brief is 'make it cinematic'", "separating timelines, worlds or eras"]
related: [colour-harmony-and-palettes.md, film-emulation-and-texture.md, grade-structure-and-colour-management.md, collaboration-and-review.md, ../cinematography/README.md, ../directing-and-storytelling/README.md]
---

# Look development and intent
A look is the consistent visual signature of a piece crafted in post (Cullen Kelly). Good colourists make shots pretty; great ones design a system that is decided early, built from parts they understand, tested on real footage, and traceable to what each scene means.

## Tier 1 · Master principles

### COL-LOOK-01 · Build the look as one global system before you touch individual shots
**Rule:** Decide the show look first and apply it at timeline or group level; balance shots underneath it.
**Why:** Colour timers chose a print stock before timing a single shot. A global look gives cohesion and makes each shot fix smaller. People who worked with Stefan Sonnenfeld describe his most powerful move as the global change across a whole sequence.
**Apply:** Put the look node in the same place on every shot (Kelly prefers the end of the chain). Judge it across the project: it should improve roughly 80% of shots. If you keep tweaking the look per shot, the look is wrong.
**Source:** Cullen Kelly, "5 Lessons From the Celluloid Era", Frame.io Insider (2020), [link](https://blog.frame.io/2020/11/16/color-grading-lessons-from-celluloid-film/) · verified; Kelly, "High and Low Contrast Looks" (2020), [link](https://blog.frame.io/2020/03/02/crafting-style-using-contrast-looks/) · verified; Lowepost forum thread on Sonnenfeld, [link](https://lowepost.com/forums/topic/502-stefan-sonnenfeld/) · community
**See also:** COL-PIP-03

### COL-LOOK-02 · Be an author, not a shopper: own every component of the look
**Rule:** Treat a look as an aggregate of separable attributes (tone curve, colour rendition, highlight rolloff, halation, grain, weave, apparent resolution) and control each one on purpose.
**Why:** Steve Yedlin argues that among professional formats most of the look comes from the maths that prepares the image for display, not the camera. Packaged looks hide those parts, so you can't adapt them when a shot breaks. He urges filmmakers to be "authors instead of shoppers."
**Apply:** For any look or LUT in use, write down what each component does. If you can't say why it bends a colour, you can't fix the shot it fails on.
**Source:** Steve Yedlin, *On Color Science* (2016), [link](https://www.yedlin.net/NerdyFilmTechStuff/OnColorScience/) · verified; Yedlin, "Knowing Our Tools", [link](https://yedlin.net/NerdyFilmTechStuff/KnowingOurTools.html) · verified
**See also:** COL-FLM-01

### COL-LOOK-03 · Set the look in prep, with the cinematographer, and put it on set
**Rule:** Build the show LUT before principal photography and get it onto monitors and dailies.
**Why:** Lighting ratios, exposure, costume and set choices get made against it, so the DI becomes refinement instead of rescue. Jill Bogdanowicz built *Joker*'s LUT with Lawrence Sher before shooting. Tom Poole joined *Euphoria*'s stock tests and built the dailies LUT. Peter Doyle compressed his grade into an on-set LUT for *Disclaimer*, so the final was "matching and refining." Dado Valentic: he isn't inventing a look at the end of the job.
**Apply:** Ask to grade camera, lens and make-up tests (Asa Shoul works from script stage). Export camera-ready LUT formats. Carry CDLs and look metadata into the DI conform.
**Source:** Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary; Company 3 on *Euphoria*, [link](https://www.company3.com/shifting-the-visual-language-of-euphoria/) · secondary; postPerspective on Doyle, [link](https://postperspective.com/colorist-peter-doyle-creating-past-and-present-for-disclaimer/) · secondary; TV Technology on Valentic, [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary; FilmLight, Asa Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified
**See also:** COL-CLB-03, ../cinematography/README.md

### COL-LOOK-04 · Keep shot-specific exposure and contrast out of a reusable look, or know why you're breaking the rule
**Rule:** A look meant for every shot shouldn't move middle exposure. Contrast belongs in the look only when the look is the display transform itself.
**Why:** At ResolveCon 2024 Kelly argued that exposure and contrast aren't allowed in look development, because they are per-shot decisions. Critics pointed out that his own LUTs carry strong contrast. Print-style transforms are inseparable from their tone curve.
**Apply:** If the look is a flavour over a neutral transform, keep it to hue and saturation (the same report notes Erik Messerschmidt's hue-only on-set LUTs for *The Killer*). If the look is a print-style transform, build the curve in once and grade under it, never against it.
**Source:** Report of Kelly at ResolveCon 2024, daejeonchronicles, [link](https://daejeonchronicles.com/2024/09/08/exposure-contrast-not-allowed-in-look-development/) · secondary; Yedlin, Display Prep Demo FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified

### COL-LOOK-05 · Give every film its own recipe, and judge it in motion
**Rule:** Don't carry a signature look from job to job. Build each one for the project and test it moving, at length.
**Why:** Sonnenfeld tests looks on screen rather than talking about them, because you can't tell if a look works until you see it. Mitch Paulson and Jean-Clément Soret both say they have no signature style. Charles Haine: "a single shot tests naught."
**Apply:** Test candidate looks on a reel of tentpole shots from different scenes, lighting and skin tones, played in motion with sound.
**Source:** People of Post on Sonnenfeld's *Superman*, [link](https://peopleofpost.com/image-craft/color-grading/stefan-sonnenfelds-grade-superman/) · secondary; Frame.io, Mitch Paulson interview (2019), [link](https://blog.frame.io/2019/03/04/mitch-paulson-efilm/) · verified; FilmLight, Soret, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/jean_clement_soret.php) · verified; Haine, "LUTs vs Transforms" (2020), [link](https://blog.frame.io/2020/04/27/luts-vs-transforms/) · verified

### COL-LOOK-06 · Build on what was shot; when the gap is too wide, change the look
**Rule:** If the moodboard and the footage disagree badly, steer the look toward the footage instead of forcing it with keys.
**Why:** On Lift Gamma Gain, Barend Onneweer says the strongest looks build on art direction, wardrobe and lighting, and you can't fit a square peg into a round hole. DP Michael Weinheim says any look can be forced onto any footage, but it takes heavy work and may never feel right. Ben Starkey: with no production design behind it, don't push harder than the material supports. Yedlin notes his own film look depends on traditional film lighting ratios.
**Apply:** Before committing, check that the scene's lighting ratio, palette and exposure can carry the look. If it fails on more than a few shots, change the look.
**Source:** LGG, "Can any look work on any footage?", [link](https://www.liftgammagain.com/forum/index.php?threads/can-any-look-actually-work-on-any-footage-or-are-there-hard-lighting-capture-limits.19917/) · community; LGG, "Grade for the story when the frame gives you nothing", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community; Yedlin, "Reply To Those Asking For My Recipe", [link](https://yedlin.net/NerdyFilmTechStuff/ReplyToRecipeRequests.html) · verified

### COL-LOOK-07 · Start from the story's emotional map, not from a reference frame
**Rule:** Before choosing palettes, break the script into scenes and locations and decide what each should feel like.
**Why:** Andrea Chlebak asks of each scene whether it is grounded or fantastical, then sets the film's colour story, often by time period. Tom Poole watches a piece alone a couple of times, notes what jumps out, then writes a colour bible. Peter Doyle points to the rules of a world, such as Hogwarts' candlelight with no electricity, as the constraints a grade must respect.
**Apply:** Write a one-page colour bible: scene groups, the feeling of each, the rules of the world. Build looks against it, not against stills you happen to like.
**Source:** Jonny Elwyn, "How to Become a Better Colorist" (talks incl. Chlebak), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; Televisual, "The Art of the Grade: Tom Poole", [link](https://www.televisual.com/news/the-art-of-the-grade-tom-poole/) · secondary; Filmworkz podcast, Peter Doyle, [link](https://filmworkz.com/create-incredible-podcast-peter-doyle/) · secondary

## Tier 2 · Advanced technique

### COL-LOOK-08 · Do a loose first pass of a few shots per scene, then step back
**Rule:** Set one or two shots in each scene, move on, and only then refine.
**Why:** Poole's first session is deliberately loose. Dave Hussey screens a feature once, sets a shot or two per scene, then plays the stills together to see if the film flows. Siggy Ferstl does a solo first pass on each episode before the room fills up. Paul Ensby keeps the first pass to printer lights, saturation and contrast, then adds secondaries in a second pass.
**Apply:** Time-box the first pass. Don't open a qualifier until every scene has a direction.
**Source:** Televisual, Tom Poole, [link](https://www.televisual.com/news/the-art-of-the-grade-tom-poole/) · secondary; Jonny Elwyn (Hussey talk), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; Company 3 on Ferstl, [link](https://www.company3.com/siggy-ferstl-the-boys-final-season/) · secondary; Paul Ensby, *Romeo & Juliet* case study, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified

### COL-LOOK-09 · Show blind options early, then cut down fast
**Rule:** Present several distinct looks without steering, narrow quickly to one, then lock tentpoles.
**Why:** Dermot Shane offers blind options and cuts them down fast to what fits the film. Haine explores widely early, then locks 8-10 tentpole shots. Chlebak says collaboration means offering a perspective different from the client's, then experimenting until you reach something nobody imagined at the start.
**Apply:** Make three looks that differ in kind (contrast, palette, texture), not three variations of one.
**Source:** LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community; Haine, "Remote Color Grading" (2020), [link](https://blog.frame.io/2020/04/13/client-collaboration-in-a-remote-color-grading-workflow/) · verified; FilmLight, Andrea Chlebak, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/andrea_chlebak.php) · verified

### COL-LOOK-10 · Expect to grade a feature about three times
**Rule:** Plan for the look to be rebuilt, not just tweaked, before it is right.
**Why:** Doyle says he expects to grade a film roughly three times and must be willing to throw looks away and try new ones.
**Apply:** Don't over-polish pass one. Save versions so a discarded look can come back.
**Source:** FilmLight, "Meet the Colourist: Peter Doyle", [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified

### COL-LOOK-11 · Develop looks in log through a display transform, never on a baked Rec.709 clip
**Rule:** Do preferential look moves in a log working space, ahead of a conversion you control.
**Why:** Kelly does look development in log, where subjective moves (such as cooling shadows with one channel's curve) behave like vision. A log-to-709 LUT at the start of the chain clips range every later move needs. Yedlin argues that ordinary grading knobs (add, multiply, power) are too blunt to build a core look; that needs real tone mapping and colour-volume tools.
**Apply:** Working space wide and scene-referred, look after the balance, output transform last.
**Source:** Kelly, "Log vs. Linear" (2024), [link](https://blog.frame.io/2024/08/05/when-should-you-color-grade-in-log-linear/) · verified; Kelly, "Why You Should Care About HDR" (2020), [link](https://blog.frame.io/2020/10/12/5-reasons-to-care-about-hdr/) · verified; Yedlin, *On Color Science*, [link](https://www.yedlin.net/NerdyFilmTechStuff/OnColorScience/) · verified
**See also:** COL-PIP-01

### COL-LOOK-12 · Put only global, pixel-wise operations in a show LUT
**Rule:** Show LUTs may hold colour, contrast and tone. Keep windows, vignettes, grain, blur and halation out.
**Why:** Spatial and textural operations don't survive export. Yedlin notes halation needs neighbouring pixels, so a LUT can't hold it. Chris Wright advises building LUTs around memory colours and neutrality with smooth saturation to avoid posterisation, using tetrahedral interpolation.
**Apply:** One LUT per camera log format. Export 33-point cubes. Test across varied environments. Version every export with a still.
**Source:** Kelly, "Build Your Own LUTs" (2020), [link](https://blog.frame.io/2020/07/27/building-your-own-luts-how-and-why/) · verified; Yedlin, Display Prep FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified; LGG, "Look Development Advice", [link](https://www.liftgammagain.com/forum/index.php?threads/look-development-advice.19390/) · community

### COL-LOOK-13 · Use as few show LUTs as possible, ideally one
**Rule:** Stretch one look to cover the film's range instead of adding a LUT per mood.
**Why:** Bogdanowicz and Sher both prefer a single show LUT. For *Folie à Deux* she expanded the *Joker* LUT so the musical numbers could open up, rather than making a second one. Colorfront warns that separate SDR and HDR LUT sets drift apart.
**Apply:** If a scene needs a different world, try scene-level grading over the one LUT first.
**Source:** Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary; Bruno Munger (Colorfront), Frame.io (2021), [link](https://blog.frame.io/2021/03/08/hdr-whitepaper-preserving-creative-intent/) · secondary

### COL-LOOK-14 · Separate the scene from the treatment, and make each choice on purpose
**Rule:** Treat production design and lighting as the scene, and the grade as subtext you control.
**Why:** Jason Myres says that even when the scene is weak, the treatment gives you control, as long as you decide each shot: warm or cool push, whether skin goes with the grade or is held out, and how deep and tinted the shadows are.
**Apply:** For each scene, write those three decisions down before grading.
**Source:** LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community

### COL-LOOK-15 · Separate worlds and timelines with texture and brightness, not just hue
**Rule:** When a film runs parallel timelines or eras, vary patina, sharpness, brightness and saturation as well as colour.
**Why:** On *Disclaimer*, Doyle gave each DP's storyline its own texture, adjusting patina and sharpness, and graded each as its own block. For *Totally Killer*, Siggy Ferstl made the 1980s brighter, warmer and more saturated, using an exposure flare at the time-travel moment as the transition. He dropped period film-stock emulation because its contrast was too harsh. Myres cites *Traffic*, where each location's heavy grade always tells you where you are.
**Apply:** Define two or three variables that change between worlds and hold everything else constant.
**Source:** postPerspective on Doyle, [link](https://postperspective.com/colorist-peter-doyle-creating-past-and-present-for-disclaimer/) · secondary; Creative COW on Ferstl, [link](https://creativecow.net/company-3s-siggy-ferstl-discusses-grading-prime-videos-totally-killer-with-davinci-resolve-studio/) · secondary; LGG, "Grading the look", [link](https://www.liftgammagain.com/forum/index.php?threads/grading-the-look.19770/) · community

## Tier 3 · Fundamentals experts still slip on

### COL-LOOK-16 · Match the look's ambition to the hours you have
**Rule:** If the look needs heavy per-shot windows, curves and keys, it won't scale to feature length on a short schedule.
**Why:** Clark Bierbaum warns that such looks don't scale, and that clients wanting a big-budget look from modest footage need early expectation-setting. Kelly plans a set number of hours and passes so priorities stay sharp.
**Apply:** Price the look in hours per shot before pitching it.
**Source:** LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community; Kelly, "5 Lessons" (2020), [link](https://blog.frame.io/2020/11/16/color-grading-lessons-from-celluloid-film/) · verified

### COL-LOOK-17 · Don't approve a look from a hero still
**Rule:** Judge looks on moving, full-quality footage, never on a compressed still.
**Why:** Onneweer notes heavy treatments look easier on stills than in motion, where temporal artefacts force you to tone them down. Joe Marler points out that reference stills are compressed and several generations from source.
**Apply:** Play a 30-second reel of the look on several scenes before anyone signs it off.
**Source:** LGG, "Grading the look", [link](https://www.liftgammagain.com/forum/index.php?threads/grading-the-look.19770/) · community; LGG, "Grade for the story…", [link](https://www.liftgammagain.com/forum/index.php?threads/how-do-you-grade-for-the-story-when-the-frame-gives-you-nothing-to-work-with.19796/) · community

## Self-check before you ship
- [ ] Is the look applied once, globally, with no per-shot edits to the look itself?
- [ ] Can I name what every component of the look does, and why?
- [ ] Was the look tested on varied footage in motion, not on one still?
- [ ] Does each scene's treatment trace back to a written intent (colour bible)?
- [ ] Is there only one show LUT, or a clear reason for more?
- [ ] Is anything spatial or textural hiding inside a LUT?
- [ ] Do separate worlds or eras differ on deliberate, limited variables?

## See also
- [colour-harmony-and-palettes.md](colour-harmony-and-palettes.md), [film-emulation-and-texture.md](film-emulation-and-texture.md), [grade-structure-and-colour-management.md](grade-structure-and-colour-management.md), [collaboration-and-review.md](collaboration-and-review.md)
- Lighting and on-set colour: [../cinematography/README.md](../cinematography/README.md)
