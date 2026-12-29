---
id: COL-DEL
title: HDR, SDR and delivery
skillset: colour-grading
summary: Grading HDR and SDR masters, using extra range with restraint, deriving versions, metadata, QC and remasters.
open_when: ["delivering HDR (PQ, HLG, Dolby Vision) and SDR", "multiple masters: cinema, streaming, web", "an HDR grade feels garish", "QC or tagging problems", "remastering an older title"]
related: [grade-structure-and-colour-management.md, phones-and-social.md, contrast-and-tonality.md, skin-tones.md]
---

# HDR, SDR and delivery
Delivery is where intent leaks away. Great colourists grade one master in the widest space, derive the rest, treat HDR range as an option rather than an obligation, get the metadata right, and finish with a QC pass by eye and scope.

## Tier 1 · Master principles

### COL-DEL-01 · Grade the widest master first and derive SDR in parallel
**Rule:** Grade HDR (or the widest range you're delivering) as the hero, and derive SDR from it instead of stretching an SDR grade up.
**Why:** Dado Valentic: grade in HDR and create the SDR master in parallel, because stretching SDR to HDR gives poor results. Ian Vertovec finishes HDR first, then derives SDR. Cullen Kelly found a look built in HDR looked more vibrant after conversion to SDR, and one HDR grade can feed phones to theatres. Colorfront advises one reference master with every deliverable derived from it.
**Apply:** Keep the SDR down-conversion live on a second monitor while you grade HDR.
**Source:** TV Technology, "Moving Up a Grade" (Valentic), [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary; Jonny Elwyn (Vertovec talk), [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/how-to-become-a-better-colorist-2/) · secondary; Kelly, "Why You Should Care About HDR" (2020), [link](https://blog.frame.io/2020/10/12/5-reasons-to-care-about-hdr/) · verified; Bruno Munger (Colorfront), Frame.io (2021), [link](https://blog.frame.io/2021/03/08/hdr-whitepaper-preserving-creative-intent/) · secondary

### COL-DEL-02 · Extra range is an option, not an obligation
**Rule:** Use only as much peak brightness and colour volume as the film needs.
**Why:** Marc Wielage compares it to audio mixing: a display's full capability doesn't mean every shot should use it. Jill Bogdanowicz has said an HDR grade can be held to around 200 nits if that's the film's look. Valentic doesn't want viewers' eyes to "fall out" from brightness. Asa Shoul: extra highlight detail through a window doesn't mean it should be brighter. Steve Yedlin argues tonality is artful, not clinical, and options are not requirements.
**Apply:** Set a project peak and a highlight ceiling for skin and diffuse whites, and break them only for story beats.
**Source:** Frame.io, "Who Crafts the Look of Remastered Films?" (Wielage) (2021), [link](https://blog.frame.io/2021/12/06/remastering-film-color/) · secondary; British Cinematographer, Bogdanowicz, [link](https://britishcinematographer.co.uk/jill-bogdanowicz-senior-colourist-company-3/) · secondary; FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified; Yedlin, "Debunking HDR" (section headings), [link](https://yedlin.net/DebunkingHDR/index.html) · verified

### COL-DEL-03 · Spend HDR highlights on story beats and real speculars
**Rule:** Save the brightest values for moments and materials that earn them: a star, gold, glints, magic.
**Why:** Jason Druss points to a tiny, very bright star in *Dune* that hit harder than the same moment in IMAX, and to HDR gold that glitters "like gold is supposed to." Peter Doyle saw HDR remasters of *Harry Potter* as a chance for the magic moments while keeping the filmic look.
**Apply:** List the five or so moments per reel that get peak brightness, and keep everything else in a calmer range.
**Source:** Jason Druss, "HDR Isn't About Tech" (2021), [link](https://blog.frame.io/2021/11/22/hdr-creative-storytelling-benefits/) · verified; Televisual, "The art of the grade: Peter Doyle", [link](https://www.televisual.com/news/the-art-of-the-grade/) · secondary

### COL-DEL-04 · Every deliverable must match the approved master; differences are errors
**Rule:** Each version should reproduce the approved creative decisions, and any format-specific change should be deliberate and logged.
**Why:** Yedlin argues that when a version looks different from the approved master, the pipeline is at fault; it is not an enhancement. Kelly: each gamut and gamma target needs its own master, and one file sent to two outlets renders badly on at least one. Volpatto keeps spec adaptations such as HDR in group nodes so the creative grade stays shared.
**Apply:** Compare every deliverable side by side with the hero master before sign-off.
**Source:** Yedlin, "Errors Versus Enhancements", [link](https://yedlin.net/NerdyFilmTechStuff/ErrorsVsEnhancementsInColorReproduction.html) · verified; Kelly, "Grading for Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified; Jonny Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-DEL-05 · Bring HDR into prep and editorial, not just the finish
**Rule:** Make sure HDR is monitored where creative decisions are made, so the finish doesn't bring surprises.
**Why:** Julian Nelson lists treating HDR as something that "arrives later" and reviewing only in SDR as common mistakes, and recommends HDR monitors in editorial rooms. At the SMPTE panel, colourists noted many DPs still don't light or shoot for HDR, often for lack of HDR monitoring.
**Apply:** Offer production a scene-referred show LUT with labelled SDR and HDR outputs from day one.
**Source:** Julian Nelson, "The Evolution of HDR", postPerspective, [link](https://postperspective.com/the-evolution-of-hdr-from-start-to-finish/) · verified; postPerspective, SMPTE panel, [link](https://postperspective.com/lessons-from-smptes-ask-the-colorist-panel/) · secondary

## Tier 2 · Advanced technique

### COL-DEL-06 · Keep per-scene HDR mapping and global mapping in separate layers
**Rule:** Put HDR-specific trims where they can't pollute the creative grade.
**Why:** Volpatto puts per-scene HDR mapping in the post-group and global HDR mapping in the timeline, leaving the clip-level creative grade shared across versions.
**Apply:** If you make a trim on a clip node "just for HDR," move it.
**Source:** Elwyn on Volpatto, [link](https://jonnyelwyn.co.uk/film-and-video-editing/cool-videos-films-projects-creative-work/feature-film-colour-grading-with-colorist-walter-volpatto/) · secondary

### COL-DEL-07 · In HDR, re-balance faces against brighter surrounds
**Rule:** Expect to window leads in HDR, where bright backgrounds pull the eye harder than in SDR.
**Why:** Shoul finds HDR needs a careful, time-consuming approach, with windowing often needed to keep the lead actor balanced against newly bright surroundings.
**Apply:** In every bright exterior, check that the face is still the first thing you see in HDR.
**Source:** FilmLight, Shoul, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/asa_shoul.php) · verified

### COL-DEL-08 · Rein in saturation and skin when grading HDR directly
**Rule:** HDR's colour volume makes garish easy. Pull saturation and skin back toward the intended emotion.
**Why:** On *Marco Polo*, the first HDR-graded TV show, Valentic found grading HDR directly produced images too bright and too saturated, a "carnival" that ignored the period mood. He warns oversaturated skin looks unnatural. On *Superman*, Sonnenfeld kept saturated reds and blues holding up without artefacts or a harsh, video-like feel.
**Apply:** Compare HDR skin with the SDR derivative. If HDR skin looks hotter, it is.
**Source:** Mixing Light, Colorist Podcast EP 022 (Valentic), [link](https://mixinglight.com/color-grading-tutorials/colorist-podcast-ep-022-dado-valentic/) · secondary; TV Technology (Valentic), [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary; People of Post on Sonnenfeld, [link](https://peopleofpost.com/image-craft/color-grading/stefan-sonnenfelds-grade-superman/) · secondary

### COL-DEL-09 · Keep a consumer TV beside the reference
**Rule:** Check HDR and SDR on a good consumer set as well as the mastering monitor.
**Why:** Valentic uses a Panasonic OLED TV as a consumer reference alongside his Sony OLED studio monitor. Nelson notes even budget TVs show SDR above 200 nits while SDR is often still mastered at 100, so home SDR is brighter than your master.
**Apply:** Decide calls on the reference. Use the consumer set to catch what viewers will see.
**Source:** FlatpanelsHD, "How Hollywood movies are color graded for HDR & SDR", [link](https://flatpanelshd.com/news.php?id=1550810819&subaction=showfull) · secondary; Nelson, postPerspective, [link](https://postperspective.com/the-evolution-of-hdr-from-start-to-finish/) · verified

### COL-DEL-10 · Inspect metadata and tags before delivery
**Rule:** Check every file's gamut, transfer and mastering metadata, and remove wrong tags.
**Why:** Kelly warns that a Rec.2020 flag on a Rec.709 master, or missing tags, cause desaturated or shifted playback. YouTube requires PQ or HLG, Rec.2020 primaries and matrix, and SMPTE ST 2086 plus MaxCLL/MaxFALL for PQ. It assumes BVM-X300 values if they're missing, and P3-mastered material tagged as 2020 oversaturates.
**Apply:** Run a metadata inspector on the final file, not just the render settings.
**Source:** Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified; YouTube Help, "Upload HDR videos", [link](https://support.google.com/youtube/answer/7126552) · verified

### COL-DEL-11 · For YouTube HDR, supply your own SDR conversion LUT
**Rule:** Don't rely only on the platform's automatic HDR-to-SDR conversion for difficult material.
**Why:** YouTube converts HDR to SDR automatically, which can be imperfect. It accepts a .cube LUT built on a Rec.709/2.4 display from a Rec.2020 PQ-to-709 conversion plus your look. The LUT has no spatial or per-shot control, so windows and keys won't carry over.
**Apply:** Keep the SDR LUT global and gentle, and denoise PQ shadows before upload, as YouTube may strip some noise anyway.
**Source:** YouTube Help, "Upload HDR videos", [link](https://support.google.com/youtube/answer/7126552) · verified
**See also:** COL-SOC-11

### COL-DEL-12 · Finish with a scope QC pass for reds, gamut and legal levels
**Rule:** After grading by eye, do a few dedicated QC passes on scopes.
**Why:** Charles Haine flags saturated reds and oranges as a frequent QC failure, says broadcast-safe filters aren't perfect, recommends the CIE plot so gamut clipping is deliberate, and notes scopes won't catch moiré.
**Apply:** One pass for levels, one for gamut and saturation, one by eye for moiré and artefacts.
**Source:** Haine, "When to Use Color Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

### COL-DEL-13 · Budget time and structure for many versions
**Rule:** Plan HDR and multi-format work as extra schedule, and build one timeline that versions cleanly.
**Why:** Valentic asks producers for more time in HDR because it needs more precision. Doyle's deliveries routinely include IMAX, 2D, 3D and HDR, so he keeps one timeline that reversions across resolutions, aspect ratios and colour spaces. Mitch Paulson describes Deakins films graded in 2D, 3D, HDR and home video versions.
**Apply:** Quote HDR trims and each extra version as separate line items.
**Source:** TV Technology (Valentic), [link](https://www.tvtechnology.com/opinions/moving-up-a-grade) · secondary; FilmLight, Doyle, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/peter_doyle.php) · verified; Frame.io, Paulson (2019), [link](https://blog.frame.io/2019/03/04/mitch-paulson-efilm/) · verified

### COL-DEL-14 · On remasters, reproduce intent rather than modernise
**Rule:** Start from the last approved version, recover detail, and do no harm.
**Why:** Wielage starts from a previously approved remaster when one exists, compares it with new negative scans, and aims to reproduce the original colour, brightness and contrast with added shadow and highlight detail. "The intent is never to make an old film look like a modern film." Doyle remastered the *Harry Potter* series and Burton's *Batman* films in 4K HDR while keeping the filmic look.
**Apply:** When unsure, do less. Get the filmmaker's current wishes in writing when they differ from the original.
**Source:** Frame.io, remastering article (Wielage) (2021), [link](https://blog.frame.io/2021/12/06/remastering-film-color/) · secondary; Televisual, Doyle, [link](https://www.televisual.com/news/the-art-of-the-grade/) · secondary

## Tier 3 · Fundamentals experts still slip on

### COL-DEL-15 · Don't trust automatic conversions and legaliser filters blindly
**Rule:** Check every automatic tone-map, platform conversion and broadcast-safe filter by eye.
**Why:** Haine says broadcast-safe filters aren't perfect. YouTube says its automatic SDR conversion may fail on difficult clips. Yedlin's HDR essay criticises enforced automated conversions that drift from intent.
**Apply:** Watch the converted version in full at least once.
**Source:** Haine (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified; YouTube Help, [link](https://support.google.com/youtube/answer/7126552) · verified; Yedlin, "Debunking HDR", [link](https://yedlin.net/DebunkingHDR/index.html) · verified

### COL-DEL-16 · Control and calibrate the room
**Rule:** Grade on a calibrated display in a controlled room, and recalibrate regularly.
**Why:** Kelly: keep ambient light dimmer than the display and matched to its white point, because displays drift with age. Siggy Ferstl credits a vigilant support crew who keep displays calibrated and hardware reliable.
**Apply:** Put recalibration dates on the suite calendar.
**Source:** Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified; postPerspective, "Meet the Artist: Siggy Ferstl", [link](https://postperspective.com/meet-artist-company-3s-siggy-ferstl/) · verified

## Self-check before you ship
- [ ] Is there one hero master, with every other version derived from it?
- [ ] Is HDR peak brightness reserved for chosen moments, with skin and whites capped?
- [ ] Are faces still dominant in bright HDR exteriors?
- [ ] Do HDR-only trims live in group or timeline layers, not clip nodes?
- [ ] Were tags and mastering metadata inspected on the final files?
- [ ] Did a scope QC pass check reds, gamut and legal levels?
- [ ] Was every automatic conversion watched in full?

## See also
- [grade-structure-and-colour-management.md](grade-structure-and-colour-management.md), [phones-and-social.md](phones-and-social.md), [skin-tones.md](skin-tones.md)
