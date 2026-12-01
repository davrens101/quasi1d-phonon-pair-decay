# Readable revision record

- Opened with a plain-language Overview, model schematic and Results at a glance table. The main text keeps the setup, Theorem 1, an explanation of what the bounds do and do not imply, and a short proof sketch.
- Moved the complex-gauge pressure comparison to Appendix A, the charge-transport and pair-matrix proof to Appendix B, the winding and helicity proof to Appendix C, and the square-lattice limitation to Appendix D. All four blocks are byte-identical except for the required punctuation change from `Rayleigh--Ritz` to `Rayleigh-Ritz`.
- Kept both DOIs, the source link and the README's AI-use and licence line. No separate funding, competing-interest or acknowledgments text appears in the baseline. The byline keeps the existing affiliation, adds `davisrens@gmail.com`, and carries the affiliation-confirmation comment.
- Page count: 4 at baseline `cce4f2a`, 6 after revision. The untracked PDF at `_readable/main.pdf` is 128,105 bytes; SHA-256 `351b05980a86bee5e77ca423824c84802bdcde03942e4894c2d9dca39d7d84cb`.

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

env = re.compile(rb'\\begin\{(theorem|lemma|proposition|corollary|conjecture)\}(.*?)\\end\{\1\}', re.S)
ref = re.compile(rb'\\(?:label|ref|eqref|autoref)\{[^{}]*\}')
def extract(src):
    return sorted((kind, b' '.join(ref.sub(b'', body).split())) for kind, body in env.findall(src))

base = subprocess.check_output(['git', '-C', '.', 'show', 'origin/main:note/main.tex'])
revised = Path('note/main.tex').read_bytes()
a, b = extract(base), extract(revised)
print(f'origin/main environments: {len(a)}; revised environments: {len(b)}')
print('normalized theorem-like diff:', 'EMPTY' if a == b else 'NONEMPTY')
assert a == b and a
PY
```

Output:

```text
origin/main environments: 1; revised environments: 1
normalized theorem-like diff: EMPTY
```

The theorem body also matched byte for byte after removing only its new cross-reference label. The README AI-use and licence line matched byte for byte.

## Statement corrections

None. No erratum is needed.

## Build and review

Tectonic 0.17.0 with `SOURCE_DATE_EPOCH=1795952406` produced the reviewed PDF. The log had no overfull boxes, badness 10000, or unresolved citations or references. All six pages were rendered at 2x for visual checks of text, captions and float placement. The CI paper job uses the same pinned epoch and retains its reference and URL assertions. Neither the Lean checks nor the numerical replays were needed to draw the figures.
