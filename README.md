# An Improved Upper Bound for Isosceles Triples in Planar Point Sets

Research manuscript by Wesley Wan concerning Erdős Problem #1087.

**Zenodo records:**

- **Current version (December 10, 2026):** [10.5281/zenodo.25069036](https://doi.org/10.5281/zenodo.25069036).
- **Previous version (December 9, 2026; AI referee-reviewed):** [10.5281/zenodo.25028118](https://doi.org/10.5281/zenodo.25028118).
- **Cite all versions (concept DOI):** [10.5281/zenodo.25028117](https://doi.org/10.5281/zenodo.25028117).

## Current manuscript

The LaTeX revision is dated December 10, 2026. It incorporates the clarifications requested in the review of the December 9 version (publication repository commit `bbc3335`).

## Results

For an arbitrary set of n distinct planar points, the manuscript presents an upper bound of O(n^(17/8) log^(1/8)(2n)) for apex-distinguished isosceles triples, and O(n^(25/8) log^(1/8)(2n)) for four-element subsets containing a repeated distance. It also discusses a little-o refinement using an external weak pinned-distance theorem.

**Review status:** The December 9 manuscript received two independent AI referee readings that reported no proof gaps ([public report](https://erdosproblemaday.com/submission/uhearb)). The December 10 revision has not itself received those referee readings. Independent human correctness and mathematical priority review remain pending. This is not a peer-reviewed publication or a claim to a complete solution of Problem #1087.

## Files

- `main.tex`: current December 10 self-contained LaTeX manuscript with bibliography and AI-assistance disclosure.
- [`main.pdf`](main.pdf): compiled PDF of the revised December 10 manuscript.
- `check_exponents.py`: exact rational arithmetic checks for supporting exponent calculations.

The accompanying manuscript contains the geometric proofs. The arithmetic checks do not verify those proofs or establish originality.

## Reproduction

Compile `main.tex` twice using pdfLaTeX, or upload it to Overleaf and recompile. No separate bibliography or figures are required.

Run the arithmetic checks with Python 3 (standard library only):

```sh
python3 check_exponents.py
```

The manuscript is based on research checkpoint `7201e90` in the author's separate private research repository. Unfinished experiments and the private repository history are not included here.

## Disclosure

Generative AI was used substantially in the mathematical exploration, proof development, computational checks, and manuscript preparation. See the manuscript's Acknowledgments and AI Disclosure section for details. Author contributions and submission-policy eligibility should be confirmed by the author before submission to an external venue.
