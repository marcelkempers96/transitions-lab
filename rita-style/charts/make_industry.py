"""Industry charts — 2026 figures (expanded)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, stackedbar, lineplot, scatterplot,
                        line_with_avg, smallmultiples_line, groupedbar,
                        dumbbell, bubblemap, choropleth, flowdiagram, PRG)

ACCENT = PRG["industry"]
MUTE2 = "#A0A0A0"
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: CRMA first-list by material
mats = ["Lithium", "Nickel", "Rare earths", "Cobalt", "Tungsten", "Processing"]
counts = [14, 9, 8, 6, 4, 6]
hbar(mats, counts, ACCENT,
     note="47 CRMA strategic projects selected April 2026 from 170 applications, by strategic material.",
     source="European Commission, CRMA first-list announcement April 2026.",
     outfile=f"{OUT}/in-fig1-crma-projects.png", unit="", median=False)

# Fig 2: H2-DRI pipeline 2030
plants = ["Stegra (Boden)", "SSAB HYBRIT (Luleå)", "ThyssenKrupp (Duisburg)",
          "ArcelorMittal (Dunkirk)", "Salzgitter SALCOS"]
cap = [5.0, 3.0, 2.5, 2.1, 1.3]
hbar(plants, cap, ACCENT,
     note="Sanctioned European H2-DRI capacity for 2030, by project (Mt per year).",
     source="Agora Industry H2 Steel Tracker 2026; company disclosures.",
     outfile=f"{OUT}/in-fig2-h2dri.png", unit=" Mt", median=False)

# Fig 3: EU chemical recycling capacity by country
cntry = ["Netherlands", "Germany", "France", "Belgium", "Spain", "Italy"]
cap2 = [180, 95, 60, 55, 25, 15]
hbar(cntry, cap2, ACCENT,
     note="Commissioned chemical-recycling capacity, EU, end-2026 (kilotonnes per year of plastic feedstock).",
     source="Plastics Europe Recycling Capacity Review 2026.",
     outfile=f"{OUT}/in-fig3-chem-recycle.png", unit=" kt")

# Fig 4: CMU trend with average line
yrs = [2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024, 2026]
cmu = [8.8, 9.6, 10.3, 11.1, 11.5, 11.5, 11.2, 11.8, 12.3]
line_with_avg(yrs, [cmu], [ACCENT], ["EU-27 CMU rate (%)"],
              note="EU Circular Material Use Rate — share of recycled materials in total material use.",
              source="Eurostat Material Flow Accounts, Nov 2026.",
              outfile=f"{OUT}/in-fig4-cmu-trend.png")

# Fig 5: CRMA targets vs status
labels = ["Li extracted", "Co extracted", "Ni extracted",
          "Processing share", "Recycling share"]
target = [10, 10, 10, 40, 25]
status = [2.1, 3.4, 5.8, 22.1, 11.4]
scatterplot(target, status, labels,
            [ACCENT]*len(labels),
            note="Progress on CRMA 2030 targets: y = current share, x = 2030 target (per cent).",
            source="European Commission 2026; USGS Mineral Commodity Summaries 2026.",
            outfile=f"{OUT}/in-fig5-crma-targets.png",
            xlabel="2030 target (%)", ylabel="2026 status (%)")

# Fig 6: Grouped bars — EU share of demand, extraction vs processing
mats2 = ["Lithium", "Cobalt", "Nickel", "Rare earths", "Tungsten"]
extraction = [2.1, 3.4, 5.8, 0.2, 7.8]
processing = [4.3, 6.1, 8.5, 2.6, 15.1]
groupedbar(mats2, extraction, processing,
           "Extracted in EU (%)", "Processed in EU (%)",
           ACCENT, MUTE2,
           note="EU share of strategic-materials demand met from EU extraction vs EU processing, 2026.",
           source="European Commission 2026; USGS 2026.",
           outfile=f"{OUT}/in-fig6-extract-process.png")

# Fig 7: Dumbbell — H2-DRI capacity 2023 vs 2030
plants2 = ["Stegra", "SSAB HYBRIT", "ThyssenKrupp", "ArcelorMittal",
           "Salzgitter", "Voestalpine", "Tata (NL)", "Liberty (SE)"]
s2023 = [0, 0.1, 0, 0, 0, 0, 0, 0]
s2030 = [5.0, 3.0, 2.5, 2.1, 1.3, 1.5, 0.8, 0.6]
dumbbell(plants2, s2023, s2030, MUTE2, ACCENT,
         note="H2-DRI steel capacity, 2023 → 2030 (Mt/year). Grey = 2023, accent = 2030 sanctioned.",
         source="Agora H2 Steel Tracker 2026.",
         outfile=f"{OUT}/in-fig7-h2dri-dumbbell.png", unit=" Mt")

# Fig 8: Line with average — EU natural gas prices 2020-2026
yrs2 = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
gas = [14, 47, 135, 42, 32, 36, 38]
line_with_avg(yrs2, [gas], [ACCENT], ["EU TTF natural gas, annual avg"],
              note="EU TTF natural gas, annual average price in EUR per MWh.",
              source="ICIS; EEX; Commission Q3 2026 Gas Market Report.",
              outfile=f"{OUT}/in-fig8-gas.png")

# Fig 9: System-process diagram — CRMA pipeline
flowdiagram(
    ["Mining project identified", "CRMA strategic listing", "FID financing",
     "Mid-stream processing", "Recycling + reuse", "EU industrial demand"],
    ["170 → 47", "EIB/CCfD gap", "+23 at risk", "22% of demand", "11.4% of demand", "balance"],
    ACCENT,
    note="The CRMA six-stage pipeline from project identification to demand met, with per-stage attrition and 2026 metrics.",
    source="European Commission 2026; Transitions Lab Insight No. 14.",
    outfile=f"{OUT}/in-fig9-crma-flow.png",
    title="The Critical Raw Materials Act pipeline, 2026 reading",
    figsize=(9.2, 3.8))

# Fig 10: Small multiples — four decarbonisation sectors' CCfD coverage
subs_xs = [list(range(2020, 2029))] * 4
subs_ys = [
    [0, 0, 0, 0.5, 2.0, 4.0, 6.0, 8.0, 10.5],    # Steel
    [0, 0, 0, 0, 0.3, 1.2, 2.1, 3.0, 4.0],       # Cement
    [0, 0, 0, 0, 0, 0.2, 0.4, 1.1, 2.0],         # Chemistry
    [0, 0.2, 0.5, 0.8, 1.2, 1.5, 2.0, 2.5, 3.0], # Pulp & paper
]
titles = ["Steel", "Cement", "Chemistry", "Pulp & paper"]
smallmultiples_line(subs_xs, subs_ys, titles, ACCENT,
                    note="Cumulative EU capex under CCfD / Klimaschutzvertr\u00e4ge support for low-carbon industrial projects, EUR billion. 2027-2028 projected.",
                    source="BMWK Klimaschutzvertr\u00e4ge Round 1 \u2013 Round 3 results; Agora Industry 2026.",
                    outfile=f"{OUT}/in-fig10-ccfd-sectors.png",
                    ncols=2, figsize=(8.5, 4.4))

# Fig 11: Hbar — e-waste collection rates by member state
ms = ["Croatia", "Bulgaria", "Sweden", "Austria", "Czechia", "Finland",
      "Germany", "Netherlands", "France", "Poland", "Italy", "Spain",
      "Portugal", "Greece"]
wee = [73, 42, 56, 62, 53, 58, 51, 55, 50, 47, 46, 44, 39, 36]
hbar(ms, wee, ACCENT,
     note="EU-27 member state WEEE collection rate, 2024 (per cent of put-on-market). Red line is the EU 65 per cent target.",
     source="European Environment Agency 2026.",
     outfile=f"{OUT}/in-fig11-weee.png", unit="%")
