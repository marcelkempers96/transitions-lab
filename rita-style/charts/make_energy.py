"""Energy & Water charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, lineplot, choropleth, scatterplot, PRG

ACCENT = PRG["energy"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: cumulative mini-grid connections by country
cntry = ["Nigeria", "Ethiopia", "DRC", "Madagascar", "Sierra Leone",
         "Mozambique", "Kenya", "Senegal", "Niger", "Mali"]
conn = [3400000, 1700000, 1300000, 820000, 680000, 610000, 540000,
        460000, 370000, 320000]
hbar(cntry, [c/1000 for c in conn], ACCENT,
     note="Cumulative mini-grid customer connections, end-2025 (thousands).",
     source="AMDA Benchmarking Africa's Minigrids 2026.",
     outfile=f"{OUT}/en-fig1-minigrid.png", unit="k",
     highlight={"Nigeria", "Ethiopia", "DRC"})

# Fig 2: African storage commissioned by country (MW)
cntry2 = ["South Africa", "Egypt", "Morocco", "Namibia", "Senegal",
          "Kenya", "Nigeria", "Mozambique", "Ghana", "Côte d'Ivoire"]
mw = [513, 300, 220, 110, 85, 65, 48, 42, 36, 24]
hbar(cntry2, mw, ACCENT,
     note="Front-of-meter battery storage commissioned by country, Q3 2026 (MW).",
     source="AESA Storage Market Review Q3 2026.",
     outfile=f"{OUT}/en-fig2-storage.png", unit=" MW",
     highlight={"South Africa", "Egypt", "Morocco"})

# Fig 3: Africa renewables growth 2017-2026
yrs = [2017, 2019, 2021, 2023, 2024, 2025, 2026]
re_gw = [42, 48, 53, 60, 64, 66.7, 77.3]
lineplot(yrs, [re_gw], [ACCENT], ["African installed renewable capacity"],
         note="Cumulative installed renewable generation capacity, Africa, GW.",
         source="IEA Africa Energy Outlook 2026.",
         outfile=f"{OUT}/en-fig3-re-growth.png")

# Fig 4: Choropleth — electricity access rate 2026
vals = {
    "KEN": 77, "UGA": 50, "RWA": 83, "ETH": 54, "NGA": 58,
    "ZAF": 89, "GHA": 87, "SEN": 71, "COD": 24, "TZA": 48,
    "MOZ": 36, "SLE": 37, "ZMB": 46, "ZWE": 52, "CMR": 69,
    "EGY": 100, "MAR": 100, "DZA": 99, "TUN": 100, "AGO": 47,
    "MDG": 38, "CIV": 72, "MLI": 55, "NER": 19, "BFA": 23,
}
choropleth(vals, ACCENT,
           note="Electricity access rate, 2026 (per cent of population).",
           source="IEA Africa Energy Outlook 2026; World Bank WDI Nov 2026.",
           outfile=f"{OUT}/en-fig4-access.png",
           bounds=((-20, 55), (-37, 38)))

# Fig 5: Water-ATMs vs kiosks in Nairobi, 2022-2026
yrs2 = [2022, 2023, 2024, 2025, 2026]
kiosks = [2800, 3000, 3150, 3300, 3400]
atms = [180, 280, 420, 540, 650]
lineplot(yrs2, [kiosks, atms], [ACCENT, "#C99531"],
         ["Kiosks", "Water-ATMs"],
         note="Nairobi water-vending outlets by type, 2022-2026.",
         source="Nairobi City Water & Sewerage Company Decentralised Service Delivery Partnership Report 2026.",
         outfile=f"{OUT}/en-fig5-nairobi-vending.png")
