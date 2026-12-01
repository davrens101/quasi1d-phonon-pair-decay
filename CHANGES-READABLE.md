# Readable revision record

- Opened with a plain-language Overview, model schematic and Results at a glance table. The main text keeps the setup, Theorem 1, an explanation of what the bounds do and do not imply, and a short proof sketch.
- Moved the complex-gauge pressure comparison to Appendix A, the charge-transport and pair-matrix proof to Appendix B, the winding and helicity proof to Appendix C, and the square-lattice limitation to Appendix D. Kept the proof steps, changed `Rayleigh--Ritz` to `Rayleigh-Ritz`, and defined the proof notation where it is introduced.
- Kept both DOIs, the source link and the README's AI-use and licence line. No separate funding, competing-interest or acknowledgments text appears in the baseline. The byline keeps the existing affiliation, adds `davisrens@gmail.com`, and carries the affiliation-confirmation comment.
- Page count: 4 at baseline `cce4f2a`, 6 at round 2 input `580199a`, and 6 after round 2. The tracked PDF at `note/main.pdf` is 133,132 bytes; SHA-256 `6befbeb90656889d748617f46eb48ef6a1d3142cf729b302dc93e2be1ef022e2`. It is linked from the README. `_readable/` remains untracked.

## Round 1 review fixes

1. Restored the cylinder hypotheses in both tables: integer width, same spin hopping at zero flux, oscillator and twist couplings, and positive scale `U` without a sign restriction on `F`. Separated the fixed-width consequences from the fixed-parameter aspect-ratio limit. Specified fixed supports and cyclic separation in the charge-correlation result.
2. Stated the strict per-site Holstein square bound `> βt/16` for the quadratic gauge cost, uniformly at positive phonon energy, with no implication for physical flux curvature or stiffness. Appendix D identifies the expansion whose coefficient is bounded.
3. Defined the canonical and cutoff partition functions, Fourier coefficients, time ordering, insertions, free oscillator Hamiltonian, column number, gauge parameters and site count before use.
4. Expanded SSH and BKT in the README and defined the four plot quantities before the preview.

## Round 2 review fix

1. Stated the free phonon assumptions from `RIGOR.md` in the manuscript model and both results tables: independent neutral harmonic oscillators, one per SSH bond or Holstein site. The square Holstein rows explicitly require one such free oscillator per site. These assumptions explain why the SSH harmonic covariance in Appendix A contributes no cross-bond terms. Theorem 1 and its proof are unchanged.

## Figures and sources

- `note/figures/cylinder-schematic.pdf`: schematic from the model geometry in `note/main.tex`, showing axial wraparound and the distinction between a bond oscillator and a site oscillator. No data are plotted.
- `note/figures/helicity-envelope.pdf` and `helicity-envelope.png`: the bound in equation (1) of `note/main.tex` at equal hopping, coupling and temperature energy scales, for any positive integer width and any positive phonon energy. The endpoints mark the applicability threshold. The curves are exact-formula envelopes, not measurements or replay data. The README preview is 1200 by 495 pixels.
- `note/figures/build_figures.py` generates both vector figures and the preview.

## Verbatim check

The theorem check compares the revised source to `origin/main`, not to revised `HEAD`. This isolates the theorem-like environments, including any optional titles, then normalizes whitespace and label/reference commands:

```sh
python - <<'PY'
import re
import subprocess
from pathlib import Path

env = re.compile(rb'\\begin\{(theorem|lemma|proposition|corollary|conjecture|definition)\}(.*?)\\end\{\1\}', re.S)
ref = re.compile(rb'\\(?:label|ref|eqref|autoref)\{[^{}]*\}')
def extract(src):
    return sorted((kind, b' '.join(ref.sub(b'', body).split())) for kind, body in env.findall(src))

base = subprocess.check_output(['git', '-C', '.', 'show', 'origin/main:note/main.tex'])
revised = Path('note/main.tex').read_bytes()
a, b = extract(base), extract(revised)
print(f'origin/main environments: {len(a)}; revised environments: {len(b)}')
print('normalized theorem-like diff:', 'EMPTY' if a == b else 'NONEMPTY')
assert a == b and a
assert env.findall(base)[0][1] == env.findall(revised)[0][1].replace(rb'\label{thm:cylinder}' + b'\n', b'', 1)
print('theorem body after removing new label: byte-identical')
PY
```

Output:

```text
origin/main environments: 1; revised environments: 1
normalized theorem-like diff: EMPTY
theorem body after removing new label: byte-identical
```

The README AI-use and licence line and the manuscript DOI and source lines also matched the baseline byte for byte.

## Statement corrections

None. No erratum is needed.

## Build and review

Tectonic 0.17.0 with `SOURCE_DATE_EPOCH=1795952406` built the tracked PDF from archived manuscript inputs. The byte-reproduction check rebuilds from a clean `git archive HEAD` and compares the output with `note/main.pdf`. The TeX log had no overfull boxes, badness 10000, or unresolved citations or references. All six pages were rendered at 2x and visually checked for text, captions and float placement. The CI paper job uses the same pinned epoch and retains its reference and URL assertions. The pdfLaTeX, Lean and numerical replay checks and hosted CI were not rerun for this revision.
