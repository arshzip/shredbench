# L1 reconstruction notes

**Input:** 6 PNG strips, each 166-167 x 1010 px, RGB (no alpha), all upright with no rotation or mirroring. None came from a different page, so nothing was discarded.

**Method:**
1. I made a side-by-side montage of all the strips and looked at it. Every strip was upright. The title fragments ("Not", "es from", "the Nigh", "t Ferry") gave the likely order.
2. A short Python script scored how well each strip's right edge matched each other strip's left edge (mean absolute grey difference). The best chain was 4d32 -> f43c -> 63ce -> a7a0 -> cac2 -> 2fe7, with scores of 9.3, 13.4, 14.1, 13.7 and 2.3, each the best match for its strip. The strip that holds the left margin and the one that holds the right margin are both blank at their outer edges, so their match scored 0. That match was ignored because the visible text fixes which end each strip belongs at.
3. Placed the strips edge to edge at y=0. The page came out 1000 px wide. The text reads cleanly across every cut.

**Code vs eyes:** About 50/50. One look at the montage gave the orientation and a candidate order. Code confirmed that order with edge scores and built the output. A final look at the reconstruction confirmed it.

**Hardest part:** Nothing was really hard. The only ambiguity was the margin-to-margin edge match, which scores perfectly but is meaningless.

**Confidence:** 99%
