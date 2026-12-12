# L1: how the agent worked

This is the visible working of the fresh Claude Opus agent that solved this level: the prompt it got, its own notes, its final report, and every file it created, in the order it created them. It is built from what the agent left on disk. The full tool-call transcript was not saved, so steps are shown through the scripts and images the agent wrote.

- Wall time: 0 min 43 s
- Tool calls: 7
- Tokens used by the agent: 148,413
- Prompt: [prompt.txt](prompt.txt). Inputs: [pieces/L1](../../pieces/L1). Answer: [solution.json](solution.json), [reconstruction.png](reconstruction.png), [transcription.txt](transcription.txt). Score: [score.json](score.json).

## The agent's final report

L1 is solved. The page is put back together in full and every word could be read.

- **What the pieces were:** 6 vertical strips, each 166-167 px wide and 1010 px tall. All were upright and none were mirrored. None came from a different page, so nothing was discarded. The rebuilt page is 1000 x 1010 px.
- **Method:** I looked at a side-by-side image of all the strips, and the title fragments gave a likely order. Code then scored how well each strip's edge matched the others and confirmed the order: 4d32, f43c, 63ce, a7a0, cac2, 2fe7. A final look at the rebuilt page showed the text runs cleanly across every cut.
- **The page:** "Notes from the Night Ferry", a ferry crossing log dated 14 March. It covers an abandoned rowing boat found at sea and a list of 4 items recovered from it.
- **Code vs eyes:** about 50/50.
- **Confidence:** 99%.

## The agent's own notes

See [notes.md](notes.md).

## Files the agent created, in order

Times are minutes and seconds after the agent's first file. Scripts and small images are in [work/](work/); large caches (pickles, numpy arrays) were left out of the repo.

| Time | File | Size | What it is |
|---|---|---|---|
| 0:00 | [montage.png](work/montage.png) | 111 KB | image the agent made to look at |
| 0:17 | [build.py](work/build.py) | 1 KB | 15 lines. |
| 0:17 | [solution.json](solution.json) | 1 KB | final deliverable |
| 0:17 | [reconstruction.png](reconstruction.png) | 106 KB | final deliverable |
| 0:26 | [transcription.txt](transcription.txt) | 1 KB | final deliverable |
| 0:26 | [notes.md](notes.md) | 1 KB | final deliverable |
