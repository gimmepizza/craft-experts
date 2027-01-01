# craft-experts

What great animators, cinematographers, editors, sound designers, writers and makers have said about doing the work well, turned into 3,958 short, sourced tips that an AI assistant (or you) can check a piece of work against.

Ask an AI to "make this animation better" and you usually get generic advice. This gives it something specific to work from: a rule, the reason, how to check it, who said it and where.

> **ANI-TIM-06 · Hold a strong pose longer than feels comfortable**
> **Rule:** When you think a pose has been held long enough, add another 8 to 10 frames.
> **Apply:** Mark every return to neutral on the timeline, and delay each one unless the story needs the snap.

It covers 20 crafts: animation, cinematography, editing, colour grading, sound design, directing and storytelling, motion design and VFX, short-form video, visual art, photography, music, writing, graphic design, production design, craft and making, performance and voice, creative practice, 3D art, comics, and live and interactive visuals.

## Use it with Claude Code

```bash
git clone https://github.com/gimmepizza/craft-experts ~/.claude/skills/craft-experts
```

Or install it as a plugin, from inside Claude Code:

```
/plugin marketplace add gimmepizza/craft-experts
/plugin install craft-experts@craft-experts
```

Then ask as you normally would: "review this reel's edit", "this walk cycle feels floaty", "plan the lighting for a tabletop shot". Claude opens the index, then only the files that job needs. No file is over 300 lines, so it never fills the context.

**With any other assistant:** point it at [INDEX.md](INDEX.md), or at [llms.txt](llms.txt).

## Use it without an AI

Browse from [INDEX.md](INDEX.md), or search from a terminal. It needs Python 3.11 or later and nothing else.

```bash
python tools/search.py hold pose --skillset animation
python tools/search.py silence --label verified --full
```

[examples/review-a-stiff-animation.md](examples/review-a-stiff-animation.md) walks through one real job from start to finish.

## How far to trust it

The library was researched and written by Claude agents, working to rules I set in [CONVENTIONS.md](CONVENTIONS.md). Treat it as a well-organised set of leads, not as the last word.

- **Every tip names its source** and gives it a confidence label: `verified` (their own words), `secondary` (reported by someone else), `community` (a working practitioner or forum) or `unverified` (a known book nobody could open).
- **A spot check found mistakes.** Before this release, 55 source entries were checked against their pages. Of the 38 `verified` entries whose page could be opened, 31 were right, 5 overstated something, 1 had the wrong label and 1 didn't support its tip. Everything found was fixed, but the rest of the library will hold similar errors. Details are in [meta/evidence.md](meta/evidence.md).
- **Some skillsets are thinner than others.** [meta/gaps.md](meta/gaps.md) lists where.

If a tip puts words in someone's mouth, please [open an issue](https://github.com/gimmepizza/craft-experts/issues/new?template=wrong-credit.yml). Those get fixed first.

## Does it make the work better?

It's too early to say. In one small blind test the two animations made with the library were picked as "more alive", but I was the only judge and there was one brief. On a different job, copying an existing animation exactly, it made no clear difference. The numbers and the limits are in [meta/evidence.md](meta/evidence.md).

![Eight frames from each of two paper crane animations. Top row made without the library, bottom row made with it.](examples/crane-with-and-without.jpg)

*Same brief, same model. Top: without the library. Bottom: with it.*

## Contributing

Corrections and first-hand sources are the most useful things you can send. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Tips are written in the library's own words. The ideas belong to the people credited, and links go to their work.
