---
id: COL-TON
title: Contrast and tonality
skillset: colour-grading
summary: Exposure, tone-curve shape, highlight and shadow rolloff, black levels and local contrast, as working colourists handle them.
open_when: ["a shot feels flat, harsh or 'video'", "client says too contrasty or crushed", "highlights clip or skies blow", "deciding high-con vs low-con"]
related: [look-development.md, skin-tones.md, grade-structure-and-colour-management.md, hdr-sdr-and-delivery.md, ../cinematography/README.md]
---

# Contrast and tonality
Contrast is the shape of the tone scale, not one number on a knob. Great work sets exposure first, pushes contrast against what was captured, rolls off the ends so separation survives, and adds bite locally without flattening faces.

## Tier 1 · Master principles

### COL-TON-01 · Set exposure before contrast, judged on the key side of the face
**Rule:** Fix exposure first, on the subject's key side, and only then decide contrast.
**Why:** Many "too contrasty" or "crushed" notes are really exposure problems (Cullen Kelly). Walter Volpatto balances the subject, usually skin, first and treats background shadows separately.
**Apply:** Before touching contrast, ask whether the subject feels under or over. Check the fill side before darkening for mood, or you'll crush it.
**Source:** Kelly, "How Pro Colorists Look at Image Contrast" (2023), [link](https://blog.frame.io/2023/07/24/how-professional-colorists-look-at-image-contrast-ratio/) · verified; Kelly, "8 Strategies for Client Notes" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified; Jonny Elwyn on Volpatto's node tree, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-TON-02 · Treat contrast as a shape: build it with toe and shoulder
**Rule:** Make contrast with a curve that has a toe and a shoulder, not by spreading lift and gain.
**Why:** Lift and gain push both ends outward together and crush or clip them. Kelly separates linear, tonal, spatial and colorimetric contrast, so you can ask which kind a shot needs. Volpatto keeps about seven stops around 18% grey near linear and shapes the toe and shoulder gently: gentler for softer, harder for punch.
**Apply:** S-curve with guard points near the middle. For low-con looks, lift the bottom and lower the top, then put a small toe and shoulder back so it doesn't look unfinished.
**Source:** Kelly, "How to Fix the Dreaded 'Video Look'" (2023), [link](https://blog.frame.io/2023/05/01/remove-video-look-using-davinci-resolve/) · verified; Kelly, "8 Strategies" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified; Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-TON-03 · Push contrast against the captured ratio, not with it
**Rule:** High-ratio scenes get a conservative touch; low-ratio scenes usually need contrast added.
**Why:** Kelly reads the captured ratio from the nose shadow: hard sun versus overcast. Grades that drift from the on-set contrast lose photographic credibility. He reserves high-con for well-exposed, controlled, busy or muted footage and stylised work, and low-con for underexposed, high-ratio, already-saturated or naturalistic material.
**Apply:** Read the nose shadow before reaching for the curve. Treat this as a rule of thumb, not a formula.
**Source:** Kelly, "Image Contrast" (2023), [link](https://blog.frame.io/2023/07/24/how-professional-colorists-look-at-image-contrast-ratio/) · verified; Kelly, "High and Low Contrast Looks" (2020), [link](https://blog.frame.io/2020/03/02/crafting-style-using-contrast-looks/) · verified

### COL-TON-04 · Roll off highlights to reveal separation; don't pull gain
**Rule:** Compress the top of the scale with a shoulder or tone mapping, leaving the mids alone.
**Why:** Pulling gain moves every patch down and flattens the picture, a compromise Kelly calls "gnarly." Paul Ensby makes digital read filmic by rolling off highlights with Baselight's Base Grade and taking the harshness off whites. Steven Bodner keeps shape in skies and whites. Yvan Lucas uses Base Grade for highlights and shadows instead of windows and keys.
**Apply:** Use a CST's luminance mapping or a two-point shoulder. Don't over-roll, which gives a creamy matte you may not want.
**Source:** Kelly, "What is Rolloff?" (2024), [link](https://blog.frame.io/2024/09/16/what-is-rolloff-a-pro-colorist-explains/) · verified; FilmLight, Paul Ensby, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/paul_ensby.php) · verified; Bodner, *True Detective*, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified; FilmLight, Yvan Lucas, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/yvan_lucas.php) · verified

### COL-TON-05 · Exposure is expressive: read the negative before you "fix" it
**Rule:** A shot is only over or under relative to its intent. Find out what's there before deciding.
**Why:** Kelly pushes offset hard both ways to see what detail survives (never grading at those extremes), plays the shot in case it evolves, and refuses to relight in the grade. Yedlin: data that was never captured can't be recovered.
**Apply:** Find the pinned highlights first. Set the face to a sensible midtone, then judge what the highlights can bear.
**Source:** Kelly, "Under- and Over-Exposed Footage" (2023), [link](https://blog.frame.io/2023/10/09/how-to-grade-under-and-over-exposed-footage-images/) · verified; Yedlin, *On Color Science*, [link](https://www.yedlin.net/NerdyFilmTechStuff/OnColorScience/) · verified

## Tier 2 · Advanced technique

### COL-TON-06 · Move exposure as light: linear gain or log offset, not gamma
**Rule:** Make exposure moves with a scene-referred control that shifts all stops evenly.
**Why:** In a scene-referred space one move can recover an underexposed scene like opening the lens. Kelly finds the linear Global wheel more uniform than log offset, which tends to milk out shadows. Gamma moves mids with ends pinned, which is not an exposure response. In display-referred work, though, offset clips fast and gamma is safer.
**Apply:** Exposure node in linear (or offset in log). Keep gamma for nuance.
**Source:** Kelly, "Log vs. Linear" (2024), [link](https://blog.frame.io/2024/08/05/when-should-you-color-grade-in-log-linear/) · verified; Kelly, "What is Gamma?" (2024), [link](https://blog.frame.io/2024/09/02/what-is-gamma-a-pro-colorist-explains/) · verified; Kelly, "5 Lessons" (2020), [link](https://blog.frame.io/2020/11/16/color-grading-lessons-from-celluloid-film/) · verified

### COL-TON-07 · Make printer lights your base balance tool
**Rule:** Do the primary balance with log offset or printer points in small increments.
**Why:** Volpatto graded most of *The Master* in printer-light offsets, sometimes taking hours on a scene, and keeps luma mix at 0 in his base node. Bodner set *True Detective*'s balance in printer points. Eric Whipp did printer lights first on *Fury Road*, then video-style grading. Printer points are also a unit filmmakers understand.
**Apply:** One balance node, offset only. Add gain only when you need more contrast.
**Source:** Volpatto, *The Master*, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified; Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified; Whipp, *Mad Max: Fury Road*, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified

### COL-TON-08 · Steer where contrast lands with pivot
**Rule:** Set the amount with contrast, then move the pivot to aim it at shadows or highlights.
**Why:** Lowering the pivot weights the change to the shadows. To soften a hard look, Kelly adds negative contrast in a node before it with the pivot near 0.336. For snow and bright scenes he lowers contrast and raises the pivot to soften the highlight rolloff.
**Apply:** Leave pivot alone and every contrast move fights your skin exposure.
**Source:** Kelly, "Image Contrast" (2023), [link](https://blog.frame.io/2023/07/24/how-professional-colorists-look-at-image-contrast-ratio/) · verified; Kelly, "Crushed Blacks" (2024), [link](https://blog.frame.io/2024/05/06/how-a-pro-colorist-handles-crushed-blacks-in-resolve/) · verified

### COL-TON-09 · Lift crushed shadows and rebalance in the same breath
**Rule:** When you open the low end, lower gamma (and raise gain if needed) so the picture doesn't float.
**Why:** Kelly raises lift, then lowers gamma and raises gain to keep contrast. Elias Nemer warns that lifting without lowering gamma puts "air" in the blacks. Jason Myres recommends the shadow log wheel for targeted lifts.
**Apply:** Do the lift in its own node so you can tune it apart from exposure, or open only the darkest shadows with a sampled curve.
**Source:** Kelly, "Crushed Blacks" (2024), [link](https://blog.frame.io/2024/05/06/how-a-pro-colorist-handles-crushed-blacks-in-resolve/) · verified; LGG, "Blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/blacks.19837/) · community

### COL-TON-10 · Re-balance saturation every time you change contrast
**Rule:** Adding contrast raises colourfulness, and lowering it drains colour. Compensate.
**Why:** Kelly's rule of thumb is to add roughly 5-8% saturation for every 10% drop in contrast. With high-con, reduce saturation or roll it off. For underexposed shots: moderate offset, lower contrast, a little more saturation, light spatial noise reduction.
**Apply:** After any contrast change, check whether skin got hotter or colder before moving on.
**Source:** Kelly, "High and Low Contrast Looks" (2020), [link](https://blog.frame.io/2020/03/02/crafting-style-using-contrast-looks/) · verified; Kelly, "Under- and Over-Exposed" (2023), [link](https://blog.frame.io/2023/10/09/how-to-grade-under-and-over-exposed-footage-images/) · verified

### COL-TON-11 · Taper saturation into the highlights
**Rule:** Pull saturation down as luminance approaches clip.
**Why:** It softens the edge between saturated colour and clipped areas and reads more like film. Kelly drops the top of the Lum vs Sat curve to about 0.8. Ryan McNeal calls Lum vs Sat the key curve in a Company 3-style look, and Adeyemi Ibikunle warms highlights slightly before desaturating them.
**Apply:** Keep the taper on a secondary branch so it holds across shots.
**Source:** Kelly, "Under- and Over-Exposed" (2023), [link](https://blog.frame.io/2023/10/09/how-to-grade-under-and-over-exposed-footage-images/) · verified; LGG, "Company3, tinting blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/company3-tinting-blacks-neutrals-contemporary-blue-look.16713/) · community

### COL-TON-12 · Add bite locally or by frequency, and watch the noise
**Rule:** When a soft image needs punch, add contrast to chosen areas or detail bands, not the whole curve.
**Why:** On *Ex Machina*, Asa Shoul added bite to smoky, multi-glass shots without amplifying noise. Ian Vertovec uses texture tools to change contrast in high- or low-frequency detail without making the image look sharper or softer. Whipp used soft keys for local contrast and gave eyes extra contrast.
**Apply:** Try a frequency or texture tool before a global S-curve on noisy or diffused footage.
**Source:** FilmLight, Asa Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; Jonny Elwyn (Vertovec talk), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified

### COL-TON-13 · Shape the frame with soft, wide shading instead of crushing
**Rule:** Guide the eye with large, soft offset-lowered windows, not by darkening the whole image.
**Why:** George Miller asked Whipp for an "eye-scan," where you instantly see what matters, built with vignettes and shading. Shoul darkens areas on purpose to draw the eye to characters. Kelly uses an inverted, very soft, wide window with a slight offset drop to add weight without crushing the subject.
**Apply:** If you can see the window's edge, it's too small or too hard.
**Source:** Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified; FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; Kelly, "Video Look" (2023), [link](https://blog.frame.io/2023/05/01/remove-video-look-using-davinci-resolve/) · verified

### COL-TON-14 · Know which tone controls are secretly spatial
**Rule:** Treat Resolve's Shadows/Highlights sliders as spatial tools, and keep them small.
**Why:** Shebbe Klaasen points out they are spatial, which the manual doesn't make clear. McNeal saw them create halos at hard edges, and they didn't survive his LUT tests. Nemer keeps Shadows around 15-20 and never above 30-40.
**Apply:** Don't use them in anything you'll export as a LUT. Check edges at 200%.
**Source:** LGG, "Blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/blacks.19837/) · community

### COL-TON-15 · Rescue a blown sky with a shaped tint, not exposure
**Rule:** Where the sky is pinned, add a soft graduated tint. Offset won't bring back detail that isn't there.
**Why:** Kelly uses a very soft, elongated window at the top of frame nudged blue, limited by a luma qualifier so it doesn't spread, plus a little gamma warmth to sell sunlight. Where a story needs more, Whipp and Ferstl replaced skies outright.
**Apply:** If the tint bleeds onto hair or buildings, the fix is worse than the problem.
**Source:** Kelly, "Under- and Over-Exposed" (2023), [link](https://blog.frame.io/2023/10/09/how-to-grade-under-and-over-exposed-footage-images/) · verified; Creative COW on Ferstl, [link](https://creativecow.net/company-3s-siggy-ferstl-discusses-grading-prime-videos-totally-killer-with-davinci-resolve-studio/) · secondary

## Tier 3 · Fundamentals experts still slip on

### COL-TON-16 · Before regrading blacks, confirm you and the client see the same blacks
**Rule:** Rule out display and room differences first.
**Why:** Kelly: mismatched displays can make blacks look crushed, and you can't fix a display in the grade. Repeated crushed-blacks notes may mean the look itself is wrong; toggle it off to see.
**Apply:** Review the disputed shot together on one display before changing anything.
**Source:** Kelly, "Crushed Blacks" (2024), [link](https://blog.frame.io/2024/05/06/how-a-pro-colorist-handles-crushed-blacks-in-resolve/) · verified

### COL-TON-17 · Don't lift so far that blacks go milky
**Rule:** Keep a true black anchor unless the milky look is the point.
**Why:** Kelly lists lifting until the image looks washed out or flat as a common mistake. Jason Bowdach's film recipe lifts the lowest point only slightly and keeps deep shadows and speculars near neutral black and white.
**Apply:** Check the darkest 2% on the waveform after every shadow lift.
**Source:** Kelly, "Crushed Blacks" (2024), [link](https://blog.frame.io/2024/05/06/how-a-pro-colorist-handles-crushed-blacks-in-resolve/) · verified; Jason Bowdach, "Emulate the Look of Film" (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

### COL-TON-18 · Re-anchor your eye against scopes during long sessions
**Rule:** Use scopes at the start and end of a session, and whenever you feel blacks "look fine."
**Why:** Charles Haine: over hours your eye adapts and you keep pushing blacks and shadows higher because they start to look normal.
**Apply:** Spot-check black level on known shots every hour or two.
**Source:** Charles Haine, "When to Use Color Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

### COL-TON-19 · Judge brightness with the sound on
**Rule:** Make final density calls while listening to the mix.
**Why:** Shoul finds silent viewing makes images seem darker, by about two printer points (a quarter stop). Bodner and Whipp both review scenes with audio to check tone and flow.
**Apply:** Do the density pass with audio, never muted.
**Source:** FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified

## Self-check before you ship
- [ ] Was exposure set on the face's key side before any contrast decision?
- [ ] Is contrast built with a toe and shoulder, not stretched lift and gain?
- [ ] Do highlights hold separation without a gain pull darkening everything?
- [ ] Did saturation get rebalanced after contrast changes?
- [ ] Are true blacks intact (or milky on purpose)?
- [ ] Are any spatial tone tools hiding halos at edges?
- [ ] Was the final density pass watched with sound?

## See also
- [skin-tones.md](skin-tones.md), [look-development.md](look-development.md), [hdr-sdr-and-delivery.md](hdr-sdr-and-delivery.md)
- Lighting ratios on set: [../cinematography/README.md](../cinematography/README.md)
