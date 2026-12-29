---
id: COL-FLM
title: Film emulation, grain and texture
skillset: colour-grading
summary: Negative and print emulation, grading under print LUTs, grain, halation, gate weave, softness and the texture of the finished image.
open_when: ["client wants a 'film look'", "choosing or grading under a print LUT", "adding grain, halation or weave", "digital looks plastic or too clean", "intercutting film and digital"]
related: [look-development.md, contrast-and-tonality.md, grade-structure-and-colour-management.md, matching-and-continuity.md]
---

# Film emulation, grain and texture
Film emulation is a model of a photochemical chain (negative, print, grain, halation, weave), not a filter. Great work builds the parts separately in a scene-referred pipeline, puts most of the effort into the colour and tone transform, and keeps texture felt rather than seen.

## Tier 1 · Master principles

### COL-FLM-01 · Treat the film look as components, and know which one does the work
**Rule:** Build and judge grain, halation, gate weave and the colour/tone transform separately. Spend most effort on the transform.
**Why:** Steve Yedlin names those four components and says the complex colour and tone transform carries most of the perceived character, including skin rendering and highlight rolloff. Cullen Kelly warns that grain on a low-contrast, digital-feeling image still reads as digital.
**Apply:** Turn grain, halation and weave off and ask whether it still feels like film. If not, fix the transform first.
**Source:** Yedlin, Display Prep Demo FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified; Kelly, "How a Pro Colorist Uses Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified

### COL-FLM-02 · Emulate the negative before the print
**Rule:** Don't feed camera log straight into a print emulation (PFE) LUT. Get the footage to behave like a negative scan first.
**Why:** Juan Melara: PFE LUTs expect log film scans in Rec.709. A plain colour space transform gets the format right but not the response, so skin goes monotone, greens go yellow-brown and reds go orange. Negative emulation before the PFE fixes this. Yedlin adds that matching a print system needs measurements from printed film, and that scanned negative needs as much transforming as digital.
**Apply:** Camera, then negative emulation, then the print stage. Judge skin and foliage first.
**Source:** Juan Melara, "Print Film Emulation in 2021", [link](https://juanmelara.com.au/blog/print-film-emulation-luts-for-download) · verified; Yedlin, Display Prep FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified

### COL-FLM-03 · Aim for film-like, not indistinguishable from film
**Rule:** Emulate the qualities the project needs, not a lab-perfect replica.
**Why:** On Lift Gamma Gain, Ryan McNeal says most clients prefer detail over perfect emulation. R Neil Haugen, with decades of photochemical work, notes that batch, lab and processing variation means no single authentic look exists for a stock. Marc Wielage argues lighting, lenses and art direction matter more than the format. Walter Volpatto aimed for *The Master* to feel like a 1960 film, not a modern film imitating one.
**Apply:** Write down the three film qualities you're after (for example, highlight rolloff, subtractive colour, fine grain) and emulate only those.
**Source:** LGG, "Best example of film emulation?", [link](https://www.liftgammagain.com/forum/index.php?threads/what-is-the-best-example-of-film-emulation.15452/) · community; Volpatto, *The Master*, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified

### COL-FLM-04 · Grade texture as part of the image, not as an afterthought
**Rule:** Shape sharpness, density, grain and patina as deliberately as colour.
**Why:** Peter Doyle doesn't consider grading to be just about changing colour. It shapes sharpness, density, texture and patina to give the image physicality. Jean-Clément Soret likes grain for authenticity and dislikes plastic images. Tom Poole has warned that digital tools tend to homogenise images.
**Apply:** Add a texture line to your colour bible for each scene or world.
**Source:** FilmLight, Peter Doyle, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified; FilmLight, Soret, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/jean_clement_soret.php) · verified; Televisual, Tom Poole, [link](https://www.televisual.com/news/the-art-of-the-grade-tom-poole/) · secondary

## Tier 2 · Advanced technique

### COL-FLM-05 · Under a print LUT, expect dark and dense, and grade with offset and pivot
**Rule:** Correct input first, then exposure with master offset, contrast with contrast/pivot, and white balance with the offset wheel.
**Why:** Melara notes footage under a PFE looks dark, contrasty and undersaturated, and that's normal. After a big offset-wheel move, use the shadow log wheel to remove the tint it puts in the shadows. Add saturation only after the input conversion is verified.
**Apply:** For exact colour matches (a product swatch), switch to an editable PFE PowerGrade instead of a locked LUT.
**Source:** Melara, "Print Film Emulation in 2021", [link](https://juanmelara.com.au/blog/print-film-emulation-luts-for-download) · verified

### COL-FLM-06 · Decide whether a film LUT is your display transform or a flavour
**Rule:** Run a print LUT as the display transform at full strength and grade under it, or use it as a flavour at low opacity. Don't mix the two.
**Why:** Volpatto uses film LUTs at full opacity, fed Cineon log with Rec.709 primaries. Simona Cristea blends LUTs at roughly 5-10% to add depth and reduce the digital feel. Jason Bowdach notes most LUTs only offer opacity, so half strength is the only real compromise. The right use depends on whether the LUT is the look or one ingredient.
**Apply:** Full strength: feed the input the LUT expects. Low opacity: recheck contrast and skin, since partial LUTs shift both.
**Source:** Jonny Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary; Cristea, Lowepost, [link](https://lowepost.com/casestudies/cristiano-ronaldo-legacy-r41/) · verified; Bowdach, "Emulate the Look of Film" (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

### COL-FLM-07 · Add grain globally, before the look, and soften the image under it
**Rule:** Put grain at timeline level ahead of the creative look, with a slight linear-light blur before it.
**Why:** Kelly reasons that real grain is the sharpest thing in the frame, so the image under it should be a touch softer. He grades clips with the film look and grain already in place because grain changes how exposure and texture read. Volpatto also puts grain before the main look in his timeline node, adding more per shot only where needed.
**Apply:** Build the look and grain on day one, not in the last session.
**Source:** Kelly, "Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified; Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-FLM-08 · Grain should be felt, not seen
**Rule:** Dial grain until it sits just below conscious notice.
**Why:** Kelly sets it at full opacity to judge character, then drops to around 30%, or until it's felt more than seen. Bowdach: if grain looks like it's sitting on top of the image, it's too strong. Grain presets are starting points, not accurate stock models.
**Apply:** Judge grain at 100% on the reference display at viewing distance, never zoomed in.
**Source:** Kelly, "Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified; Bowdach (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

### COL-FLM-09 · Make grain per-channel and responsive to image content
**Rule:** Use grain that varies by colour channel and responds to density, not one flat monochrome layer.
**Why:** Jill Bogdanowicz controlled grain separately in red, green and blue on *Joker: Folie à Deux* so it isn't one flat layer, and adjusted size and amount per shot. Yedlin says the hard part of grain modelling is how amplitude interacts with dark, bright and coloured areas. Kelly warns that per-shot tailoring causes jumps, so vary per shot only to keep the perceived texture even.
**Apply:** Check grain in a dark shadow, a bright sky and a saturated colour. It should behave differently in each.
**Source:** Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary; Yedlin, "On Film Grain Emulation", [link](https://yedlin.net/NerdyFilmTechStuff/OnFilmGrainEmulation.html) · verified; Kelly, "Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified

### COL-FLM-10 · Judge grain by the result, not by "real scan" labels
**Rule:** Choose grain tools on how they look in motion, not on whether they use scanned plates.
**Why:** Yedlin argues that added grain is always an algorithm, so "authentic scan versus digital" is a false split. A finite set of scans eventually loops, and a good random model can do better.
**Apply:** Watch long static shots for repeating grain patterns.
**Source:** Yedlin, "On Film Grain Emulation", [link](https://yedlin.net/NerdyFilmTechStuff/OnFilmGrainEmulation.html) · verified

### COL-FLM-11 · Build halation in linear light, scaled to intensity and dark surround
**Rule:** Halation should flare most around bright sources against darkness and fade on bright backgrounds. A fixed threshold won't do that.
**Why:** On Lift Gamma Gain, Matthias Tomasi notes halo brightness and width both scale with intensity. He works in scene-linear: isolate only the brightest areas, tint orange, blur (radius sets the maximum width), add back. Benoit Cote says scene-referred working is essential so one setting holds across shots. Yedlin: halation is spatial, so a LUT can't hold it.
**Apply:** Test on a practical lamp in a dark room and on a window in a bright room. The halo should differ.
**Source:** LGG, "Halation and Gate Weave", [link](https://www.liftgammagain.com/forum/index.php?threads/halation-and-gate-weave.13056/) · community; Yedlin, Display Prep FAQ, [link](https://yedlin.net/NerdyFilmTechStuff/DispPrepDemoFAQ/index.html) · verified

### COL-FLM-12 · Keep gate weave to a fraction of a pixel, and use it only where it earns its place
**Rule:** Weave should be barely perceptible, and is often best left out.
**Why:** In the same thread, Volpatto suggests a shift of roughly a quarter to half a pixel. Wielage thinks weave is mainly worth adding when matching archival footage, where weave, jitter and grain must match, and calls halation a flaw rather than a quality.
**Apply:** Add weave only if you'd notice its absence when intercutting with real film.
**Source:** LGG, "Halation and Gate Weave", [link](https://www.liftgammagain.com/forum/index.php?threads/halation-and-gate-weave.13056/) · community

### COL-FLM-13 · Roughen digital capture toward film's perceived resolution, and know the counter-view
**Rule:** Clinical digital often needs controlled softness, diffusion, halation and grain to read as film.
**Why:** McNeal says digital usually needs roughening to match film's perceived resolution. Bowdach adds a light blur for smaller gauges. Keidrych Wasley disagrees that film resolves less, citing IMAX, and says grain can raise perceived detail. Use softness for 16mm and 35mm feels, not for large-format looks.
**Apply:** Match softness to the gauge you're implying, and keep eyes and the focal plane crisp.
**Source:** LGG, "Best example of film emulation?", [link](https://www.liftgammagain.com/forum/index.php?threads/what-is-the-best-example-of-film-emulation.15452/) · community; Bowdach (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified

### COL-FLM-14 · Use period stocks as inspiration, not a straitjacket
**Rule:** Borrow what a stock or process does for the story, and drop what fights it.
**Why:** For *The Irishman*, Yvan Lucas and a colour scientist built LUTs from Ektachrome, Kodachrome and bleach processes. Bogdanowicz modelled *Joker* on late-70s and early-80s negative and print stocks. Siggy Ferstl tested period stock emulation for *Totally Killer* and dropped its harsh contrast in favour of period colour values. Melara uses print emulation on most of his work, as a creative choice.
**Apply:** Test the period stock, then keep its colour and drop its contrast, or the reverse, as the story needs.
**Source:** FilmLight, Yvan Lucas, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/yvan_lucas.php) · verified; Company 3 on Bogdanowicz, [link](https://www.company3.com/bogdanowicz-colors-joker2/) · secondary; Creative COW on Ferstl, [link](https://creativecow.net/company-3s-siggy-ferstl-discusses-grading-prime-videos-totally-killer-with-davinci-resolve-studio/) · secondary; Melara (2021), [link](https://juanmelara.com.au/blog/print-film-emulation-luts-for-download) · verified

### COL-FLM-15 · Finish by dirtying the image slightly
**Rule:** Take the clinical edge off clean digital: tame harsh whites, add light vignetting and fine texture.
**Why:** Paul Ensby's finishing steps include dirtying up the image, reducing harsh whites at the top and light vignetting. Cristea adds light grain to clean digital. On *Straight Outta Compton*, Mitch Paulson pushed underexposed digital files until they produced a grain-like noise.
**Apply:** A/B the finished shot with and without this pass. It should feel more photographic, not more processed.
**Source:** FilmLight, Ensby, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/paul_ensby.php) · verified; Cristea, Lowepost, [link](https://lowepost.com/casestudies/cristiano-ronaldo-legacy-r41/) · verified; Frame.io, Mitch Paulson (2019), [link](https://blog.frame.io/2019/03/04/mitch-paulson-efilm/) · verified

### COL-FLM-16 · When it was shot on film, protect what the stock gave you
**Rule:** On film originals, grade toward the negative's own character and the lab's reference, not toward a digital idea.
**Why:** On *La La Land*, Linus Sandgren and the dailies colourist worked with what the negative provided rather than heavy manipulation. Marcell Rév's cross-processed Ektachrome came in green and needed very precise corrections from Tom Poole. Steven Bodner used no LUTs on *True Detective*'s 35mm for maximum flexibility. Volpatto let a lab timer's 65mm answer prints guide *The Master*.
**Apply:** Get a reference print or approved scan and grade the DI toward it.
**Source:** ASC, *La La Land*, [link](https://theasc.com/article/la-la-land-city-of-stars/) · secondary; Kodak on *Euphoria*, [link](https://www.kodak.com/en/motion/blog-post/euphoria/) · secondary; Bodner, Lowepost, [link](https://lowepost.com/casestudies/true-detective-r21/) · verified; Volpatto, Lowepost, [link](https://lowepost.com/casestudies/the-master-r13/) · verified

## Tier 3 · Fundamentals experts still slip on

### COL-FLM-17 · Re-check the grade after adding grain
**Rule:** Grain shifts colour, contrast and sharpness. Re-grade with it on.
**Why:** Bowdach warns grain changes the image underneath, and Kelly grades clips with grain already in place.
**Apply:** Never add grain in the last hour before delivery.
**Source:** Bowdach (2019), [link](https://blog.frame.io/2019/10/21/emulating-film-look/) · verified; Kelly, "Film Grain" (2023), [link](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/) · verified

### COL-FLM-18 · A film-out or emulation that differs from the approved master is an error
**Rule:** Don't call a pipeline shift an "enhancement." Verify every film-out or emulated deliverable against the approved master.
**Why:** Yedlin argues that a film print looking more vibrant than the approved digital master is a lookup-table error, not a property of film. Any format-specific look should be deliberate.
**Apply:** Screen the film-out against the DCP and fix the LUT, not the grade.
**Source:** Yedlin, "Errors Versus Enhancements", [link](https://yedlin.net/NerdyFilmTechStuff/ErrorsVsEnhancementsInColorReproduction.html) · verified

## Self-check before you ship
- [ ] With grain, halation and weave off, does the transform alone feel right?
- [ ] Is the print LUT fed the input it expects (negative emulation or correct log)?
- [ ] Is each film LUT either a full-strength display transform or a deliberate low-opacity flavour?
- [ ] Is grain applied globally, felt not seen, and consistent across cuts?
- [ ] Does halation scale with intensity and surround?
- [ ] Is weave absent unless intercutting with real film?
- [ ] Was the grade rechecked with all texture on?

## See also
- [look-development.md](look-development.md), [contrast-and-tonality.md](contrast-and-tonality.md), [matching-and-continuity.md](matching-and-continuity.md)
- Capture and lenses: [../cinematography/README.md](../cinematography/README.md)
