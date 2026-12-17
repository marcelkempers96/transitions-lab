"""Financial Inclusion charts — 2026 (expanded)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import (hbar, lineplot, choropleth, scatterplot, bubblemap,
                        line_with_avg, smallmultiples_line, groupedbar,
                        dumbbell, flowdiagram, PRG)

ACCENT = PRG["finance"]
MUTE2 = "#A0A0A0"
OUT = "/home/user/transitions-lab/rita-style/tex/figs"
os.makedirs(OUT, exist_ok=True)

# Fig 1: ownership vs active use
yrs = [2021, 2022, 2023, 2024, 2025, 2026]
owner = [55, 60, 65, 70, 73, 76]
active = [48, 48, 49, 50, 50, 51]
line_with_avg(yrs, [owner, active], [ACCENT, MUTE2],
              ["Account ownership (%)", "Active use last 90 days (%)"],
              note="African adult account ownership vs active use rate, 2021-2026 (per cent).",
              source="World Bank Findex 2025; GSMA 2026.",
              outfile=f"{OUT}/fi-fig1-owner-use.png")

# Fig 2: PAYG active contracts
yrs2 = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
pcy = [5.1, 7.6, 10.2, 13.1, 15.8, 18.4, 22.8]
line_with_avg(yrs2, [pcy], [ACCENT], ["Active PAYG contracts (millions)"],
              note="Active African PAYG asset-finance contracts, millions, end-of-year.",
              source="GOGLA Sector Performance Report 2026; operator disclosures.",
              outfile=f"{OUT}/fi-fig2-payg-active.png")

# Fig 3: 30-day arrears with average
yrs3 = [2021, 2022, 2023, 2024, 2025, 2026]
arr = [11.2, 12.6, 14.1, 16.3, 18.7, 19.8]
line_with_avg(yrs3, [arr], [ACCENT], ["Sector 30-day arrears (%)"],
              note="Sector-weighted 30-day arrears rate across African PAYG portfolios.",
              source="GOGLA; operator credit disclosures Oct 2026.",
              outfile=f"{OUT}/fi-fig3-arrears.png")

# Fig 4: Gender gap
mks = ["Kenya", "Uganda", "Rwanda", "Tanzania", "Ghana", "Nigeria",
       "Senegal", "Ethiopia", "Mozambique", "DRC"]
gap = [3.1, 7.4, 4.2, 9.1, 7.3, 11.5, 10.8, 13.2, 14.1, 16.0]
hbar(mks, gap, ACCENT,
     note="Financial-inclusion gender gap by African lead market, 2026 (percentage points).",
     source="World Bank Findex 2025; CGAP 2026.",
     outfile=f"{OUT}/fi-fig4-gender.png", unit=" pp",
     highlight={"Nigeria", "Ethiopia", "Mozambique", "DRC"})

# Fig 5: Choropleth — account ownership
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

# Fig 6: Bubble map — mobile money accounts (connectivity)
mm_accounts = {
    "KEN": 55000000, "UGA": 32000000, "TZA": 36000000, "GHA": 24000000,
    "NGA": 42000000, "CIV": 15000000, "SEN": 9000000, "RWA": 7000000,
    "ETH": 18000000, "ZMB": 8000000, "CMR": 12000000, "MLI": 6000000,
    "ZAF": 14000000, "MOZ": 7000000, "MWI": 5000000, "BFA": 7000000,
    "NER": 4000000, "COD": 14000000,
}
bubblemap(mm_accounts, ACCENT,
          note="Active mobile-money accounts by country, 2026 (bubble radius ~ accounts).",
          source="GSMA State of the Industry Report on Mobile Money 2026.",
          outfile=f"{OUT}/fi-fig6-mm-bubble.png",
          label_top=8)

# Fig 7: Dumbbell — account ownership 2021 vs 2026
dc = ["Rwanda", "Kenya", "Nigeria", "Ghana", "Tanzania", "Ethiopia",
      "Senegal", "Mozambique", "DRC"]
o2021 = [48, 82, 51, 58, 45, 35, 42, 29, 26]
o2026 = [78, 92, 64, 72, 72, 54, 71, 50, 42]
dumbbell(dc, o2021, o2026, MUTE2, ACCENT,
         note="Account ownership rate, 2021 → 2026 (per cent of adults).",
         source="World Bank Findex 2017, 2021, 2025.",
         outfile=f"{OUT}/fi-fig7-ownership-dumbbell.png", unit="%")

# Fig 8: Small multiples — 6 markets PAYG arrears
subs_xs = [list(range(2021, 2027))] * 6
subs_ys = [
    [11, 12, 13, 15, 17, 18],      # Kenya
    [10, 11, 13, 16, 19, 21],      # Uganda
    [12, 13, 14, 16, 18, 19],      # Tanzania
    [15, 16, 17, 20, 23, 24],      # Nigeria
    [8, 9, 10, 12, 14, 15],        # Rwanda
    [12, 14, 15, 18, 20, 21],      # Ghana
]
titles = ["Kenya", "Uganda", "Tanzania", "Nigeria", "Rwanda", "Ghana"]
smallmultiples_line(subs_xs, subs_ys, titles, ACCENT,
                    note="30-day PAYG arrears rate by country, 2021-2026 (%).",
                    source="Operator disclosures via GOGLA; Transitions Lab compilation.",
                    outfile=f"{OUT}/fi-fig8-arrears-countries.png",
                    ncols=3)

# Fig 9: Grouped — climate-linked lending by destination 2023 vs 2026
dest = ["Renewable IPPs", "Electric mobility", "Cold-chain", "Climate-tech",
        "Green bonds refi", "SME climate loans", "Household frontier"]
y2023 = [240, 90, 50, 80, 140, 70, 30]
y2026 = [820, 410, 240, 310, 480, 290, 90]
groupedbar(dest, y2023, y2026,
           "2023 (USD m)", "2026 (USD m)",
           MUTE2, ACCENT,
           note="African climate-linked lending disbursements by destination segment, 2023 vs 2026 (USD million).",
           source="Climate Policy Initiative Africa Climate Finance Landscape 2026.",
           outfile=f"{OUT}/fi-fig9-climate-lending.png")

# Fig 10: Flow diagram — PAYG lifecycle
flowdiagram(
    ["Operator imports device", "Agent/SACCO originates",
     "PAYG weekly collects", "GSM shut-off on default", "Workout or recovery",
     "Household owns asset"],
    ["USD 180-2,400", "KYC + credit", "USD 2-8/wk", "<5% at 60d", "lease ext.", "Year 2-3"],
    ACCENT,
    note="The six-stage African PAYG asset-finance lifecycle. 2026 operational metrics per stage.",
    source="GOGLA Sector Performance Report 2026; Transitions Lab April 2026 insight.",
    outfile=f"{OUT}/fi-fig10-payg-flow.png",
    title="How a Kenyan PAYG contract actually clears",
    figsize=(9.6, 3.8))
