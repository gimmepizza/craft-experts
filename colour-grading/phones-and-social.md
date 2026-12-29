---
id: COL-SOC
title: Grading for phones, web and social feeds
skillset: colour-grading
summary: Gamma and tagging for web, player and OS colour quirks, surviving compression, reviewing on phones and tablets, and grading short ads that must land instantly.
open_when: ["delivering to YouTube, Vimeo, Instagram or TikTok", "client says it looks washed out on their Mac or phone", "banding or blocking after upload", "approvals happen on iPads and phones"]
related: [hdr-sdr-and-delivery.md, collaboration-and-review.md, contrast-and-tonality.md, ../short-form-video/README.md]
---

# Grading for phones, web and social feeds
Most viewing now happens on phones, laptops and web players the colourist can't control. Great work grades to a standard in a controlled room, makes deliberate web versions, designs gradients and darks for the codec, and checks on the devices the client actually uses. (Platform formats and pacing: [../short-form-video/README.md](../short-form-video/README.md).)

## Tier 1 · Master principles

### COL-SOC-01 · Grade to a standard in a controlled room, and don't chase every player
**Rule:** Make it right on a calibrated reference, deliver to spec, and accept that the viewer's chain varies.
**Why:** On Lift Gamma Gain, Rajneesh Kassin describes a major studio that tested many settings across many devices, found real-world displays too unpredictable, and kept Rec.709/2.4 for its master. Clark Bierbaum: make it right on a calibrated monitor, then release it. Charles Haine advises against chasing every home setup. Cullen Kelly frames the goal as the most faithful result for the most viewers.
**Apply:** Fix the master first. Handle device differences with versions and viewing instructions, not by regrading for one laptop.
**Source:** LGG, "Export looks different depending on Player", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community; Haine, "Remote Color Grading" (2020), [link](https://blog.frame.io/2020/04/13/client-collaboration-in-a-remote-color-grading-workflow/) · verified; Kelly, "Grading for Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified

### COL-SOC-02 · Make the web gamma choice deliberately, because experts disagree
**Rule:** Decide between a 2.4 master, a 2.2 web version, or a Rec.709-A version with a slight lift, and tell the client which you chose.
**Why:** Kelly delivers Gamma 2.2 for web and mobile and 2.4 for broadcast and streaming, since 2.2 is closer to sRGB on phones and laptops. On LGG, Cary Knoop and Sami Sanpakkila stay at 2.4, and Ben Starkey notes YouTube's own spec says Rec.709/2.4. Ryan McNeal grades at 2.4, outputs Rec.709-A and adds about 0.2 of gamma lift for web-only files, and says managed platforms such as Netflix need a different approach. Choose 2.4 when playback is TV-like or managed, and 2.2 or 709-A when it's mainly browsers and laptops.
**Apply:** Make the web version from the same grade with an output change, never a separate grade.
**Source:** Kelly, "A New Approach to Grading Color in Resolve" (2024), [link](https://blog.frame.io/2024/04/01/new-resolve-template-node-graphs-color-grading/) · verified; Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified; LGG, "Youtube in calibrated TV for 2.4", [link](https://www.liftgammagain.com/forum/index.php?threads/youtube-in-calibrated-tv-for-2-4.19105/) · community

### COL-SOC-03 · Don't default to dark and moody for small screens
**Rule:** Grade low-key work with the small, bright, reflective screen in mind.
**Why:** Dave Hussey has warned that with so much viewed on sites like YouTube, you can't always lean moody on the small screen. Kelly notes small, conservative adjustments translate across screens more reliably than bold ones.
**Apply:** Watch dark scenes on a phone at mid brightness in a lit room. If faces vanish, lift the mids rather than the blacks.
**Source:** shots, "Creative Fervor" (Hussey), [link](https://shots.net/news/view/creative-fervor) · secondary; Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified

### COL-SOC-04 · Design gradients and darks for the codec
**Rule:** Large, smooth gradients, especially dark blue-greys and single-channel colour ramps, are what web codecs break first.
**Why:** On LGG, Patrick Faith says large, subtle gradients block easily and that a test VP9 encode reveals problems before upload. McNeal reports dark blue-grey gradients band heavily, and gradients relying on one channel (a mostly red image) suffer. Some cross-channel variation and a light grain or noise can help, but test it, because platforms have begun denoising.
**Apply:** Encode a test at the platform's codec and bitrate and check skies, smoke and dark walls on a phone.
**Source:** LGG, "Youtube compression has destroyed my video", [link](https://www.liftgammagain.com/forum/index.php?threads/help-youtube-compression-has-destroyed-my-video.16604/) · community

### COL-SOC-05 · In short ads and social spots, the grade must land instantly
**Rule:** Short formats need immediate impact, but built from the whole picture, not filter effects.
**Why:** Hussey: commercials must make an impact instantly because the format is short, while music videos let you push further. Jean-Clément Soret finds commercials demand quicker, more immediate decisions. Simona Cristea grades the overall picture instead of stacking heavy effects, so the result doesn't look like a social-media filter.
**Apply:** Judge the first two seconds alone. If the look only works once you've settled in, it's too slow for a feed.
**Source:** LBB Online, "33 Years… with Dave Hussey", [link](https://lbbonline.com/news/33-years-of-colour-grading-smash-hit-music-videos-with-dave-hussey) · secondary; FilmLight, Soret, [link](https://www.filmlight.ltd.uk/customers/meet-the-colourist/jean_clement_soret.php) · verified; Cristea, Lowepost, [link](https://lowepost.com/casestudies/cristiano-ronaldo-legacy-r41/) · verified

## Tier 2 · Advanced technique

### COL-SOC-06 · Review on the client's device, with auto-brightness off, in its native app
**Rule:** Check the grade on the tablet or phone your client will approve on, set up predictably.
**Why:** Haine checks on an iPad Pro after the broadcast monitor, turns auto-brightness off, and reviews in the native app the client uses because browsers can add casts. Kassin lends clients a semi-calibrated iPad Pro set to Rec.709/BT.1886 and finds Frame.io on iOS matches his deliveries closely. The SMPTE panel noted iPads have become standard for remote reviews.
**Apply:** Send clients a setup note with brightness, true-tone and app settings alongside the review link.
**Source:** Haine (2020), [link](https://blog.frame.io/2020/04/13/client-collaboration-in-a-remote-color-grading-workflow/) · verified; LGG, "Export looks different…", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community; postPerspective, SMPTE panel, [link](https://postperspective.com/lessons-from-smptes-ask-the-colorist-panel/) · secondary

### COL-SOC-07 · Know the Mac gamma trap and tag SDR files 1-1-1
**Rule:** Deliver Rec.709 SDR tagged 1-1-1, and don't bake gamma boosts into finals to please one Mac.
**Why:** Jason Sedmak: only 1-1-1 tags are Rec.709-compliant. ColorSync can strip contrast and saturation from them (the "QuickTime gamma bug"). Delivering 1-2-1 for Macs breaks elsewhere. Clients on newer Macs can switch to an "HDTV Video (BT.709-BT.1886)" reference mode. Jamie LeJeune notes macOS and iOS handle the same file differently, and VLC isn't colour-managed on Macs.
**Apply:** For Mac-only approvals, a boosted review file is fine if it's labelled. Never ship it as the master.
**Source:** LGG, "Export looks different depending on Player", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community

### COL-SOC-08 · Verify the export by re-importing it
**Rule:** Re-import the rendered file into the grading app with correct settings, and inspect its tags.
**Why:** Firat Konuslu re-imports exports to check them under known conditions. Kelly runs a metadata inspector to remove wrong tags and confirm correct ones, since missing tags can cause desaturated playback.
**Apply:** Compare the re-imported file against the timeline with a wipe before sending.
**Source:** LGG, "Export looks different…", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community; Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified

### COL-SOC-09 · Upload a high-quality mezzanine file, not a pre-compressed one
**Rule:** Give platforms a 10-bit intermediate to re-encode, rather than your own compressed file.
**Why:** Perry Paolantonio: platforms recompress everything, so don't pre-compress, and ProRes LT is a good, light 10-bit upload. McNeal recommends ProRes 422 and uploading at 4K or higher, reporting that a 4K upload's HD stream looks better than an HD upload's. Becky Lac disagreed, preferring HD uploads. These are anecdotal, so test on your footage.
**Apply:** A/B a 4K and an HD upload of one difficult shot, viewed at HD on a phone.
**Source:** LGG, "Youtube compression…", [link](https://www.liftgammagain.com/forum/index.php?threads/help-youtube-compression-has-destroyed-my-video.16604/) · community

### COL-SOC-10 · Pull back out-of-gamut colours before upload
**Rule:** Tame extreme saturated colours, especially reds, before web delivery.
**Why:** Richard Dean found that pulling oversaturated dominant colours back in a colour warper cleaned up his Vimeo uploads. Haine flags saturated reds and oranges as frequent QC problems.
**Apply:** Check the vectorscope edge and the CIE plot on any shot with signage, LEDs or red wardrobe.
**Source:** LGG, "Youtube compression…", [link](https://www.liftgammagain.com/forum/index.php?threads/help-youtube-compression-has-destroyed-my-video.16604/) · community; Haine, "Scopes" (2023), [link](https://blog.frame.io/2023/09/18/when-to-use-color-scopes-and-when-not-to/) · verified

### COL-SOC-11 · Denoise before the platform does it for you
**Rule:** Control noise yourself before upload rather than leaving it to platform processing.
**Why:** YouTube says PQ footage can show shadow noise, which its processing may partly remove, and that denoising before upload gives you control. McNeal reports YouTube has started denoising noisy content, which can undo deliberate grain.
**Apply:** If grain is part of the look, test how much survives the platform and adjust size and strength.
**Source:** YouTube Help, "Upload HDR videos", [link](https://support.google.com/youtube/answer/7126552) · verified; LGG, "Youtube compression…", [link](https://www.liftgammagain.com/forum/index.php?threads/help-youtube-compression-has-destroyed-my-video.16604/) · community

### COL-SOC-12 · Expect players and phones to assume bright rooms
**Rule:** Grade for where the piece will actually be watched, knowing many players adjust for assumed bright viewing.
**Why:** Konuslu notes players often adapt images to assumed bright conditions by design. Sedmak grades in a dim room for a 2.4 display or an office-bright room for 2.2. McNeal argues 2.4 suits dim viewing, and his web lift matches contrast for brighter rooms.
**Apply:** Match your room to the target gamma for the version you're judging.
**Source:** LGG, "Export looks different…", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community; LGG, "Youtube in calibrated TV for 2.4", [link](https://www.liftgammagain.com/forum/index.php?threads/youtube-in-calibrated-tv-for-2-4.19105/) · community

### COL-SOC-13 · Give clients viewing instructions for approvals
**Rule:** Tell reviewers how to set up their screen, or lend them one.
**Why:** Kelly cites the *Boogie Nights* DVD note asking viewers to calibrate their TV. Sedmak points Mac clients to a reference display mode. Kassin's studio lends calibrated iPads. Rory Gordon once travelled to a client's home to calibrate their review device.
**Apply:** Add a three-line viewing note to every review email.
**Source:** Kelly, "Mixed Delivery" (2019), [link](https://blog.frame.io/2019/10/14/grading-mixed-delivery/) · verified; LGG, "Export looks different…", [link](https://www.liftgammagain.com/forum/index.php?threads/export-looks-different-depending-on-player.19621/) · community; postPerspective, SMPTE panel, [link](https://postperspective.com/lessons-from-smptes-ask-the-colorist-panel/) · secondary

## Tier 3 · Fundamentals experts still slip on

### COL-SOC-14 · Don't judge an upload in its first minutes
**Rule:** Wait for the platform to finish processing before judging quality.
**Why:** Paolantonio notes early playback can look worse than the final result. Kassin says 4K processing can take hours.
**Apply:** Check the higher-resolution renditions only once they're all available.
**Source:** LGG, "Youtube compression…", [link](https://www.liftgammagain.com/forum/index.php?threads/help-youtube-compression-has-destroyed-my-video.16604/) · community

### COL-SOC-15 · When "it looked different at home," investigate with curiosity
**Rule:** Treat device complaints as a chain problem to diagnose, not an attack on the grade.
**Why:** Kelly's advice for "this doesn't look like I remember": check display and environment, check for accidental grade or render changes, fix mistakes openly, and reassure with side-by-sides.
**Apply:** Ask what device, app and brightness they watched on before touching the grade.
**Source:** Kelly, "8 Strategies for Client Notes" (2021), [link](https://blog.frame.io/2021/11/15/color-grading-strategies-for-client-notes/) · verified
**See also:** COL-CLB-17

### COL-SOC-16 · Managed platforms and raw web players need different masters
**Rule:** Know whether a platform colour-manages playback before choosing your web trim.
**Why:** McNeal's lifted Rec.709-A approach is only for web-only deliverables. He notes platforms that colour-manage their own playback, such as Netflix, need a different approach.
**Apply:** Keep a delivery matrix per platform: gamma, tag, resolution, codec.
**Source:** LGG, "Youtube in calibrated TV for 2.4", [link](https://www.liftgammagain.com/forum/index.php?threads/youtube-in-calibrated-tv-for-2-4.19105/) · community

## Self-check before you ship
- [ ] Is the master graded to a standard on a calibrated display in a matched room?
- [ ] Is the web gamma choice deliberate and explained to the client?
- [ ] Are SDR files tagged 1-1-1, with no baked "Mac fix" in the master?
- [ ] Did a test encode show no banding in skies, smoke or dark walls?
- [ ] Was the piece watched on a phone at normal brightness in a lit room?
- [ ] Do the first two seconds land on their own (for feeds and ads)?
- [ ] Did reviewers get viewing instructions?

## See also
- [hdr-sdr-and-delivery.md](hdr-sdr-and-delivery.md), [collaboration-and-review.md](collaboration-and-review.md)
- Short-form craft: [../short-form-video/README.md](../short-form-video/README.md)
