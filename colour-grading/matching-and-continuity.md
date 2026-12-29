---
id: COL-MAT
title: Matching and continuity
skillset: colour-grading
summary: Shot matching and scene balance across cuts, cameras, formats, long takes, episodes and VFX, and deciding when not to match.
open_when: ["shots in a scene don't cut together", "mixed cameras or film formats", "client says 'these don't match'", "long takes or changing daylight", "episodic consistency"]
related: [skin-tones.md, contrast-and-tonality.md, grade-structure-and-colour-management.md, ../editing/README.md]
---

# Matching and continuity
Yvan Lucas calls continuity the foundation of grading and the hardest part of the job. Great matching works on what the eye is most sensitive to (exposure, contrast, faces), in the context of the cut, in a neutral working space, and knows when a mismatch is the point.

## Tier 1 · Master principles

### COL-MAT-01 · Protect continuity before style
**Rule:** Get scenes cutting smoothly before adding creative flourishes, and do it fast so look work gets the time.
**Why:** Lucas calls continuity the foundation, and says his film-lab training built a colour memory of how a scene should look. Natasha Leonnet puts continuity first on live action and animation alike. Andrea Chlebak warns that basic matching eats DI time that should go to look development.
**Apply:** Do a balance-and-match pass on every scene before any secondary work.
**Source:** FilmLight, Yvan Lucas, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/yvan_lucas.php) · verified; postPerspective, Leonnet on *Spider-Verse*, [link](https://postperspective.com/efilms-natasha-leonnet-talks-about-grading-spider-man-into-the-spider-verse/) · verified; FilmLight, Chlebak, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/andrea_chlebak.php) · verified

### COL-MAT-02 · Match contextually, not literally
**Rule:** The goal is a cut that flows, not identical numbers.
**Why:** Cullen Kelly separates literal matching (shared elements such as a white wall, checked on scopes) from contextual matching (does the cut flow). A deliberate mismatch can be a dramatic tool.
**Apply:** Play across the cut at speed. If it flows, stop, even if the parade disagrees.
**Source:** Kelly, "8 Strategies for Client Notes" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified

### COL-MAT-03 · Match exposure and contrast first, colour last
**Rule:** Fix brightness and contrast mismatches before hue.
**Why:** Kelly: the eye is more sensitive to exposure and contrast than to colour. On *Fury Road*, Eric Whipp tied each look to the next through contrast and saturation so scenes flowed across cuts.
**Apply:** Match density with offset, then contrast with pivot, then nudge balance.
**Source:** Kelly, "8 Strategies" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified; Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified

### COL-MAT-04 · Match to a hero shot within a scene structure
**Rule:** Pick a hero (master) shot per scene, set the scene look on it, ripple, then match each shot to the hero.
**Why:** Walter Volpatto has a scene-look node he replicates across the scene before matching each shot to the hero. Paul Ensby starts from the master shot and holds a still as a constant reference. Charles Haine picks tentpoles from the opening, middle and climax, two or three per sequence.
**Apply:** Mark heroes in the timeline. Never match shot to shot down a chain, because errors accumulate.
**Source:** Jonny Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary; Ensby, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified; Haine, "Remote Color Grading" (2020), [link](https://blog.frame.io/2020/04/13/client-collaboration-in-a-remote-color-grading-workflow/) · verified

### COL-MAT-05 · Match sources in a neutral scene-referred space, before the look
**Rule:** Bring every camera into one working space with proper input transforms, and match there. Apply the look after.
**Why:** In Steve Yedlin's pipeline, footage from different sources is matched first in a neutral space, and a separate viewing transform makes the look. Haine notes device-specific input transforms let different cameras match with little heavy grading, which LUT-only pipelines can't do as well.
**Apply:** If two cameras need big per-shot fixes to match, suspect the input transforms first.
**Source:** Yedlin, Display Prep Demo FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified; Haine, "LUTs vs Transforms" (2020), [link](https://blog.frame.io/2020/04/27/luts-vs-transforms/) · verified

## Tier 2 · Advanced technique

### COL-MAT-06 · Play stills together to check flow across the film
**Rule:** Review the film as a grid of stills, and watch it whole, several times.
**Why:** After setting a shot or two per scene, Dave Hussey plays the stills together in Resolve's still store to see if the grade flows as a film. Ensby balances colour and light across beginning, middle and end by reviewing the whole film several times.
**Apply:** Keep a gallery album with one still per scene and scroll it after every session.
**Source:** Jonny Elwyn (Hussey talk), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; Ensby, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified

### COL-MAT-07 · Cross-check the leads' skin across reels
**Rule:** Faces must match across scenes shot months apart. Check them reel against reel.
**Why:** Volpatto kept three leads' skin consistent on *The Master* by repeatedly cross-checking reels. Whipp matched skin across a six-month shoot. Steven Bodner made skin matching the priority on *True Detective* because viewers watch faces.
**Apply:** Build a "faces" album of each lead from every scene and compare side by side.
**Source:** Volpatto, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified; Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified; Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified

### COL-MAT-08 · Lean on scopes while balancing, then trust your eye
**Rule:** Use scopes heavily for the initial balance, then work by eye, then return to scopes for QC.
**Why:** Haine: balancing first shots is a back-and-forth between scope and image. Use split screen against the hero and highlight mode to scope only a selected area. The histogram helps on tricky matches, and the RGB parade shows casts in shadows.
**Apply:** Split-screen against the hero still with the parade open, then turn the scopes off for the creative pass.
**Source:** Haine, "When to Use Color Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

### COL-MAT-09 · Use a chart only when it shares the scene's light, and blend the result
**Rule:** Chart matches help only if the chart was lit like the scene. Never accept them at full strength blindly.
**Why:** Kelly: a chart lit by its own source matches to itself, not the scene. Clean patches, exact overlay alignment, the correct chart type and matching colour-management settings all matter. The match can also darken the image. He often blends to about 50% and judges by eye.
**Apply:** Run the match in the balance node, lower key output, compare before and after. Throw it away if it fights the intended warmth.
**Source:** Kelly, "How to Use a Color Chart" (2023), [link](https://blog.frame.io/2023/11/06/how-to-use-a-color-chart-in-davinci-resolve/) · verified

### COL-MAT-10 · Ride colour through long takes and changing daylight
**Rule:** Animate gradual corrections where light changes within a shot, but don't flatten a designed evolution.
**Why:** Bodner's six-minute *True Detective* oner needed many colour rides, tracked windows and dissolves. Leonnet adjusted *Mulan* scenes as natural light moved through dusk, sunset and overcast. Kelly warns against flattening a shot's intended change with unnecessary keyframes.
**Apply:** Watch the whole shot first. Keyframe only the drift that wasn't intended, with long, eased transitions.
**Source:** Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified; postPerspective on *Mulan*, [link](https://postperspective.com/live-action-mulan-enhancing-storytelling-with-color/) · secondary; Kelly, "Under- and Over-Exposed" (2023), [link](https://blog.frame.io/2023/10/09/how-to-grade-under-and-over-exposed-footage-images/) · verified

### COL-MAT-11 · Blend mixed formats with small offsets, not separate looks
**Rule:** When intercutting formats, pre-match the sources, then blend with small saturation and contrast trims under one look.
**Why:** Volpatto pre-matched *The Master*'s 35mm negative and 65mm IP scans, then used just a touch of saturation and contrast to blend them. Yedlin notes scanned negative is a source needing as much transformation as digital. Siggy Ferstl describes blending footage from different sources into one cohesive look as core to the job.
**Apply:** Give each format its own input group and one shared look. Fix differences in the group, not per shot.
**Source:** Volpatto, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified; Yedlin, Display Prep FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified; postPerspective, "Meet the Artist: Siggy Ferstl", [link](https://postperspective.com/meet-artist-company-3s-siggy-ferstl/) · verified

### COL-MAT-12 · Hold episodic consistency, but refresh revisited spaces
**Rule:** Keep a series' look stable across episodes, and vary rooms you return to often.
**Why:** Asa Shoul keeps long-series consistency while allowing stylistic variation, shifting contrast, saturation or colour slightly in frequently revisited rooms to keep them fresh.
**Apply:** Keep a per-location reference still and decide consciously whether each return matches or evolves.
**Source:** FilmLight, Asa Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified

### COL-MAT-13 · Keep grain and texture reading the same across the cut
**Rule:** Texture jumps break continuity as surely as colour jumps.
**Why:** Kelly warns that tailoring grain shot by shot creates jumps, and applies it globally. Jill Bogdanowicz, by contrast, adjusted grain size and amount per shot on *Folie à Deux*. Both are after grain that reads consistently, so per-shot changes should even out differences in the source, not add them.
**Apply:** Check texture across the cut at 100% on the reference display, not on a scaled viewer.
**Source:** Kelly, "How a Pro Colorist Uses Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified; Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary
**See also:** COL-FLM-09

### COL-MAT-14 · Keep VFX and grade on one colour pipeline
**Rule:** Agree colour space, LUT supply and re-delivery with every VFX vendor up front, and pass grades as metadata.
**Why:** Peter Doyle says a centralised colour-management pipeline is essential when work is split across many VFX houses, and passed near-final grades as BLGs so nothing was baked in. Shoul runs VFX pipeline meetings on colour space, LUTs and re-delivery. Whipp used VFX mattes to grade subjects apart from composited backgrounds.
**Apply:** Ask for mattes with every comp, and check returned shots against the graded plate.
**Source:** FilmLight, Peter Doyle, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified; postPerspective on Doyle, [link](https://postperspective.com/colorist-peter-doyle-creating-past-and-present-for-disclaimer/) · secondary; FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified

### COL-MAT-15 · Let machine learning do the groundwork, not the decisions
**Rule:** Use matching automation to speed up tedious work. Make the final match by eye.
**Why:** At SMPTE's "Ask the Colorist" panel, John Daro said ML and perceptual models can analyse a reference shot and apply it across a sequence, freeing time for mood and story. Leonnet cautioned that many "AI" features are older automation renamed and can't replace taste.
**Apply:** Treat auto-matches as a first pass and review every one in context.
**Source:** postPerspective, "Lessons From SMPTE's 'Ask the Colorist' Panel", [link](https://postperspective.com/lessons-from-smptes-ask-the-colorist-panel/) · secondary

## Tier 3 · Fundamentals experts still slip on

### COL-MAT-16 · When told "these don't match," pause and verify first
**Rule:** Check the display and ask what feels wrong before re-matching.
**Why:** Kelly advises pausing on this note to separate literal from contextual issues and to find how the client wants the cut to feel. Sometimes the mismatch is a display or environment difference, not the grade.
**Apply:** Review the cut together on one calibrated display, then ask which shot feels like the outlier.
**Source:** Kelly, "8 Strategies" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified

## Self-check before you ship
- [ ] Does every scene have a hero shot that the others match to?
- [ ] Were exposure and contrast matched before colour?
- [ ] Do the leads' faces match reel to reel?
- [ ] Are mixed cameras and formats unified at the input or group level, not per shot?
- [ ] Does grain or texture read the same across cuts?
- [ ] Do VFX returns match the graded plates?
- [ ] Is every remaining mismatch deliberate?

## See also
- [skin-tones.md](skin-tones.md), [grade-structure-and-colour-management.md](grade-structure-and-colour-management.md), [contrast-and-tonality.md](contrast-and-tonality.md)
- Cutting and continuity of the edit: [../editing/README.md](../editing/README.md); VFX integration: [../motion-design-and-vfx/README.md](../motion-design-and-vfx/README.md)
