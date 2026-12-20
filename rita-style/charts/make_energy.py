"""Energy & Water charts — 2026 (expanded)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, lineplot, choropleth, scatterplot, bubblemap,
                        line_with_avg, smallmultiples_line, groupedbar,
                        dumbbell, flowdiagram, PRG)

ACCENT = PRG["energy"]
MUTE2 = "#A0A0A0"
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

# Fig 3: Africa renewables growth with average
yrs = [2017, 2019, 2021, 2023, 2024, 2025, 2026]
re_gw = [42, 48, 53, 60, 64, 66.7, 77.3]
line_with_avg(yrs, [re_gw], [ACCENT], ["African installed renewable capacity (GW)"],
              note="Cumulative installed renewable generation capacity, Africa, GW.",
              source="IEA Africa Energy Outlook 2026.",
              outfile=f"{OUT}/en-fig3-re-growth.png")

# Fig 4: Choropleth — electricity access rate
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

# Fig 5: Nairobi water vending
yrs2 = [2022, 2023, 2024, 2025, 2026]
kiosks = [2800, 3000, 3150, 3300, 3400]
atms = [180, 280, 420, 540, 650]
lineplot(yrs2, [kiosks, atms], [ACCENT, "#C99531"],
         ["Kiosks", "Water-ATMs"],
         note="Nairobi water-vending outlets by type, 2022-2026.",
         source="Nairobi City Water & Sewerage Company 2026.",
         outfile=f"{OUT}/en-fig5-nairobi-vending.png")

# Fig 6: Bubble map — people connected via mini-grids
mg_people = {
    "NGA": 3400000, "ETH": 1700000, "COD": 1300000, "MDG": 820000,
    "SLE": 680000, "MOZ": 610000, "KEN": 540000, "SEN": 460000,
    "NER": 370000, "MLI": 320000, "TZA": 250000, "GHA": 190000,
    "ZMB": 140000, "UGA": 160000, "RWA": 80000, "AGO": 95000,
}
bubblemap(mg_people, ACCENT,
          note="People connected by mini-grid service, end-2025 (bubble radius ~ connections).",
          source="AMDA Benchmarking Africa's Minigrids 2026.",
          outfile=f"{OUT}/en-fig6-minigrid-bubble.png",
          label_top=8)

# Fig 7: Water access choropleth
water_vals = {
    "KEN": 59, "UGA": 56, "RWA": 61, "ETH": 48, "NGA": 50,
    "ZAF": 94, "GHA": 72, "SEN": 69, "COD": 26, "TZA": 48,
    "MOZ": 47, "SLE": 32, "ZMB": 54, "ZWE": 65, "CMR": 55,
    "EGY": 99, "MAR": 93, "DZA": 93, "TUN": 93, "AGO": 41,
    "MDG": 28, "CIV": 72, "MLI": 61, "NER": 46, "BFA": 46,
}
choropleth(water_vals, ACCENT,
           note="Share of population with at least basic drinking-water service, 2024-2026 average (JMP).",
           source="UN-Water JMP 2026.",
           outfile=f"{OUT}/en-fig7-water-access.png",
           bounds=((-20, 55), (-37, 38)))

# Fig 8: Line with average — Mission 300 vs run rate
yrs3 = [2025, 2026, 2027, 2028, 2029, 2030]
new_conn_target = [10, 25, 45, 68, 95, 125]  # millions (target ~ 300M total over 2025-2030)
run_rate = [10, 23, 36, 49, 62, 75]
line_with_avg(yrs3, [new_conn_target, run_rate],
              [ACCENT, MUTE2],
              ["Mission 300 trajectory", "Current run-rate projection"],
              note="Cumulative new electricity connections, 2025-2030 (millions). Mission 300 target vs Transitions Lab 2026 run-rate estimate.",
              source="World Bank Mission 300 Progress Report Q3 2026; Transitions Lab projection.",
              outfile=f"{OUT}/en-fig8-mission300.png")

# Fig 9: Dumbbell — electricity access 2020 vs 2026
dcntry = ["Rwanda", "Kenya", "Ghana", "Senegal", "Nigeria", "Ethiopia",
          "Tanzania", "Mozambique", "DRC", "Niger"]
a2020 = [43, 69, 82, 68, 52, 45, 40, 30, 19, 15]
a2026 = [83, 77, 87, 71, 58, 54, 48, 36, 24, 19]
dumbbell(dcntry, a2020, a2026, MUTE2, ACCENT,
         note="Electricity access rate, 2020 → 2026 (per cent of population).",
         source="World Bank WDI; IEA Africa Energy Outlook 2026.",
         outfile=f"{OUT}/en-fig9-access-dumbbell.png", unit="%")

# Fig 10: System-process diagram — Mission 300 pipeline
flowdiagram(
    ["Generation (RE + conv)", "Transmission (HV grid)", "Distribution (MV/LV)",
     "Last-mile connection", "Customer meter + pay"],
    ["+9-11 GW 2026", "queue 2029+", "DISCO upgrade", "mini-grid or SHS", "PAYG or tariff"],
    ACCENT,
    note="The five-stage African electricity delivery pipeline. 2026 metrics per stage.",
    source="Transitions Lab June 2026; IEA 2026.",
    outfile=f"{OUT}/en-fig10-pipeline.png",
    title="How Mission 300 connections actually get delivered",
    figsize=(9.2, 3.8))

# Fig 11: Small multiples — 6 countries' mini-grid cumulative
subs_xs = [list(range(2020, 2027))] * 6
subs_ys = [
    [1200, 1700, 2100, 2500, 2900, 3200, 3400],   # Nigeria (thousands)
    [700, 900, 1100, 1300, 1500, 1700, 1800],     # Ethiopia
    [500, 700, 850, 950, 1100, 1300, 1450],       # DRC
    [250, 350, 450, 550, 650, 820, 950],          # Madagascar
    [150, 220, 310, 420, 520, 540, 620],          # Kenya
    [100, 180, 310, 460, 580, 680, 820],          # Sierra Leone
]
titles = ["Nigeria", "Ethiopia", "DRC", "Madagascar", "Kenya", "Sierra Leone"]
smallmultiples_line(subs_xs, subs_ys, titles, ACCENT,
                    note="Cumulative mini-grid connections, 2020-2026 (thousands).",
                    source="AMDA Benchmarking 2026.",
                    outfile=f"{OUT}/en-fig11-minigrid-smallmultiples.png",
                    ncols=3)
