# Transitions Lab 2026 Reports (RITA house style)

The six programme reports, rebuilt on the RITA house style: same typography, chapter openers with line illustrations,
"In short" boxes, stat tiles, key-numbers tables, headline charts with "how to read", note and source lines,
numbered citations and layout checks. Method: see the RITA playbook (`RITA/papers/PLAYBOOK.md`).

| Folder | Report | Programme colour | Status |
|---|---|---|---|
| `02-e-mobility/` | E-Mobility & Transport in 2026 | coral `#B4552F` | Draft (97 pages): RITA Study 02 chapters, world maps, Lab chapters. See `VERIFY.md` |
| 01, 03 to 06 | Industry, Energy & Water, Agriculture, AI & Digital, Financial Inclusion | cobalt, forest, sun, plum, teal | To do after the pilot is approved |

## Layout

- `shared/tlab-paper.sty`: the RITA style with Transitions Lab branding and the six programme colours
  (`programme=IM|EM|EW|AE|AI|FI`). `\unv` prints the dagger for figures awaiting verification; `\tlabdraftnote` adds the draft notice to the credits.
- `shared/rita-icons.tex`, `shared/icons/`: chapter illustrations (RITA scenes plus `emobility.tex`).
- `shared/ritachart.py`, `shared/ritamap.py`: chart and map modules. They read cached data from `data/cache` (not committed).
- Each report: `main.tex`, `refs.bib`, `make_figs.py`, `figs/`, `VERIFY.md`.

## Build

```bash
cd reports/02-e-mobility
python3 make_figs.py           # needs data/cache and, for reused charts, the RITA repo (RITA_S02=path/to/figs)
latexmk -lualatex -interaction=nonstopmode -silent main.tex
python3 ../tools/spills.py main.pdf; bash ../tools/bottom.sh main.pdf
```
