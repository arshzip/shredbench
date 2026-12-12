# L6 notes

**Pieces:** 937 RGBA chips (~40 px jittered-grid quads, irregular edges, alpha mask), random 90-degree rotations and mirrors, noise, some material lost at the cuts. Two pages are mixed: the main page (a ferry crossing log, "...the Night Ferry") and a distractor (a recipe page: "butter and sugar", "lemons if", "oven", "was copied from", "kitchen"...).

**Method**
- Code: For each of the 8 orientations of each piece, I extracted corner points and edge "staircase" profiles. Neighbouring pieces' cut profiles match almost exactly, so the geometry turned out to be the strongest signal. I also extracted ink profiles along each edge. I scored candidate pairs E-W and N-S (geometry + ink continuity) and kept the top 40 per side. Consistent 2x2 loops seeded clusters, which I grew with seam checks. Piece positions come from a least-squares solve of the pairwise offsets. Per-piece orientation classifiers (glyph statistics) were near chance, so I dropped them.
- Eyes: I set the orientation of each cluster by looking at renders of 4 candidate orientations. I guided the cluster merges by reading the text and checking candidate offsets with seam costs: heading, "Marigold, 14 March", "crate of oranges / west at", the item list, etc. I also removed wrong attachments: recipe-page clusters and an upside-down group that the automatic merge had joined.
- Roughly 60% code, 40% looking at images.

**Result:** 511 pieces placed in one connected page (the 3 heading pieces "he Ni" were placed by hand, with an approximate offset). The other 426 files are in "discard". That list holds the recipe distractor pieces, but also roughly 150-200 main-page pieces I could not place, mostly blank margin chips plus a few text chips (e.g. "cla", the "T" of the heading). Many blank margin chips inside the placed area are probably in the wrong cells, because blank pieces can only be placed by edge shape.

**Hardest:** the blank margin pieces (no content signal), orientation ambiguity on small text chips, separating the two pages (same font, paper and noise), and the text-heavy seams where lost material makes the content cost misleading.

**Confidence:** text body layout and transcription about 80%. Exact placement of all pieces about 40% (blank/margin regions are weak, and the discard list mixes distractors with unplaced main-page pieces).
