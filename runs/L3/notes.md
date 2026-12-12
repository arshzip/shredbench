# L3 reconstruction notes

**Result:** 100 pieces, all 100x101 RGB chips, all upright (rot 0, no flip). They form a 10 x 10 grid (1000 x 1010 page). No pieces discarded.

**Method**
1. Code: loaded all pieces, checked size/mode/background colour (identical everywhere, so no distinguishing distractor background), found 21 pieces with no dark ink.
2. Code: for each piece computed the vertical "text band" profile (rows containing ink). Pieces in the same grid row share identical band offsets, so this split the 79 inked pieces into 10 row groups (title row, 7 body/list rows, a top-margin row whose only ink is the tops of the title letters at the bottom edge, and the closing row).
3. Eyes: viewed each row group at 2x and ordered the pieces left-to-right by reading the word fragments across seams (e.g. "Th|e Mari|gold left| the eas|tern pie|r at 11:4|42 with n|nineteen"). The column-0 piece of each row is the one with text only at its right edge (80 px left margin).
4. Vertical order: from the narrative plus line-pitch consistency (38 px line pitch, 60 px across paragraph breaks, 101 px row height, so no vertical material appears lost).
5. Code: the 7 top-margin pieces were assigned to title columns by an exhaustive permutation matching their bottom row against the title row's top row.
6. Code: among the "blank" pieces, 3 contain the grey subtitle rule (y=85-86); they were placed at title-row columns 7-9 so the rule runs continuously from x=80 to x=920. The remaining 18 truly blank pieces fill margin cells (column 9 and empty cells right of short lines); their exact positions are interchangeable and cannot be determined from content.
7. Edge-difference costs were computed but were noisy (equal-cost blank neighbours), so they were used only as a sanity check.

**Code vs eyes:** roughly 50/50 - code for grouping into rows, margin matching and building outputs; eyes for left-to-right ordering and verifying the final page.

**Hardest part:** realising the page is 10 columns wide (rightmost column all blank) so that the 21 blank chips account exactly for the margins, and locating the 3 near-blank pieces that carry the subtitle underline. Also: the title montage was easy to misread at low zoom; zooming was needed.

**Distractors:** none found - every inked piece fits the single page's text and the counts work out exactly (100 = 10 x 10).

**Confidence:** 97% for all inked pieces (text reads perfectly continuously); exact placement of the 18 fully blank pieces is arbitrary (indistinguishable).
