# Transitions Lab 2026 Reports (RITA house style)

The six programme reports, rebuilt on the RITA house style: same typography, chapter openers with line illustrations,
"In short" boxes, stat tiles, key-numbers tables, headline charts with "how to read", note and source lines,
numbered citations and layout checks. Method: see the RITA playbook (`RITA/papers/PLAYBOOK.md`).

| Folder | Report | Programme colour | Status |
|---|---|---|---|
| `02-e-mobility/` | E-Mobility and Transport Transitions, 2026 Report | coral `#B4552F` | Draft (97 pages): RITA Study 02 chapters, world maps, Lab chapters. See `VERIFY.md` |
| `04-agriculture/` | Agriculture and Ecosystems Transitions, 2026 Report | sun `#C99531` | Draft (73 pages): 17 chapters, 7 world-map pairs, 7 Africa maps, Lab cases (biochar at three scales, Reef Support). See `VERIFY.md` |
| `03-energy-water/` | Energy and Water Transitions, 2026 Report | forest `#1D473A` | Draft (94 pages, 6 Pexels photos plus MiMaji case photos): 19 chapters, 7 world-map pairs, 5 Africa maps plus reused RITA maps, Lab case (MiMaji water transparency, Nairobi). See `VERIFY.md` |
| 01 | Industry | cobalt | Draft (95 pages): 18 chapters on manufacturing, emissions, steel/cement/aluminium, minerals and processing, trade, strategic projects, circularity, mine waste, workforce, finance, the Moerdijk case, countries and policy; 7 world-map pairs, 6 Africa maps; see VERIFY.md |
| 05 | AI & Digital | plum | Draft (94 pages): 19 chapters on connectivity, the usage gap, broadband, data centres and grids, compute, the digital economy, AI in firms, informality, payments, verification, governance, absorption and the two-wheeler encyclopedia case; 7 world-map pairs, 6 Africa maps; see VERIFY.md |
| 06 | Finance | teal | Draft (91 pages): 19 chapters on accounts, mobile money, exclusion, borrowing and saving, credit depth and price, access points, remittances, firms, PAYG, cost of capital, climate finance, instruments, Study 02, rails, countries and policy; 7 world-map pairs, 6 Africa maps; see VERIFY.md |

## Layout

- `shared/tlab-paper.sty`: the RITA style with Transitions Lab branding and the six programme colours
  (`programme=IM|EM|EW|AE|AI|FI`). `\unv` prints the dagger for figures awaiting verification; `\tlabdraftnote` adds the draft notice to the credits.
- `shared/rita-icons.tex`, `shared/icons/`: chapter illustrations (RITA scenes plus `emobility.tex` and `agriculture.tex`).
- `shared/ritachart.py`, `shared/ritamap.py`: chart and map modules. They read cached data from `data/cache` (not committed).
- Each report: `main.tex`, `refs.bib`, `make_figs.py`, `figs/`, `VERIFY.md`.

## Build

```bash
cd reports/02-e-mobility
python3 make_figs.py           # needs data/cache and, for reused charts, the RITA repo (RITA_S02=path/to/figs)
latexmk -lualatex -interaction=nonstopmode -silent main.tex
python3 ../tools/spills.py main.pdf; bash ../tools/bottom.sh main.pdf
```
