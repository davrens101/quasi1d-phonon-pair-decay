# Pair density matrices and axial helicity for quantum bond phonons on cylinders

At positive temperature, making a cylinder longer at fixed width cannot produce an extensive electron-pair eigenvalue in the spinful bond SSH or density-coupled Holstein model. The equilibrium resistance to an axial twist also tends to zero, even if the width grows, provided the aspect ratio tends to infinity at fixed hopping, coupling and temperature. The bounds apply at every positive phonon energy and every fixed electron number without direct electron interactions. They do not determine a square-lattice BKT transition or describe the ground state.

![Upper bounds on axial helicity for bond SSH and Holstein as the cylinder aspect ratio increases](note/figures/helicity-envelope.png)

Upper bounds from equation (1) in [the note](note/main.tex), for hopping, coupling and temperature in energy units all equal, any positive integer width and any positive phonon energy. The markers show where the theorem's decay factor is one ninth. The curves interpolate the formula between discrete cylinder aspect ratios; they are not measurements.

The cylinder rows below share the spinful bond SSH or density-coupled Holstein setup: at least three periodic columns, positive hopping, coupling, temperature and phonon energy, one axial link per site to the next column, transverse hopping only within columns, no direct electron interactions and any fixed electron number.

| Result | Additional conditions | Status | Where |
| :-- | :-- | :-- | :-- |
| Positive pair matrix, norm bound and no extensive eigenvalue | At fixed width, the norm bound is independent of length. | proved | Theorem 1 |
| Exponential decay of equal-time charge correlations | Fixed-support electronic fields of opposite nonzero charges in separated column intervals. | proved | Theorem 1 |
| Absolute bound on zero-flux axial helicity and a vanishing limit | Finite-length bound when the exponential decay factor is at most one ninth; vanishing limit as the aspect ratio tends to infinity at fixed hopping, coupling and temperature. | proved | Theorem 1 |
| Quadratic gauge cost bounded away from zero uniformly in phonon energy | Even isotropic Holstein square torus at zero flux, half an electron per site, positive coupling at most one quarter of the hopping, positive temperature in energy units at most one sixty-fourth of the hopping. This is not a physical flux-curvature bound. | proved | Appendix D |

The [pinned build](BUILD.md) produces a 6-page PDF (128,105 bytes; SHA-256 `351b05980a86bee5e77ca423824c84802bdcde03942e4894c2d9dca39d7d84cb`).

Research record: [Pair density matrices and axial helicity for quantum bond phonons on cylinders](https://supermatics.io/research/quasi1d-phonon-pair-decay).

Davis Rens, SuperMatics Inc., ORCID 0000-0001-5839-5197.

Article: https://doi.org/10.5281/zenodo.24369897  
Supplement: https://doi.org/10.5281/zenodo.24369899  
Source: https://github.com/SuperMatics-Inc/quasi1d-phonon-pair-decay

The note gives bounds for positive-temperature cylinders and chains with quantum bond phonons. The Holstein result is of known type. The work does not establish a square-lattice BKT bound. `RIGOR.md` contains the extended proof and the source is in `note/`.

## Exact checks

With Python 3:

```sh
python -B replay.py --all-mutants
python -B replay_pressure.py --all-mutants
```

The two aggregates reject 10 cylinder and 9 pressure mutants. These exact arithmetic checks cover selected finite coefficients and logic, not the analytic proof.

## Lean

With elan and the pinned Lean toolchain:

```sh
cd lean
lake exe cache get
lake build
lake env lean Core.lean
lake env lean Pressure.lean
```

These files formalize finite lemmas only, not the functional-analytic or thermodynamic arguments. Mathlib is pinned in `lean/lake-manifest.json`.

## Manuscript

With `pdflatex` and BibTeX installed, use the same pinned timestamp. The reviewed PDF hash in [BUILD.md](BUILD.md) is for Tectonic, not pdfLaTeX.

```sh
cd note
export SOURCE_DATE_EPOCH="$(cat source-date-epoch.txt)"
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

AI research agents generated proofs, checks, code and manuscript drafts under D. Rens' direction and review. The software is released under Apache-2.0; the manuscript is CC BY 4.0.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24369897.svg)](https://doi.org/10.5281/zenodo.24369897)

For citation, see the associated Zenodo records: [Pair density matrices and axial helicity for quantum bond phonons on cylinders](https://doi.org/10.5281/zenodo.24369897); [Replay supplement for Pair density matrices and axial helicity for quantum bond phonons on cylinders](https://doi.org/10.5281/zenodo.24369899).

See [CITATION.cff](CITATION.cff) for citation metadata.
