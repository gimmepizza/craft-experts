---
id: LIV-PAT
title: Patches and performance
skillset: live-visuals
summary: Building TouchDesigner and shader systems that stay fast, readable and alive through a show.
open_when: ["a TouchDesigner patch is slow, black, frozen or silent", "preparing a patch for a show or installation", "projection mapping setup"]
related: [tracking-and-input.md, working-with-ai.md, ../production-design/README.md]
---

# Patches and performance

Live systems fail quietly. Good builders measure, look at every stage, and assume silence means a fault.

## Tier 1 · Master principles

### LIV-PAT-01 · Find which side is slow before fixing anything
**Rule:** Drop the render to 64 x 64. If it speeds up, the graphics chip is the limit. If not, the processor is.
**Why:** Cutting graphics work does nothing while the processor is the bottleneck.
**Apply:** Run this test before changing a single effect.
**Source:** Derivative, *Optimize*, TouchDesigner user guide, [link](https://derivative.ca/UserGuide/Optimize) · verified

### LIV-PAT-02 · Silence is not success
**Rule:** Walk the chain and look at what each operator puts out.
**Why:** Wrong paths, missing lights and unset render flags give black or frozen pictures with no error.
**Apply:** The fault is at the first stage whose output stops making sense.
**Source:** Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community; Alexander Frings, td-tox-builder, [link](https://github.com/DGApex/td-tox-builder) · community

### LIV-PAT-03 · Check identity, not existence
**Rule:** Confirm a reference points to the right thing, not merely to something.
**Why:** Frings lists failures where every check passed because TouchDesigner had put its own file under the expected name.
**Apply:** Put a unique marker in your code and check for it.
**Source:** Alexander Frings, td-tox-builder, [link](https://github.com/DGApex/td-tox-builder) · community

## Tier 2 · Advanced technique

### LIV-PAT-04 · Halve resolution where nobody looks
**Rule:** Run blurs, glows and feedback at lower resolution.
**Why:** Halving width and height leaves a quarter of the pixels and roughly a quarter of the cost.
**Apply:** Lower one stage at a time and stop when you can see it.
**Source:** Derivative, *Optimize*, TouchDesigner user guide, [link](https://derivative.ca/UserGuide/Optimize) · verified

### LIV-PAT-05 · Do fixed work first
**Rule:** Put steps that never change before the part that moves.
**Why:** Anything after a moving operator is recalculated every frame.
**Apply:** Watch the animated wires. Each one is work done every frame.
**Source:** Elburz Sorkhabi, *Introduction to TouchDesigner*, [link](https://github.com/interactiveimmersivehq/Introduction-to-touchdesigner) · verified; Derivative, *Optimize*, TouchDesigner user guide, [link](https://derivative.ca/UserGuide/Optimize) · verified

### LIV-PAT-06 · Keep scripts out of the frame loop
**Rule:** Use built-in operators for per-frame values, and scripts for events.
**Why:** Derivative notes per-frame scripts are costly. An expression runs fast only if every word in it is one the engine recognises.
**Apply:** Hover over the parameter and look for "Optimized".
**Source:** Derivative, *Optimize*, TouchDesigner user guide, [link](https://derivative.ca/UserGuide/Optimize) · verified; Derivative, *Optimized Python Expressions*, [link](https://derivative.ca/UserGuide/Optimized_Python_Expressions) · verified

### LIV-PAT-07 · Change heavy networks while they are asleep
**Rule:** Bypass a new operator, set it up, wire it, then switch it on.
**Why:** Hallberg saw repeated hangs when changing connections while large inputs were cooking.
**Apply:** Save first. Lower the point count before any restructuring.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

### LIV-PAT-08 · Project test patterns before content
**Rule:** Send a grid, a frame counter and a moving sweep through the full chain.
**Why:** They expose warp errors, dropped frames and scaling faults that artwork hides.
**Apply:** Save the calibration as show-critical data, labelled by venue and date.
**Source:** Niklaz Hallberg, touch-designer-skill field notes, [link](https://github.com/niklazhallberg/touch-designer-skill) · community

## Tier 3 · Fundamentals experts still slip on

### LIV-PAT-09 · Point to named outputs
**Rule:** End each chain in a named null and refer only to that.
**Why:** Everything behind it can then be rebuilt without breaking what follows.
**Apply:** Search for references to working operators and redirect them.
**Source:** Mattia Casalegno, *TouchDesigner for Artists* teaching notes, [link](https://github.com/ARadicalHypothesis/touchdesigner-for-artists) · community; Derivative, TDMCP documentation and skills, [link](https://github.com/TouchDesigner/TDMCP) · verified

### LIV-PAT-10 · Budget in milliseconds
**Rule:** Plan for 16 ms a frame at 60 fps, or 33 at 30.
**Why:** Everything, tracking included, has to fit in that window.
**Apply:** If 60 is uneven, lock to a steady 30.
**Source:** Elburz Sorkhabi, *Introduction to TouchDesigner*, [link](https://github.com/interactiveimmersivehq/Introduction-to-touchdesigner) · verified

## Self-check before you ship

- [ ] Was the bottleneck measured?
- [ ] Does every stage output what you expect?
- [ ] Does it hold its frame rate for an hour?
- [ ] Has it been restarted from cold on the show machine?
- [ ] Is calibration backed up?

## See also

- [tracking-and-input.md](tracking-and-input.md)
- [working-with-ai.md](working-with-ai.md)
- [production-design](../production-design/README.md)
