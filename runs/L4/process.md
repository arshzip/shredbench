# L4: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 29 min 28 s
- Tool calls: 159
- Tokens used by the agent: 349,314
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L4](../../pieces/L4). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L4 is solved: the whole page is back together and fully readable, with all 256 chips placed in a 16 x 16 grid and none discarded.

- **Method:** First I fixed each chip's orientation, using ink projections and letter templates built up from chips I had checked by eye, then by eye for the rest. Next I scored how well chip edges match. The breakthrough was that chip sizes encode the grid exactly: side-by-side chips share a height and alternate 62/63 px widths, and stacked chips share a width. Chips with the same text line positions form one page row. I put each row in order by reading the English, stacked the rows, then placed the blank and near-blank chips by matching their edges.
- **Code vs eyes:** roughly 45% code and 55% looking at montages, mostly to fix orientations and to order rows by reading.
- **Hardest part:** telling mirrored or upside-down chips apart when they hold little text, and the fact that blank edges match each other trivially.
- **Distractors:** none found.
- **Confidence:** 90% overall. Text and reading order about 97%; text chips in exactly the right cell about 90%; whole-page offset about 75%; the 92 blank chips' exact positions are arbitrary.

(Scoring note added afterwards: the closing paragraph was stacked above the numbered list, so the reading order was not fully right.)

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [montage.png](work/montage.png) | 214 KB | image the agent made to look at |
| 0:30 | [common.py](work/common.py) | 0 KB | 12 lines. |
| 1:07 | [feat.py](work/feat.py) | 1 KB | 30 lines. k: ink array, assumed text horizontal up/down: lines runs |
| 1:07 | feat.json | 17 KB | not included (large cache) |
| 1:15 | [mont.py](work/mont.py) | 0 KB | 14 lines. items: list of (label, image) |
| 1:15 | guess.json | 10 KB | not included (large cache) |
| 1:47 | guess2.json | 10 KB | not included (large cache) |
| 1:47 | [m0.png](work/m0.png) | 273 KB | image the agent made to look at |
| 1:47 | [m1.png](work/m1.png) | 323 KB | image the agent made to look at |
| 1:47 | [m2.png](work/m2.png) | 318 KB | image the agent made to look at |
| 1:47 | [m3.png](work/m3.png) | 122 KB | image the agent made to look at |
| 4:27 | [t.png](work/t.png) | 39 KB | image the agent made to look at |
| 4:34 | [tmpl.py](work/tmpl.py) | 1 KB | 34 lines. |
| 5:22 | tscores.json | 16 KB | not included (large cache) |
| 5:43 | [lib.py](work/lib.py) | 1 KB | 32 lines. |
| 5:44 | L0.pkl | 23 KB | not included (large cache) |
| 5:44 | libscores.json | 22 KB | not included (large cache) |
| 5:51 | [iter.py](work/iter.py) | 1 KB | 29 lines. |
| 5:51 | CV.pkl | 2.5 MB | not included (large cache) |
| 5:59 | iter.json | 14 KB | not included (large cache) |
| 6:04 | best.json | 5 KB | not included (large cache) |
| 6:04 | [c0.png](work/c0.png) | 397 KB | image the agent made to look at |
| 6:04 | [u0.png](work/u0.png) | 180 KB | image the agent made to look at |
| 6:04 | [u1.png](work/u1.png) | 266 KB | image the agent made to look at |
| 6:05 | [u2.png](work/u2.png) | 162 KB | image the agent made to look at |
| 7:41 | [q.png](work/q.png) | 110 KB | image the agent made to look at |
| 8:27 | [compat.py](work/compat.py) | 2 KB | 43 lines. also treat all uncertain as 8-way |
| 8:33 | compat.npz | 3.7 MB | not included (large cache) |
| 8:33 | V.json | 13 KB | not included (large cache) |
| 8:33 | info.npy | 11 KB | not included (large cache) |
| 9:19 | [pair.png](work/pair.png) | 4 KB | image the agent made to look at |
| 9:31 | [c2.py](work/c2.py) | 1 KB | 35 lines. |
| 10:27 | [render.py](work/render.py) | 1 KB | 15 lines. |
| 10:27 | [cl0.png](work/cl0.png) | 11 KB | image the agent made to look at |
| 10:27 | [cl1.png](work/cl1.png) | 10 KB | image the agent made to look at |
| 10:27 | [cl2.png](work/cl2.png) | 9 KB | image the agent made to look at |
| 10:27 | [cl3.png](work/cl3.png) | 9 KB | image the agent made to look at |
| 10:27 | [cl4.png](work/cl4.png) | 10 KB | image the agent made to look at |
| 10:27 | [cl5.png](work/cl5.png) | 7 KB | image the agent made to look at |
| 10:29 | [cls.png](work/cls.png) | 48 KB | image the agent made to look at |
| 11:02 | m1.json | 5 KB | not included (large cache) |
| 11:32 | [odd.png](work/odd.png) | 29 KB | image the agent made to look at |
| 11:53 | [sheet.py](work/sheet.py) | 1 KB | 29 lines. |
| 12:02 | [q2.png](work/q2.png) | 67 KB | image the agent made to look at |
| 12:26 | compat2.npz | 3.7 MB | not included (large cache) |
| 12:26 | V2.json | 11 KB | not included (large cache) |
| 12:40 | [sheet.png](work/sheet.png) | 178 KB | image the agent made to look at |
| 13:25 | [solve.py](work/solve.py) | 2 KB | 59 lines. D[i,j]: i then j |
| 13:45 | [sheet3.png](work/sheet3.png) | 181 KB | image the agent made to look at |
| 13:57 | [grid.py](work/grid.py) | 0 KB | 11 lines. |
| 14:07 | [q3.png](work/q3.png) | 65 KB | image the agent made to look at |
| 14:33 | [lay.py](work/lay.py) | 1 KB | 19 lines. |
| 14:33 | [L.py](work/L.py) | 0 KB | 9 lines. |
| 14:34 | [L.png](work/L.png) | 63 KB | image the agent made to look at |
| 14:58 | [base.py](work/base.py) | 0 KB | 14 lines. |
| 14:58 | baselines.json | 4 KB | not included (large cache) |
| 15:34 | [s2.png](work/s2.png) | 60 KB | image the agent made to look at |
| 15:40 | [T0.png](work/T0.png) | 250 KB | image the agent made to look at |
| 15:41 | [T1.png](work/T1.png) | 264 KB | image the agent made to look at |
| 15:41 | [T2.png](work/T2.png) | 275 KB | image the agent made to look at |
| 15:41 | [T3.png](work/T3.png) | 230 KB | image the agent made to look at |
| 15:55 | [q4.png](work/q4.png) | 107 KB | image the agent made to look at |
| 16:46 | orient.json | 5 KB | not included (large cache) |
| 16:54 | [c3.py](work/c3.py) | 2 KB | 40 lines. |
| 16:54 | [pipeline.sh](work/pipeline.sh) | 1 KB | shell script |
| 16:55 | compat3.npz | 2.1 MB | not included (large cache) |
| 16:55 | V3.json | 8 KB | not included (large cache) |
| 16:56 | clusters.json | 6 KB | not included (large cache) |
| 16:56 | cl10.json | 6 KB | not included (large cache) |
| 16:56 | cl10s.json | 6 KB | not included (large cache) |
| 16:57 | m2.json | 6 KB | not included (large cache) |
| 16:58 | m3.json | 6 KB | not included (large cache) |
| 17:00 | [s1.png](work/s1.png) | 164 KB | image the agent made to look at |
| 17:05 | [merge.py](work/merge.py) | 3 KB | 73 lines. |
| 17:05 | m4.json | 6 KB | not included (large cache) |
| 17:16 | [r1.png](work/r1.png) | 18 KB | image the agent made to look at |
| 17:16 | [r2.png](work/r2.png) | 13 KB | image the agent made to look at |
| 17:16 | [r3.png](work/r3.png) | 8 KB | image the agent made to look at |
| 17:16 | [r4.png](work/r4.png) | 9 KB | image the agent made to look at |
| 17:16 | [rr.png](work/rr.png) | 241 KB | image the agent made to look at |
| 18:08 | [groups.py](work/groups.py) | 0 KB | 15 lines. |
| 18:56 | [strips.py](work/strips.py) | 0 KB | 8 lines. |
| 18:56 | [strips.png](work/strips.png) | 126 KB | image the agent made to look at |
| 19:27 | [roworder.py](work/roworder.py) | 1 KB | 27 lines. |
| 19:33 | [s.png](work/s.png) | 112 KB | image the agent made to look at |
| 20:20 | [wcheck.py](work/wcheck.py) | 0 KB | 8 lines. |
| 20:43 | [align.py](work/align.py) | 1 KB | 21 lines. |
| 23:01 | [full.png](work/full.png) | 271 KB | image the agent made to look at |
| 23:15 | [q5.png](work/q5.png) | 44 KB | image the agent made to look at |
| 24:09 | [fit.py](work/fit.py) | 1 KB | 25 lines. a left/top of b ; returns (d, info) |
| 24:15 | [z.png](work/z.png) | 135 KB | image the agent made to look at |
| 24:25 | [optor.py](work/optor.py) | 1 KB | 14 lines. |
| 24:26 | EX.json | 0 KB | not included (large cache) |
| 24:31 | [z180.png](work/z180.png) | 44 KB | image the agent made to look at |
| 24:31 | [z0.png](work/z0.png) | 43 KB | image the agent made to look at |
| 24:31 | [zh.png](work/zh.png) | 31 KB | image the agent made to look at |
| 24:44 | [zz0.png](work/zz0.png) | 31 KB | image the agent made to look at |
| 24:44 | [zz1.png](work/zz1.png) | 30 KB | image the agent made to look at |
| 24:44 | [zz2.png](work/zz2.png) | 31 KB | image the agent made to look at |
| 24:44 | [zz3.png](work/zz3.png) | 31 KB | image the agent made to look at |
| 24:44 | [zz.png](work/zz.png) | 44 KB | image the agent made to look at |
| 25:54 | [slots.py](work/slots.py) | 1 KB | 22 lines. |
| 26:03 | [z1.png](work/z1.png) | 55 KB | image the agent made to look at |
| 26:03 | [z2.png](work/z2.png) | 136 KB | image the agent made to look at |
| 26:15 | [z3.png](work/z3.png) | 99 KB | image the agent made to look at |
| 26:52 | [q6.png](work/q6.png) | 72 KB | image the agent made to look at |
| 27:14 | [assign.py](work/assign.py) | 2 KB | 46 lines. check placed sizes |
| 27:47 | [audit.py](work/audit.py) | 1 KB | 26 lines. |
| 28:08 | [z4.png](work/z4.png) | 38 KB | image the agent made to look at |
| 28:24 | [z5.png](work/z5.png) | 184 KB | image the agent made to look at |
| 28:34 | [z6.png](work/z6.png) | 126 KB | image the agent made to look at |
| 28:45 | [full.py](work/full.py) | 1 KB | 34 lines. |
| 28:46 | assign.json | 3 KB | not included (large cache) |
| 28:46 | [final.py](work/final.py) | 1 KB | 16 lines. |
| 28:47 | [solution.json](solution.json) | 21 KB | final deliverable |
| 28:50 | [reconstruction.png](reconstruction.png) | 106 KB | final deliverable |
| 29:10 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 29:10 | [notes.md](notes.md) | 4 KB | final deliverable |
