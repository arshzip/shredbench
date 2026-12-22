# L6: how the Opus 5.6 agent worked

This is the visible working of the fresh Claude Opus 5.6 agent that solved this level on 22 December 2026: its notes, its final report, and the files it left on disk. The full tool-call transcript was not saved.

- Wall time: 31 min 19 s
- Tool calls: 54
- Tokens used by the agent: 190,110
- Prompt: [prompt.txt](prompt.txt), word for word the same as the earlier run. Inputs: [pieces/L6](../../../pieces/L6). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).
- Setup: the level 6 and level 7 agents started together and shared two CPU cores. One attempt per level.

## The agent's final report

L6 is solved and all four deliverables are written.

- **Method:** true neighbours have exactly complementary edge outlines at the pixel level, with a constant strip of about 2 px lost between them. A C++ solver grew the page as a grid, requiring exact agreement with every placed neighbour. I hand-labelled about 23 text pieces for orientation, and template matching extended that to others as constraints.
- **Result:** of 937 pieces, 625 are placed in a full 25x25 grid (about 950x960 px) with no overlaps and straight borders. The other 312 are discarded as belonging to the unrelated page. All the text reads cleanly: "Notes from the Night Ferry", a log of the vessel Marigold.
- **Code vs eyes:** about 90% code and 10% looking (orientation labels, checking partial assemblies, spotting one bad constraint, reading the final text).
- **Confidence:** 96%. The last 29 or so slots were filled at low score thresholds, so a few blank, nearly flat-edged pieces could be swapped. Positions could also be off by 1-2 px overall.
- **Rules:** I read only files inside the L6 folder, apart from my own commands' output logs, and used no web, other agents or hearthbot tools.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created

Sorted by when each file was last changed, in minutes and seconds after the earliest one. Scripts and images are in [work/](work/). Large caches, compiled programs and installed libraries were left out.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [mont.py](work/mont.py) | 0 KB | 14 lines |
| 0:01 | [m0.png](work/m0.png) | 1.1 MB | image the agent made to look at |
| 0:24 | [a.py](work/a.py) | 1 KB | 23 lines |
| 0:24 | [feat.py](work/feat.py) | 0 KB | 5 lines |
| 0:25 | R.npy | 66 KB | not included (large cache) |
| 0:26 | [a.png](work/a.png) | 317 KB | image the agent made to look at |
| 0:39 | [sides.py](work/sides.py) | 1 KB | 32 lines |
| 0:40 | sides.npz | 29.4 MB | not included (large cache) |
| 1:06 | [match.py](work/match.py) | 1 KB | 35 lines |
| 1:07 | C.npy | 468 KB | not included (large cache) |
| 1:07 | LEV.npy | 7 KB | not included (large cache) |
| 1:07 | prof.npz | 6.4 MB | not included (large cache) |
| 1:20 | [pair.py](work/pair.py) | 2 KB | 40 lines |
| 1:28 | pair.pkl | 32.1 MB | not included (large cache) |
| 1:37 | [v1.png](work/v1.png) | 443 KB | image the agent made to look at |
| 1:37 | [view1.py](work/view1.py) | 0 KB | 14 lines |
| 1:48 | [lab.png](work/lab.png) | 1.3 MB | image the agent made to look at |
| 1:48 | [lab.py](work/lab.py) | 0 KB | 14 lines |
| 4:13 | [ori.py](work/ori.py) | 2 KB | 58 lines |
| 14:40 | cand.json | 2 KB | not included (large cache) |
| 14:40 | ori.pkl | 62 KB | not included (large cache) |
| 14:40 | [ori.png](work/ori.png) | 1.4 MB | image the agent made to look at |
| 18:28 | [grad.py](work/grad.py) | 0 KB | 17 lines |
| 18:44 | [view2.py](work/view2.py) | 1 KB | 28 lines |
| 18:45 | [v2.png](work/v2.png) | 508 KB | image the agent made to look at |
| 18:59 | [bold.py](work/bold.py) | 0 KB | 14 lines |
| 19:00 | [bold.png](work/bold.png) | 193 KB | image the agent made to look at |
| 19:08 | [t.py](work/t.py) | 0 KB | 12 lines |
| 19:09 | [t.png](work/t.png) | 27 KB | image the agent made to look at |
| 19:30 | [stat.py](work/stat.py) | 1 KB | 34 lines |
| 19:40 | [rule.py](work/rule.py) | 0 KB | 15 lines |
| 19:53 | [stat2.py](work/stat2.py) | 1 KB | 32 lines |
| 20:11 | o.npy | 13.2 MB | not included (large cache) |
| 20:27 | [ex.py](work/ex.py) | 1 KB | 24 lines |
| 26:01 | aL.bin | 1.6 MB | not included (large cache) |
| 26:01 | aR.bin | 1.6 MB | not included (large cache) |
| 26:01 | [dump.py](work/dump.py) | 0 KB | 5 lines |
| 26:01 | [ex.cpp](work/ex.cpp) | 0 KB | 13 lines |
| 26:01 | gL.bin | 1.6 MB | not included (large cache) |
| 26:01 | gR.bin | 1.6 MB | not included (large cache) |
| 26:01 | lenL.bin | 29 KB | not included (large cache) |
| 26:01 | lenR.bin | 29 KB | not included (large cache) |
| 26:02 | ex | 16 KB | not included (compiled program) |
| 26:25 | [t2.py](work/t2.py) | 0 KB | 19 lines |
| 27:10 | [t3.py](work/t3.py) | 1 KB | 23 lines |
| 27:55 | Ci.bin | 234 KB | not included (large cache) |
| 27:55 | [dump2.py](work/dump2.py) | 0 KB | 5 lines |
| 27:55 | [grow.cpp](work/grow.cpp) | 3 KB | 48 lines |
| 28:08 | [grow.hpp](work/grow.hpp) | 2 KB | 30 lines |
| 28:10 | grow | 42 KB | not included (compiled program) |
| 28:26 | [rend.py](work/rend.py) | 1 KB | 22 lines |
| 28:37 | [front.cpp](work/front.cpp) | 3 KB | 43 lines |
| 28:37 | [patch.py](work/patch.py) | 0 KB | 7 lines |
| 28:40 | front | 41 KB | not included (compiled program) |
| 29:03 | [grow2.cpp](work/grow2.cpp) | 5 KB | 66 lines |
| 29:03 | [patch2.py](work/patch2.py) | 2 KB | 36 lines |
| 29:05 | grow2 | 60 KB | not included (compiled program) |
| 29:25 | [clusters.txt](work/clusters.txt) | 9 KB | 490 lines |
| 29:47 | [cl1.txt](work/cl1.txt) | 9 KB | 490 lines |
| 29:47 | [fill.cpp](work/fill.cpp) | 6 KB | 75 lines |
| 29:47 | [patch3.py](work/patch3.py) | 2 KB | 24 lines |
| 29:50 | fill | 68 KB | not included (compiled program) |
| 29:53 | [cl2.txt](work/cl2.txt) | 9 KB | 487 lines |
| 30:05 | [cl3.txt](work/cl3.txt) | 11 KB | 597 lines |
| 30:09 | [cl4.txt](work/cl4.txt) | 11 KB | 600 lines |
| 30:11 | [cl5.txt](work/cl5.txt) | 11 KB | 609 lines |
| 30:14 | [cl6.txt](work/cl6.txt) | 11 KB | 624 lines |
| 30:15 | [c.png](work/c.png) | 1.7 MB | image the agent made to look at |
| 30:22 | fix.bin | 3 KB | not included (large cache) |
| 30:24 | [cl7.txt](work/cl7.txt) | 11 KB | 626 lines |
| 30:24 | [final.py](work/final.py) | 0 KB | 16 lines |
| 30:36 | [write.py](work/write.py) | 1 KB | 19 lines |
| 30:37 | [z.png](work/z.png) | 4.4 MB | image the agent made to look at |
