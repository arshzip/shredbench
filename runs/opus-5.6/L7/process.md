# L7: how the Opus 5.6 agent worked

This is the visible working of the fresh Claude Opus 5.6 agent that solved this level on 22 December 2026: its notes, its final report, and the files it left on disk. The full tool-call transcript was not saved.

- Wall time: 177 min 0 s
- Tool calls: 157
- Tokens used by the agent: 427,088
- Prompt: [prompt.txt](prompt.txt), word for word the same as the earlier run. Inputs: [pieces/L7](../../../pieces/L7). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).
- Setup: the level 6 and level 7 agents started together and shared two CPU cores. One attempt per level.

## The agent's final report

All four L7 files are written. The page text is fully recovered, but much of the blank area is guesswork.

1. **Method:** I identified the font (DejaVu Serif) and used a decoder to read each inked chip's letters and orientation. Chips were joined by matching cut edges (a constant 6 px strip is lost at each cut) plus text continuity. Blank chips were placed by edge shape only.
2. **Result:** 1,920 chips placed and 480 discarded. The text is 19 lines: "Notes from the Night Ferry", a subtitle, three paragraphs and a numbered list. Every line matches its rendered text almost to noise level. The one unclear mark is the comma after "finally", which could be a full stop.
3. **Weak spots:** 266 of the placed chips are hole-filling guesses, and some overlap. The margins, top right and bottom of the page are low confidence, and part of the horizontal rule is missing. The page size (40 x 48 chips) is assumed. Some discarded blanks probably belong to the page.
4. **Code vs eyes:** about 85% code and 15% looking (choosing the font, spotting wrong joins, completing sentences). I pip-installed two libraries into `out/lib`, matplotlib (for its bundled font) and numba, and used Python's own bundled help text for letter statistics. I used no web pages, other folders or agents.
5. **Confidence:** about 97% for the text and inked chips, 75% for blanks between text lines, 15-25% for margins and bottom, and 60% overall.

## The agent's own notes

See [notes.md](notes.md).

## Isolation note

The finished level 6 answer, which is the same page, sat unencrypted in `/tmp/shredlab/L6/out` for about half an hour while this agent was still running. None of this agent's scripts point to that folder, and about 20 minutes after it was locked, [hyp.py](work/hyp.py) was still testing wrong guesses for missing words. The answer key itself was encrypted until both agents had finished.

## Files the agent created

Sorted by when each file was last changed, in minutes and seconds after the earliest one. Scripts and images are in [work/](work/). Large caches, compiled programs and installed libraries were left out.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [load.py](work/load.py) | 0 KB | 3 lines |
| 0:00 | [a.py](work/a.py) | 0 KB | 19 lines |
| 0:00 | [m1.png](work/m1.png) | 1.3 MB | image the agent made to look at |
| 0:00 | [mall.png](work/mall.png) | 2.1 MB | image the agent made to look at |
| 0:00 | [p5.png](work/p5.png) | 3 KB | image the agent made to look at |
| 0:09 | [b.py](work/b.py) | 0 KB | 20 lines |
| 0:28 | [c.py](work/c.py) | 0 KB | 17 lines |
| 0:47 | [d.py](work/d.py) | 1 KB | 25 lines |
| 1:07 | [feat.py](work/feat.py) | 1 KB | 34 lines |
| 1:29 | [m1.py](work/m1.py) | 2 KB | 55 lines |
| 1:32 | m1.npz | 70.1 MB | not included (large cache) |
| 1:32 | [m1v.png](work/m1v.png) | 375 KB | image the agent made to look at |
| 1:43 | [v.py](work/v.py) | 0 KB | 8 lines |
| 1:43 | [v.png](work/v.png) | 1.5 MB | image the agent made to look at |
| 3:00 | [sz.py](work/sz.py) | 1 KB | 25 lines |
| 4:32 | [dec.py](work/dec.py) | 2 KB | 60 lines |
| 4:32 | [t1.py](work/t1.py) | 0 KB | 7 lines |
| 5:13 | [dec2.py](work/dec2.py) | 2 KB | 61 lines |
| 5:13 | [run1.py](work/run1.py) | 0 KB | 9 lines |
| 7:18 | [v2.py](work/v2.py) | 0 KB | 13 lines |
| 7:22 | [g.png](work/g.png) | 574 KB | image the agent made to look at |
| 7:22 | [big.png](work/big.png) | 396 KB | image the agent made to look at |
| 10:59 | r1.pkl | 121 KB | not included (large cache) |
| 10:59 | [s1.py](work/s1.py) | 0 KB | 7 lines |
| 12:27 | [sz3.py](work/sz3.py) | 0 KB | 1 lines |
| 12:27 | [sz2.py](work/sz2.py) | 2 KB | 47 lines |
| 14:44 | [dec3.py](work/dec3.py) | 2 KB | 44 lines |
| 14:44 | [p1.py](work/p1.py) | 0 KB | 8 lines |
| 15:07 | [v3.py](work/v3.py) | 0 KB | 7 lines |
| 15:09 | [v3.png](work/v3.png) | 13 KB | image the agent made to look at |
| 15:28 | [dec4.py](work/dec4.py) | 1 KB | 27 lines |
| 15:28 | [run2.py](work/run2.py) | 0 KB | 18 lines |
| 22:57 | r2.pkl | 354 KB | not included (large cache) |
| 22:57 | [run2.log](work/run2.log) | 0 KB | 2 lines |
| 24:45 | [s2.py](work/s2.py) | 0 KB | 13 lines |
| 25:25 | [marg.py](work/marg.py) | 1 KB | 41 lines |
| 25:25 | [run3.py](work/run3.py) | 0 KB | 24 lines |
| 25:30 | m3.pkl | 41.2 MB | not included (large cache) |
| 25:43 | [pair.py](work/pair.py) | 0 KB | 23 lines |
| 25:56 | [e.py](work/e.py) | 0 KB | 5 lines |
| 26:12 | [pr1.py](work/pr1.py) | 1 KB | 37 lines |
| 26:19 | Js.npy | 61.7 MB | not included (large cache) |
| 26:19 | [an.py](work/an.py) | 0 KB | 9 lines |
| 26:28 | [h1.py](work/h1.py) | 0 KB | 16 lines |
| 26:30 | [h1.png](work/h1.png) | 40 KB | image the agent made to look at |
| 26:36 | [h2.py](work/h2.py) | 0 KB | 6 lines |
| 27:10 | [h3.py](work/h3.py) | 0 KB | 12 lines |
| 27:10 | [h4.py](work/h4.py) | 0 KB | 12 lines |
| 27:21 | [e2.py](work/e2.py) | 0 KB | 12 lines |
| 27:21 | [pr2.py](work/pr2.py) | 1 KB | 39 lines |
| 27:25 | J6.npy | 10.3 MB | not included (large cache) |
| 27:33 | [h5.py](work/h5.py) | 0 KB | 11 lines |
| 28:10 | [shape.py](work/shape.py) | 0 KB | 18 lines |
| 28:10 | [sh1.py](work/sh1.py) | 1 KB | 41 lines |
| 29:56 | [lay.py](work/lay.py) | 1 KB | 18 lines |
| 30:29 | [e3.py](work/e3.py) | 1 KB | 38 lines |
| 30:48 | [run4.py](work/run4.py) | 1 KB | 36 lines |
| 40:08 | r4.pkl | 3.5 MB | not included (large cache) |
| 40:08 | [r4.log](work/r4.log) | 0 KB | 5 lines |
| 42:18 | [e4.py](work/e4.py) | 1 KB | 34 lines |
| 43:17 | [e5.py](work/e5.py) | 0 KB | 10 lines |
| 44:00 | [g2.py](work/g2.py) | 0 KB | 7 lines |
| 44:27 | [e6.py](work/e6.py) | 1 KB | 34 lines |
| 45:46 | [prof.py](work/prof.py) | 0 KB | 9 lines |
| 46:15 | [e7.py](work/e7.py) | 1 KB | 44 lines |
| 46:15 | [core_old.py](work/core_old.py) | 5 KB | 137 lines |
| 47:06 | [e8.py](work/e8.py) | 1 KB | 30 lines |
| 47:33 | [e9.py](work/e9.py) | 1 KB | 23 lines |
| 47:44 | [g1.py](work/g1.py) | 0 KB | 11 lines |
| 48:04 | [g1.png](work/g1.png) | 29 KB | image the agent made to look at |
| 48:04 | g1.pkl | 0 KB | not included (large cache) |
| 48:21 | [look.py](work/look.py) | 2 KB | 63 lines |
| 48:21 | [g3.py](work/g3.py) | 0 KB | 5 lines |
| 49:28 | g3.pkl | 1 KB | not included (large cache) |
| 49:28 | [g3.png](work/g3.png) | 55 KB | image the agent made to look at |
| 50:19 | [e10.py](work/e10.py) | 1 KB | 30 lines |
| 50:19 | [g4.py](work/g4.py) | 0 KB | 8 lines |
| 50:57 | g4.pkl | 1 KB | not included (large cache) |
| 50:57 | [g4.png](work/g4.png) | 73 KB | image the agent made to look at |
| 51:21 | [seeds.py](work/seeds.py) | 1 KB | 24 lines |
| 53:18 | [beam.py](work/beam.py) | 4 KB | 108 lines |
| 53:18 | [w1.py](work/w1.py) | 0 KB | 11 lines |
| 54:32 | w1.pkl | 1 KB | not included (large cache) |
| 54:32 | [w1.png](work/w1.png) | 47 KB | image the agent made to look at |
| 54:41 | [grow.py](work/grow.py) | 8 KB | 210 lines |
| 54:41 | [w2.py](work/w2.py) | 0 KB | 10 lines |
| 54:41 | [w1f.py](work/w1f.py) | 0 KB | 4 lines |
| 60:50 | w2.pkl | 16 KB | not included (large cache) |
| 60:50 | [w2.png](work/w2.png) | 617 KB | image the agent made to look at |
| 61:18 | [lab.py](work/lab.py) | 0 KB | 10 lines |
| 61:22 | [a.png](work/a.png) | 501 KB | image the agent made to look at |
| 61:26 | [b.png](work/b.png) | 679 KB | image the agent made to look at |
| 61:47 | [m1a.py](work/m1a.py) | 1 KB | 24 lines |
| 62:11 | [merge.py](work/merge.py) | 0 KB | 18 lines |
| 62:16 | t1.pkl | 15 KB | not included (large cache) |
| 62:16 | [t1.png](work/t1.png) | 139 KB | image the agent made to look at |
| 62:23 | [w3.py](work/w3.py) | 0 KB | 8 lines |
| 67:52 | w3.pkl | 23 KB | not included (large cache) |
| 67:52 | [w3.png](work/w3.png) | 209 KB | image the agent made to look at |
| 68:13 | [tx.py](work/tx.py) | 1 KB | 22 lines |
| 68:26 | [t2.py](work/t2.py) | 1 KB | 11 lines |
| 68:40 | [t3.py](work/t3.py) | 0 KB | 11 lines |
| 68:44 | [c.png](work/c.png) | 396 KB | image the agent made to look at |
| 69:16 | [t4.py](work/t4.py) | 1 KB | 25 lines |
| 69:27 | [t5.py](work/t5.py) | 0 KB | 17 lines |
| 69:49 | [t6.py](work/t6.py) | 0 KB | 17 lines |
| 70:20 | [w4.py](work/w4.py) | 0 KB | 9 lines |
| 71:13 | w4.pkl | 24 KB | not included (large cache) |
| 71:13 | [w4.png](work/w4.png) | 217 KB | image the agent made to look at |
| 71:27 | [c1.py](work/c1.py) | 0 KB | 16 lines |
| 71:40 | [known.py](work/known.py) | 3 KB | 61 lines |
| 71:40 | [w5.py](work/w5.py) | 0 KB | 11 lines |
| 72:28 | w5.pkl | 27 KB | not included (large cache) |
| 72:28 | [w5.png](work/w5.png) | 244 KB | image the agent made to look at |
| 72:43 | [c2.py](work/c2.py) | 1 KB | 17 lines |
| 73:07 | [c3.py](work/c3.py) | 0 KB | 16 lines |
| 73:21 | [w6.py](work/w6.py) | 0 KB | 22 lines |
| 74:27 | w6.pkl | 29 KB | not included (large cache) |
| 74:27 | [w6.png](work/w6.png) | 267 KB | image the agent made to look at |
| 74:44 | [d1.py](work/d1.py) | 0 KB | 10 lines |
| 75:00 | [full.py](work/full.py) | 1 KB | 35 lines |
| 77:10 | [snap.py](work/snap.py) | 2 KB | 48 lines |
| 77:10 | [w7.py](work/w7.py) | 0 KB | 6 lines |
| 78:58 | w7.pkl | 30 KB | not included (large cache) |
| 78:58 | [w7.png](work/w7.png) | 270 KB | image the agent made to look at |
| 79:15 | [hyp.py](work/hyp.py) | 2 KB | 43 lines |
| 79:28 | [g8.py](work/g8.py) | 0 KB | 11 lines |
| 79:31 | [g8.png](work/g8.png) | 13 KB | image the agent made to look at |
| 80:02 | [hyp2.py](work/hyp2.py) | 2 KB | 50 lines |
| 80:02 | [d2.py](work/d2.py) | 0 KB | 8 lines |
| 80:06 | [d.png](work/d.png) | 327 KB | image the agent made to look at |
| 80:21 | [d3.py](work/d3.py) | 1 KB | 12 lines |
| 80:38 | [w8.py](work/w8.py) | 0 KB | 14 lines |
| 84:04 | w8.pkl | 31 KB | not included (large cache) |
| 84:04 | [w8.png](work/w8.png) | 284 KB | image the agent made to look at |
| 84:17 | [d4.py](work/d4.py) | 1 KB | 17 lines |
| 84:39 | [b1.py](work/b1.py) | 0 KB | 11 lines |
| 85:01 | [b1.png](work/b1.png) | 1.1 MB | image the agent made to look at |
| 85:08 | [d5.py](work/d5.py) | 0 KB | 8 lines |
| 85:22 | [w9.py](work/w9.py) | 1 KB | 29 lines |
| 88:59 | w9.pkl | 33 KB | not included (large cache) |
| 88:59 | [w9.png](work/w9.png) | 296 KB | image the agent made to look at |
| 89:18 | [un.py](work/un.py) | 0 KB | 10 lines |
| 89:22 | [d6.py](work/d6.py) | 0 KB | 11 lines |
| 89:37 | [r1.py](work/r1.py) | 0 KB | 15 lines |
| 90:02 | [rule.py](work/rule.py) | 2 KB | 60 lines |
| 90:02 | [w10.py](work/w10.py) | 0 KB | 14 lines |
| 92:14 | w10.pkl | 35 KB | not included (large cache) |
| 92:14 | [w10.png](work/w10.png) | 318 KB | image the agent made to look at |
| 92:23 | [gr.py](work/gr.py) | 0 KB | 12 lines |
| 92:53 | [w11.py](work/w11.py) | 0 KB | 15 lines |
| 96:21 | w11.pkl | 35 KB | not included (large cache) |
| 96:21 | [w11.png](work/w11.png) | 311 KB | image the agent made to look at |
| 96:37 | [cal.py](work/cal.py) | 1 KB | 19 lines |
| 96:54 | [core.py](work/core.py) | 7 KB | 178 lines |
| 96:54 | [chk.py](work/chk.py) | 0 KB | 19 lines |
| 97:07 | [prune.py](work/prune.py) | 1 KB | 27 lines |
| 98:02 | w12.pkl | 35 KB | not included (large cache) |
| 98:02 | [w12.png](work/w12.png) | 318 KB | image the agent made to look at |
| 98:15 | [bd.py](work/bd.py) | 0 KB | 19 lines |
| 98:19 | [out.py](work/out.py) | 0 KB | 22 lines |
| 98:33 | [re.py.txt](work/re.py.txt) | 0 KB | 0 lines |
| 98:33 | [rend.py](work/rend.py) | 0 KB | 12 lines |
| 98:58 | [bt.py](work/bt.py) | 1 KB | 27 lines |
| 99:36 | [w13.py](work/w13.py) | 0 KB | 13 lines |
| 100:35 | w13.pkl | 38 KB | not included (large cache) |
| 100:35 | [w13.png](work/w13.png) | 337 KB | image the agent made to look at |
| 101:16 | w14.pkl | 39 KB | not included (large cache) |
| 101:16 | [w14.png](work/w14.png) | 345 KB | image the agent made to look at |
| 104:18 | w15.pkl | 40 KB | not included (large cache) |
| 104:18 | [w15.png](work/w15.png) | 353 KB | image the agent made to look at |
| 104:29 | [ruin.py](work/ruin.py) | 3 KB | 79 lines |
| 107:02 | w16.pkl | 40 KB | not included (large cache) |
| 107:02 | [w16.png](work/w16.png) | 353 KB | image the agent made to look at |
| 107:10 | [hl.py](work/hl.py) | 0 KB | 6 lines |
| 116:24 | x1.pkl | 44 KB | not included (large cache) |
| 116:24 | [x1.png](work/x1.png) | 379 KB | image the agent made to look at |
| 116:25 | x2.pkl | 43 KB | not included (large cache) |
| 116:25 | [x2.png](work/x2.png) | 378 KB | image the agent made to look at |
| 125:58 | y2.pkl | 44 KB | not included (large cache) |
| 125:58 | [y2.png](work/y2.png) | 381 KB | image the agent made to look at |
| 126:02 | y1.pkl | 44 KB | not included (large cache) |
| 126:02 | [y1.png](work/y1.png) | 381 KB | image the agent made to look at |
| 126:11 | [b2.py](work/b2.py) | 0 KB | 6 lines |
| 126:43 | [bt2.py](work/bt2.py) | 1 KB | 29 lines |
| 127:16 | [bh.py](work/bh.py) | 1 KB | 38 lines |
| 154:43 | [f1.py](work/f1.py) | 1 KB | 42 lines |
| 156:42 | z0.pkl | 44 KB | not included (large cache) |
| 156:48 | [sa.py](work/sa.py) | 3 KB | 77 lines |
| 166:17 | z1.pkl | 51 KB | not included (large cache) |
| 166:17 | [z1.png](work/z1.png) | 446 KB | image the agent made to look at |
| 166:17 | z2.pkl | 50 KB | not included (large cache) |
| 166:17 | [z2.png](work/z2.png) | 441 KB | image the agent made to look at |
| 175:54 | w2_.pkl | 51 KB | not included (large cache) |
| 175:54 | [w2_.png](work/w2_.png) | 447 KB | image the agent made to look at |
| 175:54 | w1_.pkl | 51 KB | not included (large cache) |
| 175:54 | [w1_.png](work/w1_.png) | 446 KB | image the agent made to look at |
| 176:08 | [fin.py](work/fin.py) | 0 KB | 23 lines |
| 176:15 | final.pkl | 59 KB | not included (large cache) |
| 176:25 | [fin2.py](work/fin2.py) | 1 KB | 24 lines |
| 176:27 | feat.npz | 11.5 MB | not included (large cache) |
| 176:30 | final2.pkl | 59 KB | not included (large cache) |
