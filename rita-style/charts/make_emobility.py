"""E-Mobility charts — 2026 figures (expanded set)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, stackedbar, lineplot, scatterplot, choropleth,
                        bubblemap, line_with_avg, smallmultiples_line,
                        groupedbar, dumbbell, flowdiagram, PRG)

ACCENT = PRG["emobility"]
MUTE2 = "#A0A0A0"
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: African 2W electric new-sales share 2026 (keep existing)
countries = ["Uganda", "Kenya", "Rwanda", "Tanzania", "Ghana",
             "Ethiopia", "Nigeria", "Zambia", "Senegal", "Mozambique"]
share = [20.0, 15.5, 12.0, 7.0, 6.2, 4.0, 1.5, 3.1, 4.4, 2.6]
hbar(countries, share, ACCENT,
     note="Share of new 2W sales that are electric, 2026 YTD (Jan-Nov).",
     source="Transitions Lab compilation from national licensing bodies, Nov 2026; MarqStats 2026.",
     outfile=f"{OUT}/em-fig1-2w-share.png",
     unit="%", highlight={"Uganda", "Kenya", "Rwanda", "Nigeria"})

# Fig 2: Weekly rider economics grouped
mkts = ["Kenya", "Uganda", "Rwanda", "Tanzania", "Ghana", "Nigeria"]
petrol = [22, 19, 18, 17, 16, 14]
elec = [29, 23, 22, 21, 21, 24]
groupedbar(mkts, petrol, elec, "Petrol 2W weekly (USD)",
           "Electric 2W weekly (USD)",
           ACCENT, MUTE2,
           note="Weekly rider cost including fuel/swap plus PAYG lease. Year 1 only.",
           source="Transitions Lab April 2026 rider-economics reading.",
           outfile=f"{OUT}/em-fig2-weekly-cost.png")

# Fig 3: Line with average — EU 2W registrations 2020-2026
yrs = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
eu2w = [92000, 142000, 183953, 168500, 141200, 108437, 96000]
line_with_avg(yrs, [eu2w], [ACCENT], ["EU-27 electric 2W registrations"],
              note="Yearly registrations across EU-27; 2026 extrapolated from Jan-Oct. Dashed line is the 2020-2026 mean.",
              source="ACEM; Eurostat series road_eqr_mopeds, Nov 2026.",
              outfile=f"{OUT}/em-fig3-eu-decline.png")

# Fig 4: Choropleth — electric 2W penetration across Africa
vals_africa = {
    "UGA": 20.0, "KEN": 15.5, "RWA": 12.0, "TZA": 7.0, "GHA": 6.2,
    "ETH": 4.0, "NGA": 1.5, "ZMB": 3.1, "SEN": 4.4, "MOZ": 2.6,
    "COD": 1.2, "CIV": 2.3, "TGO": 8.1, "BEN": 7.2, "ZWE": 2.0,
    "ZAF": 5.1, "MAR": 3.8, "EGY": 2.4, "AGO": 1.1, "CMR": 1.8,
}
choropleth(vals_africa, ACCENT,
           note="Electric 2W share of new 2W sales, 2026 YTD. Grey = no data.",
           source="Transitions Lab compilation, Nov 2026.",
           outfile=f"{OUT}/em-fig4-africa-share.png",
           bounds=((-20, 55), (-37, 38)))

# Fig 5: Bus electrification by city, horizontal bars
cities = ["Shenzhen", "Santiago", "Beijing", "Bogota", "Sao Paulo",
          "Cape Town", "Nairobi", "Casablanca", "Mexico City", "Lagos"]
fleet_pct = [100, 66, 84, 34, 18, 13, 7, 9, 5, 0.3]
hbar(cities, fleet_pct, ACCENT,
     note="Electric bus share of active urban bus fleet, late 2026.",
     source="BasiGo, MyCiTi, RATP Dev, SPTrans, TransMilenio, CleanTechnica.",
     outfile=f"{OUT}/em-fig5-bus-share.png", unit="%")

# Fig 6: BUBBLE MAP — active electric 2W rider fleet by African country
rider_fleet = {
    "KEN": 420000, "UGA": 260000, "RWA": 95000, "TZA": 115000,
    "GHA": 42000, "NGA": 38000, "ETH": 55000, "TGO": 48000,
    "BEN": 29000, "SEN": 18000, "ZAF": 22000, "MOZ": 9000, "CIV": 14000,
    "CMR": 6000, "ZMB": 7000, "AGO": 4000, "MAR": 16000, "EGY": 11000,
}
bubblemap(rider_fleet, ACCENT,
          note="Active electric 2W rider fleet by African country, end-2026. Bubble radius ~ fleet size.",
          source="Transitions Lab compilation from Ampersand, Spiro, Roam, M-Kopa, Zembo data; national licensing where available.",
          outfile=f"{OUT}/em-fig6-rider-fleet.png",
          label_top=8)

# Fig 7: Dumbbell — share of electric 2W, 2021 vs 2026
dmkts = ["Uganda", "Kenya", "Rwanda", "Tanzania", "Ghana",
         "Ethiopia", "Togo", "Benin", "Nigeria", "Zambia"]
start = [2.1, 3.4, 1.2, 1.1, 0.4, 0.3, 0.8, 0.5, 0.1, 0.4]
end =   [20, 15.5, 12, 7, 6.2, 4.0, 8.1, 7.2, 1.5, 3.1]
dumbbell(dmkts, start, end, MUTE2, ACCENT,
         note="Share of new 2W sales that are electric, 2021 → 2026 (percentage points). Grey = start, accent = end.",
         source="Transitions Lab compilation.",
         outfile=f"{OUT}/em-fig7-dumbbell.png", unit="%")

# Fig 8: Small multiples — 6 African countries electric 2W share 2020-2026
subs_xs = [list(range(2020, 2027))] * 6
subs_ys = [
    [0.5, 1.2, 2.1, 5.4, 10.2, 15.5, 20.0],   # UGA
    [0.8, 2.1, 3.4, 6.5, 10.1, 13.4, 15.5],   # KEN
    [0.2, 0.7, 1.2, 3.1, 6.5, 9.5, 12.0],     # RWA
    [0.1, 0.4, 1.1, 2.4, 4.2, 5.4, 7.0],      # TZA
    [0.2, 0.3, 0.4, 0.8, 1.2, 1.4, 1.5],      # NGA
    [0.1, 0.2, 0.3, 0.9, 1.8, 3.2, 4.0],      # ETH
]
titles = ["Uganda", "Kenya", "Rwanda", "Tanzania", "Nigeria", "Ethiopia"]
smallmultiples_line(subs_xs, subs_ys, titles, ACCENT,
                    note="Country-level electric 2W share of new sales, 2020-2026 (%).",
                    source="Transitions Lab compilation from national licensing.",
                    outfile=f"{OUT}/em-fig8-small-multiples.png",
                    ncols=3)

# Fig 9: Process diagram — the rider switch decision
flowdiagram(
    ["Vehicle imported / assembled", "Operator onboards rider", "SACCO issues lease",
     "Rider rides daily", "Payments collected, Year-1 gap managed", "Rider owns at Year 3"],
    ["@ USD 950-1,400", "KYC + stage visit", "weekly USD 6-9", "swap USD 1.80", "SACCO workout", "equity"],
    ACCENT,
    note="The African electric 2W rider-switch pipeline, 2026 reading. Each arrow carries a per-stage operational metric.",
    source="Transitions Lab March 2026 fieldwork.",
    outfile=f"{OUT}/em-fig9-process.png",
    title="How a Nairobi boda-boda rider actually switches to electric",
    figsize=(9.2, 3.8))

# Fig 10: Chargers/swap stations across lead markets
cntry = ["Togo", "Rwanda", "Kenya", "Uganda", "Benin", "Nigeria", "Tanzania", "Ghana"]
stations = [680, 620, 560, 410, 290, 150, 80, 50]
hbar(cntry, stations, ACCENT,
     note="Operational battery-swap stations by country, Nov 2026 (Ampersand, Spiro, Roam, Zembo networks combined).",
     source="Operator disclosures Nov 2026; Transitions Lab compilation.",
     outfile=f"{OUT}/em-fig10-swap-stations.png", unit="")
