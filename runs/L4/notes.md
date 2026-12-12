# L4 reconstruction notes

## What the pieces were
256 rectangular RGB chips, about 63 px square (widths 62/63, heights 63/64). There was no alpha channel and no visible noise. Each chip was rotated by a multiple of 90 degrees and/or mirrored. 164 chips had text or marks; 92 were blank paper. Piece sizes turned out to be exact grid data: neighbours left and right always have the same height and alternating widths (62/63), and neighbours above and below have the same width. This fits a 16 x 16 grid cut at int(i*1000/16) by int(j*1010/16), which makes a 1000 x 1010 page with 64-px rows at indices 7 and 15. I found no material loss at the cuts, because strokes continue pixel for pixel across seams.

## Method (code plus eyes)
1. **Orientation** (code, then eyes): row/column ink projections gave text direction (0 vs 90). Up/down and mirroring came from glyph template matching, with templates bootstrapped from a few chips I checked by eye and grown iteratively. That fixed about a third of the chips with confidence. I set the rest from montages, mainly by catching mirrored or flipped text. A few subtitle chips were vertical flips that template matching had missed, and I fixed those by eye.
2. **Pairwise compatibility** (code): boundary-pixel dissimilarity, gated by exact size rules (same height, alternating width for left/right; same width for top/bottom) and by matching text baseline phase (38-px line pitch).
3. **Clustering** (code): Kruskal-style merging of mutual-best pairs, then cluster-level merging. This produced correct fragments of up to about 16 chips, plus some wrong merges.
4. **Final assembly** (mostly eyes, with code help): chips with the same height and the same baseline set make up one page row, so rows came out cleanly. I ordered the chips in each row by reading the English text, checked widths alternated, and stacked rows using baseline phase and reading. Small chips holding only ascender or descender tips (for example the "y" tail of "Ferry", the tops of "drifting", the bottoms of "We logged the") and the blank chips were placed by an assignment (Hungarian) on edge agreement and exact slot size. I then checked the result visually.

Split: about 45% code (features, compatibility, clustering, slot assignment, rendering) and 55% looking at montages and partial renders (orientation fixes, row ordering by reading, checking).

## Distractors
Every one of the 256 chips fits the 16 x 16 grid with seamless edges. That includes the two awkward mark-only chips, which turned out to be the "drifting" ascender tops and the tip of the "d" in "folded". So I discarded nothing. If any unrelated chips were mixed in, they must be blank margin chips that look the same as this page's blanks.

## Hardest parts
- Mirror and up/down detection on chips with little text. Generic heuristics were close to chance; glyph templates and eyeballing were needed.
- Pixel compatibility alone could not separate candidates well. Blank edges match each other trivially, and many chips share line positions. The grid-size constraint and reading the text were what made it solvable.
- Blank chips cannot be told apart, so their exact positions (and the rotations of chips with no content) are arbitrary within the blank area.

## Confidence
- Text layout and reading order: about 97%.
- Every text-bearing chip in its exact cell with the correct orientation: about 90%.
- Absolute page placement (content starting at column 0, row 0): about 75%. It depends on the inferred int() cut grid; a symmetric-margin reading would shift everything one column right.
- Positions of the 92 blank chips: essentially arbitrary.

Overall confidence in the reconstruction: 90%.
