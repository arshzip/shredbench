# L7 reconstruction notes

## Result
**I did not reconstruct the page.** `solution.json` lists all 2400 pieces. A small number of local merges are kept, but almost every piece ends up in a filler grid layout (34 px cells, packed in rows), not in its true position. `reconstruction.png` shows that layout, so it is not a readable page. The transcription is `[?]`: I can read individual letter fragments on pieces (body text in a serif face, a bold title face, some thin gray horizontal rules), but no line of the page. Discard list: empty. I did not find a reliable way to tell the distractor page's pieces apart from the real ones.

## What the input looked like
- 2400 RGBA chips, each about 20x20 px of content (8-32 px per side), with binary alpha and 1-px wobbly cut edges.
- Pieces are rotated and mirrored. Each piece has its own random brightness and tint (paper background varies from 230 to 253) and its own noise level (std about 3 to 20).
- About 1/3 of pieces carry ink. Body text has an x-height of roughly 7-8 px, so a single chip holds about one line-height of text. A larger bold title is spread over about 25 chips. There are about 53 chips containing parts of thin gray horizontal rules.

## Method (mostly code, about 85% code and 15% looking at montages)
1. Cropped each piece and built all 8 dihedral orientations. Extracted boundary descriptors for each side: intensity along the edge (later a 3-px band minimum), the edge-shape profile, and corner-based side length.
2. Computed pairwise edge compatibility for all 19,200 x 19,200 oriented sides, in 3 variants:
   - bounding-box-aligned with a ±3 px shift;
   - corner-aligned with equal side length;
   - brightness-normalised with a band minimum.
   I kept the top-10 candidates and checked best-buddy status and the ratio to the second-best candidate.
3. Ran a Kruskal-style cluster merge on a grid, tracking orientation with D4 group algebra. I also tried a 1-D chain or strip variant and free-offset (T-junction) matching.
4. Viewed montages, the title pieces, the gray-rule pieces and candidate pairs by eye to check the hypotheses.

## What went wrong / hardest part
- Even for ink-bearing edges, the best edge match was rarely clearly better than the second best: the median best/second ratio was about 1.0. Clusters mixed text directions, which shows the merges were wrong.
- Blank pieces (about 2/3 of the set) are interchangeable on content, and per-piece brightness jitter removes the background-gradient cue.
- I could not establish the cut geometry. The rule-line pieces show tops that are not aligned along a rule. Text chips had good matches on random sides rather than on two opposite sides. Title chips' true neighbours did not appear among the equal-length candidates. So neither the "global grid" model nor the "strips then cross-cut" model was confirmed, and every matcher I built rested on an unverified assumption.
- Each full pairwise pass took 7-15 minutes on 4 CPU cores, which limited how many hypotheses I could test.

## Confidence
Reconstruction: about 1%. Assume the piece placements and orientations are wrong. Transcription: nothing readable as page text.
