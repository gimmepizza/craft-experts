---
id: META-GH
title: Similar projects on GitHub, and what we took from them
summary: GitHub projects that package craft knowledge for AI agents, searched 25 Dec 2026, with the structural ideas borrowed for this library.
---

# Similar projects on GitHub

Searched 25 Dec 2026 with the GitHub CLI. Star counts are as of that date. We took structural ideas only, no content.

## Closest to this library

| Repo | Stars | What it is | Idea we took |
|---|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 212k | Official Agent Skills: a short `SKILL.md` plus reference files loaded on demand | The cascade: a small entry file, deeper files opened only when needed |
| [AustinZ21/cinematic-skills](https://github.com/AustinZ21/cinematic-skills) | 454 | Agent skill for camera language and shot planning: `SKILL.md` + `references/` (foundations, moves, time-and-space, review, cheat-sheets) | A separate review / critique pass, which we put in every avenue's self-check |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 5.0k | Motion design principles for agents, split into director/ (philosophy, decision framework, emotion mapping), patterns/ and reference/ (timing tables, quality checklist) | Split "how to think" from "how to do" and end with a quality checklist; tiers 1 and 2 follow this |
| [dylantarre/animation-principles](https://github.com/dylantarre/animation-principles) | 821 | Disney's 12 principles as a Claude Code skill, with docs organised by domain and by thinking style | More than one way in: by topic and by problem. Our INDEX "common jobs" and each file's `open_when` do this |
| [younatics/MotionBook](https://github.com/younatics/MotionBook) | 1.5k | A catalogue "for people and agents" that ships `llms.txt` and `catalog.json` | A machine-readable entry file next to the human one |
| [AnswerDotAI/llms-txt](https://github.com/AnswerDotAI/llms-txt) | 2.8k | The `/llms.txt` standard: one markdown file that tells a language model what a site holds | Candidate for a root `llms.txt` mirroring INDEX.md |

## Human resource lists worth mining later

- [oli-z/awesome-filmmaking](https://github.com/oli-z/awesome-filmmaking): film-making resources
- [ad-si/awesome-video-production](https://github.com/ad-si/awesome-video-production): software, services and resources for video
- [Greenysmac/awesome-davinci-resolve](https://github.com/Greenysmac/awesome-davinci-resolve): curated by r/colorists
- [landscape82/awesome-sound-design-resources](https://github.com/landscape82/awesome-sound-design-resources)
- [rubenxyz/awesome-screenwriting-tools](https://github.com/rubenxyz/awesome-screenwriting-tools)
- [vpavlenko/study-music](https://github.com/vpavlenko/study-music): music theory books and courses
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) and [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills): lists of Claude skills, including creative ones

## AI video tools (different goal: generating video, not craft guidance)

[storytold/artcraft](https://github.com/storytold/artcraft), [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar), [lemomo-ai/lemo-animi](https://github.com/lemomo-ai/lemo-animi), [dacnay816y62-hub/cinema-dna-21x9x3](https://github.com/dacnay816y62-hub/cinema-dna-21x9x3), [tomatoparkdao/omniailab-ai-director](https://github.com/tomatoparkdao/omniailab-ai-director), [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill).

## Close projects found later

Searched 24 Dec 2026: [geegl/directorskills](https://github.com/geegl/directorskills) (ten film-production books as AI skills, in Chinese), [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) (screenwriting) and [vargHQ/skills](https://github.com/vargHQ/skills) (video techniques, with credited sources).

## How this library differs

In these searches we found no project that covers many crafts, credits each tip to a named practitioner with a link and a confidence label, and splits it all into small files an AI can open one at a time. Small projects may have been missed. If you know one, please open an issue.
