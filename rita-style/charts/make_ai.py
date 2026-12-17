"""AI & Digital Systems charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, lineplot, scatterplot, PRG

ACCENT = PRG["ai"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: EU data-centre electricity demand 2020-2028p
yrs = [2020, 2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
twh = [58, 62, 68, 76, 88, 99, 112, 135, 155]
lineplot(yrs, [twh], [ACCENT], ["EU-27 data-centre electricity demand"],
         note="Annual electricity consumption, EU-27 data centres, TWh. 2027-2028 projected.",
         source="IEA Electricity 2026: Data Centres and the AI Boom; TYNDP 2026.",
         outfile=f"{OUT}/ai-fig1-demand.png")

# Fig 2: Grid connection queue duration by market (years)
markets = ["Amsterdam", "Dublin", "Frankfurt", "Milan", "Paris",
           "Madrid", "Lisbon", "Stockholm", "Helsinki", "Athens"]
yrs2 = [5.8, 5.1, 4.9, 4.3, 3.8, 2.6, 1.8, 1.5, 1.3, 2.1]
hbar(markets, yrs2, ACCENT,
     note="Average grid-connection queue duration for new large loads (>50 MW), 2026 (years).",
     source="ENTSO-E TYNDP 2026; TenneT, EirGrid, Mainova, Terna capacity statements.",
     outfile=f"{OUT}/ai-fig2-queue.png", unit=" yrs",
     highlight={"Amsterdam", "Dublin", "Frankfurt"})

# Fig 3: EU jobs displaced vs created 2024-2028p
yrs3 = [2024, 2025, 2026, 2027, 2028]
disp = [1.1, 1.6, 2.1, 2.7, 3.2]  # millions
crea = [0.8, 1.1, 1.4, 1.8, 2.3]
lineplot(yrs3, [disp, crea], [ACCENT, "#A0A0A0"],
         ["Displaced by automation", "Created in AI-adjacent roles"],
         note="EU-27 annual jobs displaced vs created by AI/automation (millions). 2027-2028 projected.",
         source="European Commission JRC: AI and Labour Markets, 2026 Update.",
         outfile=f"{OUT}/ai-fig3-jobs.png")

# Fig 4: Hyperscaler EU capex 2024-2027
op = ["Microsoft", "AWS", "Google", "Meta", "Oracle"]
cap = [22, 16, 15, 8, 4]  # EUR billion
hbar(op, cap, ACCENT,
     note="Announced European data-centre capex, 2024-2027 (EUR billion).",
     source="Company sustainability reports; Microsoft, AWS, Google, Meta, Oracle 2026 disclosures.",
     outfile=f"{OUT}/ai-fig4-capex.png", unit=" bn", median=False)

# Fig 5: Data-centre water use 2020-2026
yrs4 = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
water = [148, 162, 175, 190, 230, 275, 320]
lineplot(yrs4, [water], [ACCENT], ["EU data-centre water consumption"],
         note="Annual water consumption by EU-27 data centres, million cubic metres.",
         source="IEA Electricity 2026; Dutch Data Center Association 2026.",
         outfile=f"{OUT}/ai-fig5-water.png")
