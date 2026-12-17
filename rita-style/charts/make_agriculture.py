"""Agriculture & Ecosystems charts — 2026 (expanded)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, lineplot, choropleth, scatterplot, bubblemap,
                        line_with_avg, smallmultiples_line, groupedbar,
                        dumbbell, flowdiagram, PRG)

ACCENT = PRG["agriculture"]
MUTE2 = "#A0A0A0"
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: African biochar production by country 2026
cntry = ["Kenya", "Uganda", "Ethiopia", "Rwanda", "Tanzania",
         "Ghana", "Malawi", "Nigeria", "Zambia", "Mozambique"]
kt = [24, 16, 14, 9, 7, 5, 4, 3.5, 2.5, 2]
hbar(cntry, kt, ACCENT,
     note="Smallholder-sourced biochar production, 2026 (kilotonnes).",
     source="IBI 2026 Global Biochar Market Report; Transitions Lab compilation.",
     outfile=f"{OUT}/ag-fig1-biochar.png", unit=" kt",
     highlight={"Kenya", "Uganda", "Ethiopia", "Rwanda"})

# Fig 2: Removal credit price with average
yrs = [2022, 2023, 2024, 2025, 2026]
hi = [19, 15, 12, 38, 66]
lo = [6, 5, 7, 11, 14]
line_with_avg(yrs, [hi, lo], [ACCENT, MUTE2],
              ["High-integrity (ICVCM-CCP)", "Low-integrity"],
              note="Voluntary carbon market quarterly average prices by integrity tier, USD per tCO2e.",
              source="ICVCM 2026; Ecosystem Marketplace Q4 2026.",
              outfile=f"{OUT}/ag-fig2-price-split.png")

# Fig 3: SMS advisory reach vs adoption
yrs2 = [2022, 2023, 2024, 2025, 2026]
reach = [34, 44, 55, 66, 79]
adopt = [14, 14, 15, 17, 18]
lineplot(yrs2, [reach, adopt],
         [ACCENT, MUTE2],
         ["SMS reach (millions)", "Adoption of input package (%)"],
         note="African smallholder advisory reach vs adoption of input package.",
         source="Precision Agriculture for Development 2026 Impact Assessment.",
         outfile=f"{OUT}/ag-fig3-reach-adopt.png")

# Fig 4: Coastal MRV coverage
cntry3 = ["Indonesia", "Mozambique", "Mexico", "Philippines",
          "Vietnam", "Brazil", "Madagascar", "Senegal", "Kenya", "Thailand"]
ha = [34200, 12800, 9600, 8400, 6800, 5900, 4300, 3400, 2800, 2600]
hbar(cntry3, [h/1000 for h in ha], ACCENT,
     note="Coastal MRV verified coverage by country, Q4 2026 (thousands of hectares).",
     source="Blue Carbon Initiative 2026 Status Report.",
     outfile=f"{OUT}/ag-fig4-coastal-mrv.png", unit="k ha")

# Fig 5: Choropleth — biochar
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

# Fig 6: Bubble map — SMS advisory reach
sms_reach = {
    "KEN": 7200000, "ETH": 6100000, "UGA": 5400000, "RWA": 2800000,
    "TZA": 4300000, "NGA": 11200000, "GHA": 3100000, "MLI": 1200000,
    "BFA": 1400000, "MWI": 1700000, "ZMB": 1100000, "SEN": 2100000,
    "CIV": 1800000, "COD": 3400000, "AGO": 800000, "MOZ": 1400000,
}
bubblemap(sms_reach, ACCENT,
          note="Smallholder households reached by SMS advisory services, 2026 (bubble radius ~ reach).",
          source="Precision Agriculture for Development; Digital Green; iCow; Esoko 2026.",
          outfile=f"{OUT}/ag-fig6-sms-reach.png",
          label_top=8)

# Fig 7: Dumbbell — removal credit prices by segment, 2023 vs 2026
segments = ["DAC", "Enhanced-rock-weathering", "Biochar removal",
            "Afforestation removal", "REDD+ CCP-tagged",
            "REDD+ non-tagged", "Cookstove"]
p2023 = [420, 85, 15, 22, 11, 6, 5]
p2026 = [410, 120, 66, 55, 23, 10, 7]
dumbbell(segments, p2023, p2026, MUTE2, ACCENT,
         note="Voluntary carbon credit average price by segment, 2023 → 2026 (USD per tCO2e).",
         source="Ecosystem Marketplace; ICVCM 2026.",
         outfile=f"{OUT}/ag-fig7-price-dumbbell.png", unit="")

# Fig 8: Line — global biochar production 2020-2028p
yrs3 = [2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
global_biochar = [140, 180, 220, 250, 280, 360, 480, 620, 820]
africa_biochar = [15, 22, 32, 42, 52, 58, 63, 88, 118]
line_with_avg(yrs3, [global_biochar, africa_biochar],
              [ACCENT, MUTE2],
              ["Global production (kt)", "African smallholder-sourced"],
              note="Global and African smallholder-sourced biochar production, 2020-2028p (kilotonnes).",
              source="IBI 2026 Global Biochar Market Report; Transitions Lab projection.",
              outfile=f"{OUT}/ag-fig8-biochar-trend.png")

# Fig 9: Small multiples — four countries' biochar trajectory
subs_xs = [list(range(2020, 2027))] * 4
subs_ys = [
    [2, 4, 7, 12, 18, 22, 24],   # Kenya
    [1, 3, 5, 8, 12, 14, 16],    # Uganda
    [1, 2, 4, 7, 10, 12, 14],    # Ethiopia
    [0.5, 1, 2, 4, 6, 8, 9],     # Rwanda
]
smallmultiples_line(subs_xs, subs_ys,
                    ["Kenya", "Uganda", "Ethiopia", "Rwanda"], ACCENT,
                    note="Smallholder biochar production by country, 2020-2026 (kt).",
                    source="Transitions Lab compilation from IBI.",
                    outfile=f"{OUT}/ag-fig9-biochar-countries.png", ncols=2, figsize=(8.5, 4.4))

# Fig 10: Flow diagram — biochar value chain
flowdiagram(
    ["Crop residue collected", "Collective kiln pyrolysis", "Biochar to soil",
     "MRV verification", "Credit issuance", "Revenue flow-through"],
    ["4-7 KES/kg", "340-420 kg/burn", "2-4 t/ha", "USD 11/ha", "USD 58/tCO2e", "USD 320-540/hh"],
    ACCENT,
    note="The Cluster 5 collective-biochar value chain: six stages from residue collection to household revenue.",
    source="Transitions Lab Working Paper No. 05 (Cluster 5 case).",
    outfile=f"{OUT}/ag-fig10-biochar-flow.png",
    title="How a Western Kenya biochar project actually pays a household",
    figsize=(9.6, 3.8))
