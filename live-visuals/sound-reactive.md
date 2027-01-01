---
id: LIV-AUD
title: Sound-reactive visuals
skillset: live-visuals
summary: Making pictures that seem to come from the music instead of twitching beside it.
open_when: ["audio-reactive visuals look twitchy or generic", "mapping frequency bands to visuals", "beat detection misfires"]
related: [look-and-finish.md, ../music/README.md, ../sound-design/README.md]
---

# Sound-reactive visuals

The common failure is everything reacting to everything. Choose what listens, and to what.

## Tier 1 · Master principles

### LIV-AUD-01 · Fast up, slow down
**Rule:** Let values rise in 5 to 30 ms and fall over 150 to 500 ms.
**Why:** Hits land sharply, then decay like something physical.
**Apply:** Twitchy means the fall is too short. Late on the beat means the rise is too long.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-AUD-02 · Separate the ears from the eyes
**Rule:** Have one part turn sound into named signals and another draw from them, knowing nothing about sound.
**Why:** Koltiugin splits reactive patches into a driver and a self-sufficient core, so the source can change without touching the visual.
**Apply:** Unplug the audio. The visual should still run on its defaults.
**Source:** Maksim Koltiugin, td-skills, [link](https://github.com/ktnkv/td-skills) · community

## Tier 2 · Advanced technique

### LIV-AUD-03 · Bands before bars
**Rule:** Average the spectrum into 3 to 16 bands, starting with low, mid and high.
**Why:** Single frequency bins jump about, while averaged bands follow the music.
**Apply:** Give each band its own job: low for weight, mid for presence, high for sparkle.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-AUD-04 · Use two thresholds for anything that switches
**Rule:** Turn on at a high level and off at a lower one.
**Why:** A single threshold flickers when the signal hovers around it.
**Apply:** Start with on at 0.7 and off at 0.5.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-AUD-05 · Give beats a rest period
**Rule:** After a trigger, ignore new ones for 100 to 250 ms.
**Why:** A kick drum's tail can fire the trigger twice.
**Apply:** When the music software can share its tempo, use that in place of detection.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-AUD-06 · Smooth again after rounding
**Rule:** When sound sets a whole number such as a count, smooth, round, then smooth the result.
**Why:** Rounded values pop at each step.
**Apply:** Watch the count during a slow fade-out.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

## Tier 3 · Fundamentals experts still slip on

### LIV-AUD-07 · Bring audio down to frame rate first
**Rule:** Resample and smooth before sound reaches a shader or particle system.
**Why:** Audio has about 48,000 samples a second and pictures 60, so raw audio flickers at random.
**Apply:** Check how many samples the channel carries where the visual reads it.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

## Self-check before you ship

- [ ] Can you name what each band controls?
- [ ] Does something stay calm while the rest moves?
- [ ] Does it still look right in a quiet passage?
- [ ] Does the beat trigger fire once per beat?
- [ ] Was it tested with the real source and room?

## See also

- [look-and-finish.md](look-and-finish.md)
- [music](../music/README.md)
- [sound-design](../sound-design/README.md)
