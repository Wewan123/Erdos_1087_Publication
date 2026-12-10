# An Improved Upper Bound for Isosceles Triples in Planar Point Sets

Research manuscript by Wesley Wan concerning Erdős Problem #1087.

**Zenodo record:** [10.5281/zenodo.25028118](https://doi.org/10.5281/zenodo.25028118).

## Results presented in the draft

For an arbitrary set of n distinct planar points, the manuscript presents an upper bound of O(n^(17/8) log^(1/8)(2n)) for apex-distinguished isosceles triples, and O(n^(25/8) log^(1/8)(2n)) for four-element subsets containing a repeated distance. It also discusses a little-o refinement using an external weak pinned-distance theorem.

**Review status:** independent human correctness and mathematical priority review are pending. This archive is a research draft, not a peer-reviewed publication or a claim to a complete solution of Problem #1087.

## Files

- `main.tex`: self-contained LaTeX manuscript with bibliography and AI-assistance disclosure.
- `main.pdf`: earlier compiled draft; for the revised manuscript PDF, use the Zenodo record linked above. The LaTeX source `main.tex` has been updated to the revised version.
- `check_exponents.py`: exact rational arithmetic checks for supporting exponent calculations.

The accompanying manuscript contains the geometric proofs. The arithmetic checks do not verify those proofs or establish originality.

## Reproduction

Compile `main.tex` twice using pdfLaTeX, or upload it to Overleaf and recompile. No separate bibliography or figures are required.

Run the arithmetic checks with Python 3 (standard library only):

```sh
python3 check_exponents.py
```

The draft is based on research checkpoint `7201e90` in the author's separate private research repository. Unfinished experiments and the private repository history are not included here.

## Disclosure

Generative AI was used substantially in the mathematical exploration, proof development, computational checks, and manuscript preparation. See the manuscript's Acknowledgments and AI Disclosure section for details. Author contributions and submission-policy eligibility should be confirmed by the author before public release.
