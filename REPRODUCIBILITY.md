# Reproduce

- Run `python3 -IB verification/check.py` and compare with `receipts/finite.txt`.
- Enter `formalization/` and run `lean -DwarningAsError=true Supporting.lean`. Compare with `receipts/lean-axioms.txt`.
- Build `paper/main.tex` with BibTeX using `latexmk -pdf main.tex` from `paper/`. The supplied PDF was built with Tectonic using the existing offline TeX bundle.
- Open `figures/guide.html` in any modern browser. The double guide and GIF use the geometry in `figures/diagram.py`. The two-dimensional truncation guide is also standalone.
- Verify the current files with `shasum -a 256 -c SHA256SUMS.txt`.
