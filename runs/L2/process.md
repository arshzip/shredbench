# L2: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 1 min 28 s
- Tool calls: 12
- Tokens used by the agent: 158,558
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L2](../../pieces/L2). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L2 is solved completely.

- **What the pieces were:** 30 vertical strips, each 33-34 px wide and 1010 px tall. None was rotated or mirrored, no foreign strips were mixed in, and no noise or material loss showed. The strips add up to exactly 1000 px of width, so "discard" is empty.
- **Method:** Code computed edge-match scores for every pair of strips, in both normal and mirrored form. That gave one clean chain of 21 text strips, all unmirrored. Ink-height checks ruled out any 180-degree rotation. Reading the montage placed the 4 sparse strips at the line starts and ends. The grey rule under the subtitle ends on one of the 5 blank strips, which put that strip after the last text strip. Equal margins (79 px each side) split the other 4 blank strips 2 left, 2 right.
- **Code vs eyes:** about 70% code (edge matching, ink extents, rule position) and 30% looking at images (reading the montage and chain, placing the margin strips, final check).
- **The page:** it reads cleanly in full: "Notes from the Night Ferry", a ferry crossing log with two paragraphs, a numbered list of four items and a closing sentence.
- **Confidence:** 99%. The 4 fully blank margin strips are identical, so their order among themselves can't be known, but it doesn't change the image.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [montage.png](work/montage.png) | 121 KB | image the agent made to look at |
| 0:10 | [an.py](work/an.py) | 0 KB | 8 lines. |
| 0:21 | [match.py](work/match.py) | 1 KB | 27 lines. predict boundary: use last col and first col, also gradient extrapolation |
| 0:21 | D.npy | 92 KB | not included (large cache) |
| 0:31 | [render.py](work/render.py) | 0 KB | 12 lines. |
| 0:31 | [chain.png](work/chain.png) | 99 KB | image the agent made to look at |
| 0:31 | [sparse.png](work/sparse.png) | 16 KB | image the agent made to look at |
| 0:57 | [build.py](work/build.py) | 1 KB | 16 lines. |
| 0:57 | [solution.json](solution.json) | 2 KB | final deliverable |
| 0:58 | [reconstruction.png](reconstruction.png) | 106 KB | final deliverable |
| 1:10 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 1:10 | [notes.md](notes.md) | 2 KB | final deliverable |
