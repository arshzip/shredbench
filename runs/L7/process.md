# L7: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 69 min 0 s
- Tool calls: 86
- Tokens used by the agent: 263,206
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L7](../../pieces/L7). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L7 was not solved. The page was not reassembled and no text was recovered.

- **solution.json:** lists all 2400 pieces. A few local merges are kept, but nearly all pieces sit in a filler grid layout. The discard list is empty because I found no reliable way to spot the distractor page's pieces.
- **The pieces:** 2400 chips of about 20x20 px with wobbly edges. Each is rotated and/or mirrored, and each has its own brightness, tint and noise level. About a third carry ink.
- **Method (about 85% code, 15% eyes):** I compared the edges of every piece against every other piece in all 8 orientations, in three variants (shift-tolerant, corner-aligned equal-length, and brightness-normalised). I then joined pieces into clusters, starting with the most confident matches, and also tried building strips and matching with free offsets. I looked at montages of the title pieces, the rule pieces and candidate pairs. Each full comparison pass took 7 to 15 minutes.
- **Why it failed:** the best edge match was rarely better than the runner-up (median best/second ratio about 1.0); about two-thirds of the chips are blank and the per-piece brightness changes remove any shading clue; the cut pattern was never pinned down; the clusters mixed text running in different directions.
- **Confidence:** about 1%; nothing readable was transcribed.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [load.py](work/load.py) | 0 KB | 10 lines. |
| 0:00 | P.pkl | 14.8 MB | not included (large cache) |
| 0:13 | [mont.py](work/mont.py) | 1 KB | 14 lines. |
| 0:13 | [m0.png](work/m0.png) | 241 KB | image the agent made to look at |
| 0:46 | [shapes.png](work/shapes.png) | 86 KB | image the agent made to look at |
| 0:54 | bgstats.npy | 75 KB | not included (large cache) |
| 0:59 | [h2.png](work/h2.png) | 2 KB | image the agent made to look at |
| 2:44 | [desc.py](work/desc.py) | 1 KB | 39 lines. |
| 2:46 | desc.npz | 19.8 MB | not included (large cache) |
| 3:03 | [cost.py](work/cost.py) | 2 KB | 43 lines. query right side (sign=+1) vs candidate left side; or query left vs candidate right (sign=-1) |
| 7:03 | [dgroup.py](work/dgroup.py) | 1 KB | 16 lines. |
| 9:03 | [pc.py](work/pc.py) | 1 KB | 23 lines. |
| 9:11 | [asm.py](work/asm.py) | 1 KB | 35 lines. |
| 9:27 | [merge.py](work/merge.py) | 2 KB | 53 lines. |
| 9:35 | [render.py](work/render.py) | 1 KB | 27 lines. |
| 18:51 | [m1.png](work/m1.png) | 111 KB | image the agent made to look at |
| 34:25 | cost.npz | 3.5 MB | not included (large cache) |
| 34:35 | edges.pkl | 1.2 MB | not included (large cache) |
| 34:40 | clusters.pkl | 72 KB | not included (large cache) |
| 34:42 | [c456.png](work/c456.png) | 87 KB | image the agent made to look at |
| 34:42 | [c232.png](work/c232.png) | 86 KB | image the agent made to look at |
| 34:42 | [c2118.png](work/c2118.png) | 77 KB | image the agent made to look at |
| 34:42 | [c306.png](work/c306.png) | 98 KB | image the agent made to look at |
| 34:57 | [pairs.py](work/pairs.py) | 1 KB | 29 lines. |
| 34:57 | [pairs1.png](work/pairs1.png) | 112 KB | image the agent made to look at |
| 34:57 | [pairs2.png](work/pairs2.png) | 114 KB | image the agent made to look at |
| 35:16 | [free.py](work/free.py) | 1 KB | 18 lines. |
| 45:35 | inks.npy | 19 KB | not included (large cache) |
| 45:46 | [pairs2.py](work/pairs2.py) | 1 KB | 24 lines. B row (y-dl) in B side coords aligns to A side row y: B_top_side = A_top_side + dl |
| 45:46 | [p2a.png](work/p2a.png) | 122 KB | image the agent made to look at |
| 46:16 | [chain.py](work/chain.py) | 2 KB | 57 lines. |
| 46:20 | chains.pkl | 64 KB | not included (large cache) |
| 46:25 | [rchain.py](work/rchain.py) | 1 KB | 20 lines. |
| 46:25 | [ch1.png](work/ch1.png) | 167 KB | image the agent made to look at |
| 46:35 | [bold.png](work/bold.png) | 104 KB | image the agent made to look at |
| 46:46 | [freepair.py](work/freepair.py) | 1 KB | 16 lines. A row y aligned with B row y-s |
| 47:30 | [title.png](work/title.png) | 43 KB | image the agent made to look at |
| 47:57 | [rules.png](work/rules.png) | 84 KB | image the agent made to look at |
| 48:38 | [rule7.png](work/rule7.png) | 25 KB | image the agent made to look at |
| 49:01 | [desc2.py](work/desc2.py) | 2 KB | 36 lines. |
| 49:01 | [cost2.py](work/cost2.py) | 2 KB | 38 lines. |
| 49:04 | desc2.npz | 12.6 MB | not included (large cache) |
| 49:13 | [pc2.py](work/pc2.py) | 1 KB | 18 lines. |
| 60:04 | [merge2.py](work/merge2.py) | 2 KB | 53 lines. |
| 60:04 | [asm2.py](work/asm2.py) | 1 KB | 35 lines. |
| 63:49 | [cost2.log](work/cost2.log) | 0 KB | run log |
| 63:49 | cost2.npz | 3.3 MB | not included (large cache) |
| 63:52 | edges2.pkl | 902 KB | not included (large cache) |
| 63:54 | clusters2.pkl | 77 KB | not included (large cache) |
| 63:57 | [d788.png](work/d788.png) | 188 KB | image the agent made to look at |
| 63:57 | [d1163.png](work/d1163.png) | 136 KB | image the agent made to look at |
| 63:57 | [d751.png](work/d751.png) | 144 KB | image the agent made to look at |
| 64:33 | [desc3.py](work/desc3.py) | 2 KB | 36 lines. |
| 64:33 | [cost3.py](work/cost3.py) | 2 KB | 39 lines. |
| 64:34 | bg.npy | 10 KB | not included (large cache) |
| 64:36 | desc3.npz | 12.6 MB | not included (large cache) |
| 64:37 | [c3_0.log](work/c3_0.log) | 0 KB | run log |
| 64:37 | [c3_1.log](work/c3_1.log) | 0 KB | run log |
| 64:37 | [c3_2.log](work/c3_2.log) | 0 KB | run log |
| 64:37 | [c3_3.log](work/c3_3.log) | 0 KB | run log |
| 66:53 | cost3_3.npz | 1.6 MB | not included (large cache) |
| 66:54 | cost3_0.npz | 1.6 MB | not included (large cache) |
| 66:54 | cost3_1.npz | 1.6 MB | not included (large cache) |
| 66:57 | cost3_2.npz | 1.6 MB | not included (large cache) |
| 67:05 | cost3.npz | 3.3 MB | not included (large cache) |
| 67:14 | [pc3.py](work/pc3.py) | 1 KB | 18 lines. |
| 67:14 | [asm3.py](work/asm3.py) | 1 KB | 29 lines. |
| 67:15 | edges3.pkl | 1.1 MB | not included (large cache) |
| 67:23 | [top3.py](work/top3.py) | 1 KB | 20 lines. |
| 67:23 | [qs.txt](work/qs.txt) | 0 KB | text output |
| 67:24 | [t3.png](work/t3.png) | 68 KB | image the agent made to look at |
| 67:39 | [free3.py](work/free3.py) | 1 KB | 23 lines. |
| 67:50 | [free.png](work/free.png) | 27 KB | image the agent made to look at |
| 67:57 | [merge3.py](work/merge3.py) | 2 KB | 53 lines. |
| 67:58 | clusters3.pkl | 42 KB | not included (large cache) |
| 68:02 | [tmp.png](work/tmp.png) | 2 KB | image the agent made to look at |
| 68:02 | [cl3.png](work/cl3.png) | 100 KB | image the agent made to look at |
| 68:14 | [solution.json](solution.json) | 159 KB | final deliverable |
| 68:15 | [reconstruction.png](reconstruction.png) | 2.1 MB | final deliverable |
| 68:28 | [transcription.txt](transcription.txt) | 0 KB | final deliverable |
| 68:28 | [notes.md](notes.md) | 3 KB | final deliverable |
