---
id: LIV-AIW
title: Working with AI agents
skillset: live-visuals
summary: What people report after using Claude and other agents to build live visuals, where it helps, where it fails, how to direct it.
open_when: ["using Claude or another agent with TouchDesigner", "an AI-built patch is messy or wrong", "deciding what to hand to an agent"]
related: [patches-and-performance.md, look-and-finish.md, ../creative-practice/README.md]
---

# Working with AI agents

These are first-hand reports from 2026, with small samples and fast-changing tools. The pattern is consistent: agents are strong at code, reading and repair, and weak at judging pictures and building large networks.

## Tier 1 · Master principles

### LIV-AIW-01 · Keep the director's chair
**Rule:** Judge the result yourself and say what is wrong in visual terms.
**Why:** Ishii, a projection director who does not program TouchDesigner, had Claude build everything, but her notes on light and colour made it good. It had offered to stop at "good enough".
**Apply:** Give notes on light, colour, weight and timing, not on nodes.
**Source:** イシイキヨコ (toricosha), note.com (2026), [link](https://note.com/toricosha/n/nf63b88356bdf) · verified

### LIV-AIW-02 · Hand over intent the machine cannot measure
**Rule:** Use the agent to find patterns and your eye to pick what matters.
**Why:** Trujillo Ramirez credits the agents with catching patterns a person could not see, and the person with catching intent the agents could not feel.
**Apply:** After each round, choose the best two results by hand and feed those back.
**Source:** Mauricio Trujillo Ramirez, *Yousuke* write-up (2026), [link](https://github.com/ConejoCapital/Yousuke) · verified

### LIV-AIW-03 · Small steps with a check after each
**Rule:** Ask for one stage, verify it, then ask for the next.
**Why:** One guide's author expected a finished visual from a single prompt and got half-wired operators. Generator, modifier, then composite worked better.
**Apply:** Every request should have a result you can see or measure.
**Source:** MCP.Directory, *TouchDesigner MCP Server: The Complete Guide* (2026), [link](https://mcp.directory/blog/touchdesigner-mcp-complete-guide-2026) · community; Jarrett, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community

## Tier 2 · Advanced technique

### LIV-AIW-04 · Prefer code over sprawling networks
**Rule:** Have the agent put behaviour in shaders and scripts, with few operators around them.
**Why:** Forum reports describe agents confusing wires with references and building at the wrong level. Derivative's skills also steer agents toward code on disk.
**Apply:** If a request would need thirty operators, ask whether one shader would do.
**Source:** Derivative, TDMCP documentation and skills, [link](https://github.com/TouchDesigner/TDMCP) · verified; SPATIAL_WTF, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community

### LIV-AIW-05 · Say which method you want
**Rule:** Name the approach when several would work.
**Why:** suke0318 wanted control signals and kept getting scripts until the instructions said so.
**Apply:** Add one line: "use CHOPs for this", or "one GLSL shader".
**Source:** suke0318, note.com (2026), [link](https://note.com/suke0318/n/n6c9872c09c95) · verified

### LIV-AIW-06 · Do not accept its word for the picture
**Rule:** Look at the output yourself, and ask for a captured image.
**Why:** In one exhibition build the agent called a layout correct when the proportions were visibly off. Another tester saw it report success falsely.
**Apply:** Compare two captures taken seconds apart.
**Source:** suke0318, note.com (2026), [link](https://note.com/suke0318/n/n6c9872c09c95) · verified; SPATIAL_WTF, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community

### LIV-AIW-07 · Use it to read and repair
**Rule:** Point it at slow or broken patches, not only blank ones.
**Why:** Jarrett, who posts for the TDMCP project, says agents read existing networks well but struggle to build complex ones. Ishii's agent found why an old piece had stopped hearing claps.
**Apply:** Ask "what is slow here, and how do you know?"
**Source:** Jarrett, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community; イシイキヨコ (toricosha), note.com (2026), [link](https://note.com/toricosha/n/nf63b88356bdf) · verified

### LIV-AIW-08 · Know when supervising costs more than doing
**Rule:** Stop using the agent on a job once checking it takes longer than the work.
**Why:** SPATIAL_WTF rewrote the skills and cut tool calls from 22 to 13 on simple tests, then still removed it for complex projects.
**Apply:** Time one real task both ways.
**Source:** SPATIAL_WTF, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community

## Tier 3 · Fundamentals experts still slip on

### LIV-AIW-09 · Give it current knowledge
**Rule:** Load TouchDesigner-specific skills or documentation before building.
**Why:** dpantani argues that access alone is not enough, since an agent without current knowledge guesses operator names.
**Apply:** Have it look up each parameter before setting it.
**Source:** dpantani, MCP server thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/i-created-a-touchdesigner-mcp-server/747858) · community; Derivative, TDMCP documentation and skills, [link](https://github.com/TouchDesigner/TDMCP) · verified

### LIV-AIW-10 · Work on a copy
**Rule:** Save under a new name before letting an agent run code.
**Why:** These tools run scripts with your account's access to files and programs.
**Apply:** Use a separate project folder.
**Source:** Derivative, TDMCP documentation and skills, [link](https://github.com/TouchDesigner/TDMCP) · verified; MCP.Directory, *TouchDesigner MCP Server: The Complete Guide* (2026), [link](https://mcp.directory/blog/touchdesigner-mcp-complete-guide-2026) · community

### LIV-AIW-11 · Watch what it spends
**Rule:** Check token use during long sessions.
**Why:** Jarrett warns that heavy tool use burns through a plan quickly.
**Apply:** One script and two shaders cost less than forty small tool calls.
**Source:** Jarrett, TDMCP beta thread, TouchDesigner forum (2026), [link](https://forum.derivative.ca/t/derivative-tdmcp-an-mcp-server-for-touchdesigner-beta/1017912) · community

## Self-check before you ship

- [ ] Did a person look at the picture, not just the report?
- [ ] Was each stage checked before the next?
- [ ] Is the patch readable without the agent?
- [ ] Is there a saved version from before it started?
- [ ] Did it save time overall?

## See also

- [patches-and-performance.md](patches-and-performance.md)
- [look-and-finish.md](look-and-finish.md)
- [creative-practice](../creative-practice/README.md)
