"""Industry charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, stackedbar, lineplot, scatterplot, PRG

ACCENT = PRG["industry"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: CRMA first-list 47 projects by material
mats = ["Lithium", "Nickel", "Rare earths", "Cobalt", "Tungsten", "Processing"]
counts = [14, 9, 8, 6, 4, 6]
hbar(mats, counts, ACCENT,
     note="47 CRMA strategic projects selected April 2026 from 170 applications, by strategic material.",
     source="European Commission, CRMA first-list announcement April 2026.",
     outfile=f"{OUT}/in-fig1-crma-projects.png", unit="", median=False)

# Fig 2: H2-DRI pipeline 2030 (Mt/yr)
plants = ["Stegra (Boden)", "SSAB HYBRIT (Luleå)", "ThyssenKrupp (Duisburg)",
          "ArcelorMittal (Dunkirk)"]
cap = [5.0, 3.0, 2.5, 2.1]
hbar(plants, cap, ACCENT,
     note="Sanctioned European H2-DRI capacity for 2030, by project (Mt per year).",
     source="Agora Industry H2 Steel Tracker 2026; company disclosures.",
     outfile=f"{OUT}/in-fig2-h2dri.png", unit=" Mt", median=False)

# Fig 3: EU chemical recycling capacity by country (kt/yr)
cntry = ["Netherlands", "Germany", "France", "Belgium", "Spain"]
cap2 = [180, 95, 60, 55, 25]
hbar(cntry, cap2, ACCENT,
     note="Commissioned chemical-recycling capacity, EU, end-2026 (kilotonnes per year of plastic feedstock).",
     source="Plastics Europe Recycling Capacity Review 2026.",
     outfile=f"{OUT}/in-fig3-chem-recycle.png", unit=" kt")

# Fig 4: Circular Material Use Rate trend 2010-2026
yrs = [2010, 2014, 2018, 2020, 2022, 2024, 2026]
cmu = [8.8, 10.3, 11.5, 11.5, 11.2, 11.8, 12.3]
lineplot(yrs, [cmu], [ACCENT], ["EU-27 CMU rate (%)"],
         note="EU Circular Material Use Rate — share of recycled materials in total material use.",
         source="Eurostat Material Flow Accounts, Nov 2026.",
         outfile=f"{OUT}/in-fig4-cmu-trend.png")

# Fig 5: CRMA 2030 targets vs 2026 status
labels = ["Li extracted", "Co extracted", "Ni extracted",
          "Processing share", "Recycling share"]
target = [10, 10, 10, 40, 25]
status = [2.1, 3.4, 5.8, 22.1, 11.4]
# plot as scatter — current vs target distance
scatterplot(target, status, labels,
            [ACCENT]*len(labels),
            note="Progress on CRMA 2030 targets: y = current share (per cent), x = 2030 target.",
            source="European Commission 2026; USGS Mineral Commodity Summaries 2026.",
            outfile=f"{OUT}/in-fig5-crma-targets.png",
            xlabel="2030 target (%)", ylabel="2026 status (%)")
