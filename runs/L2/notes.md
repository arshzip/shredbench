# L2 reconstruction notes

**Input:** 30 vertical strips, 33-34 px wide x 1010 px tall, all RGB (no alpha), identical background colour (250,248,240), apparently no noise and no lost material at the cuts (seams are pixel-exact).

**Method**
1. Code: measured per-strip ink extents. Every inked strip had ink from y~98 to y~946, so no strip was rotated 180 degrees (that would have shifted the extents). 5 strips had no dark ink at all (margins).
2. Code: computed left/right edge dissimilarity for every ordered pair of strips, in both normal and mirrored orientation (last column vs first column plus linear extrapolation). The best-match graph gave one clean 21-strip chain, all unmirrored.
3. Eyes: rendered the chain and the 4 remaining low-ink strips; read the text to place the first text strip (0ac615, holds the left margin and the first letters "N", "Cr", "Th", "pa"...) at the left and the three line-ending strips (4ceae0 "wo/elv", 0d589f "uld", 7388a3) at the right, confirmed by edge scores.
4. Code: the grey header rule starts at x=13 of the first text strip and ends at x=20 of blank strip c7e300, which places c7e300 right after 7388a3. With symmetric margins (2 blank strips + 13 px on each side = 79 px) the remaining 4 blank strips go 2 left, 2 right. The 4 fully blank strips are interchangeable; their order among themselves cannot be determined and does not affect the image.
5. Mirrored check: no strip needed flipping; text reads correctly everywhere. No foreign pieces: all 30 fit the page (total width exactly 1000 px), so discard is empty.

**Code vs eyes:** roughly 70% code (edge matching, ink extents, rule-line position), 30% eyes (montage inspection, reading the chain, placing the edge strips, final check).

**Hardest part:** placing the sparse edge strips and the blank margin strips, since edge matching is uninformative on near-empty columns; the header rule and text reading resolved it.

**Confidence:** 99% for the full reconstruction and transcription (only the arbitrary order of the 4 identical blank margin strips is unknowable).
