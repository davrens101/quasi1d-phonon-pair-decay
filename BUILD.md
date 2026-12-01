# Manuscript build

The reviewed PDF is `_readable/main.pdf` (6 pages, 128,105 bytes; SHA-256 `351b05980a86bee5e77ca423824c84802bdcde03942e4894c2d9dca39d7d84cb`). It is a build product, not a tracked file. `MANIFEST.sha256` covers all tracked files except itself; verify it from the repository root with `sha256sum -c MANIFEST.sha256`.

## Reproduce the PDF

Use Tectonic 0.17.0. From the repository root:

```sh
mkdir -p _readable
(
  cd note
  export SOURCE_DATE_EPOCH="$(cat source-date-epoch.txt)"
  tectonic -X compile main.tex --keep-logs --outdir ../_readable
)
sha256sum _readable/main.pdf
```

`note/source-date-epoch.txt` pins `1795952406`, the timestamp of the baseline commit `cce4f2a`. Keep the tracked vector figures unchanged when checking the PDF hash. CI also builds with pdfLaTeX and BibTeX using the same epoch and checks the references and links. Its PDF is not expected to match the Tectonic hash.

## Regenerate the figures

With Python and Matplotlib 3.11.2, run `python -B note/figures/build_figures.py` from the repository root. The script writes the two vector PDFs used by the note and the 1200-pixel-wide helicity preview used by the README. The figure captions give the sources and plot parameters; no replay or external dataset is needed.
