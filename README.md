# Compact models for semialgebraic modal logic

[![Exact diagnostic](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/compact-models-semialgebraic-modal-logic/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666115-blue)](https://doi.org/10.5281/zenodo.24666115)

Every closed semialgebraic set has the modal logic of a compact polyhedron. A sufficiently large single radial truncation also preserves the semialgebraic logic and is a strong deformation retract. The logic and homotopy result extends to locally closed semialgebraic spaces.

![Rotating radial collar diagram](figures/guide.gif)


The question appears after Corollary 5.65 in Simon Kreuzer’s *Modal Logics of Tame Topologies*, printed p. 81 of the UvA Library copy. The proof uses Hardt triviality to obtain a radial product. The doubled truncation matches pointed open neighborhoods across a two-sided seam. For a single truncation, an open fold and an open compression give the two logic inclusions, while radial clamping preserves homotopy. [Original thesis](https://dspace.uba.uva.nl/bitstreams/fb97c7cd-4367-4a02-bc06-f73c750c277d/download#page=84)

- [Manuscript PDF](paper/main.pdf), [TeX source](paper/main.tex) and [bibliography](paper/references.bib)
- [Original double proof](proof/DOUBLE.md) and [uncounted truncation companion](proof/TRUNCATION.md)
- [Interactive double diagram](figures/guide.html), [rotating GIF](figures/guide.gif) and [truncation guide](figures/truncation.html)
- [Literature audit](audits/LITERATURE.md), [proof audit](audits/REFEREE.md) and [reproduction instructions](REPRODUCIBILITY.md)

Internally reviewed manuscript. Priority remains unverified. The complete arguments are analytic. Lean verifies two supporting semantic lemmas and the arithmetic replay checks sampled formulas.
