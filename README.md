# Sharp growth and failure of integral comparison for areally mean univalent functions

[Read the note](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Arithmetic checks](check.py)

This research draft gives two proposed results for holomorphic functions normalized by $f(0)=0$ and $f'(0)=1$. Count preimages with multiplicity. Areal mean univalence requires that the total area covered over each disk centered at zero, counting overlaps, be at most the area of the disk.

* **Pointwise growth.** Theorem 1 gives $|f(z)|\le |z|/(1-|z|)^2$ under a logarithmic mean condition implied by areal mean univalence. The Koebe function attains the bound. This addresses the upper growth question in [Hayman and Lingham, Problem 6.24](https://arxiv.org/pdf/1809.07200#page=126). The accompanying derivative questions are left open here.
* **Integral comparison.** Theorem 2 constructs an areally mean univalent function whose circular integral of a convex nondecreasing function of its log modulus exceeds the Koebe value. This addresses [Baernstein's question on p. 162, before Theorem 4](https://doi.org/10.1007/BF02392144). His theorem for weakly p-valent functions is unaffected.

[Spencer's 1941 paper](https://doi.org/10.2307/1969250) is a historical source for the class. [Garabedian and Royden (1954)](https://doi.org/10.2307/1969696) studied the one-quarter theorem. The date of the first statement of the upper growth question has not been established here.

## Verification

The note was developed with AI assistance. Its arguments have not been independently refereed or formalized in Lean. No priority claim is made.

Run `python check.py` with standard Python 3. It verifies rational bounds used for the perturbation in Sections 4–5 and the row sums of 24 sample Fourier matrices with their exact geometric tails. These checks cover only the indicated arithmetic. The proof for all radii and the analytic details are in the note.

## Rebuild

Run `pdflatex paper.tex` twice for the typeset body. For the PDF with page footers, run `python build.py` with pdfLaTeX, pdftoppm, and the Python packages Pillow, PyMuPDF, pypdf and reportlab installed. The final PDF is written under `output/pdf`.
