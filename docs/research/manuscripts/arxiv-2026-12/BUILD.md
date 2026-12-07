# Build verification — arXiv source tree

**Toolchain:** TeX Live 2023 (pdfTeX 3.141592653-2.6-1.40.25), `pdflatex`, stock `article` class.

**Command** (run from this directory):

```sh
pdflatex -interaction=nonstopmode main.tex    # ×3, so \ref and \cite resolve
```

**Result of the committed tree:**

| Check                            | Value                                                        |
| -------------------------------- | ------------------------------------------------------------ |
| Passes                           | 3                                                            |
| Errors (`^!` in the log)         | **0**                                                        |
| Undefined references / citations | **0**                                                        |
| Overfull boxes                   | 1 (cosmetic)                                                 |
| Pages (from the log)             | **16** — `Output written on main.pdf (16 pages …)`           |
| Tables                           | **8** (Tables 1–8; every column present in the rendered PDF) |
| Figures                          | **3** (`figures/fig1.pdf`, `fig2.pdf`, `fig3.pdf`)           |
| Bibliography                     | `main.bbl` committed; **bibtex is not required** at arXiv    |

**Packages used** (all stock, none exotic): `article`, `geometry`, `fontenc[T1]`,
`inputenc[utf8]`, `cmap`, `graphicx`, `booktabs`, `longtable`, `tabularx`, `array`,
`amsmath`, `amssymb`, `url`, `hyperref`.

**Regenerate the figures:** `python3 figures/make_figures.py` (requires matplotlib; writes
the three vector PDFs in place). The plotted values are transcribed from the manuscript's
tables; the intervals on Figure 2 are Wilson 95% intervals computed from the same published
counts (see the script header).

The raw `main.log` is produced by the build but is not committed (the repository ignores
`*.log`); this file records the verification result instead.
