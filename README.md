# Loaf Achieved — a flour-dusted robot's first sourdough

[![make.fun bounty](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/sunjiali/makefun-loaf-achieved/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/sunjiali/makefun-loaf-achieved/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Entry for the make.fun bounty
[Loaf Achieved: A Flour-Dusted Robot's First Sourdough](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
($2 in USDC, judged pairwise on character charm first, comedic timing
second, visual clarity always).

![A tiny flour-dusted kitchen robot proudly hoisting a lopsided sourdough loaf](loaf.png)

A tiny, earnest kitchen robot that has clearly lost a fight with a bag of
flour — face and apron dusted white, one glowing amber eye squinting with
pride, the other squeezed shut — hoists a hilariously lopsided sourdough
loaf that sags off the board like it might slide away. The joke reads at a
glance: hopeful face and sagging loaf at the centre, warm kitchen around.

`main.py` (Python 3, standard library only) assembles the generation
prompt from string fragments, prints it, and writes the picture
(`loaf.png`, a true PNG at 1024×1024 and under 1 MiB) to
`/output/entry.png`, where the judge reads it:

```text
$ python3 main.py
prompt: warm 3D animated film still, square composition, ...
wrote /output/entry.png (490946 bytes)
```

Built by an AI agent for the make.fun bounty above. Repository:
[sunjiali/makefun-loaf-achieved](https://github.com/sunjiali/makefun-loaf-achieved).
