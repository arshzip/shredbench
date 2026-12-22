# Notes
**Method.** 937 chips with wavy edges, all rotated/mirrored.
1. Hand-labelled the upright orientation of ~23 text chips from a contact sheet, then template matching spread that to the other text chips (170 used as constraints).
2. Found that true neighbours have *exactly* complementary pixel edge profiles, with a constant strip lost between them. Side pairs were tested for zero-mismatch complementarity and scored by how unlikely a chance match was.
3. Grew the page as a grid (C++), requiring every placed neighbour to agree on the exact position, with one-step look-ahead. Then fixed the grid to 25x25 using the straight outer edges and filled the remaining slots.
4. Gap width (2 px) was chosen so that text baselines have an even 36 px pitch.

**Result.** 625 chips placed (full 25x25 grid, about 950x960 px), no overlaps, all four borders straight; 312 chips discarded as the other page.

**Code vs eyes.** About 90% code, 10% looking: orientation labels, checking partial clusters, spotting one bad orientation constraint ("3. A"), reading the final text.

**Hardest.** Nearly half the chips are blank; brightness turned out to be random per chip (useless), and ink rarely continues cleanly across the lost strip, so edge geometry had to do the work.

**Confidence.** 96%. Text is certain. The last ~30 slots were filled at low score thresholds, so a few blank chips with nearly flat edges could be swapped. There may also be a 1-2 px absolute offset.
