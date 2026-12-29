---
id: META-EVIDENCE
title: What has been tested
summary: The source check done before release, and the small tests of whether the library improves work, with their limits.
open_when: ["deciding how far to trust a tip", "deciding whether the library is worth using"]
---

# What has been tested

## Are the sources right? (29 Dec 2026)

A Claude agent drew a seeded random sample of 55 source entries across all 19 skillsets, opened each page and compared it with the tip.

| Label | Checked | Right | Overstated | Not supported | Wrong label | Page wouldn't open |
|---|---|---|---|---|---|---|
| verified | 40 | 31 | 5 | 1 | 1 | 2 |
| secondary | 15 | 12 | 2 | 0 | 0 | 1 |

- About 1 in 5 of the `verified` entries it could open had some flaw. With a sample this small, the true share could be anywhere from about 9% to 33%.
- No invented source turned up.
- The most serious error credited an essay about Alexander Mackendrick to Mackendrick himself. It affected seven tips.
- All of these were corrected. So were eight writing tips that rested only on books nobody had opened, two tips labelled `verified` from a search excerpt, and links to seven works where the copy looked unofficial.
- `community` sources were not sampled.

## Does it make original work better? (25 Dec 2026)

One brief: an 8-second paper crane animation. Four runs, on Claude Opus 5.5 and 5.6, each with and without the library. Labels were shuffled, and the author judged without seeing the key.

The two library runs were judged better: "more alive". They showed a thought before each action and kept the paper behaving like paper.

Limits: one brief, one run per setup, and one judge, who also built the library. Both Opus 5.6 runs were cut off at 45 minutes. On Opus 5.5 the library added about 54% to the cost.

A larger test, with a placebo prompt and more judges, is planned.

## Does it help copy existing work? (28 Dec 2026)

On 16 development tasks from the Animation2Code benchmark, where the goal is to recreate a given animation, pointing Claude at the library made no clear difference: appearance 0.904 against 0.899, motion 0.317 against 0.310. Rendering the result and comparing it with the reference helped far more. For exact copies, measure; don't reach for craft advice.
