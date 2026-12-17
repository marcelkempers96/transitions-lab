"""Agriculture & Ecosystems charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, lineplot, choropleth, scatterplot, PRG

ACCENT = PRG["agriculture"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: African biochar production by country 2026 (kt)
cntry = ["Kenya", "Uganda", "Ethiopia", "Rwanda", "Tanzania",
         "Ghana", "Malawi", "Nigeria", "Zambia", "Mozambique"]
kt = [24, 16, 14, 9, 7, 5, 4, 3.5, 2.5, 2]
hbar(cntry, kt, ACCENT,
     note="Smallholder-sourced biochar production, 2026 (kilotonnes).",
     source="IBI 2026 Global Biochar Market Report; Transitions Lab compilation.",
     outfile=f"{OUT}/ag-fig1-biochar.png", unit=" kt",
     highlight={"Kenya", "Uganda", "Ethiopia", "Rwanda"})

# Fig 2: High-integrity removal credit price trajectory 2022-2026
yrs = [2022, 2023, 2024, 2025, 2026]
hi = [19, 15, 12, 38, 66]
lo = [6, 5, 7, 11, 14]
lineplot(yrs, [hi, lo], [ACCENT, "#A0A0A0"],
         ["High-integrity (ICVCM-CCP tag)", "Low-integrity"],
         note="Voluntary carbon market quarterly average prices by integrity tier, USD per tCO2e.",
         source="ICVCM 2026; Ecosystem Marketplace Q4 2026.",
         outfile=f"{OUT}/ag-fig2-price-split.png")

# Fig 3: SMS advisory reach vs adoption 2022-2026
yrs2 = [2022, 2023, 2024, 2025, 2026]
reach = [34, 44, 55, 66, 79]  # millions
adopt = [14, 14, 15, 17, 18]  # per cent
# dual axis via scatter
lineplot(yrs2, [reach, adopt],
         [ACCENT, "#A0A0A0"],
         ["SMS reach (millions)", "Adoption of input package (%)"],
         note="African smallholder advisory reach vs adoption of input package.",
         source="Precision Agriculture for Development 2026 Impact Assessment.",
         outfile=f"{OUT}/ag-fig3-reach-adopt.png")

# Fig 4: Coastal MRV coverage (ha) by country 2026
cntry3 = ["Indonesia", "Mozambique", "Mexico", "Philippines",
          "Vietnam", "Brazil", "Madagascar", "Senegal", "Kenya", "Thailand"]
ha = [34200, 12800, 9600, 8400, 6800, 5900, 4300, 3400, 2800, 2600]
hbar(cntry3, [h/1000 for h in ha], ACCENT,
     note="Coastal MRV verified coverage by country, Q4 2026 (thousands of hectares).",
     source="Blue Carbon Initiative 2026 Status Report.",
     outfile=f"{OUT}/ag-fig4-coastal-mrv.png", unit="k ha")

# Fig 5: Choropleth — African biochar production
vals = {
    "KEN": 24, "UGA": 16, "ETH": 14, "RWA": 9, "TZA": 7,
    "GHA": 5, "MWI": 4, "NGA": 3.5, "ZMB": 2.5, "MOZ": 2,
    "CMR": 1.5, "CIV": 1.5, "SEN": 1, "COD": 1, "AGO": 0.5,
}
choropleth(vals, ACCENT,
           note="Smallholder-sourced biochar production by country, 2026 (kt).",
           source="Transitions Lab compilation from IBI, national programmes.",
           outfile=f"{OUT}/ag-fig5-biochar-map.png",
           bounds=((-20, 55), (-37, 38)))
