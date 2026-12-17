"""AI & Digital Systems charts — 2026 (expanded)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, lineplot, scatterplot, bubblemap,
                        line_with_avg, smallmultiples_line, groupedbar,
                        dumbbell, choropleth, flowdiagram, PRG)

ACCENT = PRG["ai"]
MUTE2 = "#A0A0A0"
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: EU data-centre demand with average
yrs = [2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
twh = [58, 62, 68, 76, 88, 99, 112, 135, 155]
line_with_avg(yrs, [twh], [ACCENT], ["EU-27 data-centre electricity demand"],
              note="Annual electricity consumption, EU-27 data centres, TWh. 2027-2028 projected.",
              source="IEA Electricity 2026: Data Centres and the AI Boom; TYNDP 2026.",
              outfile=f"{OUT}/ai-fig1-demand.png")

# Fig 2: Grid connection queue duration
markets = ["Amsterdam", "Dublin", "Frankfurt", "Milan", "Paris",
           "Madrid", "Lisbon", "Stockholm", "Helsinki", "Athens"]
yrs2 = [5.8, 5.1, 4.9, 4.3, 3.8, 2.6, 1.8, 1.5, 1.3, 2.1]
hbar(markets, yrs2, ACCENT,
     note="Average grid-connection queue duration for new large loads (>50 MW), 2026 (years).",
     source="ENTSO-E TYNDP 2026.",
     outfile=f"{OUT}/ai-fig2-queue.png", unit=" yrs",
     highlight={"Amsterdam", "Dublin", "Frankfurt"})

# Fig 3: EU jobs displaced vs created with average
yrs3 = [2024, 2025, 2026, 2027, 2028]
disp = [1.1, 1.6, 2.1, 2.7, 3.2]
crea = [0.8, 1.1, 1.4, 1.8, 2.3]
line_with_avg(yrs3, [disp, crea], [ACCENT, MUTE2],
              ["Displaced by automation", "Created in AI-adjacent roles"],
              note="EU-27 annual jobs displaced vs created by AI/automation (millions). 2027-2028 projected.",
              source="European Commission JRC: AI and Labour Markets, 2026 Update.",
              outfile=f"{OUT}/ai-fig3-jobs.png")

# Fig 4: Hyperscaler EU capex
op = ["Microsoft", "AWS", "Google", "Meta", "Oracle"]
cap = [22, 16, 15, 8, 4]
hbar(op, cap, ACCENT,
     note="Announced European data-centre capex, 2024-2027 (EUR billion).",
     source="Company sustainability reports; Microsoft, AWS, Google, Meta, Oracle 2026.",
     outfile=f"{OUT}/ai-fig4-capex.png", unit=" bn", median=False)

# Fig 5: Water use with average
yrs4 = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
water = [148, 162, 175, 190, 230, 275, 320]
line_with_avg(yrs4, [water], [ACCENT], ["EU data-centre water consumption"],
              note="Annual water consumption by EU-27 data centres, million cubic metres.",
              source="IEA Electricity 2026; Dutch Data Center Association 2026.",
              outfile=f"{OUT}/ai-fig5-water.png")

# Fig 6: Bubble map — EU data-centre capacity by country
dc_capacity = {
    "NLD": 1950, "IRL": 1140, "DEU": 1680, "FRA": 680, "GBR": 1210,
    "ESP": 670, "ITA": 440, "FIN": 310, "SWE": 420, "NOR": 180,
    "DNK": 190, "BEL": 240, "AUT": 160, "POL": 220, "CHE": 290,
    "PRT": 95, "GRC": 48, "ROU": 72, "CZE": 85, "HUN": 54,
}
bubblemap(dc_capacity, ACCENT,
          note="Installed hyperscale and colocation data-centre capacity by European country, end-2026 (MW).",
          source="Dutch Data Center Association 2026; EIA Data Center Review 2026.",
          outfile=f"{OUT}/ai-fig6-dc-bubble.png",
          cont="Europe",
          bounds=((-12, 32), (34, 72)),
          label_top=8)

# Fig 7: Dumbbell — queue duration 2023 vs 2026
dq = ["Amsterdam", "Dublin", "Frankfurt", "Milan", "Madrid", "Lisbon",
      "Stockholm", "Helsinki", "Athens"]
q2023 = [1.9, 1.7, 2.1, 1.5, 1.1, 0.9, 1.0, 1.0, 1.3]
q2026 = [5.8, 5.1, 4.9, 4.3, 2.6, 1.8, 1.5, 1.3, 2.1]
dumbbell(dq, q2023, q2026, MUTE2, ACCENT,
         note="Grid-connection queue duration 2023 → 2026 by hub (years).",
         source="ENTSO-E TYNDP 2026; TenneT, EirGrid, Mainova capacity statements.",
         outfile=f"{OUT}/ai-fig7-queue-dumbbell.png", unit=" yrs")

# Fig 8: Small multiples — four markets demand growth
subs_xs = [list(range(2020, 2027))] * 4
subs_ys = [
    [22, 24, 26, 29, 33, 37, 42],   # NL
    [12, 13, 14, 16, 18, 20, 22],   # IE
    [11, 12, 13, 14, 16, 18, 21],   # DE
    [6, 6.5, 7, 7.5, 8.5, 10, 12],  # FR
]
titles = ["Netherlands", "Ireland", "Germany", "France"]
smallmultiples_line(subs_xs, subs_ys, titles, ACCENT,
                    note="National data-centre electricity consumption, 2020-2026 (TWh).",
                    source="National TSO figures 2026.",
                    outfile=f"{OUT}/ai-fig8-dc-countries.png",
                    ncols=2, figsize=(8.5, 4.4))

# Fig 9: Grouped bars — displacement vs creation by sector
sectors = ["Clerical", "Customer svc", "Translation", "Legal junior",
           "Fin processing", "ML eng", "Data-ctr ops", "Trust & safety"]
displaced = [620, 440, 180, 220, 360, 0, 0, 0]
created = [0, 0, 0, 0, 0, 280, 340, 220]
groupedbar(sectors, displaced, created,
           "Displaced (thousands)", "Created (thousands)",
           ACCENT, MUTE2,
           note="EU-27 jobs displaced vs created by automation, 2024-2026 cumulative, by sector (thousands).",
           source="European Commission JRC 2026; Transitions Lab compilation.",
           outfile=f"{OUT}/ai-fig9-sector-jobs.png")

# Fig 10: Flow diagram — AI infrastructure pipeline
flowdiagram(
    ["GPU shipment", "Site siting", "Grid connection", "Water + cooling",
     "Workload live", "AI Act compliance"],
    ["Nvidia + AMD", "weeks → yrs", "4-7 yr queue", "320 Mm3", "41% AI", "Q4 2026"],
    ACCENT,
    note="The six-stage AI infrastructure pipeline, 2026 reading. The constraint has moved from GPU to grid to water to compliance.",
    source="Transitions Lab September 2026 insight.",
    outfile=f"{OUT}/ai-fig10-pipeline.png",
    title="Where AI infrastructure actually hits a wall",
    figsize=(9.6, 3.8))
