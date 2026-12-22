# Notes, L7

**Method**
- 2,400 irregular chips of about 20 px. Every chip needs one of 8 orientations. A constant 6 px strip is missing along every cut.
- I recognised the typeface by eye as DejaVu Serif and confirmed it by rendering text and matching it to chips: 25 px body, 22 px grey subtitle, 40 px bold title. The font came from the matplotlib package, which I pip-installed into `out/lib`. I also installed numba there. A small letter-bigram table was built from Python's own bundled pydoc text.
- A Viterbi decoder read the letters on each inked chip and gave its orientation and baseline.
- Neighbouring chips have exactly matching cut profiles, offset by the 6 px gap. I scored neighbours on cut profile plus text continuity, then grew clusters best-first with look-ahead and beam search.
- I read the clusters, merged them, and guessed missing words. Guessed words were kept only if the rendered line matched the chips almost to noise level. The known text was then used to place the remaining inked chips.
- Blank chips were placed by cut shape only, using simulated annealing.

**Code vs eyes**: about 85% code, 15% looking (choosing the font, spotting wrong joins, reading and completing sentences, choosing which clusters to merge).

**Hardest**: blank chips. About 1,500 of the 2,400 have no ink, and one or two cut edges rarely identify a chip uniquely.

**Known weak spots**
- 266 of the 1,920 placed chips were put in at the end only to fill holes. Many do not fit their neighbours, and some overlap. Treat them as guesses.
- The bottom of the page (below the last text line), the outer margins and the top right are mostly low confidence.
- The page size is an assumption (40 columns x 48 rows, about 1000 x 1212 px). I tested for page borders and found no clear answer.
- A stretch of the horizontal rule at the right is missing; some of its chips are probably in `discard`.
- `discard` holds 480 chips. The inked ones do not fit this page's text and look like another page. The blank ones there are simply what was left over, so some probably belong to this page.
- The comma after "finally" could be a full stop; both fit equally well and I chose by grammar.

**Confidence**
- Text and placement of the inked chips: about 97%.
- Blank chips between text lines: about 75%.
- Blank chips in margins and at the bottom: about 15-25%.
- Whole reconstruction: about 60%.
