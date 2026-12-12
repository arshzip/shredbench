# L6: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 60 min 15 s
- Tool calls: 230
- Tokens used by the agent: 171,839
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L6](../../pieces/L6). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L6 is partly solved. 511 of the 937 pieces are assembled into one readable page. The other 426 are all marked as discard, but that list is mixed: it holds the recipe pieces from the other page and also an estimated 150-200 pieces of the real page that I could not place, mostly blank margin pieces.

- **Method:** Code compared the shapes of the cut edges and the ink along them, for every rotation and mirror of each piece. Neighbouring edges matched almost exactly, so edge shape was the strongest clue. The code grew clusters from small loops of four pieces that fit each other, then solved for positions. I then set each cluster's orientation by eye, guided the merges by reading the text, and removed wrong joins (recipe clusters and an upside-down group). I placed the three bold title pieces ("he Ni") by hand, so their exact spot is approximate.
- **Code vs eyes:** roughly 60% code, 40% looking at images.
- **Result:** the transcription has [?] gaps only where pieces are missing; I did not fill them by guessing.
- **Confidence:** about 80% for the text layout and transcription, about 40% for exact piece placement.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [m1.png](work/m1.png) | 595 KB | image the agent made to look at |
| 0:20 | [geom.py](work/geom.py) | 1 KB | 22 lines. polygon fill test |
| 0:20 | geom.json | 127 KB | not included (large cache) |
| 0:40 | bg.npy | 37 KB | not included (large cache) |
| 0:46 | [txt0.png](work/txt0.png) | 900 KB | image the agent made to look at |
| 0:46 | [txt1.png](work/txt1.png) | 393 KB | image the agent made to look at |
| 1:29 | bgm.npy | 22 KB | not included (large cache) |
| 1:29 | [scatter.png](work/scatter.png) | 3 KB | image the agent made to look at |
| 2:09 | [prep.py](work/prep.py) | 2 KB | 56 lines. |
| 2:19 | feats.pkl | 36.5 MB | not included (large cache) |
| 2:36 | [pair.py](work/pair.py) | 2 KB | 49 lines. axis: index into corner coords for along-edge coordinate (1 for vertical edges, 0 horizontal) |
| 4:43 | [textdir.py](work/textdir.py) | 1 KB | 19 lines. crop inner region |
| 4:43 | textdir.json | 99 KB | not included (large cache) |
| 11:50 | EW.pkl | 11.7 MB | not included (large cache) |
| 17:18 | [prep2.py](work/prep2.py) | 1 KB | 33 lines. |
| 17:23 | strips.pkl | 2.0 MB | not included (large cache) |
| 17:43 | [util.py](work/util.py) | 1 KB | 24 lines. |
| 17:43 | [pairs.png](work/pairs.png) | 216 KB | image the agent made to look at |
| 18:40 | [feat3.py](work/feat3.py) | 3 KB | 64 lines. per oriented piece side features side definitions: (start corner, end corner, along-axis, inward sign, boundary func) |
| 18:59 | f3.pkl | 33.4 MB | not included (large cache) |
| 19:10 | [pair3.py](work/pair3.py) | 1 KB | 32 lines. |
| 22:21 | pairs3.pkl | 16.7 MB | not included (large cache) |
| 22:55 | [show.py](work/show.py) | 0 KB | 10 lines. |
| 22:56 | [a1.png](work/a1.png) | 437 KB | image the agent made to look at |
| 23:08 | [chk.py](work/chk.py) | 1 KB | 29 lines. |
| 23:09 | [pairs2.png](work/pairs2.png) | 162 KB | image the agent made to look at |
| 23:53 | [a2.png](work/a2.png) | 2 KB | image the agent made to look at |
| 24:42 | [pair4.py](work/pair4.py) | 2 KB | 48 lines. |
| 28:47 | pairs4.pkl | 17.0 MB | not included (large cache) |
| 29:16 | [a3.png](work/a3.png) | 279 KB | image the agent made to look at |
| 29:34 | [showg.py](work/showg.py) | 1 KB | 14 lines. |
| 29:35 | g3.png | 2.3 MB | not included (large cache) |
| 29:36 | [g3c.png](work/g3c.png) | 262 KB | image the agent made to look at |
| 29:54 | [orient.py](work/orient.py) | 2 KB | 43 lines. erode mask to avoid edges |
| 30:01 | [ori.png](work/ori.png) | 761 KB | image the agent made to look at |
| 30:26 | [lab.png](work/lab.png) | 258 KB | image the agent made to look at |
| 30:36 | orient2.py.tmp | 0 KB | not included (large cache) |
| 30:36 | [orient2.py](work/orient2.py) | 2 KB | 66 lines. |
| 30:38 | orient.pkl | 27 KB | not included (large cache) |
| 31:15 | [showc.py](work/showc.py) | 1 KB | 15 lines. |
| 33:04 | [merge.py](work/merge.py) | 5 KB | 145 lines. |
| 33:42 | merged.pkl | 15 KB | not included (large cache) |
| 34:12 | [georank.py](work/georank.py) | 1 KB | 28 lines. |
| 34:38 | [g4.png](work/g4.png) | 1.2 MB | image the agent made to look at |
| 34:39 | [g4a.png](work/g4a.png) | 401 KB | image the agent made to look at |
| 34:53 | [g4b.png](work/g4b.png) | 644 KB | image the agent made to look at |
| 35:16 | [orient3.py](work/orient3.py) | 2 KB | 69 lines. |
| 35:36 | [skew.py](work/skew.py) | 1 KB | 25 lines. |
| 35:59 | [asm.py](work/asm.py) | 4 KB | 119 lines. |
| 36:01 | [g5.png](work/g5.png) | 437 KB | image the agent made to look at |
| 36:11 | [asm2.py](work/asm2.py) | 4 KB | 100 lines. |
| 36:16 | clusters.pkl | 23 KB | not included (large cache) |
| 36:39 | asm.pkl | 3 KB | not included (large cache) |
| 36:55 | [loops.py](work/loops.py) | 1 KB | 29 lines. |
| 37:24 | [posit.py](work/posit.py) | 1 KB | 24 lines. |
| 37:24 | [showl.py](work/showl.py) | 1 KB | 14 lines. |
| 37:25 | [l0.png](work/l0.png) | 484 KB | image the agent made to look at |
| 37:31 | [l1.png](work/l1.png) | 506 KB | image the agent made to look at |
| 38:16 | [l2.png](work/l2.png) | 389 KB | image the agent made to look at |
| 38:28 | [build.py](work/build.py) | 3 KB | 83 lines. |
| 38:50 | [l3.png](work/l3.png) | 377 KB | image the agent made to look at |
| 39:14 | lclusters.pkl | 9 KB | not included (large cache) |
| 39:14 | lc5.pkl | 9 KB | not included (large cache) |
| 39:14 | [showall.py](work/showall.py) | 1 KB | 20 lines. pack in rows of width 1400 |
| 39:15 | [all0.png](work/all0.png) | 691 KB | image the agent made to look at |
| 39:24 | [all1.png](work/all1.png) | 672 KB | image the agent made to look at |
| 39:44 | [showk.py](work/showk.py) | 0 KB | 12 lines. |
| 39:45 | [k1.png](work/k1.png) | 349 KB | image the agent made to look at |
| 39:56 | [k2.png](work/k2.png) | 380 KB | image the agent made to look at |
| 40:14 | [k3.png](work/k3.png) | 401 KB | image the agent made to look at |
| 40:16 | [k4.png](work/k4.png) | 297 KB | image the agent made to look at |
| 40:39 | [k5.png](work/k5.png) | 457 KB | image the agent made to look at |
| 40:59 | [show4.py](work/show4.py) | 1 KB | 29 lines. |
| 41:01 | [q1.png](work/q1.png) | 747 KB | image the agent made to look at |
| 41:07 | [q2.png](work/q2.png) | 1.1 MB | image the agent made to look at |
| 41:09 | [q3.png](work/q3.png) | 970 KB | image the agent made to look at |
| 41:17 | [q4.png](work/q4.png) | 1.0 MB | image the agent made to look at |
| 41:19 | [q5.png](work/q5.png) | 918 KB | image the agent made to look at |
| 41:33 | [q6.png](work/q6.png) | 787 KB | image the agent made to look at |
| 41:34 | [q7.png](work/q7.png) | 677 KB | image the agent made to look at |
| 43:11 | [build2.py](work/build2.py) | 4 KB | 94 lines. |
| 43:15 | loops.pkl | 205 KB | not included (large cache) |
| 43:35 | [q8.png](work/q8.png) | 324 KB | image the agent made to look at |
| 43:42 | [merge2.py](work/merge2.py) | 6 KB | 161 lines. |
| 44:13 | merged2.pkl | 14 KB | not included (large cache) |
| 44:14 | b2.pkl | 11 KB | not included (large cache) |
| 44:15 | b2c.pkl | 10 KB | not included (large cache) |
| 44:16 | [b2a.png](work/b2a.png) | 1.0 MB | image the agent made to look at |
| 44:32 | m3.pkl | 14 KB | not included (large cache) |
| 44:34 | b3.pkl | 11 KB | not included (large cache) |
| 45:09 | m4.pkl | 14 KB | not included (large cache) |
| 45:11 | b4.pkl | 11 KB | not included (large cache) |
| 45:39 | b4c.pkl | 11 KB | not included (large cache) |
| 45:40 | [b4a.png](work/b4a.png) | 815 KB | image the agent made to look at |
| 45:47 | [dbg.py](work/dbg.py) | 1 KB | 16 lines. |
| 46:27 | m5.pkl | 14 KB | not included (large cache) |
| 46:29 | b5.pkl | 11 KB | not included (large cache) |
| 46:29 | b5c.pkl | 11 KB | not included (large cache) |
| 46:31 | [b5a.png](work/b5a.png) | 846 KB | image the agent made to look at |
| 46:42 | [b4b.png](work/b4b.png) | 780 KB | image the agent made to look at |
| 47:05 | [gm.png](work/gm.png) | 282 KB | image the agent made to look at |
| 47:11 | [merge3.py](work/merge3.py) | 6 KB | 158 lines. |
| 47:12 | g1.pkl | 10 KB | not included (large cache) |
| 47:19 | m6.pkl | 14 KB | not included (large cache) |
| 47:22 | b6.pkl | 10 KB | not included (large cache) |
| 47:40 | b6c.pkl | 10 KB | not included (large cache) |
| 47:42 | [k6.png](work/k6.png) | 806 KB | image the agent made to look at |
| 47:54 | [k7.png](work/k7.png) | 248 KB | image the agent made to look at |
| 48:10 | [k6z.png](work/k6z.png) | 274 KB | image the agent made to look at |
| 48:21 | [guided.py](work/guided.py) | 1 KB | 36 lines. |
| 48:21 | [gmerge.py](work/gmerge.py) | 1 KB | 16 lines. |
| 48:27 | [showcells.py](work/showcells.py) | 1 KB | 18 lines. |
| 48:28 | [c27.png](work/c27.png) | 162 KB | image the agent made to look at |
| 48:30 | [cmain.png](work/cmain.png) | 240 KB | image the agent made to look at |
| 48:50 | [gm2.png](work/gm2.png) | 695 KB | image the agent made to look at |
| 48:51 | [gm2c.png](work/gm2c.png) | 306 KB | image the agent made to look at |
| 48:59 | g2.pkl | 10 KB | not included (large cache) |
| 49:07 | m7.pkl | 13 KB | not included (large cache) |
| 49:09 | b7.pkl | 10 KB | not included (large cache) |
| 49:17 | [cm7.png](work/cm7.png) | 576 KB | image the agent made to look at |
| 49:18 | [c1.png](work/c1.png) | 184 KB | image the agent made to look at |
| 49:20 | [c2.png](work/c2.png) | 118 KB | image the agent made to look at |
| 49:51 | [gm3.png](work/gm3.png) | 290 KB | image the agent made to look at |
| 49:57 | g3.pkl | 10 KB | not included (large cache) |
| 50:04 | m8.pkl | 13 KB | not included (large cache) |
| 50:05 | b8.pkl | 10 KB | not included (large cache) |
| 50:12 | [c107.png](work/c107.png) | 303 KB | image the agent made to look at |
| 50:15 | [cm8.png](work/cm8.png) | 217 KB | image the agent made to look at |
| 50:28 | b8c.pkl | 10 KB | not included (large cache) |
| 50:30 | [b8a.png](work/b8a.png) | 633 KB | image the agent made to look at |
| 50:39 | [allpairs.py](work/allpairs.py) | 1 KB | 15 lines. |
| 50:51 | [gm4_19.png](work/gm4_19.png) | 283 KB | image the agent made to look at |
| 50:53 | [gm4_20.png](work/gm4_20.png) | 283 KB | image the agent made to look at |
| 50:55 | [gm4_21.png](work/gm4_21.png) | 282 KB | image the agent made to look at |
| 50:55 | [gm4.png](work/gm4.png) | 293 KB | image the agent made to look at |
| 51:04 | g4.pkl | 10 KB | not included (large cache) |
| 51:12 | m9.pkl | 13 KB | not included (large cache) |
| 51:14 | b9.pkl | 10 KB | not included (large cache) |
| 51:22 | [cm9.png](work/cm9.png) | 678 KB | image the agent made to look at |
| 51:30 | [c58.png](work/c58.png) | 134 KB | image the agent made to look at |
| 51:58 | [gm5_20.png](work/gm5_20.png) | 451 KB | image the agent made to look at |
| 52:01 | [gm5_21.png](work/gm5_21.png) | 454 KB | image the agent made to look at |
| 52:01 | [gm5.png](work/gm5.png) | 513 KB | image the agent made to look at |
| 52:08 | g5.pkl | 10 KB | not included (large cache) |
| 52:29 | m10.pkl | 13 KB | not included (large cache) |
| 52:32 | b10.pkl | 10 KB | not included (large cache) |
| 52:32 | b10c.pkl | 10 KB | not included (large cache) |
| 52:33 | [b10a.png](work/b10a.png) | 545 KB | image the agent made to look at |
| 52:52 | [direct.py](work/direct.py) | 1 KB | 38 lines. |
| 53:05 | [merge4.py](work/merge4.py) | 6 KB | 166 lines. |
| 54:37 | m11.pkl | 13 KB | not included (large cache) |
| 54:40 | m11c.pkl | 12 KB | not included (large cache) |
| 54:42 | [m11a.png](work/m11a.png) | 1.4 MB | image the agent made to look at |
| 54:58 | [m11b.png](work/m11b.png) | 562 KB | image the agent made to look at |
| 55:10 | [place.py](work/place.py) | 1 KB | 23 lines. quick adjacency count |
| 55:16 | [cm11.png](work/cm11.png) | 262 KB | image the agent made to look at |
| 55:18 | [c10.png](work/c10.png) | 84 KB | image the agent made to look at |
| 55:36 | [cm11b.png](work/cm11b.png) | 577 KB | image the agent made to look at |
| 55:48 | [edit.py](work/edit.py) | 1 KB | 17 lines. |
| 55:48 | e1.pkl | 13 KB | not included (large cache) |
| 55:50 | [ce1.png](work/ce1.png) | 547 KB | image the agent made to look at |
| 56:48 | [main_e1.png](work/main_e1.png) | 1.4 MB | image the agent made to look at |
| 56:48 | [main_top.png](work/main_top.png) | 673 KB | image the agent made to look at |
| 56:48 | [main_bot.png](work/main_bot.png) | 733 KB | image the agent made to look at |
| 57:04 | sub_oran.pkl | 0 KB | not included (large cache) |
| 57:04 | [sub_oran.png](work/sub_oran.png) | 112 KB | image the agent made to look at |
| 57:12 | e1b.pkl | 13 KB | not included (large cache) |
| 57:24 | e2.pkl | 13 KB | not included (large cache) |
| 57:26 | [chk_e2.png](work/chk_e2.png) | 272 KB | image the agent made to look at |
| 57:36 | other.pkl | 3 KB | not included (large cache) |
| 57:37 | [other_all.png](work/other_all.png) | 689 KB | image the agent made to look at |
| 57:46 | [o_crop.png](work/o_crop.png) | 287 KB | image the agent made to look at |
| 57:57 | sub_ni.pkl | 0 KB | not included (large cache) |
| 57:57 | [sub_ni.png](work/sub_ni.png) | 46 KB | image the agent made to look at |
| 58:09 | e2b.pkl | 13 KB | not included (large cache) |
| 58:14 | t1.pkl | 13 KB | not included (large cache) |
| 58:16 | [hd1.png](work/hd1.png) | 134 KB | image the agent made to look at |
| 58:17 | t2.pkl | 13 KB | not included (large cache) |
| 58:19 | [hd2.png](work/hd2.png) | 134 KB | image the agent made to look at |
| 58:19 | t3.pkl | 13 KB | not included (large cache) |
| 58:21 | [hd3.png](work/hd3.png) | 132 KB | image the agent made to look at |
| 58:22 | [hd.png](work/hd.png) | 400 KB | image the agent made to look at |
| 58:30 | t4.pkl | 13 KB | not included (large cache) |
| 58:32 | [hd4.png](work/hd4.png) | 147 KB | image the agent made to look at |
| 59:25 | [final.py](work/final.py) | 1 KB | 34 lines. |
| 59:28 | [solution.json](solution.json) | 50 KB | final deliverable |
| 59:28 | [reconstruction.png](reconstruction.png) | 1.4 MB | final deliverable |
| 59:45 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 59:45 | [notes.md](notes.md) | 2 KB | final deliverable |
