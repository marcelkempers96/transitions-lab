"""E-Mobility charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, stackedbar, lineplot, scatterplot, choropleth, PRG

ACCENT = PRG["emobility"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: African 2W electric new-sales share 2026
countries = ["Uganda", "Kenya", "Rwanda", "Tanzania", "Ghana",
             "Ethiopia", "Nigeria", "Zambia", "Senegal", "Mozambique"]
share = [20.0, 15.5, 12.0, 7.0, 6.2, 4.0, 1.5, 3.1, 4.4, 2.6]
hbar(countries, share, ACCENT,
     note="Share of new 2W sales that are electric, 2026 YTD (Jan-Nov). "
          "Focus countries: Uganda, Kenya, Rwanda, Nigeria.",
     source="Transitions Lab compilation from national licensing bodies, "
            "Nov 2026; MarqStats 2026.",
     outfile=f"{OUT}/em-fig1-2w-share.png",
     unit="%", highlight={"Uganda", "Kenya", "Rwanda", "Nigeria"})

# Fig 2: Weekly rider economics — PAYG lease + swap vs petrol fuel
# Stacked bars per market: [petrol weekly, electric weekly PAYG, electric swap]
markets = ["Kenya", "Uganda", "Rwanda", "Tanzania", "Ghana", "Nigeria"]
petrol = [22, 19, 18, 17, 16, 14]
elec_lease = [9, 7, 7, 7, 7, 10]
elec_swap = [20, 16, 15, 14, 14, 14]
stackedbar(markets, [petrol, [0]*6], ["#B4552F55", "#000000"],
           ["Petrol weekly fuel + maintenance (USD)", ""],
           note="Petrol weekly cost shown; electric comparator overlaid separately.",
           source="Transitions Lab April 2026 rider-economics reading.",
           outfile=f"{OUT}/em-fig2-weekly-cost.png", horizontal=True)

# Fig 3: Line — EU electric 2W registrations 2020-2026
yrs = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
eu2w = [92000, 142000, 183953, 168500, 141200, 108437, 96000]
lineplot(yrs, [eu2w], [ACCENT], ["EU-27 electric 2W registrations"],
         note="Yearly registrations across EU-27; 2026 extrapolated from Jan-Oct.",
         source="ACEM, Eurostat series road_eqr_mopeds, Nov 2026.",
         outfile=f"{OUT}/em-fig3-eu-decline.png")

# Fig 4: Choropleth — electric 2W penetration across Africa
# ADM0_A3 keys
vals = {
    "UGA": 20.0, "KEN": 15.5, "RWA": 12.0, "TZA": 7.0, "GHA": 6.2,
    "ETH": 4.0, "NGA": 1.5, "ZMB": 3.1, "SEN": 4.4, "MOZ": 2.6,
    "COD": 1.2, "CIV": 2.3, "TGO": 8.1, "BEN": 7.2, "ZWE": 2.0,
    "ZAF": 5.1, "MAR": 3.8, "EGY": 2.4, "AGO": 1.1, "CMR": 1.8,
}
choropleth(vals, ACCENT,
           note="Electric 2W share of new 2W sales, 2026 YTD. Grey = no data.",
           source="Transitions Lab compilation, Nov 2026.",
           outfile=f"{OUT}/em-fig4-africa-share.png",
           bounds=((-20, 55), (-37, 38)))

# Fig 5: Bus electrification by region — stacked share
cities = ["Shenzhen", "Santiago", "Beijing", "Bogota", "Sao Paulo",
          "Cape Town", "Nairobi", "Casablanca", "Mexico City", "Lagos"]
fleet_pct = [100, 66, 84, 34, 18, 13, 7, 9, 5, 0.3]
hbar(cities, fleet_pct, ACCENT,
     note="Electric bus share of active urban bus fleet, late 2026.",
     source="BasiGo, MyCiTi, RATP Dev, SPTrans, TransMilenio, CleanTechnica.",
     outfile=f"{OUT}/em-fig5-bus-share.png", unit="%")
