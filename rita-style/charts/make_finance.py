"""Financial Inclusion charts — 2026 figures."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import hbar, lineplot, choropleth, scatterplot, PRG

ACCENT = PRG["finance"]
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: African account ownership vs active use 2021-2026
yrs = [2021, 2022, 2023, 2024, 2025, 2026]
owner = [55, 60, 65, 70, 73, 76]
active = [48, 48, 49, 50, 50, 51]
lineplot(yrs, [owner, active], [ACCENT, "#A0A0A0"],
         ["Account ownership (%)", "Active use last 90 days (%)"],
         note="African adult account ownership vs active use rate, 2021-2026 (per cent).",
         source="World Bank Findex 2025; GSMA State of the Industry Report on Mobile Money 2026.",
         outfile=f"{OUT}/fi-fig1-owner-use.png")

# Fig 2: PAYG active contracts by year
yrs2 = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
pcy = [5.1, 7.6, 10.2, 13.1, 15.8, 18.4, 22.8]
lineplot(yrs2, [pcy], [ACCENT], ["Active PAYG contracts"],
         note="Active African PAYG asset-finance contracts, millions, end-of-year.",
         source="GOGLA Sector Performance Report 2026; operator disclosures.",
         outfile=f"{OUT}/fi-fig2-payg-active.png")

# Fig 3: 30-day arrears trajectory
yrs3 = [2021, 2022, 2023, 2024, 2025, 2026]
arr = [11.2, 12.6, 14.1, 16.3, 18.7, 19.8]
lineplot(yrs3, [arr], [ACCENT], ["Sector-weighted 30-day arrears (%)"],
         note="Sector-weighted 30-day arrears rate across African PAYG portfolios.",
         source="Transitions Lab compilation from GOGLA, operator credit disclosures Oct 2026.",
         outfile=f"{OUT}/fi-fig3-arrears.png")

# Fig 4: Gender gap by market
mks = ["Kenya", "Uganda", "Rwanda", "Tanzania", "Ghana", "Nigeria",
       "Senegal", "Ethiopia", "Mozambique", "DRC"]
gap = [3.1, 7.4, 4.2, 9.1, 7.3, 11.5, 10.8, 13.2, 14.1, 16.0]
hbar(mks, gap, ACCENT,
     note="Financial-inclusion gender gap by African lead market, 2026 (percentage points).",
     source="World Bank Findex 2025; CGAP African Gender Gap 2026 Update.",
     outfile=f"{OUT}/fi-fig4-gender.png", unit=" pp",
     highlight={"Nigeria", "Ethiopia", "Mozambique", "DRC"})

# Fig 5: Choropleth — account ownership across Africa
vals = {
    "KEN": 92, "UGA": 82, "RWA": 78, "TZA": 72, "ETH": 54,
    "NGA": 64, "GHA": 72, "SEN": 71, "ZAF": 89, "MOZ": 50,
    "COD": 42, "CIV": 61, "CMR": 63, "AGO": 45, "ZMB": 59,
    "MWI": 57, "EGY": 72, "MAR": 67, "DZA": 58, "TUN": 65,
}
choropleth(vals, ACCENT,
           note="Share of adults with a transactable account, 2026 (per cent).",
           source="World Bank Global Findex Database 2025; GSMA 2026.",
           outfile=f"{OUT}/fi-fig5-account-map.png",
           bounds=((-20, 55), (-37, 38)))
