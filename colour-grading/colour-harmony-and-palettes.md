---
id: COL-PAL
title: Colour harmony and palettes
skillset: colour-grading
summary: Colour separation, simplified palettes, saturation that adds density, tinted blacks, hero colours and colour arcs across a film.
open_when: ["image feels flat or all one colour", "client asks for more saturation or 'pop'", "designing a palette or colour arc", "a look is going garish"]
related: [look-development.md, skin-tones.md, film-emulation-and-texture.md, ../visual-art/README.md, ../cinematography/README.md]
---

# Colour harmony and palettes
In the grade, palette work is mostly separation and restraint. Spread hues so things read, then merge them into a few families that serve the story. Great colourists organise colour the production designer and DP already put there. They don't invent it with saturation. (Colour theory in painting: [../visual-art/README.md](../visual-art/README.md).)

## Tier 1 · Master principles

### COL-PAL-01 · Build separation before you add saturation
**Rule:** When an image feels dull, spread hues apart through balance before touching the saturation control.
**Why:** Cullen Kelly treats colour separation (colour contrast) as how widely hues spread on the vectorscope. Opposing warm and cool, such as warming gain or gamma while cooling offset, adds fullness that a saturation knob can't. A signal stuck in one quadrant reads flat and yellow or red.
**Apply:** Aim for the trace to span at least two quadrants. Only then lift saturation, and rebalance after.
**Source:** Kelly, "How a Pro Colorist Maximizes Color Separation" (2024), [link](https://blog.frame.io/2024/10/21/how-a-pro-colorist-maximizes-color-separation/) · verified; Kelly, "8 Strategies for Client Notes" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified

### COL-PAL-02 · Simplify the palette by merging hues into families
**Rule:** Fewer, related hues read as designed. Merge stray hues instead of desaturating everything.
**Why:** Breaking down a Company 3-style reference on Lift Gamma Gain, Ryan McNeal notes it keeps plenty of saturation but merges hues into a simplified palette, with production design doing much of the work. RK Color uses hue rotation to compress colours into a limited range. Jean-Clément Soret prefers harmonious palettes where colours blend.
**Apply:** Identify the two or three hue families in the scene and pull outliers toward them with Hue vs Hue.
**Source:** LGG, "Company3, tinting blacks/neutrals", [link](https://www.liftgammagain.com/forum/index.php?threads/company3-tinting-blacks-neutrals-contemporary-blue-look.16713/) · community; RK Color, [link](https://www.rkcolor.com/blog/tools-for-look-building/) · community; FilmLight, Soret, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/jean_clement_soret.php) · verified

### COL-PAL-03 · Let the light motivate the colour contrast
**Rule:** Build warm-cool contrast where the light already supports it: sun versus shade, practicals versus moonlight.
**Why:** Kye Leslie points out that orange/teal happens naturally, with sunlit areas warm and shade lit by blue skylight. Rajneesh Kassin says the colour-contrast look Stefan Sonnenfeld popularised relied on good art direction and lighting, with simpler tools than people assume. Paul Ensby paired cool moonlight with warm candlelight on *Romeo & Juliet*.
**Apply:** Find the motivated warm and cool sources in the frame and exaggerate those, not arbitrary zones.
**Source:** LGG, "Company3, tinting blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/company3-tinting-blacks-neutrals-contemporary-blue-look.16713/) · community; Paul Ensby, Lowepost, [link](https://lowepost.com/casestudies/romeo-juliet-r11/) · verified

### COL-PAL-04 · Give the film a colour arc, not just a palette
**Rule:** Plan how colour changes across the story, and grade scenes as steps on that arc.
**Why:** On *Mulan*, Natasha Leonnet worked from a strong overall arc, with each battle getting its own palette as the heroine's journey develops. Andrea Chlebak sets a film's colour story from a scene-by-scene emotional breakdown. On long series, Asa Shoul subtly shifts contrast, saturation or colour in often-revisited rooms to keep them fresh.
**Apply:** Sketch the arc as a strip of one still per sequence and check it reads as a progression.
**Source:** postPerspective on *Mulan*, [link](https://postperspective.com/live-action-mulan-enhancing-storytelling-with-color/) · secondary; Jonny Elwyn (Chlebak talk), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified

### COL-PAL-05 · Make saturation add density, not brightness
**Rule:** Prefer subtractive, film-like saturation, where richer colours get darker, over video saturation that holds or raises luminance.
**Why:** Steve Yedlin shows that desaturating a garish red with video maths pushes it toward greyish magenta. A film-style transform makes it dimmer and yellower without washing it out, and video measurements don't capture that perceptual difference. Kelly's HSV saturation method darkens colourful areas slightly, which reads more cinematic than the RGB knob.
**Apply:** Toggle your saturation node. Saturated areas should get slightly denser, not glow.
**Source:** Yedlin, "Video Saturation Versus Perceptual Saturation", [link](https://yedlin.net/NerdyFilmTechStuff/TwoKindsOfSatuartion.html) · verified; Kelly, "'Cinematic' Color Saturation" (2023), [link](https://blog.frame.io/2023/04/03/cinematic-color-saturation-resolve-hsv/) · verified

## Tier 2 · Advanced technique

### COL-PAL-06 · Target saturation by level with an HSV saturation channel
**Rule:** Use gamma on an HSV saturation channel to lift low-to-mid saturation while leaving vivid areas alone.
**Why:** Kelly sets a node to HSV and enables only channel 2. Gain lifts everything, gamma lifts the quiet colours, and a custom curve sculpts specific ranges. It fills out a dull frame without making already-strong colours garish.
**Apply:** Grab a still and toggle. Stop when the image stops improving, even if the scope still looks fine.
**Source:** Kelly, "'Cinematic' Color Saturation" (2023), [link](https://blog.frame.io/2023/04/03/cinematic-color-saturation-resolve-hsv/) · verified

### COL-PAL-07 · Split-tone with per-channel curves, then dial it back
**Rule:** Cool the lower tones and warm the upper ones with unlinked curves, at an intensity you only just notice.
**Why:** Kelly uses blue and green in the lows and red and green in the highs for colourfulness that feels organic, not a saturation boost. Jason Bowdach's film recipe tints shadows teal-blue and highlights warm, but keeps the deepest shadows and specular highlights near neutral so the tint doesn't wash them out.
**Apply:** Pin black and white points on each channel curve before tinting.
**Source:** Kelly, "Video Look" (2023), [link](https://blog.frame.io/2023/05/01/remove-video-look-using-davinci-resolve/) · verified; Bowdach, "Emulate the Look of Film" (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

### COL-PAL-08 · Tint the blacks on purpose, and know the reason
**Rule:** A colour in the blacks is a strong period or mood signal. Choose it deliberately and keep it consistent.
**Why:** On *La La Land*, Leonnet's main DI job was adding blue to the blacks to evoke the original Technicolor process, with a dailies LUT white point near D65 that let colours stand out. Jill Bogdanowicz's *Joker* LUT gave a subtle cyan tint in the shadows and held back strongly saturated colours. Kye Leslie notes the contemporary teal rotates toward navy as it gets darker.
**Apply:** Decide whether the tint should shift hue with depth, and put it in the look, not per shot.
**Source:** ASC, "La La Land: City of Stars", [link](https://theasc.com/article/la-la-land-city-of-stars/) · secondary; Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary; LGG, "Company3, tinting blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/company3-tinting-blacks-neutrals-contemporary-blue-look.16713/) · community

### COL-PAL-09 · Give a hero colour its own pass
**Rule:** When one colour carries meaning, grade it as a dedicated pass across the whole film.
**Why:** Red was Mulan's signature, so Leonnet set aside a full day for a red pass, keeping it bold and iconic without overwhelming. On *Fury Road*, Eric Whipp kept night scenes about 95% blue but held back roughly 5% of original colour, pushing blood or a green plant for story.
**Apply:** List the story colours, then scrub the whole timeline for each one alone.
**Source:** postPerspective on *Mulan*, [link](https://postperspective.com/live-action-mulan-enhancing-storytelling-with-color/) · secondary; Whipp, Lowepost, [link](https://lowepost.com/casestudies/mad-max-fury-road-r9/) · verified

### COL-PAL-10 · Separate a subject from its background with a small hue offset
**Rule:** When a subject and its surround share a hue, nudge one of them apart.
**Why:** On *Ex Machina*, Asa Shoul added blue to the neutral grey character so she separated from the backgrounds. On *The Master*, Walter Volpatto isolated a wall whose colour was too close to the subject's and shifted it slightly.
**Apply:** Move the background or prop, not the face, and by the least amount that separates them.
**Source:** FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; Volpatto, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified

### COL-PAL-11 · Organise colour by depth
**Rule:** Use temperature and saturation to separate foreground from background, building atmosphere and guiding the eye.
**Why:** Siggy Ferstl grades foreground and background differently, with Resolve's depth map now in his default node structure, such as cool green backgrounds behind warmer foreground skin. Leonnet cooled the low end of warm lamplit scenes in *Mulan* to give subtle depth.
**Apply:** Try a depth matte or cool-shadow split before reaching for a face key.
**Source:** Company 3 on Ferstl, [link](https://www.company3.com/siggy-ferstl-the-boys-final-season/) · secondary; postPerspective on *Mulan*, [link](https://postperspective.com/live-action-mulan-enhancing-storytelling-with-color/) · secondary

### COL-PAL-12 · Rotate hues late and gently; tame sensor greens
**Rule:** Use Hue vs Hue for palette shaping, and leave rotations until after balance and saturation.
**Why:** Chris Wright puts hue rotation last because it's the most delicate step, and prefers hue curves to Resolve's Color Slice rotation. Adeyemi Ibikunle builds the contemporary blue look by shifting primary blues toward cyan-green. RK Color warns sensor greens are often too vivid.
**Apply:** Check skin and neutrals after every rotation.
**Source:** LGG, "Look Development Advice", [link](https://www.liftgammagain.com/forum/index.php?threads/look-development-advice.19390/) · community; LGG, "Company3, tinting blacks", [link](https://www.liftgammagain.com/forum/index.php?threads/company3-tinting-blacks-neutrals-contemporary-blue-look.16713/) · community; RK Color, [link](https://www.rkcolor.com/blog/tools-for-look-building/) · community

### COL-PAL-13 · Pick the colour model for the move, and know the debate
**Rule:** Different models suit different jobs. Don't assume any "perceptual" space is truth.
**Why:** Chris Wright suggests HCL for perceptual hue control, HSL/HSV for legacy work and CMY for a film look. Peter Ganunis prefers OKLAB to CIELAB for palette distribution. Troy Sobotka disputes that LAB or OKLAB are reliable perceptual models. They disagree, so test on your footage and judge by eye.
**Apply:** If a hue move bends neighbouring colours, try the same move in another model.
**Source:** LGG, "Look Development Advice", [link](https://www.liftgammagain.com/forum/index.php?threads/look-development-advice.19390/) · community

### COL-PAL-14 · Check gamut edges before pushing saturated colours
**Rule:** Know where saturated reds, blues and LED sources sit relative to your working and delivery gamut.
**Why:** Charles Haine uses the CIE chromaticity plot so clipping is a choice, not a surprise, and flags reds and oranges as frequent QC failures. Cullen Kelly shows bright LEDs and saturated blues and magentas tearing outside ACES' gamut, which gamut compression fixes.
**Apply:** After a saturation move, check the CIE plot on the brightest coloured sources.
**Source:** Haine, "When to Use Color Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified; Kelly, "ACES 1.3" (2023), [link](https://blog.frame.io/2023/06/26/aces-1-3-color-gamut-compression/) · verified
**See also:** COL-PIP-08

## Tier 3 · Fundamentals experts still slip on

### COL-PAL-15 · Rebalance after every saturation boost
**Rule:** Saturation exposes casts. Recheck balance each time you add it.
**Why:** Kelly: small casts get exaggerated as saturation rises, so expect to cool the image or pull colours away from green afterwards.
**Apply:** Saturation node, then a quick look at neutrals, every time.
**Source:** Kelly, "Color Separation" (2024), [link](https://blog.frame.io/2024/10/21/how-a-pro-colorist-maximizes-color-separation/) · verified

### COL-PAL-16 · Don't run a strong colour-contrast scheme the length of a feature
**Rule:** Vary the intensity of warm-cool schemes across a long film.
**Why:** Marc Wielage finds orange-and-teal fine for new work but exhausting over a feature, and wrong for older films. Kelly warns that over-pushed separation reads as unnatural.
**Apply:** Watch two reels back-to-back. If the scheme feels the same throughout, ease it in some scenes.
**Source:** Frame.io, "Who Crafts the Look of Remastered Films?" (Wielage) (2021), [link](https://blog.frame.io/2021/12/06/remastering-film-color/) · secondary; Kelly, "Color Separation" (2024), [link](https://blog.frame.io/2024/10/21/how-a-pro-colorist-maximizes-color-separation/) · verified

### COL-PAL-17 · Keep whites white and blacks black unless you chose otherwise
**Rule:** Tints belong in the mids. Clean the ends unless the tinted end is the look.
**Why:** RK Color warns against letting whites and blacks drift to grey without reason. Bowdach keeps deep shadows and speculars near neutral so tints don't wash them out.
**Apply:** Check the top and bottom 2% on the RGB parade after any split-tone.
**Source:** RK Color, [link](https://www.rkcolor.com/blog/tools-for-look-building/) · community; Bowdach (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

## Self-check before you ship
- [ ] Does the vectorscope span more than one quadrant without looking garish?
- [ ] Can I name the two or three hue families in each scene?
- [ ] Is the warm-cool contrast motivated by the light in frame?
- [ ] Does saturation add density rather than glow?
- [ ] Do hero colours stay consistent across the whole film?
- [ ] Are saturated sources inside the delivery gamut?
- [ ] Does the palette progress across the story rather than staying flat?

## See also
- [look-development.md](look-development.md), [skin-tones.md](skin-tones.md), [film-emulation-and-texture.md](film-emulation-and-texture.md)
- Colour theory in painting: [../visual-art/README.md](../visual-art/README.md); production palette: [../cinematography/README.md](../cinematography/README.md)
