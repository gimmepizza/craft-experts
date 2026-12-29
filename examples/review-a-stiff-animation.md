# Example: a character animation that feels stiff

The job: a paper crane wakes up, sees a butterfly and flies after it. Everything moves, but it feels mechanical.

## 1. Pick the files

[INDEX.md](../INDEX.md) lists "An animation feels stiff or floaty" under common jobs and points to the animation skillset. Its [README](../animation/README.md) has a reading path called "Fix a move that feels wrong". For this shot, two files are enough:

- [timing-and-spacing.md](../animation/timing-and-spacing.md)
- [acting-and-performance.md](../animation/acting-and-performance.md)

## 2. Turn the tips into checks

| Tip | What to look for in this shot | Fix |
|---|---|---|
| ANI-ACT-03, show the thought before the action | The crane takes off on the same frame the butterfly appears | Freeze it for a few frames when it notices, then turn the head |
| ANI-TIM-06, hold a strong pose longer than feels comfortable | The wind-up pose is gone before you can read it | Add 8 to 10 frames |
| ANI-POS-03, break symmetry | Both wings beat together | Tilt the body and let the far wing run a frame late |
| ANI-PHY-01, sell weight through frame counts | Takeoff and glide take the same time | Keep the poses, make the start slower |

Look any of them up with `python tools/search.py ANI-ACT-03 --full`.

## 3. Fix the biggest one first

Here that is the missing thought. Change it, watch the shot again, then decide whether the others still matter. Often they matter less.

## 4. Run the self-check

Each file ends with a short list. From timing-and-spacing, for example: "Does each reaction get thinking time before it?" If you can't tick a line, either fix it or know why you're leaving it.
