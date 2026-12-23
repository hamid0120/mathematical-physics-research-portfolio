# Mathematical Physics Research Portfolio

**Independent Mathematical Physics Research Program**  
Author: **Hamid Mustafa**  
Portfolio edition: December 2026

This repository contains two related but scientifically distinct research dossiers. Each paper distinguishes proved statements from conditional results, counterexamples, and open conjectures. The portfolio is a research program, not a claim that either framework has already derived quantum gravity or established a universal physical law.

## Repository metadata

| File | Description |
|---|---|
| [`.gitignore`](.gitignore) | Excludes LaTeX build products and local Python environments. |
| [`CITATION.cff`](CITATION.cff) | GitHub citation metadata for this portfolio. |

## Projects

### 1. Reality-Stitching — versions v1.0–v14.0

**Theme:** Entropic growth of contextual theories, quantum-information projection, and statistical reconstruction of causal posets.

| File | Description |
|---|---|
| [`reality_stitching_paper.tex`](01_Reality_Stitching_Framework/reality_stitching_paper.tex) | Full LaTeX research dossier with definitions, proof statements, counterexamples, version history, references, and RS-CRC open conjecture. |
| [`reality_stitching_paper.pdf`](01_Reality_Stitching_Framework/reality_stitching_paper.pdf) | Compiled paper. |
| [`Reality_Stitching_Executive_Report.docx`](01_Reality_Stitching_Framework/Reality_Stitching_Executive_Report.docx) | Editable plain-English executive report. |
| [`Reality_Stitching_Executive_Report.pdf`](01_Reality_Stitching_Framework/Reality_Stitching_Executive_Report.pdf) | PDF companion report. |

**Established components include:** disjoint many-sorted theory amalgamation and conservativity under explicit independence assumptions; a categorical groupoid uniqueness criterion; finite-dimensional quantum relative-entropy projection; the Euclidean PR-box-to-quantum-CHSH correlator projection; order-ideal extension and chain-count recurrences; a conditional endpoint-suppression bound; the Dilworth width-to-height implication; and four-dimensional Minkowski past-volume statistics and Mellin transforms.

**Principal open bridges:** (i) unconditional almost-sure sublinear width for the proposed growth kernel, (ii) compatibility between a specifically defined sequential birth-order law and uniform sprinkling benchmarks, and (iii) convergence of a semantic action to the Benincasa–Dowker / Einstein–Hilbert continuum action. The literal maximum-coordinate-time conditioning does not produce the proposed birth-conditioned moments.

### 2. PBASC — versions v1.0–v8.0

**Theme:** Inverse wall programming and optimal spiral winding in vortex-driven annuli.

| File | Description |
|---|---|
| [`pbasc_v8_paper.tex`](02_PBASC_Inverse_Wall_Programming/pbasc_v8_paper.tex) | Full LaTeX research paper with exact stationary measure, inverse wall design, curl response, conditional spectral analysis, convergence theorem, and references. |
| [`pbasc_v8_paper.pdf`](02_PBASC_Inverse_Wall_Programming/pbasc_v8_paper.pdf) | Compiled paper, including the reproducibility plot. |
| [`PBASC_Executive_Report.docx`](02_PBASC_Inverse_Wall_Programming/PBASC_Executive_Report.docx) | Editable plain-English executive report. |
| [`PBASC_Executive_Report.pdf`](02_PBASC_Inverse_Wall_Programming/PBASC_Executive_Report.pdf) | PDF companion report. |
| [`simulate_spiral_vortex.py`](02_PBASC_Inverse_Wall_Programming/simulate_spiral_vortex.py) | Reproducible bilinear Q1 finite-element solver for the first-order curl response. |
| [`curl_response_curve.png`](02_PBASC_Inverse_Wall_Programming/curl_response_curve.png) | Generated response plot. |
| [`curl_response_results.csv`](02_PBASC_Inverse_Wall_Programming/curl_response_results.csv) | Numerical response and mean-radius table. |

**Central proved result:** on the cut-open annulus, the exact stationary radial marginal is

\[
P_g(r)=\frac{r\exp[-(V(r)-\omega g(r))/T]}{\int_{r_1}^{r_2}s\exp[-(V(s)-\omega g(s))/T]ds}.
\]

Thus a target positive radial density can be implemented in the ideal reflected-diffusion model using

\[
g(r)=\frac{V(r)+T\ln(P_{\rm target}(r)/r)}{\omega}+C.
\]

The first-order curl-response problem is formulated weakly. The straight-wall radial response is exactly zero, and the small-winding response derivative is positive for strictly positive perturbation profiles. High-winding decay and the existence of at least one finite response maximizer are conditional on the stated positive limiting spectral-gap result. Global positivity and uniqueness of the maximizing winding remain open.

## Reproduction

### Requirements

- TeX Live / MiKTeX with `pdflatex` and standard AMS, graphics, and hyperlink packages.
- Python 3.10 or newer.
- Python packages: `numpy`, `scipy`, `matplotlib`.
- Microsoft Word or LibreOffice Writer to edit `.docx` reports.

Install the Python dependencies:

```bash
python -m pip install numpy scipy matplotlib
```

### Compile the papers

From each project directory:

```bash
pdflatex -interaction=nonstopmode -halt-on-error reality_stitching_paper.tex
pdflatex -interaction=nonstopmode -halt-on-error reality_stitching_paper.tex
```

and

```bash
pdflatex -interaction=nonstopmode -halt-on-error pbasc_v8_paper.tex
pdflatex -interaction=nonstopmode -halt-on-error pbasc_v8_paper.tex
```

A further pass can be run if the TeX distribution reports that the PDF outline or cross-reference file should be rerun. The archived PDFs were built with repeated passes until there were no undefined-reference or LaTeX warnings in the final pass.

### Run the PBASC simulation

```bash
cd 02_PBASC_Inverse_Wall_Programming
python simulate_spiral_vortex.py --nr 120 --neta 160
```

Optional mesh comparison:

```bash
python simulate_spiral_vortex.py --refine
```

The script writes `curl_response_curve.png` and `curl_response_results.csv` in the project folder. It also checks that the straight-wall response is numerically zero and that the inverse-design reconstruction error is below `1e-10`.

Benchmark parameters are `r1=1`, `r2=3`, `alpha=0.2`, `omega=1`, `T=0.5`. At a `120 x 160` mesh the solver returns approximately:

| kappa | S_kappa | mean radius |
|---:|---:|---:|
| 0.0 | 0.000000000 | 2.040936907 |
| 0.5 | 0.586845189 | 2.197823217 |
| 1.0 | 1.068557567 | 2.329164038 |
| 2.0 | 1.549222094 | 2.515232967 |
| 3.0 | 1.615399138 | 2.628432296 |
| 4.0 | 1.538166645 | 2.700550632 |

These are numerical results for the specified parameters and discretization, not a proof of a universal global sign or a unique optimum.

## Scientific-status policy

- A result is called **proved** only under the hypotheses written in the paper.
- A result is **conditional** when its implication is valid but a convergence, regularity, or compactness hypothesis has not been established generally.
- A result is **open** when no proof or counterexample is available.
- A claim is marked **disproved as stated** when a stated counterexample invalidates it.
- The percentages sometimes used to describe “how much is proved” are informal project estimates, not objective scientific metrics.

## Attribution and transparency

Author: **Hamid Mustafa** / Independent Mathematical Physics Research Program. AI tools assisted with drafting, mathematical auditing, code scaffolding, and editorial organization. The author is responsible for the correctness of assumptions, proofs, references, numerical results, and final claims. This repository is shared as a research preprint; it does not claim external peer review, institutional endorsement, or priority over unreviewed related work.

## Selected foundational references

- Abramsky & Brandenburger (2011), *The sheaf-theoretic structure of non-locality and contextuality*, [New Journal of Physics](https://doi.org/10.1088/1367-2630/13/11/113036).
- Bombelli, Lee, Meyer & Sorkin (1987), *Space-time as a causal set*, [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.59.521).
- Rideout & Sorkin (2000), *Classical sequential growth dynamics for causal sets*, [Physical Review D](https://doi.org/10.1103/PhysRevD.61.024002).
- Cirel'son (1980), *Quantum generalizations of Bell's inequality*, [Letters in Mathematical Physics](https://doi.org/10.1007/BF00417500).
- Benincasa & Dowker (2010), *The scalar curvature of a causal set*, [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.104.181301).
- Schnakenberg (1976), *Network theory of microscopic and macroscopic behavior of master equation systems*, [Reviews of Modern Physics](https://doi.org/10.1103/RevModPhys.48.571).
- Reimann (2002), *Brownian motors: noisy transport far from equilibrium*, [Physics Reports](https://doi.org/10.1016/S0370-1573(01)00081-3).
- Hänggi & Marchesoni (2009), *Artificial Brownian motors: controlling transport on the nanoscale*, [Reviews of Modern Physics](https://doi.org/10.1103/RevModPhys.81.387).
- Freidlin & Wentzell (2012), *Random Perturbations of Dynamical Systems*, [Springer](https://doi.org/10.1007/978-3-642-25847-3).


## Uploading to GitHub

The folder is organized as a repository root and can be uploaded directly to a new GitHub repository. Keep the source files, PDFs, companion reports, simulation script, numerical CSV, and plot together so the results remain reproducible. The included `.gitignore` excludes LaTeX auxiliary files and local Python environments.

No reuse license is included. Uploading to GitHub makes the files publicly viewable but does not, by itself, grant permission to redistribute or modify them. Add a license of your choice if you intend to grant reuse rights.
