---
id: LIV-TRK
title: Tracking and live input
skillset: live-visuals
summary: Turning shaky camera and sensor data into signals that feel steady, quick and honest.
open_when: ["hand or body tracking jitters, lags or jumps", "effects fly to a corner when a hand leaves", "wiring MediaPipe or a sensor into visuals"]
related: [response-and-interaction.md, patches-and-performance.md]
---

# Tracking and live input

People forgive simple visuals. They do not forgive a hand that shakes, drifts or teleports.

## Tier 1 · Master principles

### LIV-TRK-01 · Steady delay beats uneven delay
**Rule:** Remove frame-time spikes before lowering the average delay.
**Why:** People adapt to a constant lag, but not to one that wobbles.
**Apply:** Look at the worst frames in a minute, not the average rate.
**Source:** takaoumehara, interactive-experience-skills, [link](https://github.com/takaoumehara/interactive-experience-skills) · community

### LIV-TRK-02 · Plan for the lost hand first
**Rule:** Hold the last position and fade out when tracking drops. Never use the raw value.
**Why:** The MediaPipe plugin writes zeros for a hand it cannot see, so effects streak to a corner.
**Apply:** Take your hand out of frame ten times. Nothing should jump or flash.
**Source:** Torin Blankensmith and Dom Scott, MediaPipe plugin README and source, [link](https://github.com/torinmb/mediapipe-touchdesigner) · verified

### LIV-TRK-03 · Smooth more when slow, less when fast
**Rule:** Use a speed-based filter such as the 1€ filter in place of a fixed average.
**Why:** Jitter shows in slow movement and lag shows in fast movement, so one fixed amount is wrong for both.
**Apply:** Set beta to 0 and lower the minimum cutoff until a still hand stops shaking. Then raise beta until fast moves stop lagging.
**Source:** Casiez, Roussel and Vogel, *1€ Filter* (CHI 2012), authors' page, [link](https://cristal.univ-lille.fr/~casiez/1euro) · verified

## Tier 2 · Advanced technique

### LIV-TRK-04 · Test with synthetic hands
**Rule:** Build a fake tracker with the same channel names, and design against it.
**Why:** AKCodez drove a hand-framed effect with emulated hands, so it could be checked without a webcam.
**Apply:** Include a hand that leaves the frame. That is the case live testing tends to miss.
**Source:** AKCodez, X-ray vision window, [link](https://github.com/AKCodez/xray-vision-touchdesigner) · community

### LIV-TRK-05 · Delay the camera to match the tracking
**Rule:** When drawing over live video, hold the picture back to match, or use the tracker's own video output.
**Why:** The plugin's browser stage adds at least three frames that no setting removes.
**Apply:** Wave quickly. The drawing should stay on the fingertip.
**Source:** Torin Blankensmith and Dom Scott, MediaPipe plugin README and source, [link](https://github.com/torinmb/mediapipe-touchdesigner) · verified; Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-TRK-06 · One clean signal, many users
**Rule:** Put smoothing, scaling and hand choice in one place, and let every visual read its output.
**Why:** A visual that reads named channels does not care whether they come from a hand, a mouse or a test signal.
**Apply:** Swap the source for a mouse. If the visual needs editing, the split is in the wrong place.
**Source:** Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community; Maksim Koltiugin, td-skills, [link](https://github.com/ktnkv/td-skills) · community

### LIV-TRK-07 · Use the detector's own numbers
**Rule:** Watch the plugin's detection time and real-time channels while tuning.
**Why:** On one M1 Pro, body pose plus segmentation at default settings took about 75 ms a frame, far slower than estimates.
**Apply:** Measure on the machine that will run the show.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

## Tier 3 · Fundamentals experts still slip on

### LIV-TRK-08 · Check which way is up
**Rule:** Raise a hand and watch the number before mapping it.
**Why:** Sources disagree: newer plugin code flips y to point up, while course notes describe it counting down.
**Apply:** Do the same for left and right, since the picture is usually mirrored.
**Source:** Torin Blankensmith and Dom Scott, MediaPipe plugin README and source, [link](https://github.com/torinmb/mediapipe-touchdesigner) · verified; Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community

### LIV-TRK-09 · Slots are not hands
**Rule:** Do not treat "hand 1" as the left hand.
**Why:** The slot follows detection order, and left and right labels describe the mirrored picture.
**Apply:** Lower one hand and raise the other. See what swaps.
**Source:** Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community

### LIV-TRK-10 · Switch off detectors you do not use
**Rule:** Turn on only the models the piece needs.
**Why:** Each detector costs processor and graphics time, and the plugin's authors advise turning off the rest.
**Apply:** List what is on. Most start on by default.
**Source:** Torin Blankensmith and Dom Scott, MediaPipe plugin README and source, [link](https://github.com/torinmb/mediapipe-touchdesigner) · verified; Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-TRK-11 · One program owns the camera
**Rule:** Close calls, browser tabs and other projects before debugging a black picture.
**Why:** A second program holding the webcam gives a black feed and no clear error.
**Apply:** Check this first. It takes ten seconds.
**Source:** Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community; AKCodez, X-ray vision window, [link](https://github.com/AKCodez/xray-vision-touchdesigner) · community

## Self-check before you ship

- [ ] Does a still hand give a still result?
- [ ] Does a fast hand stay attached to its effect?
- [ ] Does nothing jump when a hand leaves or returns?
- [ ] Was it tested with two people in frame?
- [ ] Was speed measured on the show machine?

## See also

- [response-and-interaction.md](response-and-interaction.md)
- [patches-and-performance.md](patches-and-performance.md)
