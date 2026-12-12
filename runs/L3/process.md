# L3: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 4 min 20 s
- Tool calls: 29
- Tokens used by the agent: 195,823
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L3](../../pieces/L3). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L3 is solved. The rebuilt page reads cleanly from top to bottom: "Notes from the Night Ferry", 19 lines in all.

- **The pieces:** all 100 are 100x101 rectangular chips that were never rotated or mirrored, so every piece has rot 0 and flip false. They fit together as a 10x10 grid making a 1000x1010 page. I found no pieces from another page, so the discard list is empty. The counts back this up: the 21 blank chips exactly fill the margins and the empty right-hand column.
- **Method:** code sorted the 79 pieces with text into the 10 grid rows, using the height at which text lines sit inside each piece. I then read each row at 2x zoom and put its pieces in order left to right by reading the word fragments across each cut. The order of the rows came from the story itself and from even line spacing. Code also matched the top-margin pieces to the tops of the title letters, found 3 near-blank chips carrying the grey line under the subtitle and placed them so that line runs unbroken, and built the outputs.
- **Code vs eyes:** roughly half and half. Comparing raw pixels along the cut edges was too unreliable to use for ordering.
- **Confidence:** 97%. Every piece with text is placed and the page reads continuously. The 18 completely blank chips can't be told apart, so their exact positions are arbitrary.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [montage.png](work/montage.png) | 191 KB | image the agent made to look at |
| 0:13 | [load.py](work/load.py) | 0 KB | 3 lines. |
| 0:29 | [cost.py](work/cost.py) | 1 KB | 18 lines. a right edge vs b left edge, with prediction |
| 0:36 | LR.npy | 78 KB | not included (large cache) |
| 0:36 | TB.npy | 78 KB | not included (large cache) |
| 0:36 | LRp.npy | 78 KB | not included (large cache) |
| 1:02 | [g_title.png](work/g_title.png) | 122 KB | image the agent made to look at |
| 1:19 | [show.py](work/show.py) | 0 KB | 11 lines. |
| 1:19 | [g1.png](work/g1.png) | 14 KB | image the agent made to look at |
| 1:24 | [one.png](work/one.png) | 6 KB | image the agent made to look at |
| 1:42 | [show2.py](work/show2.py) | 1 KB | 13 lines. |
| 1:42 | [a.png](work/a.png) | 75 KB | image the agent made to look at |
| 1:53 | [b.png](work/b.png) | 154 KB | image the agent made to look at |
| 2:07 | [c.png](work/c.png) | 182 KB | image the agent made to look at |
| 2:36 | [d.png](work/d.png) | 138 KB | image the agent made to look at |
| 3:42 | [build.py](work/build.py) | 2 KB | 46 lines. |
| 3:42 | [solution.json](solution.json) | 8 KB | final deliverable |
| 3:42 | [reconstruction.png](reconstruction.png) | 106 KB | final deliverable |
| 3:46 | [zoom.png](work/zoom.png) | 61 KB | image the agent made to look at |
| 4:00 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 4:00 | [notes.md](notes.md) | 2 KB | final deliverable |
