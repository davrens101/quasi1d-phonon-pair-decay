# Pair density matrices and axial helicity for quantum bond phonons on cylinders

Check finite identities for pair density matrices and axial helicity on cylinders with quantum bond phonons.

**Preprint, sole author: Davis Rens.** Lean covers the finite core only.

Quick check (see dependencies below): `python -B replay.py --all-mutants && python -B replay_pressure.py --all-mutants`.


At positive temperature, making a cylinder longer at fixed width cannot produce an extensive electron-pair eigenvalue in the spinful bond Su-Schrieffer-Heeger (SSH) or density-coupled Holstein model. The equilibrium response to an axial twist also tends to zero, even if the width grows, provided the aspect ratio tends to infinity at fixed hopping, coupling and temperature. The bounds apply at every positive phonon energy and every fixed electron number without direct electron interactions. They do not determine a square-lattice Berezinskii-Kosterlitz-Thouless (BKT) transition or describe the ground state.

The plot uses `L` for cylinder length in columns, `W` for width in sites per column, `ρₓ` for axial helicity (the zero-flux free-energy curvature normalized for this geometry), and `τ = k_B T` for temperature in energy units. It shows a bound on `|ρₓ|/τ` versus `L/W`.

![Upper bounds on axial helicity for bond SSH and Holstein as the cylinder aspect ratio increases](note/figures/helicity-envelope.png)

Upper bounds from equation (1) in [the note](note/main.tex), for hopping, coupling and temperature in energy units all equal, any positive integer width and any positive phonon energy. The markers show where the theorem's decay factor is one ninth. The curves interpolate the formula between discrete cylinder aspect ratios; they are not measurements.

The cylinder rows share one setup: `L ≥ 3` periodic columns with a positive integer number `W` of sites each. Each site has one axial link to its counterpart in the next column; all other hopping is within columns. Both spins have the same real hopping `−t` at zero flux, with `t > 0`. The free phonons are independent neutral harmonic oscillators: one per bond in SSH, coupled to hopping, or one per site in Holstein, coupled to density. The axial twist phases both bare and modulated hopping in SSH and only the hopping in Holstein. Both models have positive phonon energy `Ω`, positive temperature `τ`, no direct electron interactions and any fixed electron number. The coupling scale `U = F²/K` is positive (`F` is the force coefficient and `K` the spring constant); this does not require `F` to be positive.

| Result | Additional conditions | Status | Where |
| :-- | :-- | :-- | :-- |
| Positive pair matrix with no extensive eigenvalue at fixed width | At fixed width, the norm bound is independent of length. | proved | Theorem 1 |
| Exponential decay of equal-time charge correlations | Electronic fields of opposite nonzero charge in column intervals at positive cyclic separation, with supports fixed as the cylinder grows. | proved | Theorem 1 |
| Absolute bound on zero-flux axial helicity; no positive-temperature axial stiffness at fixed width | Absolute bound when the decay factor is at most one ninth. Separately, helicity vanishes as `L/W` tends to infinity at fixed `t`, `U` and `τ`, even if `W` grows. | proved | Theorem 1 |
| For imaginary axial phase `x` per link and inverse temperature `β = 1/τ`, the per-site quadratic gauge cost of `s = cosh x` at `x = 0` is strictly greater than `βt/16`, uniformly for every `Ω > 0` | Even isotropic Holstein square torus with one independent neutral harmonic oscillator per site in the free phonon model. Zero flux, half an electron per site, `0 < U ≤ t/4` and `0 < τ ≤ t/64`. This is not a bound on physical flux curvature or square-lattice stiffness. | proved | Appendix D |

Read the [manuscript PDF](note/main.pdf) (6 pages, 133,132 bytes; SHA-256 `6befbeb90656889d748617f46eb48ef6a1d3142cf729b302dc93e2be1ef022e2`). See [BUILD.md](BUILD.md) to reproduce it.

Research record: [Pair density matrices and axial helicity for quantum bond phonons on cylinders](https://doi.org/10.5281/zenodo.24369897).

Davis Rens, SuperMatics (acquired 2026), ORCID 0000-0001-5839-5197.

Article: https://doi.org/10.5281/zenodo.24369897  
Supplement: https://doi.org/10.5281/zenodo.24369899  
Source: https://github.com/davrens101/quasi1d-phonon-pair-decay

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

AI agents drafted code, proofs and manuscripts under my review; disclosed in each paper.
