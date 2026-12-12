# L5 reconstruction notes

**Result:** 256 pieces placed as a complete 16 x 16 grid (page about 986 x 995 px); 128 pieces discarded as belonging to a different page. The page reads cleanly from top to bottom ("Notes from the Night Ferry").

## Method
1. **Corners and sides (code).** For each piece I traced the alpha outline with OpenCV, took the four corners as the largest-area quadrilateral on the convex hull, and split the outline into 4 sides. For each side I recorded its chord length, a 24-point profile of how far the edge bows away from the chord, and the ink just inside the edge.
2. **Pairwise side costs (code).** I compared every side with every other side (1,536 x 1,536) in both handedness parities, so mirrored pieces are handled too. **Key finding:** neighbouring sides usually match *exactly*, with length and profile difference both 0. About 434 exact pairs exist. My ink-strip comparison turned out to be noisy and was used only to order the merges.
3. **Assembly (code).** Each piece starts as its own cluster. Clusters are merged Kruskal-style along the exact-geometry edges. Each merge applies one of the 8 grid symmetries plus a shift, and is rejected if any cell overlaps. This produced one cluster of 251 pieces: a 16 x 16 grid with 5 holes.
4. **Holes (code).** Each hole was filled by the leftover piece whose sides fit all of the hole's placed neighbours best. These 5 pieces had lost a little extra material, so their sides were about 1-2 px short and none matched exactly, but each was a clear winner.
5. **Orientation and positions.** I solved pixel positions by least squares, lining up shared corners. One global 90-degree rotation, chosen by eye, made the text upright.

## Code vs eyes
About 90% code, 10% eyes. I looked at montages to understand the pieces, at rendered clusters to debug a bug in my rotation mapping, and at the final page to choose the global rotation, check the result and transcribe it. I made no piece-by-piece placement by eye.

## Hardest parts
- About 40% of the pieces are blank margin or paper, so only their shape can place them.
- A side can match by coincidence: straight cuts with the same integer chord vector look identical. Requiring the whole grid to stay consistent (orientation plus no overlap) handled this.
- At first my state-to-(rot, flip) mapping was ambiguous and the clusters looked scrambled. Fixing it was what unlocked the solve.
- A few pieces had extra material loss and had no exact partners.

## Confidence
- Reconstruction: **about 95%**. The grid is complete and consistent, the text and rule lines run continuously, and the 128 leftovers include text that is not on this page (e.g. "was co...").
- Blank margin pieces: placement is the least certain part. Each one is fixed by exact shape matches, but a swapped look-alike would not be visible.
- Transcription: about 98%.
