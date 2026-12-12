# L5: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 9 min 0 s
- Tool calls: 51
- Tokens used by the agent: 220,448
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L5](../../pieces/L5). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L5 is solved. I rebuilt the whole page as a 16 x 16 grid of 256 pieces (about 986 x 995 px). I set the other 128 pieces aside as coming from a different page: some of them carry text that is not on this page (e.g. "was co...").

- **Method:** The code found each piece's 4 corners and sides from its transparent outline, then compared every side with every other side in all 8 rotations and mirrorings. Neighbouring sides usually turned out to have exactly the same shape and length, which gave about 434 exact pairs. Piling pieces together along those pairs, and refusing any join that overlapped, gave a 251-piece grid with 5 holes. The 5 missing pieces had lost a little more edge material; for each hole one leftover piece clearly fit its neighbours best. One overall 90-degree turn, chosen by eye, made the text upright.
- **Code vs eyes:** about 90% code, 10% eyes. I looked at montages to understand the pieces, to find a bug in my rotation handling, to choose the final turn, and to check and transcribe the page. I placed no piece by eye.
- **Confidence:** about 95% in the reconstruction and 98% in the transcription.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [montage.py](work/montage.py) | 1 KB | 17 lines. |
| 0:00 | [m0.png](work/m0.png) | 184 KB | image the agent made to look at |
| 0:16 | [m1.png](work/m1.png) | 95 KB | image the agent made to look at |
| 0:27 | [corners.py](work/corners.py) | 1 KB | 17 lines. corners: extremes of x+y, x-y |
| 0:27 | corners.pkl | 82 KB | not included (large cache) |
| 0:29 | [big.png](work/big.png) | 70 KB | image the agent made to look at |
| 1:06 | [feat.py](work/feat.py) | 2 KB | 46 lines. |
| 1:06 | [cornercheck.png](work/cornercheck.png) | 48 KB | image the agent made to look at |
| 1:31 | [sides.py](work/sides.py) | 2 KB | 43 lines. |
| 1:32 | sides.pkl | 1.8 MB | not included (large cache) |
| 1:32 | feat.pkl | 10.5 MB | not included (large cache) |
| 1:57 | [pair.py](work/pair.py) | 1 KB | 21 lines. |
| 2:02 | pair.pkl | 144.0 MB | not included (large cache) |
| 2:07 | [eval1.py](work/eval1.py) | 1 KB | 18 lines. |
| 2:14 | [eval2.py](work/eval2.py) | 0 KB | 13 lines. |
| 2:35 | [assemble.py](work/assemble.py) | 3 KB | 69 lines. |
| 3:08 | [c0s.png](work/c0s.png) | 268 KB | image the agent made to look at |
| 3:44 | [pairtest.py](work/pairtest.py) | 1 KB | 29 lines. |
| 4:48 | [orient.py](work/orient.py) | 1 KB | 36 lines. exclude gray rule pixels (150,150,160)? keep dark only for text direction: lines horizontal => rows profile has strong variation & columns smoother |
| 4:48 | orient.pkl | 44 KB | not included (large cache) |
| 5:28 | [states.py](work/states.py) | 3 KB | 59 lines. For each piece and each (rot,flip) compute upright image and corners. find state (m,s) giving this rot/flip |
| 5:35 | states.pkl | 15.4 MB | not included (large cache) |
| 5:44 | [render.py](work/render.py) | 3 KB | 73 lines. |
| 5:45 | [pt0.png](work/pt0.png) | 4 KB | image the agent made to look at |
| 5:45 | [pt1.png](work/pt1.png) | 2 KB | image the agent made to look at |
| 5:45 | [pt2.png](work/pt2.png) | 3 KB | image the agent made to look at |
| 5:45 | [pt3.png](work/pt3.png) | 4 KB | image the agent made to look at |
| 5:45 | [pt4.png](work/pt4.png) | 4 KB | image the agent made to look at |
| 5:45 | [pt5.png](work/pt5.png) | 4 KB | image the agent made to look at |
| 5:45 | [pt6.png](work/pt6.png) | 3 KB | image the agent made to look at |
| 5:45 | [pt7.png](work/pt7.png) | 3 KB | image the agent made to look at |
| 5:45 | [pt8.png](work/pt8.png) | 3 KB | image the agent made to look at |
| 5:45 | [pt9.png](work/pt9.png) | 2 KB | image the agent made to look at |
| 5:45 | [pt10.png](work/pt10.png) | 3 KB | image the agent made to look at |
| 5:45 | [pt11.png](work/pt11.png) | 2 KB | image the agent made to look at |
| 5:45 | [pairs.png](work/pairs.png) | 32 KB | image the agent made to look at |
| 5:52 | clusters.pkl | 12 KB | not included (large cache) |
| 5:53 | [c0.png](work/c0.png) | 67 KB | image the agent made to look at |
| 6:12 | [calib.py](work/calib.py) | 1 KB | 15 lines. |
| 6:40 | [robust.py](work/robust.py) | 1 KB | 24 lines. |
| 6:46 | robust.pkl | 72.0 MB | not included (large cache) |
| 6:55 | [hole.py](work/hole.py) | 1 KB | 25 lines. |
| 7:12 | [kruskal.py](work/kruskal.py) | 3 KB | 75 lines. |
| 7:12 | kclusters.pkl | 6 KB | not included (large cache) |
| 7:16 | kcl_0.5.pkl | 6 KB | not included (large cache) |
| 7:16 | kcl_1.0.pkl | 6 KB | not included (large cache) |
| 7:16 | kcl_2.0.pkl | 6 KB | not included (large cache) |
| 7:16 | kcl_1000000000.0.pkl | 6 KB | not included (large cache) |
| 7:23 | [k0.png](work/k0.png) | 229 KB | image the agent made to look at |
| 7:23 | [k0s.png](work/k0s.png) | 268 KB | image the agent made to look at |
| 7:35 | [fill.py](work/fill.py) | 1 KB | 26 lines. |
| 7:46 | [final.py](work/final.py) | 1 KB | 25 lines. rotate CCW 90 = 3x CW |
| 7:46 | page_grid.pkl | 4 KB | not included (large cache) |
| 7:51 | [solution.json](solution.json) | 23 KB | final deliverable |
| 7:51 | [build.py](work/build.py) | 1 KB | 12 lines. |
| 7:51 | [reconstruction.png](reconstruction.png) | 116 KB | final deliverable |
| 7:57 | [x1.png](work/x1.png) | 5 KB | image the agent made to look at |
| 7:57 | [x3.png](work/x3.png) | 1 KB | image the agent made to look at |
| 7:57 | [x.png](work/x.png) | 5 KB | image the agent made to look at |
| 8:21 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 8:21 | [notes.md](notes.md) | 3 KB | final deliverable |
