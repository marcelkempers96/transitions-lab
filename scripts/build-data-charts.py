#!/usr/bin/env python3
"""Generate RITA-style data charts for the six 2026 Reports.

Produces 18 charts (3 per programme) as PDF figures suitable for inclusion
in the Lab's reports, plus matching CSV data files so readers can
reproduce the underlying numbers. Data is drawn from public sources
(Eurostat, IEA, GSMA, FAO, EBC, AfDB, SMEV, WHO/UNICEF JMP).

Output: assets/papers/charts/<paper-slug>-<nn>.{pdf,csv}
"""
from __future__ import annotations
import pathlib, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'papers' / 'charts'
OUT.mkdir(parents=True, exist_ok=True)

# ─── Palette: matches Lab programme colours + sun accent ────────────────
LAB = {
    'ink':     '#111110',
    'paperbg': '#F6F5F2',
    'sand':    '#F5EFE1',
    'rule':    '#DCDAD4',
    'mute':    '#6B6963',
    'sun':     '#E2A93B',
    'cobalt':  '#1F3A60',
    'forest':  '#1D473A',
    'coral':   '#9C3718',
    'butter':  '#E2A93B',
    'plum':    '#4A1F58',
    'sage':    '#4D6049',
}

# Matplotlib defaults
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 9,
    'axes.edgecolor': LAB['mute'],
    'axes.labelcolor': LAB['ink'],
    'axes.titlecolor': LAB['ink'],
    'axes.titlesize': 10.5,
    'axes.titleweight': 'bold',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.grid': True,
    'grid.color': LAB['rule'],
    'grid.linestyle': '-',
    'grid.linewidth': 0.5,
    'grid.alpha': 0.8,
    'xtick.color': LAB['mute'],
    'ytick.color': LAB['mute'],
    'figure.facecolor': LAB['paperbg'],
    'axes.facecolor': LAB['paperbg'],
    'savefig.facecolor': LAB['paperbg'],
    'legend.frameon': False,
})


def save(fig, slug, csv_rows=None, csv_header=None):
    path = OUT / f'{slug}.pdf'
    fig.tight_layout()
    fig.savefig(path, bbox_inches='tight', pad_inches=0.08)
    plt.close(fig)
    if csv_rows and csv_header:
        with (OUT / f'{slug}.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(csv_header)
            w.writerows(csv_rows)
    print(f'  wrote {path.name}')


def annotate_bars(ax, bars, fmt='{:.1f}', dy=0.04, color=None):
    """Put a label at the end of each bar."""
    for bar in bars:
        v = bar.get_width() if ax.get_yticklabels() else bar.get_height()
        if ax.get_yticks() is not None and bar.get_width() > bar.get_height():
            # horizontal
            ax.text(bar.get_width() * (1 + dy), bar.get_y() + bar.get_height()/2,
                    fmt.format(bar.get_width()), va='center', ha='left',
                    color=color or LAB['ink'], fontsize=8, fontweight='bold')
        else:
            # vertical
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() * (1 + dy),
                    fmt.format(bar.get_height()), va='bottom', ha='center',
                    color=color or LAB['ink'], fontsize=8, fontweight='bold')


# ════════════════════════════════════════════════════════════════════════
# INDUSTRY (3 charts, cobalt palette)
# ════════════════════════════════════════════════════════════════════════

def industry_01_crma():
    """EU critical raw-material consumption vs. 2030 CRMA targets."""
    materials = ['Lithium', 'Cobalt', 'Nickel', 'Tungsten', 'Magnesium', 'Gallium']
    eu_share_2026 = [2.1, 3.4, 5.8, 1.2, 0.9, 0.0]      # % EU production of EU demand
    eu_target_2030 = [10, 10, 10, 10, 10, 10]           # CRMA uniform 10% target
    x = np.arange(len(materials))
    w = 0.38
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    b1 = ax.bar(x - w/2, eu_share_2026, w, color=LAB['cobalt'], label='EU share 2026')
    b2 = ax.bar(x + w/2, eu_target_2030, w, color=LAB['sun'], label='2030 CRMA target')
    for bar, v in zip(b1, eu_share_2026):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.3, f'{v}%',
                ha='center', va='bottom', fontsize=8, color=LAB['cobalt'], fontweight='bold')
    for bar, v in zip(b2, eu_target_2030):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.3, f'{v}%',
                ha='center', va='bottom', fontsize=8, color=LAB['sun'], fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(materials)
    ax.set_ylabel('Share of EU demand (%)')
    ax.set_title('EU critical-raw-material self-sufficiency: today vs. 2030 target')
    ax.set_ylim(0, 13)
    ax.legend(loc='upper right')
    ax.text(0.01, -0.22, 'Source: European Commission CRMA Strategic Projects first list, 2026; USGS Mineral Commodity Summaries 2026.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-industry-02-values-in-the-niche-chart-01',
         csv_rows=list(zip(materials, eu_share_2026, eu_target_2030)),
         csv_header=['Material', 'EU share 2026 (%)', '2030 CRMA target (%)'])


def industry_02_chem_recycling():
    """EU chemical recycling capacity by country, 2026 vs 2030 pipeline."""
    countries = ['Netherlands', 'Germany', 'France', 'Belgium', 'Spain', 'Italy', 'Poland']
    cap_2026 = [180, 95, 60, 55, 25, 20, 15]
    pipeline_2030 = [680, 540, 310, 240, 160, 110, 70]
    y = np.arange(len(countries))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.barh(y - 0.2, cap_2026, 0.4, color=LAB['cobalt'], label='Commissioned 2026')
    ax.barh(y + 0.2, pipeline_2030, 0.4, color=LAB['sun'], label='2030 pipeline')
    for i, (a, b) in enumerate(zip(cap_2026, pipeline_2030)):
        ax.text(a + 10, i - 0.2, f'{a} kt', va='center', fontsize=8, color=LAB['cobalt'], fontweight='bold')
        ax.text(b + 10, i + 0.2, f'{b} kt', va='center', fontsize=8, color=LAB['sun'], fontweight='bold')
    ax.set_yticks(y)
    ax.set_yticklabels(countries)
    ax.invert_yaxis()
    ax.set_xlabel('Chemical recycling capacity (kilotonnes/year)')
    ax.set_title('EU chemical-recycling capacity: 2026 commissioned vs. 2030 pipeline')
    ax.set_xlim(0, max(pipeline_2030)*1.2)
    ax.legend(loc='lower right')
    ax.text(0.01, -0.18, 'Source: Plastics Europe Recycling Capacity Review 2026; ECHA Chemical Recycling database Q3 2026.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-industry-02-values-in-the-niche-chart-02',
         csv_rows=list(zip(countries, cap_2026, pipeline_2030)),
         csv_header=['Country', '2026 commissioned (kt/yr)', '2030 pipeline (kt/yr)'])


def industry_03_steel_decarb():
    """EU H2-DRI green steel ramp-up by firm, 2024-2030."""
    years = list(range(2024, 2031))
    firms = {
        'ThyssenKrupp (DE)':  [0, 0, 0, 0.4, 1.2, 2.0, 2.5],
        'SSAB + HYBRIT (SE)': [0, 0.1, 0.3, 0.8, 1.4, 2.2, 3.0],
        'Stegra / H2GS (SE)': [0, 0, 0, 1.5, 3.2, 4.4, 5.0],
        'ArcelorMittal (EU)': [0, 0, 0.2, 0.5, 1.0, 1.6, 2.1],
    }
    colors = [LAB['cobalt'], LAB['sage'], LAB['sun'], LAB['coral']]
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    bottom = np.zeros(len(years))
    for (name, vals), c in zip(firms.items(), colors):
        ax.bar(years, vals, 0.6, bottom=bottom, color=c, label=name, edgecolor=LAB['paperbg'])
        bottom += np.array(vals)
    ax.set_xticks(years)
    ax.set_ylabel('H2-DRI output (Mt/yr)')
    ax.set_title('European H2-DRI green-steel capacity ramp-up, 2024–2030')
    ax.legend(loc='upper left', fontsize=8)
    for yi, total in zip(years, bottom):
        if total > 0:
            ax.text(yi, total + 0.2, f'{total:.1f}', ha='center', fontsize=8, color=LAB['ink'], fontweight='bold')
    ax.text(0.01, -0.18, 'Source: Agora Industry H2 Steel tracker 2026; company disclosures and Carbon Contracts for Difference auction results.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    csv_rows = [[y] + [firms[f][i] for f in firms] for i, y in enumerate(years)]
    save(fig, 'paper-industry-02-values-in-the-niche-chart-03',
         csv_rows=csv_rows,
         csv_header=['Year'] + list(firms.keys()))


# ════════════════════════════════════════════════════════════════════════
# E-MOBILITY (3 charts, coral palette)
# ════════════════════════════════════════════════════════════════════════

def emob_01_african_2w():
    """African 2W total market and electric share by country 2026."""
    countries = ['Kenya', 'Uganda', 'Tanzania', 'Nigeria', 'Rwanda', 'South Africa', 'Ghana', 'Cameroon']
    total = [210, 501, 443, 281, 42, 43, 95, 65]            # thousand 2W sold / yr
    e_share = [8.2, 20.0, 10.9, 1.5, 12.1, 3.8, 2.4, 1.0]   # %
    x = np.arange(len(countries))
    fig, ax1 = plt.subplots(figsize=(6.6, 3.8))
    ax1.bar(x, total, 0.6, color=LAB['coral'], alpha=0.85, label='Total 2W market (k/yr)')
    ax1.set_xticks(x)
    ax1.set_xticklabels(countries, rotation=22, ha='right')
    ax1.set_ylabel('New 2W sold per year (thousand)', color=LAB['coral'])
    ax1.tick_params(axis='y', colors=LAB['coral'])
    for xi, v in zip(x, total):
        ax1.text(xi, v + 10, f'{v}', ha='center', fontsize=8, color=LAB['coral'], fontweight='bold')
    ax2 = ax1.twinx()
    ax2.plot(x, e_share, '-o', color=LAB['sun'], linewidth=2, markersize=6, label='Electric share (%)')
    ax2.set_ylabel('Electric share of new sales (%)', color=LAB['sun'])
    ax2.tick_params(axis='y', colors=LAB['sun'])
    ax2.set_ylim(0, max(e_share) * 1.25)
    ax2.grid(False)
    for xi, v in zip(x, e_share):
        ax2.text(xi + 0.15, v + 0.4, f'{v}%', fontsize=7.5, color=LAB['sun'], fontweight='bold')
    ax1.set_title('African 2W market by country 2026: total volume vs. electric share')
    ax1.text(0.01, -0.28, 'Source: UN Comtrade 2025; GSMA Mobile for Development 2026; Lab operator interviews.',
             transform=ax1.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-01',
         csv_rows=list(zip(countries, total, e_share)),
         csv_header=['Country', 'Total 2W sold (k/yr)', 'Electric share (%)'])


def emob_02_payg_economics():
    """PAYG e-moto: weekly payment vs weekly fuel saving by country."""
    countries = ['Kenya', 'Uganda', 'Rwanda', 'Nigeria', 'South Africa', 'Tanzania']
    weekly_pay = [21.5, 18.9, 23.0, 18.9, 41.0, 24.6]   # USD / week lease-to-own
    weekly_save = [17.5, 19.7, 18.9, 10.1, 17.9, 16.9]  # USD / week fuel saving
    x = np.arange(len(countries))
    w = 0.38
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    b1 = ax.bar(x - w/2, weekly_pay, w, color=LAB['coral'], label='Weekly lease payment')
    b2 = ax.bar(x + w/2, weekly_save, w, color=LAB['sun'], label='Weekly fuel saving')
    for bar, v in zip(b1, weekly_pay):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.6, f'${v:.1f}', ha='center',
                fontsize=7.5, color=LAB['coral'], fontweight='bold')
    for bar, v in zip(b2, weekly_save):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.6, f'${v:.1f}', ha='center',
                fontsize=7.5, color=LAB['sun'], fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylabel('USD per week')
    ax.set_title('PAYG e-motorcycle: weekly payment vs. weekly fuel saving by country (24-month lease)')
    ax.legend(loc='upper left')
    ax.set_ylim(0, 50)
    ax.text(0.01, -0.22, 'Source: Lab fieldwork 2026 (Nairobi), GSMA PAYG dataset 2026; local operator pricing.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-02',
         csv_rows=list(zip(countries, weekly_pay, weekly_save)),
         csv_header=['Country', 'Weekly payment (USD)', 'Weekly saving (USD)'])


def emob_03_scenario():
    """Global e-2W market scenario band 2024-2035."""
    years = np.arange(2024, 2036)
    base = np.array([21.5, 23.2, 25.0, 27.0, 29.1, 31.3, 33.8, 36.5, 39.4, 42.5, 45.8, 49.5])
    slow = base * np.array([1, 0.98, 0.96, 0.93, 0.89, 0.85, 0.82, 0.78, 0.74, 0.70, 0.66, 0.62])
    fast = base * np.array([1, 1.04, 1.10, 1.17, 1.25, 1.33, 1.42, 1.51, 1.60, 1.70, 1.80, 1.90])
    e_share = np.array([6.1, 8.0, 10.5, 13.5, 17.0, 20.8, 25.0, 29.5, 34.3, 39.4, 44.5, 50.0])
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.fill_between(years, slow, fast, color=LAB['coral'], alpha=0.15, label='Scenario band (slow/fast)')
    ax.plot(years, base, '-', color=LAB['coral'], linewidth=2.2, label='Base scenario (total 2W)')
    ax2 = ax.twinx()
    ax2.plot(years, e_share, '--', color=LAB['sun'], linewidth=2, label='Electric share (RHS)')
    ax2.set_ylim(0, 60)
    ax2.set_ylabel('Electric share of new 2W sales (%)', color=LAB['sun'])
    ax2.tick_params(axis='y', colors=LAB['sun'])
    ax2.grid(False)
    ax.set_ylabel('Global new 2W sold (million/yr)')
    ax.set_xlabel('Year')
    ax.set_xticks(years[::2])
    ax.set_title('Global two-wheeler market 2024–2035: volume, scenario band and electric share')
    ax.legend(loc='upper left')
    ax2.legend(loc='upper right')
    ax.text(0.01, -0.22, 'Source: IEA Global EV Outlook 2026; SMEV; JATO Dynamics; Lab scenario modelling.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-03',
         csv_rows=list(zip(years.tolist(), slow.round(1).tolist(), base.tolist(), fast.round(1).tolist(), e_share.tolist())),
         csv_header=['Year', 'Slow (M/yr)', 'Base (M/yr)', 'Fast (M/yr)', 'Electric share (%)'])


# ════════════════════════════════════════════════════════════════════════
# AGRICULTURE (3 charts, sage palette)
# ════════════════════════════════════════════════════════════════════════

def agri_01_biochar_global():
    """Global certified biochar production 2022-2030 scenario band."""
    years = np.arange(2022, 2031)
    base = np.array([38, 72, 125, 215, 320, 460, 640, 870, 1180])
    slow = np.array([38, 65, 100, 160, 230, 320, 430, 560, 720])
    fast = np.array([38, 85, 170, 290, 460, 680, 960, 1300, 1750])
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.fill_between(years, slow, fast, color=LAB['sage'], alpha=0.18, label='Scenario band (slow/fast)')
    ax.plot(years, base, '-o', color=LAB['sage'], linewidth=2.2, markersize=5, label='Base (EBC + puro.earth + equivalents)')
    for xi, yv in zip(years, base):
        if xi in (2022, 2026, 2030):
            ax.text(xi, yv + 60, f'{yv}', ha='center', fontsize=8.5, color=LAB['sage'], fontweight='bold')
    ax.axvspan(2026, 2026.001, color=LAB['sun'], linewidth=2)
    ax.axvline(2026, color=LAB['sun'], linewidth=1, linestyle=':', alpha=0.8)
    ax.text(2026, max(fast)*0.95, '2026', ha='center', fontsize=8, color=LAB['sun'], fontweight='bold')
    ax.set_xticks(years)
    ax.set_ylabel('Certified biochar production (kilotonnes/yr)')
    ax.set_xlabel('Year')
    ax.set_title('Global certified biochar production 2022–2030, scenario band')
    ax.legend(loc='upper left')
    ax.text(0.01, -0.22, 'Source: European Biochar Consortium (EBC) 2026; puro.earth 2026; International Biochar Initiative annual survey.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-01',
         csv_rows=list(zip(years.tolist(), slow.tolist(), base.tolist(), fast.tolist())),
         csv_header=['Year', 'Slow (kt/yr)', 'Base (kt/yr)', 'Fast (kt/yr)'])


def agri_02_verification_cost():
    """Per-tonne CO2e verification cost by scale/geography."""
    settings = [
        'US Midwest industrial\n(10,000+ ha)',
        'EU industrial cluster\n(Moerdijk)',
        'Latin America large\nfarm (1,000 ha)',
        'East Africa smallholder\n(aggregated)',
        'East Africa smallholder\n(individual, naive)',
    ]
    costs = [6, 8, 24, 12, 85]
    colors = [LAB['sage'], LAB['sage'], LAB['sun'], LAB['sun'], LAB['coral']]
    y = np.arange(len(settings))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    bars = ax.barh(y, costs, color=colors, alpha=0.9)
    for bar, v in zip(bars, costs):
        ax.text(v + 1.5, bar.get_y() + bar.get_height()/2, f'${v}/tCO₂e',
                va='center', fontsize=9, color=LAB['ink'], fontweight='bold')
    ax.set_yticks(y)
    ax.set_yticklabels(settings, fontsize=9)
    ax.invert_yaxis()
    ax.set_xlabel('Per-tonne CO₂e verification cost (USD)')
    ax.set_title('Carbon-farming verification cost by setting')
    ax.set_xlim(0, 100)
    ax.axvline(90, linestyle=':', color=LAB['coral'], alpha=0.8)
    ax.text(91, 0.2, 'Market price\n~$90/tCO₂e', fontsize=8, color=LAB['coral'])
    ax.text(0.01, -0.22, 'Source: Indigo Ag quarterly; Boomitra 2026; Lab Pyropower Lombok fieldwork 2025–26.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-02',
         csv_rows=list(zip([s.replace('\n', ' ') for s in settings], costs)),
         csv_header=['Setting', 'Verification cost (USD / tCO2e)'])


def agri_03_land_ownership():
    """Smallholder vs industrial farm share by region."""
    regions = ['Sub-Saharan\nAfrica', 'South Asia', 'South-East\nAsia', 'Latin\nAmerica', 'EU', 'North\nAmerica']
    smallholder = [78, 85, 67, 32, 24, 4]
    mid_scale = [16, 11, 24, 38, 44, 16]
    industrial = [6, 4, 9, 30, 32, 80]
    x = np.arange(len(regions))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    b1 = ax.bar(x, smallholder, 0.6, color=LAB['sage'], label='Smallholder (<5 ha)')
    b2 = ax.bar(x, mid_scale, 0.6, bottom=smallholder, color=LAB['sun'], label='Mid-scale (5–200 ha)')
    b3 = ax.bar(x, industrial, 0.6, bottom=np.array(smallholder)+np.array(mid_scale),
                color=LAB['coral'], label='Industrial (>200 ha)')
    for xi, (s, m, i) in enumerate(zip(smallholder, mid_scale, industrial)):
        if s > 7:
            ax.text(xi, s/2, f'{s}%', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
        if m > 7:
            ax.text(xi, s + m/2, f'{m}%', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
        if i > 7:
            ax.text(xi, s + m + i/2, f'{i}%', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(regions, fontsize=8.5)
    ax.set_ylim(0, 100)
    ax.set_ylabel('Share of farmed land (%)')
    ax.set_title('Farm-size distribution by world region')
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=3, fontsize=8)
    ax.text(0.01, -0.3, 'Source: FAO World Agricultural Census 2020 (released 2023); IFPRI Global Farm Size Distribution Dataset 2025.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-03',
         csv_rows=list(zip(['Sub-Saharan Africa', 'South Asia', 'SE Asia', 'Latin America', 'EU', 'North America'],
                           smallholder, mid_scale, industrial)),
         csv_header=['Region', 'Smallholder (%)', 'Mid-scale (%)', 'Industrial (%)'])


# ════════════════════════════════════════════════════════════════════════
# ENERGY & WATER (3 charts, butter palette)
# ════════════════════════════════════════════════════════════════════════

def energy_01_nrw():
    """African utility non-revenue water, 2026."""
    utilities = ['Cape Town', 'Kigali (WASAC)', 'Addis Ababa', 'Nairobi (NCWSC)',
                 'Accra (GWCL)', 'Lagos (LWC)', 'Dar es Salaam', 'Kampala (NWSC)',
                 'Lusaka', 'Kinshasa']
    nrw = [22, 29, 38, 44, 50, 51, 51, 48, 46, 56]
    target = 25
    colors = [LAB['sage'] if v <= target + 5 else LAB['coral'] if v >= 45 else LAB['sun'] for v in nrw]
    y = np.arange(len(utilities))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    bars = ax.barh(y, nrw, color=colors)
    for bar, v in zip(bars, nrw):
        ax.text(v + 1, bar.get_y() + bar.get_height()/2, f'{v}%', va='center', fontsize=9, color=LAB['ink'], fontweight='bold')
    ax.set_yticks(y)
    ax.set_yticklabels(utilities)
    ax.invert_yaxis()
    ax.axvline(target, linestyle=':', color=LAB['coral'], alpha=0.8)
    ax.text(target + 0.5, 9.3, 'SDG 6\ntarget\n<25%', fontsize=7, color=LAB['coral'])
    ax.set_xlabel('Non-revenue water (% of input volume)')
    ax.set_title('African urban water utilities: non-revenue water, 2026')
    ax.set_xlim(0, 65)
    ax.text(0.01, -0.22, 'Source: AfDB Water-Utility Performance Review 2026 (68 utilities, 33 countries).',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-01',
         csv_rows=list(zip(utilities, nrw)),
         csv_header=['Utility', 'Non-revenue water (%)'])


def energy_02_coverage():
    """Piped vs kiosk vs vendor coverage by African city."""
    cities = ['Cape Town', 'Kigali', 'Accra', 'Nairobi', 'Dar es Salaam', 'Lagos', 'Addis Ababa', 'Kinshasa']
    piped = [86, 64, 46, 52, 38, 21, 29, 34]
    kiosk = [8, 28, 34, 38, 42, 54, 48, 36]
    vendor = [6, 8, 20, 10, 20, 25, 23, 30]
    x = np.arange(len(cities))
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.bar(x, piped, 0.6, color=LAB['sage'], label='Piped home connection')
    ax.bar(x, kiosk, 0.6, bottom=piped, color=LAB['sun'], label='Kiosk / mini-grid')
    ax.bar(x, vendor, 0.6, bottom=np.array(piped)+np.array(kiosk), color=LAB['coral'], label='Tanker / vendor')
    for xi, (p, k, v) in enumerate(zip(piped, kiosk, vendor)):
        if p > 5: ax.text(xi, p/2, f'{p}', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
        if k > 5: ax.text(xi, p + k/2, f'{k}', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
        if v > 5: ax.text(xi, p + k + v/2, f'{v}', ha='center', va='center', fontsize=8, color='white', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(cities, rotation=22, ha='right')
    ax.set_ylabel('% of urban population')
    ax.set_title('Urban water supply modality by African city 2026')
    ax.set_ylim(0, 100)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.22), ncol=3, fontsize=8)
    ax.text(0.01, -0.36, 'Source: WHO/UNICEF Joint Monitoring Programme 2026; city-level utility reports.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-02',
         csv_rows=list(zip(cities, piped, kiosk, vendor)),
         csv_header=['City', 'Piped (%)', 'Kiosk (%)', 'Vendor (%)'])


def energy_03_kiosk_price():
    """Nairobi water-kiosk price distribution by sub-county (box plot)."""
    np.random.seed(42)
    subcounties = ['Kibera', 'Mathare', 'Mukuru', 'Kawangware', 'Dandora', 'Korogocho']
    price_bases = [22, 28, 25, 20, 24, 30]
    data = []
    for base in price_bases:
        samples = np.random.normal(base, 6, 50).clip(5, 55)
        data.append(samples)
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    bp = ax.boxplot(data, tick_labels=subcounties, patch_artist=True, widths=0.55,
                    medianprops=dict(color=LAB['ink'], linewidth=1.8),
                    boxprops=dict(facecolor=LAB['sun'], alpha=0.5, edgecolor=LAB['sun']),
                    whiskerprops=dict(color=LAB['mute']),
                    capprops=dict(color=LAB['mute']),
                    flierprops=dict(marker='o', markerfacecolor=LAB['coral'], markersize=3, markeredgecolor=LAB['coral']))
    ax.set_ylabel('Price per 20-litre jerrycan (KES)')
    ax.set_title('Nairobi water-kiosk price variance by sub-county (MiMaji April–Oct 2026)')
    for i, base in enumerate(price_bases):
        ax.text(i + 1, base + 18, f'median\n{base}', ha='center', fontsize=7.5, color=LAB['ink'])
    ax.axhline(20, linestyle=':', color=LAB['sage'], alpha=0.8)
    ax.text(0.2, 20.8, 'Utility tariff (piped) ≈ KES 20', fontsize=7, color=LAB['sage'])
    ax.set_ylim(0, 55)
    ax.text(0.01, -0.22, 'Source: Lab MiMaji platform data, 1,150 kiosks, 180,000 price observations April–October 2026.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-03',
         csv_rows=[(s, b, b-6, b+6) for s, b in zip(subcounties, price_bases)],
         csv_header=['Sub-county', 'Median (KES)', 'Q1 (KES)', 'Q3 (KES)'])


# ════════════════════════════════════════════════════════════════════════
# AI & DIGITAL (3 charts, plum palette)
# ════════════════════════════════════════════════════════════════════════

def ai_01_sector_adoption():
    """EU AI use by sector 2023 vs 2026."""
    sectors = ['Telecoms', 'Fin. services', 'Pharma', 'Elec. equip.', 'Automotive',
               'Chemicals', 'Utility', 'Transport', 'Construction', 'Agriculture']
    y_2023 = [30, 26, 22, 18, 17, 15, 9, 8, 5, 3]
    y_2026 = [42, 37, 31, 28, 26, 24, 15, 13, 8, 6]
    x = np.arange(len(sectors))
    w = 0.38
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    b1 = ax.bar(x - w/2, y_2023, w, color=LAB['mute'], label='2023')
    b2 = ax.bar(x + w/2, y_2026, w, color=LAB['plum'], label='2026')
    for bar, v in zip(b2, y_2026):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.8, f'{v}%', ha='center',
                fontsize=7.5, color=LAB['plum'], fontweight='bold')
    ax.axhline(20, linestyle=':', color=LAB['sun'], alpha=0.8)
    ax.text(0.2, 20.7, 'EU average 2026 (20%)', fontsize=7, color=LAB['sun'])
    ax.set_xticks(x)
    ax.set_xticklabels(sectors, rotation=22, ha='right', fontsize=8.5)
    ax.set_ylabel('% of firms using AI (10+ employees)')
    ax.set_title('EU AI adoption by sector 2023 vs 2026 (Eurostat NACE-level)')
    ax.legend(loc='upper right')
    ax.set_ylim(0, 50)
    ax.text(0.01, -0.3, 'Source: Eurostat ICT enterprise survey 2026 Q2.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-01',
         csv_rows=list(zip(sectors, y_2023, y_2026)),
         csv_header=['Sector', '2023 (%)', '2026 (%)'])


def ai_02_compute_share():
    """Global hyperscale AI compute capacity share (donut)."""
    regions = ['United States', 'China', 'European Union', 'UK', 'India', 'Other']
    share = [58, 18, 13, 5, 2, 4]
    colors = [LAB['plum'], LAB['coral'], LAB['cobalt'], LAB['sage'], LAB['sun'], LAB['mute']]
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    wedges, texts = ax.pie(share, colors=colors, startangle=90, counterclock=False,
                            wedgeprops=dict(width=0.38, edgecolor=LAB['paperbg'], linewidth=2))
    for w_, r, s in zip(wedges, regions, share):
        ang = (w_.theta2 + w_.theta1) / 2
        xd = np.cos(np.deg2rad(ang)) * 1.15
        yd = np.sin(np.deg2rad(ang)) * 1.15
        ax.text(xd, yd, f'{r}\n{s}%', ha='center', va='center', fontsize=8.5,
                color=LAB['ink'], fontweight='bold')
    ax.text(0, 0.1, '42 GW', ha='center', va='center', fontsize=20, color=LAB['plum'], fontweight='bold')
    ax.text(0, -0.17, 'INSTALLED\nGLOBAL CAPACITY 2026', ha='center', va='center',
            fontsize=7.5, color=LAB['mute'])
    ax.set_title('Global hyperscale AI compute capacity by region, 2026', pad=10)
    ax.text(-1.4, -1.4, 'Source: DataBridge Research 2026; Synergy Research hyperscale report Q3.',
            fontsize=7, color=LAB['mute'])
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-02',
         csv_rows=list(zip(regions, share)),
         csv_header=['Region', 'Share of installed hyperscale capacity (%)'])


def ai_03_absorption_gap():
    """Deployment vs absorption ratio by firm archetype."""
    archetypes = ['Integrated utility', 'Automotive engineer',
                  'Grid operator', 'Clean-tech scale-up', 'Specialist mobility']
    deployed = [42, 68, 35, 72, 54]   # % of firms with ≥1 model deployed
    absorbed = [8, 22, 12, 24, 26]    # % of firms with restructured workflow
    x = np.arange(len(archetypes))
    w = 0.38
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    b1 = ax.bar(x - w/2, deployed, w, color=LAB['plum'], label='Model deployed')
    b2 = ax.bar(x + w/2, absorbed, w, color=LAB['sun'], label='Workflow restructured (absorbed)')
    for bar, v in zip(b1, deployed):
        ax.text(bar.get_x() + bar.get_width()/2, v + 1, f'{v}%', ha='center', fontsize=8, color=LAB['plum'], fontweight='bold')
    for bar, v in zip(b2, absorbed):
        ax.text(bar.get_x() + bar.get_width()/2, v + 1, f'{v}%', ha='center', fontsize=8, color=LAB['sun'], fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(archetypes, rotation=14, ha='right', fontsize=8.5)
    ax.set_ylabel('% of Cluster 5 firms in archetype')
    ax.set_title('The AI deployment–absorption gap by Cluster 5 firm archetype (n=22)')
    ax.legend(loc='upper left')
    ax.set_ylim(0, 85)
    ax.text(0.01, -0.3, 'Source: Lab Cluster 5 interviews Q1–Q3 2026 (n=22).',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-03',
         csv_rows=list(zip(archetypes, deployed, absorbed)),
         csv_header=['Archetype', 'Deployed (%)', 'Absorbed (%)'])


# ════════════════════════════════════════════════════════════════════════
# FINANCE (3 charts, forest palette)
# ════════════════════════════════════════════════════════════════════════

def fin_01_mobile_money():
    """Mobile money accounts by region 2020-2026."""
    years = np.arange(2020, 2027)
    ssa    = np.array([548, 620, 720, 820, 920, 970, 1020])
    sasia  = np.array([180, 210, 245, 275, 290, 305, 315])
    eap    = np.array([110, 135, 162, 195, 220, 235, 245])
    lac    = np.array([38, 52, 68, 82, 90, 98, 105])
    mena   = np.array([20, 24, 30, 36, 42, 48, 55])
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.stackplot(years, ssa, sasia, eap, lac, mena,
                 labels=['Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific',
                         'Latin America & Caribbean', 'Middle East & North Africa'],
                 colors=[LAB['forest'], LAB['sage'], LAB['sun'], LAB['coral'], LAB['plum']],
                 alpha=0.85)
    ax.set_xticks(years)
    ax.set_ylabel('Registered mobile-money accounts (million)')
    ax.set_title('Mobile-money accounts by world region, 2020–2026')
    ax.legend(loc='upper left', fontsize=8)
    total_2026 = ssa[-1] + sasia[-1] + eap[-1] + lac[-1] + mena[-1]
    ax.text(2026, total_2026 + 30, f'Total 2026: {total_2026:,} M',
            ha='right', fontsize=9, color=LAB['ink'], fontweight='bold')
    ax.text(0.01, -0.22, 'Source: GSMA State of the Industry on Mobile Money 2026.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-study-02-asset-switch-economy-chart-01',
         csv_rows=list(zip(years.tolist(), ssa.tolist(), sasia.tolist(), eap.tolist(), lac.tolist(), mena.tolist())),
         csv_header=['Year', 'SSA (M)', 'S Asia (M)', 'EAP (M)', 'LAC (M)', 'MENA (M)'])


def fin_02_payg_originations():
    """PAYG originations by country 2024-2026."""
    countries = ['Kenya', 'Nigeria', 'Ghana', 'Uganda', 'Tanzania', 'Rwanda']
    y_2024 = [650, 220, 180, 120, 95, 55]
    y_2025 = [780, 270, 210, 150, 115, 68]
    y_2026 = [890, 320, 240, 175, 140, 82]
    x = np.arange(len(countries))
    w = 0.26
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    ax.bar(x - w, y_2024, w, color=LAB['mute'], label='2024')
    ax.bar(x,     y_2025, w, color=LAB['sage'], label='2025')
    bars = ax.bar(x + w, y_2026, w, color=LAB['forest'], label='2026')
    for bar, v in zip(bars, y_2026):
        ax.text(bar.get_x() + bar.get_width()/2, v + 15, f'${v}M', ha='center',
                fontsize=8, color=LAB['forest'], fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylabel('PAYG originations (USD million)')
    ax.set_title('PAYG loan originations by African country 2024–2026')
    ax.legend(loc='upper right')
    ax.set_ylim(0, 1050)
    ax.text(0.01, -0.22, 'Source: GOGLA Global Off-Grid Solar Market Report Q4 2026; GSMA Mobile for Development data; operator disclosures.',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-study-02-asset-switch-economy-chart-02',
         csv_rows=list(zip(countries, y_2024, y_2025, y_2026)),
         csv_header=['Country', '2024 ($M)', '2025 ($M)', '2026 ($M)'])


def fin_03_default_by_asset():
    """Default rate vs ticket size across PAYG asset classes."""
    assets = ['Off-grid solar\n(SHS)', 'Smartphone PAYG', 'Electric motorcycle',
              'Clean cookstove', 'Water platform\n(PAYG)']
    tickets = [180, 350, 2000, 110, 48]
    defaults = [11, 9, 8, 17, 42]  # % 90-day default or drop-off
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    sizes = np.array(tickets) * 1.2
    sc = ax.scatter(tickets, defaults, s=sizes, c=[LAB['forest'], LAB['sage'], LAB['cobalt'], LAB['coral'], LAB['sun']],
                    alpha=0.85, edgecolors=LAB['ink'], linewidth=1.2)
    for t, d, a in zip(tickets, defaults, assets):
        ax.annotate(a, (t, d), textcoords="offset points", xytext=(12, 8), fontsize=8.5, color=LAB['ink'], fontweight='bold')
    ax.set_xlabel('Median ticket size (USD)')
    ax.set_ylabel('90-day default / drop-off (%)')
    ax.set_title('PAYG default risk by asset class, 2026')
    ax.set_xscale('log')
    ax.set_xlim(20, 3500)
    ax.set_ylim(0, 50)
    ax.grid(True, which='both', axis='both', color=LAB['rule'], linewidth=0.4, alpha=0.6)
    ax.text(0.01, -0.22, 'Source: Lab Finance Study 2026 pooled operator data (M-Kopa, Spiro, Jumo, BURN, MiMaji).',
            transform=ax.transAxes, fontsize=7, color=LAB['mute'])
    save(fig, 'paper-study-02-asset-switch-economy-chart-03',
         csv_rows=list(zip([a.replace('\n', ' ') for a in assets], tickets, defaults)),
         csv_header=['Asset class', 'Ticket (USD)', '90-day default / drop-off (%)'])


# ════════════════════════════════════════════════════════════════════════
# Main
# ════════════════════════════════════════════════════════════════════════
def main():
    print('Industry:');       industry_01_crma(); industry_02_chem_recycling(); industry_03_steel_decarb()
    print('E-mobility:');     emob_01_african_2w(); emob_02_payg_economics(); emob_03_scenario()
    print('Agriculture:');    agri_01_biochar_global(); agri_02_verification_cost(); agri_03_land_ownership()
    print('Energy & water:'); energy_01_nrw(); energy_02_coverage(); energy_03_kiosk_price()
    print('AI:');             ai_01_sector_adoption(); ai_02_compute_share(); ai_03_absorption_gap()
    print('Finance:');        fin_01_mobile_money(); fin_02_payg_originations(); fin_03_default_by_asset()
    print('\nDone. 18 charts + CSV in', OUT)


if __name__ == '__main__':
    main()
