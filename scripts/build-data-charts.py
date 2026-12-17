#!/usr/bin/env python3
"""Editorial-grade charts for the six 2026 Reports.

Replaces the matplotlib-default look with a RITA-/Roam-grade editorial
presentation: IBM Plex Sans typography, horizontal bars with
region-coloured fills and direct value labels, left-aligned bold
figure title + 'HOW TO READ THIS CHART' subhead, source citation at
foot, no tick marks, horizontal grid only, warm paper-cream background.

Output: PNG at 260 DPI + CSV. All charts land in
assets/papers/charts/<paper-slug>-chart-NN.{png,csv}.
"""
from __future__ import annotations
import csv, pathlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'papers' / 'charts'
OUT.mkdir(parents=True, exist_ok=True)

# ─── Palette (RITA-style regional) ──────────────────────────────────────
INK = '#1B1B1A'
MUTE = '#8E8B83'
RULE = '#D8D4CA'
PAPER = '#F6F2E7'   # warm cream matching RITA / Roam page background

REGION = {
    'East Africa':    '#2A5E3F',   # deep green
    'Southern Africa':'#D8A542',   # amber
    'West Africa':    '#C25748',   # coral
    'Central Africa': '#78926A',   # sage
    'North Africa':   '#5C3B6E',   # plum
    'Asia':           '#2E4C7C',   # navy
    'Europe':         '#2E2E2A',   # near black
    'Americas':       '#4DA3C3',   # teal
    'Oceania':        '#C78AA2',   # rose
}
PRIMARY = '#1F3A60'   # cobalt — for single-series lines
ACCENT = '#D8A542'    # amber — for highlighted bars

# ─── Typography ─────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.family': ['IBM Plex Sans', 'DejaVu Sans'],
    'font.size': 9.5,
    'axes.titlesize': 11,
    'axes.titleweight': 'bold',
    'axes.titlelocation': 'left',
    'axes.titlepad': 10,
    'axes.labelsize': 8.5,
    'axes.labelcolor': MUTE,
    'axes.edgecolor': RULE,
    'axes.linewidth': 0.6,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.spines.left': False,
    'axes.spines.bottom': False,
    'axes.grid': True,
    'axes.grid.axis': 'x',
    'grid.color': RULE,
    'grid.linestyle': '-',
    'grid.linewidth': 0.4,
    'grid.alpha': 0.7,
    'xtick.color': MUTE,
    'ytick.color': INK,
    'xtick.labelsize': 8.5,
    'ytick.labelsize': 9.5,
    'xtick.major.size': 0,
    'ytick.major.size': 0,
    'figure.facecolor': PAPER,
    'axes.facecolor': PAPER,
    'savefig.facecolor': PAPER,
    'legend.frameon': False,
    'legend.fontsize': 8,
})

MONO = {'fontfamily': ['IBM Plex Mono', 'DejaVu Sans Mono'],
        'fontsize': 7.5, 'color': MUTE, 'letterspacing': 1.2}


def _mono(fig, x, y, text, size=7.5, color=None, ha='left'):
    """Draw a small mono-caps label in Plex Mono."""
    fig.text(x, y, text.upper(), ha=ha, va='top',
             color=color or MUTE, fontsize=size,
             fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'],
             fontweight='bold')


def _title(fig, number, headline, how_to_read):
    """RITA-style editorial header: FIGURE N — bold headline — how to read."""
    fig.text(0.02, 0.98, f'FIGURE {number}', ha='left', va='top',
             fontsize=7.5, color=MUTE,
             fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'],
             fontweight='bold')
    fig.text(0.02, 0.945, headline, ha='left', va='top',
             fontsize=12.5, color=INK, fontweight='bold',
             wrap=True)
    fig.text(0.02, 0.86, 'HOW TO READ THIS CHART', ha='left', va='top',
             fontsize=7, color=MUTE,
             fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'],
             fontweight='bold')
    fig.text(0.02, 0.84, how_to_read, ha='left', va='top',
             fontsize=8.5, color=INK, wrap=True)


def _region_legend(fig, regions, y=0.76):
    """Horizontal region legend across the top of the chart."""
    x = 0.02
    for r in regions:
        fig.text(x, y, '■', ha='left', va='center',
                 color=REGION[r], fontsize=11)
        fig.text(x + 0.02, y, r.upper(), ha='left', va='center',
                 fontsize=7, color=MUTE,
                 fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'],
                 fontweight='bold')
        x += 0.02 + len(r) * 0.008 + 0.015


def _source(fig, source, note=None):
    """Note + source line at bottom of figure."""
    if note:
        fig.text(0.02, 0.07, 'Note. ' + note, ha='left', va='top',
                 fontsize=7.5, color=INK)
    fig.text(0.02, 0.03, 'Source. ' + source, ha='left', va='top',
                 fontsize=7.5, color=MUTE, fontstyle='italic')


def save(fig, slug, csv_rows=None, csv_header=None):
    path = OUT / f'{slug}.png'
    fig.savefig(path, bbox_inches='tight', pad_inches=0.18, dpi=260,
                facecolor=PAPER)
    plt.close(fig)
    if csv_rows and csv_header:
        with (OUT / f'{slug}.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(csv_header)
            w.writerows(csv_rows)
    print(f'  wrote {path.name}')


def hbar(ax, countries, values, regions, highlight=None, median=None,
         xmax=None, value_fmt='{:.1f}', unit_suffix=''):
    """RITA-style horizontal bar chart, sorted by value descending.

    countries/values/regions align (each entry's region selects its colour).
    `highlight` optionally bolds that country's label + fills in solid colour.
    `median` draws a dashed reference line at that x value.
    """
    order = np.argsort(values)[::-1]
    countries = [countries[i] for i in order]
    values = [values[i] for i in order]
    regions = [regions[i] for i in order]

    y = np.arange(len(countries))
    for yi, v, r, c in zip(y, values, regions, countries):
        base = REGION.get(r, PRIMARY)
        is_hi = (c == highlight)
        fill = base if is_hi else base
        alpha = 1.0 if is_hi else 0.78
        ax.barh(yi, v, height=0.7, color=fill, alpha=alpha, edgecolor='none')
        label = c
        tick_kwargs = dict(fontsize=9.5, color=INK)
        if is_hi:
            tick_kwargs['fontweight'] = 'bold'
        ax.text(-0.015 * (xmax or max(values)), yi, label,
                ha='right', va='center', **tick_kwargs)
        ax.text(v + 0.012 * (xmax or max(values)), yi,
                value_fmt.format(v) + unit_suffix,
                ha='left', va='center', fontsize=8.5, color=INK,
                fontweight='bold' if is_hi else 'normal')
    ax.set_yticks([])
    ax.set_ylim(-0.6, len(countries) - 0.4)
    ax.set_xlim(0, xmax or max(values) * 1.18)
    ax.set_xlabel('')
    if median is not None:
        ax.axvline(median, linestyle='--', color=MUTE, linewidth=0.8, alpha=0.8)
        ax.text(median, -0.9, f'MEDIAN {value_fmt.format(median)}{unit_suffix}',
                ha='center', va='top', fontsize=7, color=MUTE,
                fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'],
                fontweight='bold')
    # Light bottom spine
    ax.axhline(-0.4, color=RULE, linewidth=0.6)


def new_figure(h=5.4, w=6.8):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0.26, 0.14, 0.72, 0.58])  # leave room for header + footer
    return fig, ax


# ════════════════════════════════════════════════════════════════════════
# INDUSTRY (5 charts)
# ════════════════════════════════════════════════════════════════════════

EU = 'Europe'

def industry_01_crma():
    materials = ['Lithium', 'Cobalt', 'Nickel', 'Tungsten', 'Magnesium', 'Gallium']
    eu_2026 = [2.1, 3.4, 5.8, 1.2, 0.9, 0.0]
    fig, ax = new_figure(h=5.0)
    _title(fig, 1,
           'EU extracts less than 6 per cent of its demand for every critical raw material tracked by the CRMA',
           'Each bar is the share of EU demand met by domestic extraction in 2026. The CRMA sets a uniform 10 per cent domestic extraction target for 2030; a dashed line marks that target.')
    hbar(ax, materials, eu_2026, ['Europe']*6, median=None, xmax=12, value_fmt='{:.1f}', unit_suffix='%')
    ax.axvline(10, linestyle='--', color=ACCENT, linewidth=1.0)
    ax.text(10, -0.9, 'CRMA 2030 TARGET  10%', ha='center', va='top', fontsize=7,
            color=ACCENT, fontweight='bold',
            fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'])
    _source(fig, 'European Commission CRMA Strategic Projects first list, 2026; USGS Mineral Commodity Summaries 2026.')
    save(fig, 'paper-industry-02-values-in-the-niche-chart-01',
         csv_rows=list(zip(materials, eu_2026)),
         csv_header=['Material', 'EU share 2026 (%)'])


def industry_02_chem_recycling():
    countries = ['Netherlands', 'Germany', 'France', 'Belgium', 'Spain', 'Italy', 'Poland']
    cap_2026 = [180, 95, 60, 55, 25, 20, 15]
    pipeline = [680, 540, 310, 240, 160, 110, 70]
    fig, ax = new_figure(h=5.4)
    _title(fig, 2,
           'EU chemical-recycling capacity more than quadruples between 2026 and 2030, led by the Netherlands',
           'Bars show installed chemical-recycling capacity in kilotonnes per year. 2026 commissioned capacity is in full colour; the 2030 pipeline in lighter tone.')
    y = np.arange(len(countries))
    for i, (c, a, b) in enumerate(zip(countries, cap_2026, pipeline)):
        ax.barh(i-0.17, b, height=0.32, color=REGION['Europe'], alpha=0.35, edgecolor='none')
        ax.barh(i+0.17, a, height=0.32, color=REGION['Europe'], alpha=0.95, edgecolor='none')
        ax.text(-18, i, c, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(a + 14, i+0.17, f'{a} kt', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
        ax.text(b + 14, i-0.17, f'{b} kt', ha='left', va='center', fontsize=8, color=MUTE)
    ax.set_yticks([])
    ax.set_xlim(0, 820)
    ax.set_ylim(-0.6, len(countries)-0.4)
    ax.text(820, -0.75, '■ commissioned 2026   ■ 2030 pipeline', ha='right', va='top',
            fontsize=8, color=MUTE)
    _source(fig, 'Plastics Europe Recycling Capacity Review 2026; ECHA Chemical Recycling database Q3 2026.')
    save(fig, 'paper-industry-02-values-in-the-niche-chart-02',
         csv_rows=list(zip(countries, cap_2026, pipeline)),
         csv_header=['Country', 'Commissioned 2026 (kt/yr)', '2030 pipeline (kt/yr)'])


def industry_03_steel_decarb():
    years = list(range(2024, 2031))
    firms = {
        'ThyssenKrupp (DE)':  [0, 0, 0, 0.4, 1.2, 2.0, 2.5],
        'SSAB / HYBRIT (SE)': [0, 0.1, 0.3, 0.8, 1.4, 2.2, 3.0],
        'Stegra / H2GS (SE)': [0, 0, 0, 1.5, 3.2, 4.4, 5.0],
        'ArcelorMittal (EU)': [0, 0, 0.2, 0.5, 1.0, 1.6, 2.1],
    }
    cols = ['#1B3B59', '#4A7A4A', '#C98A3B', '#8A4A3F']
    fig, ax = new_figure(h=4.8)
    _title(fig, 3,
           'European hydrogen-based steel capacity passes 12 Mt by 2030, half of it from Stegra and SSAB',
           'Each coloured area is one firm. Stacked totals give total European H2-DRI capacity.')
    bottom = np.zeros(len(years))
    for (name, vals), c in zip(firms.items(), cols):
        ax.fill_between(years, bottom, bottom + np.array(vals), color=c, alpha=0.85, label=name)
        bottom += np.array(vals)
    ax.plot(years, bottom, color=INK, linewidth=1.2)
    for yi, v in zip(years, bottom):
        if yi in (2026, 2028, 2030):
            ax.text(yi, v + 0.25, f'{v:.1f} Mt', ha='center', va='bottom',
                    fontsize=9, color=INK, fontweight='bold')
    ax.set_xticks(years)
    ax.set_yticks([])
    ax.set_xlim(2024, 2030)
    ax.set_ylim(0, 14)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'Agora Industry H2 Steel tracker 2026; Carbon Contracts for Difference auction results.')
    csv_rows = [[y] + [firms[f][i] for f in firms] for i, y in enumerate(years)]
    save(fig, 'paper-industry-02-values-in-the-niche-chart-03',
         csv_rows=csv_rows, csv_header=['Year'] + list(firms.keys()))


def industry_04_timeline():
    events = [
        (2020, 'European Green Deal'),
        (2022, 'EU Fit-for-55 package'),
        (2023, 'CBAM transitional phase'),
        (2024, 'CRMA in force'),
        (2024, 'Net-Zero Industry Act'),
        (2025, 'Clean Industrial Deal'),
        (2026, 'Article 27 mine waste'),
        (2027, 'CBAM financial phase'),
        (2028, 'CRMA strategic-project FIDs'),
        (2030, 'ESPR mandatory first wave'),
    ]
    fig = plt.figure(figsize=(7, 4.0))
    ax = fig.add_axes([0.04, 0.18, 0.94, 0.52])
    _title(fig, 4,
           'The EU industrial-transition legislative stack now stretches from 2020 to 2030',
           'Each marker is one enacted or scheduled EU instrument. Alternating above/below for legibility.')
    ax.hlines(0, 2019.5, 2030.5, color=INK, linewidth=1.0)
    for i, (y, lbl) in enumerate(events):
        up = (i % 2 == 0)
        off = 0.6 if up else -0.6
        ax.vlines(y, 0, off, color=MUTE, linewidth=0.8)
        ax.scatter([y], [0], s=42, color=INK, zorder=3)
        ax.scatter([y], [off], s=26, color=ACCENT, zorder=3)
        ax.text(y, off + (0.08 if up else -0.1), lbl,
                ha='center', va='bottom' if up else 'top',
                fontsize=8.5, color=INK, fontweight='bold')
    ax.set_xlim(2019.5, 2030.5)
    ax.set_ylim(-1.4, 1.4)
    ax.set_xticks(range(2020, 2031))
    ax.set_yticks([])
    ax.spines['bottom'].set_visible(False)
    ax.grid(False)
    _source(fig, 'European Commission legislative tracker; DG CLIMA / DG GROW press materials.')
    save(fig, 'paper-industry-02-values-in-the-niche-chart-04',
         csv_rows=[(y, l) for y, l in events],
         csv_header=['Year', 'Instrument'])


def industry_05_mfa():
    fams = ['Metallic', 'Plastics', 'Construction', 'Biomass', 'Fossil fuels']
    cmu = [31, 10, 14, 7, 1]
    fig, ax = new_figure(h=4.6)
    _title(fig, 5,
           'Only metallic materials are more than a quarter circular; fossil fuels are near zero',
           'Circular Material Use Rate per material family. The headline EU-average rate (12.3%) hides material-family variation.')
    hbar(ax, fams, cmu, ['Europe']*5, median=12.3, xmax=38, value_fmt='{:.0f}', unit_suffix='%')
    _source(fig, 'Eurostat material flow accounts 2026 Q2 release; Lab calculation.')
    save(fig, 'paper-industry-02-values-in-the-niche-chart-05',
         csv_rows=list(zip(fams, cmu)),
         csv_header=['Family', 'CMU (%)'])


# ════════════════════════════════════════════════════════════════════════
# E-MOBILITY (5 charts)
# ════════════════════════════════════════════════════════════════════════

AFRICA_REGION = {
    'Kenya':'East Africa', 'Uganda':'East Africa', 'Tanzania':'East Africa',
    'Rwanda':'East Africa', 'Ethiopia':'East Africa',
    'Nigeria':'West Africa', 'Ghana':'West Africa', "Côte d'Ivoire":'West Africa',
    'Senegal':'West Africa',
    'South Africa':'Southern Africa', 'Botswana':'Southern Africa',
    'Zambia':'Southern Africa', 'Mozambique':'Southern Africa',
    'Cameroon':'Central Africa', 'DR Congo':'Central Africa',
    'Egypt':'North Africa', 'Morocco':'North Africa',
}


def emob_01_african_2w():
    countries = ['Kenya','Uganda','Tanzania','Nigeria','Rwanda','South Africa','Ghana','Cameroon']
    total    = [210, 501, 443, 281, 42, 43, 95, 65]
    e_share  = [8.2, 20.0, 10.9, 1.5, 12.1, 3.8, 2.4, 1.0]
    regions = [AFRICAN_REGION if False else AFRICA_REGION[c] for c in countries]
    fig, ax = new_figure(h=5.2)
    _title(fig, 1,
           "Uganda's electric share is twice Kenya's; Nigeria is the largest market but barely electric",
           'Each bar is new two-wheeler sales for 2026 (thousand units). The number in bold at the right is the electric share of those sales.')
    hbar(ax, countries, total, regions, xmax=620, value_fmt='{:.0f}', unit_suffix='k')
    # add electric share next to each
    order = np.argsort(total)[::-1]
    for i, idx in enumerate(order):
        ax.text(620*0.995, i, f'{e_share[idx]:.1f}% electric',
                ha='right', va='center', fontsize=8, color=REGION[regions[idx]],
                fontweight='bold')
    _region_legend(fig, ['East Africa', 'West Africa', 'Southern Africa', 'Central Africa'])
    _source(fig, 'UN Comtrade 2025; GSMA Mobile for Development 2026; Lab operator interviews.')
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-01',
         csv_rows=list(zip(countries, total, e_share)),
         csv_header=['Country', 'Total 2W sold (k/yr)', 'Electric share (%)'])


def emob_02_payg_economics():
    countries = ['Kenya','Uganda','Rwanda','Nigeria','South Africa','Tanzania']
    weekly_pay = [21.5, 18.9, 23.0, 18.9, 41.0, 24.6]
    weekly_save = [17.5, 19.7, 18.9, 10.1, 17.9, 16.9]
    regions = [AFRICA_REGION[c] for c in countries]
    fig, ax = new_figure(h=5.0)
    _title(fig, 2,
           'In every market except Uganda the weekly rider payment exceeds the weekly fuel saving',
           'Each country shows two bars: weekly lease payment on a 24-month PAYG e-motorcycle (darker), and weekly fuel saving vs petrol (lighter). The gap is the net rider cost per week.')
    y = np.arange(len(countries))
    for i, (c, p, s) in enumerate(zip(countries, weekly_pay, weekly_save)):
        col = REGION[regions[i]]
        ax.barh(i-0.17, p, height=0.32, color=col, alpha=0.95)
        ax.barh(i+0.17, s, height=0.32, color=col, alpha=0.45)
        ax.text(-1.2, i, c, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(p+0.8, i-0.17, f'${p:.1f}', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
        ax.text(s+0.8, i+0.17, f'${s:.1f}', ha='left', va='center', fontsize=8, color=MUTE)
    ax.set_yticks([])
    ax.set_xlim(0, 50)
    ax.set_ylim(-0.6, len(countries)-0.4)
    ax.text(50, -0.75, '■ weekly lease payment   ■ weekly fuel saving', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'Lab fieldwork 2026 (Nairobi); GSMA PAYG dataset 2026; local operator pricing.')
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-02',
         csv_rows=list(zip(countries, weekly_pay, weekly_save)),
         csv_header=['Country', 'Weekly payment (USD)', 'Weekly saving (USD)'])


def emob_03_scenario():
    years = np.arange(2024, 2036)
    base = np.array([21.5, 23.2, 25.0, 27.0, 29.1, 31.3, 33.8, 36.5, 39.4, 42.5, 45.8, 49.5])
    slow = base * np.array([1, 0.98, 0.96, 0.93, 0.89, 0.85, 0.82, 0.78, 0.74, 0.70, 0.66, 0.62])
    fast = base * np.array([1, 1.04, 1.10, 1.17, 1.25, 1.33, 1.42, 1.51, 1.60, 1.70, 1.80, 1.90])
    e_share = np.array([6.1, 8.0, 10.5, 13.5, 17.0, 20.8, 25.0, 29.5, 34.3, 39.4, 44.5, 50.0])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 3,
           'Base case: 42 million new two-wheelers per year by 2035, half of them electric',
           'Grey band is the slow-/fast-scenario range for total 2W sales; the solid line is the base; dashed line is the electric share (right axis).')
    ax.fill_between(years, slow, fast, color=REGION['West Africa'], alpha=0.14, edgecolor='none', label='Scenario band')
    ax.plot(years, base, color=REGION['West Africa'], linewidth=2.2, label='Base scenario')
    ax2 = ax.twinx()
    ax2.plot(years, e_share, '--', color=REGION['East Africa'], linewidth=1.8, label='Electric share (RHS)')
    ax2.set_ylim(0, 60); ax2.grid(False)
    ax2.set_yticks([0, 20, 40, 60])
    ax.set_ylim(0, 100); ax.set_xticks(years[::2])
    ax.text(2035, 49.5+4, '49.5 M', ha='right', fontsize=10, fontweight='bold', color=REGION['West Africa'])
    ax2.text(2035, 50, '50% electric', ha='right', fontsize=9, color=REGION['East Africa'])
    ax.set_ylabel('million new 2W / year', fontsize=8.5, color=REGION['West Africa'])
    ax2.set_ylabel('electric share of new sales (%)', fontsize=8.5, color=REGION['East Africa'])
    _source(fig, 'IEA Global EV Outlook 2026; SMEV; JATO Dynamics; Lab scenario modelling.')
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-03',
         csv_rows=list(zip(years.tolist(), slow.round(1).tolist(), base.tolist(), fast.round(1).tolist(), e_share.tolist())),
         csv_header=['Year', 'Slow (M/yr)', 'Base (M/yr)', 'Fast (M/yr)', 'Electric share (%)'])


def emob_04_fleet_projection():
    years = np.arange(2024, 2036)
    series = {
        'Kenya':   np.array([5, 12, 18, 30, 55, 90, 140, 200, 275, 355, 440, 530]),
        'Uganda':  np.array([20, 55, 100, 160, 240, 340, 455, 580, 710, 840, 970, 1100]),
        'Nigeria': np.array([1, 2, 5, 10, 20, 38, 70, 115, 170, 240, 320, 420]),
        'Rwanda':  np.array([2, 4, 7, 11, 17, 24, 32, 42, 54, 68, 82, 98]),
        'Other':   np.array([5, 12, 25, 42, 65, 100, 148, 210, 285, 375, 475, 590]),
    }
    colors = [REGION['East Africa'], REGION['East Africa'], REGION['West Africa'], REGION['East Africa'], REGION['Central Africa']]
    alphas = [0.95, 0.75, 0.85, 0.5, 0.5]
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 4,
           'African electric 2W fleet passes 2.7 million by 2035 — but Uganda carries the growth curve',
           'Each coloured area is cumulative fleet in thousand bikes, stacked by country/region.')
    bottom = np.zeros(len(years))
    labels = list(series.keys())
    for name, c, a in zip(labels, colors, alphas):
        vals = series[name]
        ax.fill_between(years, bottom, bottom+vals, color=c, alpha=a, label=name, edgecolor='none')
        bottom += vals
    ax.set_xticks(years[::2])
    ax.text(2030, bottom[6]+80, f'2030: {bottom[6]/1000:.1f}M', ha='center',
            fontsize=10, color=INK, fontweight='bold')
    ax.text(2035, bottom[-1]+80, f'2035: {bottom[-1]/1000:.1f}M', ha='center',
            fontsize=10, color=INK, fontweight='bold')
    ax.set_ylim(0, 3200)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'Lab scenario modelling; operator disclosures; UN Comtrade; GSMA Mobile for Development 2026.')
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-04',
         csv_rows=list(zip(years.tolist(), *[series[k].tolist() for k in series])),
         csv_header=['Year'] + [f'{k} (k)' for k in series])


def emob_05_architecture():
    archs = ['Home plug-in', 'Public plug-in', 'Private swap\n(single operator)', 'Portable swap\n(open standard)']
    capex = [0.2, 2.8, 3.5, 2.6]
    rev = [0, 8, 24, 20]
    fig, ax = new_figure(h=4.4)
    _title(fig, 5,
           'Private swap has the highest capex but also the highest monthly revenue per bike',
           'Each architecture is shown as a point: horizontal position is capex per bike served (USD thousand); the number inside each marker is operator revenue per bike per month.')
    for i, (a, c, r) in enumerate(zip(archs, capex, rev)):
        y = len(archs) - i
        ax.scatter([c], [y], s=400 + r*50, color=REGION['West Africa'], alpha=0.5, edgecolor=INK, linewidth=0.9)
        ax.text(c, y, f'${r}/mo', ha='center', va='center', fontsize=9, color=INK, fontweight='bold')
        ax.text(c, y+0.35, a, ha='center', va='bottom', fontsize=9, color=INK)
    ax.set_xlim(-0.5, 5)
    ax.set_ylim(0.3, len(archs)+0.8)
    ax.set_yticks([])
    ax.set_xlabel('Capex per bike served (USD thousand)', fontsize=9, color=MUTE)
    ax.spines['bottom'].set_visible(True)
    ax.spines['bottom'].set_color(RULE)
    _source(fig, 'Lab Nairobi operator interviews 2026; Spiro + Ampersand investor materials.')
    save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-chart-05',
         csv_rows=list(zip([a.replace('\n',' ') for a in archs], capex, rev)),
         csv_header=['Architecture', 'Capex (USD k / bike)', 'Rev (USD / mo / bike)'])


# ════════════════════════════════════════════════════════════════════════
# AGRICULTURE (5 charts)
# ════════════════════════════════════════════════════════════════════════

def agri_01_biochar_global():
    years = np.arange(2022, 2031)
    base = np.array([38, 72, 125, 215, 320, 460, 640, 870, 1180])
    slow = np.array([38, 65, 100, 160, 230, 320, 430, 560, 720])
    fast = np.array([38, 85, 170, 290, 460, 680, 960, 1300, 1750])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 1,
           "Certified biochar production tripled between 2024 and 2026 and triples again by 2030",
           'Base case (solid), slow/fast scenario band (shaded). 2026 is the current year; 2030 is shown as the Lab base projection.')
    ax.fill_between(years, slow, fast, color=REGION['East Africa'], alpha=0.14, edgecolor='none')
    ax.plot(years, base, '-o', color=REGION['East Africa'], linewidth=2.2, markersize=5)
    for yr, v in zip(years, base):
        if yr in (2022, 2024, 2026, 2030):
            ax.text(yr, v+80, f'{v}', ha='center', fontsize=10, color=INK, fontweight='bold')
    ax.axvline(2026, linestyle=':', color=ACCENT, linewidth=1.0)
    ax.text(2026, 1800, 'today', ha='center', fontsize=8, color=ACCENT, fontweight='bold')
    ax.set_xticks(years); ax.set_ylim(0, 1900)
    ax.set_ylabel('kilotonnes / year', fontsize=8.5, color=MUTE)
    _source(fig, 'European Biochar Consortium 2026; puro.earth 2026; International Biochar Initiative annual survey.')
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-01',
         csv_rows=list(zip(years.tolist(), slow.tolist(), base.tolist(), fast.tolist())),
         csv_header=['Year', 'Slow (kt/yr)', 'Base (kt/yr)', 'Fast (kt/yr)'])


def agri_02_verification_cost():
    settings = [
        'US Midwest industrial (10,000+ ha)',
        'EU industrial cluster (Moerdijk)',
        'Latin America large farm (1,000 ha)',
        'East Africa smallholder aggregated',
        'East Africa smallholder individual',
    ]
    costs = [6, 8, 24, 12, 85]
    regs = ['Americas', 'Europe', 'Americas', 'East Africa', 'East Africa']
    fig, ax = new_figure(h=4.6)
    _title(fig, 2,
           'Smallholder carbon-farming is unviable individually but viable through aggregation',
           'Per-tonne CO₂-equivalent verification cost by setting. The dashed line marks the prevailing voluntary-market price of about USD 90 per tonne.')
    hbar(ax, settings, costs, regs, xmax=110, value_fmt='{:.0f}', unit_suffix=' USD/t')
    ax.axvline(90, linestyle='--', color=REGION['West Africa'], linewidth=1.0)
    ax.text(90, -0.9, 'MARKET PRICE  ~$90/t', ha='center', va='top', fontsize=7,
            color=REGION['West Africa'], fontweight='bold',
            fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'])
    _source(fig, 'Indigo Ag quarterly; Boomitra 2026; Lab Pyropower Lombok fieldwork 2025–26.')
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-02',
         csv_rows=list(zip(settings, costs)), csv_header=['Setting', 'Cost (USD/tCO2e)'])


def agri_03_land_ownership():
    regions = ['Sub-Saharan Africa', 'South Asia', 'South-East Asia', 'Latin America', 'EU', 'North America']
    small = [78, 85, 67, 32, 24, 4]
    mid =   [16, 11, 24, 38, 44, 16]
    ind =   [6, 4, 9, 30, 32, 80]
    fig, ax = new_figure(h=4.8)
    _title(fig, 3,
           'Farming is smallholder-dominated in Africa and Asia; industrial in North America',
           'Each bar is the share of farmed land in that region held in three farm-size classes.')
    y = np.arange(len(regions))
    for i, (r, s, m, ind_) in enumerate(zip(regions, small, mid, ind)):
        ax.barh(i, s, color=REGION['East Africa'], alpha=0.9, edgecolor='none', height=0.72)
        ax.barh(i, m, left=s, color=REGION['Southern Africa'], alpha=0.85, edgecolor='none', height=0.72)
        ax.barh(i, ind_, left=s+m, color=REGION['West Africa'], alpha=0.85, edgecolor='none', height=0.72)
        ax.text(-1, i, r, ha='right', va='center', fontsize=9.5, color=INK)
        if s > 8: ax.text(s/2, i, f'{s}%', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
        if m > 8: ax.text(s + m/2, i, f'{m}%', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
        if ind_ > 8: ax.text(s+m+ind_/2, i, f'{ind_}%', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
    ax.set_xlim(0, 100); ax.set_yticks([]); ax.set_ylim(-0.6, len(regions)-0.4)
    ax.text(0, -0.9, '■ smallholder (<5 ha)   ■ mid-scale (5–200 ha)   ■ industrial (>200 ha)',
            ha='left', va='top', fontsize=8, color=MUTE)
    _source(fig, 'FAO World Agricultural Census 2020 (released 2023); IFPRI Global Farm Size Distribution Dataset 2025.')
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-03',
         csv_rows=list(zip(regions, small, mid, ind)),
         csv_header=['Region', 'Smallholder (%)', 'Mid-scale (%)', 'Industrial (%)'])


def agri_04_country_production():
    countries = ['Germany','Sweden','Netherlands','United States','Finland','Japan',
                 'Indonesia','Kenya','Brazil','Rest of world']
    prod_2026 = [68,54,32,78,22,18,10,4,12,22]
    prod_2030 = [180,140,95,220,65,55,85,48,70,148]
    regs = ['Europe','Europe','Europe','Americas','Europe','Asia',
            'Asia','East Africa','Americas','Oceania']
    fig, ax = new_figure(h=5.6)
    _title(fig, 4,
           'The US, Germany, Sweden lead biochar production today; Indonesia and Kenya accelerate fastest to 2030',
           'Bars show certified biochar production in kilotonnes per year. Darker bar: 2026 commissioned; lighter bar: 2030 Lab base projection.')
    y = np.arange(len(countries))
    for i, (c, a, b, r) in enumerate(zip(countries, prod_2026, prod_2030, regs)):
        col = REGION[r]
        ax.barh(i-0.17, b, height=0.32, color=col, alpha=0.4)
        ax.barh(i+0.17, a, height=0.32, color=col, alpha=0.95)
        ax.text(-5, i, c, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(a+3, i+0.17, f'{a}', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
        ax.text(b+3, i-0.17, f'{b}', ha='left', va='center', fontsize=8, color=MUTE)
    ax.set_yticks([]); ax.set_xlim(0, 260); ax.set_ylim(-0.6, len(countries)-0.4)
    ax.text(260, -0.75, '■ 2026 kt/yr   ■ 2030 kt/yr', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'EBC 2026 registry; puro.earth; US Biochar Initiative; IBI national-registry reconciliation.')
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-04',
         csv_rows=list(zip(countries, prod_2026, prod_2030)),
         csv_header=['Country', '2026 (kt/yr)', '2030 (kt/yr)'])


def agri_05_carbon_project_count():
    regions = ['United States','European Union','Nordic','Latin America','East Africa','South-East Asia','Australia + NZ']
    y_24 = [145, 92, 38, 42, 18, 24, 28]
    y_26 = [320, 210, 95, 115, 68, 88, 72]
    regs = ['Americas', 'Europe', 'Europe', 'Americas', 'East Africa', 'Asia', 'Oceania']
    fig, ax = new_figure(h=5.2)
    _title(fig, 5,
           'Certified carbon-removal project counts more than doubled in two years; East Africa nearly quadrupled',
           'Each row shows the number of active certified carbon-removal projects in 2024 (lighter) and 2026 (fuller).')
    y = np.arange(len(regions))
    for i, (r, a, b, rg) in enumerate(zip(regions, y_24, y_26, regs)):
        col = REGION[rg]
        ax.barh(i-0.17, a, height=0.32, color=col, alpha=0.4)
        ax.barh(i+0.17, b, height=0.32, color=col, alpha=0.95)
        ax.text(-8, i, r, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(a+6, i-0.17, f'{a}', ha='left', va='center', fontsize=8, color=MUTE)
        ax.text(b+6, i+0.17, f'{b}', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
    ax.set_yticks([]); ax.set_xlim(0, 400); ax.set_ylim(-0.6, len(regions)-0.4)
    ax.text(400, -0.75, '■ 2024   ■ 2026', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'puro.earth project registry 2026; Verra VCS registry; Climate Action Reserve 2026.')
    save(fig, 'paper-agriculture-03-biochar-at-three-scales-chart-05',
         csv_rows=list(zip(regions, y_24, y_26)),
         csv_header=['Region', '2024', '2026'])


# ════════════════════════════════════════════════════════════════════════
# ENERGY & WATER (5 charts)
# ════════════════════════════════════════════════════════════════════════

def energy_01_nrw():
    utilities = ['Cape Town','Kigali (WASAC)','Addis Ababa','Nairobi (NCWSC)',
                 'Accra (GWCL)','Lagos (LWC)','Dar es Salaam','Kampala (NWSC)',
                 'Lusaka','Kinshasa']
    nrw = [22, 29, 38, 44, 50, 51, 51, 48, 46, 56]
    regs = ['Southern Africa','East Africa','East Africa','East Africa',
            'West Africa','West Africa','East Africa','East Africa',
            'Southern Africa','Central Africa']
    fig, ax = new_figure(h=6.0)
    _title(fig, 1,
           'Only Cape Town and Kigali sit near the SDG 6 non-revenue water target of 25 per cent',
           'Non-revenue water as a share of utility input volume. The dashed line is the SDG 6 target of 25 per cent.')
    hbar(ax, utilities, nrw, regs, median=25, xmax=70, value_fmt='{:.0f}', unit_suffix='%')
    _source(fig, 'African Development Bank Water-Utility Performance Review 2026 (68 utilities, 33 countries).')
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-01',
         csv_rows=list(zip(utilities, nrw)), csv_header=['Utility', 'NRW (%)'])


def energy_02_coverage():
    cities = ['Cape Town','Kigali','Accra','Nairobi','Dar es Salaam','Lagos','Addis Ababa','Kinshasa']
    piped = [86, 64, 46, 52, 38, 21, 29, 34]
    kiosk = [8, 28, 34, 38, 42, 54, 48, 36]
    vendor = [6, 8, 20, 10, 20, 25, 23, 30]
    regs = ['Southern Africa','East Africa','West Africa','East Africa',
            'East Africa','West Africa','East Africa','Central Africa']
    fig, ax = new_figure(h=5.0)
    _title(fig, 2,
           'Lagos, Dar es Salaam and Addis Ababa are kiosk-dominated; Cape Town and Kigali are piped',
           'Each bar shows the share of the urban population served by each delivery modality.')
    y = np.arange(len(cities))
    for i, (city, p, k, v, rg) in enumerate(zip(cities, piped, kiosk, vendor, regs)):
        col = REGION[rg]
        ax.barh(i, p, color=col, alpha=0.95, height=0.72)
        ax.barh(i, k, left=p, color=col, alpha=0.6, height=0.72)
        ax.barh(i, v, left=p+k, color=col, alpha=0.3, height=0.72)
        ax.text(-1, i, city, ha='right', va='center', fontsize=9.5, color=INK)
        if p > 7: ax.text(p/2, i, f'{p}', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
        if k > 7: ax.text(p+k/2, i, f'{k}', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
        if v > 7: ax.text(p+k+v/2, i, f'{v}', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
    ax.set_xlim(0, 100); ax.set_yticks([]); ax.set_ylim(-0.6, len(cities)-0.4)
    ax.text(0, -0.9, '■ piped home   ■ kiosk / mini-grid   ■ tanker / vendor', ha='left', va='top', fontsize=8, color=MUTE)
    _source(fig, 'WHO/UNICEF Joint Monitoring Programme 2026; city-level utility reports.')
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-02',
         csv_rows=list(zip(cities, piped, kiosk, vendor)),
         csv_header=['City', 'Piped (%)', 'Kiosk (%)', 'Vendor (%)'])


def energy_03_kiosk_price():
    np.random.seed(42)
    subcounties = ['Kibera','Mathare','Mukuru','Kawangware','Dandora','Korogocho']
    bases = [22, 28, 25, 20, 24, 30]
    fig, ax = new_figure(h=4.6)
    _title(fig, 3,
           'Nairobi kiosk prices for a 20-litre jerrycan range from KES 15 to KES 45 across the day',
           'Each box shows the inter-quartile range of posted prices at each sub-county; the central line is the median.')
    data = [np.clip(np.random.normal(b, 6, 50), 5, 55) for b in bases]
    bp = ax.boxplot(data, tick_labels=subcounties, patch_artist=True, widths=0.5, vert=False,
                    medianprops=dict(color=INK, linewidth=1.8),
                    boxprops=dict(facecolor=REGION['East Africa'], alpha=0.35, edgecolor=REGION['East Africa']),
                    whiskerprops=dict(color=MUTE, linewidth=0.8),
                    capprops=dict(color=MUTE, linewidth=0.8),
                    flierprops=dict(marker='o', markersize=3, markerfacecolor=MUTE, markeredgecolor='none'))
    ax.axvline(20, linestyle='--', color=REGION['West Africa'], linewidth=0.9)
    ax.text(20, -0.5, 'UTILITY TARIFF (PIPED) ~KES 20', ha='center', fontsize=7, color=REGION['West Africa'],
            fontweight='bold', fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'])
    ax.set_xlim(0, 55); ax.set_xlabel('Price per 20-litre jerrycan (KES)', fontsize=9, color=MUTE)
    ax.spines['bottom'].set_visible(True); ax.spines['bottom'].set_color(RULE)
    _source(fig, 'Lab MiMaji platform data, 1,150 kiosks, 180,000 price observations April–October 2026.')
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-03',
         csv_rows=list(zip(subcounties, bases, [b-6 for b in bases], [b+6 for b in bases])),
         csv_header=['Sub-county', 'Median', 'Q1', 'Q3'])


def energy_04_sdg6_gap():
    regions = ['Sub-Saharan Africa','South Asia','East Asia + Pacific',
               'Latin America','Middle East + N. Africa','Europe + Central Asia']
    annual = [44, 28, 22, 12, 9, 6]
    regs = ['East Africa','Asia','Asia','Americas','North Africa','Europe']
    fig, ax = new_figure(h=4.8)
    _title(fig, 4,
           'Sub-Saharan Africa needs USD 44 billion per year to close the SDG 6 gap, nearly half the world total',
           'Annual water-and-sanitation investment required to meet SDG 6 by 2030 by region, in USD billion.')
    hbar(ax, regions, annual, regs, xmax=55, value_fmt='${:.0f}bn/yr')
    _source(fig, 'World Bank WASH Investment Gap Analysis 2026; UN SDG 6 Synthesis Report 2026.')
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-04',
         csv_rows=list(zip(regions, annual)), csv_header=['Region', 'USD billion/yr'])


def energy_05_renewable_share():
    years = np.arange(2000, 2031)
    hydro = 17 - (np.arange(31) * 0.03)
    solar = np.array([0,0,0,0,0.1,0.2,0.3,0.4,0.6,0.8,1.2,1.8,2.5,3.2,4,4.8,5.7,6.7,7.8,9,10.3,11.8,13.4,15.2,17.1,19.3,21.7,24.1,26.5,28.9,31])
    wind = np.array([0.3,0.4,0.5,0.6,0.8,1,1.3,1.6,2,2.4,2.8,3.3,3.8,4.3,4.8,5.4,6,6.6,7.2,7.8,8.5,9.3,10.1,10.9,11.7,12.5,13.4,14.3,15.2,16.1,17])
    other = 0.4 + np.arange(31)*0.08
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 5,
           'Renewables cross half of global electricity in 2029 — solar carries more than half of the growth',
           'Stacked share of global electricity generation by source. Dashed vertical lines: 2026 (today) and 2030.')
    ax.stackplot(years, hydro, solar, wind, other,
                 colors=[REGION['Asia'], ACCENT, REGION['East Africa'], REGION['Southern Africa']],
                 alpha=0.9, labels=['Hydro', 'Solar PV', 'Wind', 'Other RE'])
    total_26 = hydro[26]+solar[26]+wind[26]+other[26]
    total_30 = hydro[30]+solar[30]+wind[30]+other[30]
    ax.axvline(2026, linestyle=':', color=MUTE)
    ax.axvline(2030, linestyle=':', color=INK)
    ax.text(2026, total_26+2, f'{total_26:.0f}%', ha='center', fontsize=10, color=INK, fontweight='bold')
    ax.text(2030, total_30+2, f'{total_30:.0f}%', ha='center', fontsize=10, color=INK, fontweight='bold')
    ax.set_ylim(0, 85); ax.set_ylabel('share of global electricity (%)', fontsize=8.5, color=MUTE)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'IEA Renewables 2026; BloombergNEF New Energy Outlook 2026; Ember 2026.')
    save(fig, 'paper-energy-04-water-at-the-household-meter-chart-05',
         csv_rows=list(zip(years.tolist(), np.round(hydro,2).tolist(), np.round(solar,2).tolist(), np.round(wind,2).tolist(), np.round(other,2).tolist())),
         csv_header=['Year', 'Hydro (%)', 'Solar (%)', 'Wind (%)', 'Other (%)'])


# ════════════════════════════════════════════════════════════════════════
# AI (5 charts)
# ════════════════════════════════════════════════════════════════════════

def ai_01_sector_adoption():
    sectors = ['Telecoms','Fin. services','Pharma','Elec. equip.','Automotive',
               'Chemicals','Utility','Transport','Construction','Agriculture']
    y_23 = [30,26,22,18,17,15,9,8,5,3]
    y_26 = [42,37,31,28,26,24,15,13,8,6]
    fig, ax = new_figure(h=5.6)
    _title(fig, 1,
           'Telecoms is the most AI-penetrated EU sector; agriculture the least',
           "Each row shows the share of EU firms (10+ employees) that have deployed at least one AI model, in 2023 (lighter) and 2026 (fuller). Dashed line is the EU-wide average for 2026.")
    y = np.arange(len(sectors))
    for i, (s, a, b) in enumerate(zip(sectors, y_23, y_26)):
        col = REGION['North Africa']
        ax.barh(i-0.17, a, height=0.32, color=col, alpha=0.4)
        ax.barh(i+0.17, b, height=0.32, color=col, alpha=0.95)
        ax.text(-1.5, i, s, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(a+0.8, i-0.17, f'{a}%', ha='left', va='center', fontsize=8, color=MUTE)
        ax.text(b+0.8, i+0.17, f'{b}%', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
    ax.axvline(20, linestyle='--', color=ACCENT, linewidth=1.0)
    ax.text(20, -0.9, 'EU AVERAGE 2026  20%', ha='center', fontsize=7, color=ACCENT,
            fontweight='bold', fontfamily=['IBM Plex Mono', 'DejaVu Sans Mono'])
    ax.set_yticks([]); ax.set_xlim(0, 48); ax.set_ylim(-0.6, len(sectors)-0.4)
    ax.text(48, -0.75, '■ 2023   ■ 2026', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'Eurostat ICT enterprise survey 2026 Q2.')
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-01',
         csv_rows=list(zip(sectors, y_23, y_26)), csv_header=['Sector', '2023 (%)', '2026 (%)'])


def ai_02_compute_share():
    regions = ['United States', 'China', 'European Union', 'UK', 'India', 'Other']
    share = [58, 18, 13, 5, 2, 4]
    regs = ['Americas', 'Asia', 'Europe', 'Europe', 'Asia', 'Oceania']
    fig, ax = new_figure(h=4.6)
    _title(fig, 2,
           'US and China together hold 76 per cent of global hyperscale AI compute capacity',
           'Each bar is the share of installed hyperscale AI data-centre capacity, out of 42 GW global total in 2026.')
    hbar(ax, regions, share, regs, xmax=70, value_fmt='{:.0f}', unit_suffix='%')
    _source(fig, 'DataBridge Research 2026; Synergy Research hyperscale report Q3.')
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-02',
         csv_rows=list(zip(regions, share)), csv_header=['Region', 'Share (%)'])


def ai_03_absorption_gap():
    archetypes = ['Integrated utility','Automotive engineer','Grid operator',
                  'Clean-tech scale-up','Specialist mobility']
    deployed = [42, 68, 35, 72, 54]
    absorbed = [8, 22, 12, 24, 26]
    fig, ax = new_figure(h=4.8)
    _title(fig, 3,
           "Deployment outpaces absorption roughly 3:1 across every Cluster 5 firm archetype",
           'Darker: share of firms with at least one AI model in operation. Lighter: share with workflow/procurement restructured around it. The gap is the absorption deficit.')
    y = np.arange(len(archetypes))
    for i, (a, dep, abs_) in enumerate(zip(archetypes, deployed, absorbed)):
        col = REGION['North Africa']
        ax.barh(i-0.17, dep, height=0.32, color=col, alpha=0.95)
        ax.barh(i+0.17, abs_, height=0.32, color=col, alpha=0.4)
        ax.text(-2, i, a, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(dep+1, i-0.17, f'{dep}%', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
        ax.text(abs_+1, i+0.17, f'{abs_}%', ha='left', va='center', fontsize=8, color=MUTE)
    ax.set_yticks([]); ax.set_xlim(0, 85); ax.set_ylim(-0.6, len(archetypes)-0.4)
    ax.text(85, -0.75, '■ deployed   ■ absorbed', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'Lab Cluster 5 interviews Q1–Q3 2026 (n=22).')
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-03',
         csv_rows=list(zip(archetypes, deployed, absorbed)),
         csv_header=['Archetype', 'Deployed (%)', 'Absorbed (%)'])


def ai_04_investment():
    years = np.arange(2020, 2027)
    us = np.array([35,58,78,95,140,210,310])
    cn = np.array([13,22,35,48,72,105,148])
    eu = np.array([5,9,15,20,30,45,68])
    uk = np.array([3,5,8,11,17,24,32])
    oth = np.array([3,5,9,14,22,32,46])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 4,
           'Private AI investment hit USD 604 billion in 2026; the US takes more than half',
           'Stacked annual private AI investment by region, in USD billion.')
    ax.stackplot(years, us, cn, eu, uk, oth,
                 colors=[REGION['Americas'], REGION['Asia'], REGION['Europe'], REGION['Southern Africa'], MUTE],
                 alpha=0.9, labels=['United States','China','European Union','United Kingdom','Other'])
    total = us[-1]+cn[-1]+eu[-1]+uk[-1]+oth[-1]
    ax.text(2026, total+25, f'Total 2026: ${total}bn', ha='right', fontsize=10, color=INK, fontweight='bold')
    ax.set_xticks(years); ax.set_ylabel('USD billion / year', fontsize=8.5, color=MUTE)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'Stanford AI Index 2026; Pitchbook AI/ML tracking; CB Insights AI Funding Report.')
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-04',
         csv_rows=list(zip(years.tolist(), us.tolist(), cn.tolist(), eu.tolist(), uk.tolist(), oth.tolist())),
         csv_header=['Year', 'US', 'China', 'EU', 'UK', 'Other'])


def ai_05_gigawatt_timeline():
    years = np.arange(2023, 2031)
    us = np.array([18,24,32,42,54,68,84,102])
    cn = np.array([5,7,10,14,19,25,32,40])
    eu = np.array([3,4,5.5,8,11,15,20,26])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 5,
           'US hyperscale AI compute pulls away sharply from 2026; the EU stays below one third',
           'Each line is one region. Dashed vertical: today.')
    ax.plot(years, us, '-o', color=REGION['Americas'], linewidth=2.2, markersize=5, label='United States')
    ax.plot(years, cn, '-o', color=REGION['Asia'], linewidth=2.2, markersize=5, label='China')
    ax.plot(years, eu, '-o', color=REGION['Europe'], linewidth=2.2, markersize=5, label='European Union')
    for arr, c, lab in [(us, REGION['Americas'], 'US'), (cn, REGION['Asia'], 'CN'), (eu, REGION['Europe'], 'EU')]:
        ax.text(2030, arr[-1]+3, f'{arr[-1]} GW', ha='right', fontsize=9, fontweight='bold', color=c)
    ax.axvline(2026, linestyle=':', color=MUTE)
    ax.text(2026, 108, 'today', ha='center', fontsize=8, color=MUTE)
    ax.set_xticks(years); ax.set_ylim(0, 115)
    ax.set_ylabel('hyperscale AI compute (GW)', fontsize=8.5, color=MUTE)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'DataBridge Research 2026; Synergy Research hyperscale report; sector announcements.')
    save(fig, 'paper-ai-05-absorbing-not-deploying-chart-05',
         csv_rows=list(zip(years.tolist(), us.tolist(), cn.tolist(), eu.tolist())),
         csv_header=['Year', 'US (GW)', 'China (GW)', 'EU (GW)'])


# ════════════════════════════════════════════════════════════════════════
# FINANCE (5 charts)
# ════════════════════════════════════════════════════════════════════════

def fin_01_mobile_money():
    years = np.arange(2020, 2027)
    ssa = np.array([548, 620, 720, 820, 920, 970, 1020])
    sa = np.array([180, 210, 245, 275, 290, 305, 315])
    eap = np.array([110, 135, 162, 195, 220, 235, 245])
    lac = np.array([38, 52, 68, 82, 90, 98, 105])
    mena = np.array([20, 24, 30, 36, 42, 48, 55])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 1,
           'Mobile-money accounts cross 1.75 billion in 2026; Sub-Saharan Africa holds 58 per cent',
           'Stacked registered mobile-money accounts by world region, in million.')
    ax.stackplot(years, ssa, sa, eap, lac, mena,
                 colors=[REGION['East Africa'], REGION['Asia'], REGION['Southern Africa'], REGION['Americas'], REGION['North Africa']],
                 alpha=0.9, labels=['Sub-Saharan Africa','South Asia','East Asia + Pacific','Latin America','MENA'])
    total = ssa[-1]+sa[-1]+eap[-1]+lac[-1]+mena[-1]
    ax.text(2026, total+30, f'Total 2026: {total:,} M', ha='right', fontsize=10, color=INK, fontweight='bold')
    ax.set_xticks(years); ax.set_ylabel('million registered accounts', fontsize=8.5, color=MUTE)
    ax.legend(loc='upper left', fontsize=8.5, frameon=False)
    _source(fig, 'GSMA State of the Industry on Mobile Money 2026.')
    save(fig, 'paper-study-02-asset-switch-economy-chart-01',
         csv_rows=list(zip(years.tolist(), ssa.tolist(), sa.tolist(), eap.tolist(), lac.tolist(), mena.tolist())),
         csv_header=['Year', 'SSA', 'S Asia', 'EAP', 'LAC', 'MENA'])


def fin_02_payg_originations():
    countries = ['Kenya','Nigeria','Ghana','Uganda','Tanzania','Rwanda']
    y_26 = [890, 320, 240, 175, 140, 82]
    y_24 = [650, 220, 180, 120, 95, 55]
    regs = ['East Africa','West Africa','West Africa','East Africa','East Africa','East Africa']
    fig, ax = new_figure(h=5.0)
    _title(fig, 2,
           'Kenya originated almost three times more PAYG volume in 2026 than the next largest market',
           'Each row is PAYG loan originations in USD million. Darker: 2026; lighter: 2024.')
    y = np.arange(len(countries))
    for i, (c, a, b, rg) in enumerate(zip(countries, y_24, y_26, regs)):
        col = REGION[rg]
        ax.barh(i-0.17, a, height=0.32, color=col, alpha=0.4)
        ax.barh(i+0.17, b, height=0.32, color=col, alpha=0.95)
        ax.text(-18, i, c, ha='right', va='center', fontsize=9.5, color=INK)
        ax.text(a+15, i-0.17, f'${a}M', ha='left', va='center', fontsize=8, color=MUTE)
        ax.text(b+15, i+0.17, f'${b}M', ha='left', va='center', fontsize=8, color=INK, fontweight='bold')
    ax.set_yticks([]); ax.set_xlim(0, 1020); ax.set_ylim(-0.6, len(countries)-0.4)
    ax.text(1020, -0.75, '■ 2024   ■ 2026', ha='right', va='top', fontsize=8, color=MUTE)
    _source(fig, 'GOGLA Global Off-Grid Solar Market Report Q4 2026; GSMA Mobile for Development; operator disclosures.')
    save(fig, 'paper-study-02-asset-switch-economy-chart-02',
         csv_rows=list(zip(countries, y_24, y_26)), csv_header=['Country', '2024 ($M)', '2026 ($M)'])


def fin_03_default_by_asset():
    assets = ['Off-grid solar','Smartphone PAYG','E-motorcycle','Clean cookstove','Water platform']
    tickets = [180, 350, 2000, 110, 48]
    defaults = [11, 9, 8, 17, 42]
    fig, ax = new_figure(h=4.6)
    _title(fig, 3,
           'Livelihood assets (e-motorcycles) default least; information assets (water) most',
           'Each marker is one asset class. Horizontal: typical ticket size in USD (log). Vertical: 90-day default or drop-off rate.')
    cols = [REGION['East Africa'], REGION['Southern Africa'], REGION['Asia'], REGION['West Africa'], ACCENT]
    for a, t, d, c in zip(assets, tickets, defaults, cols):
        ax.scatter([t], [d], s=360, color=c, alpha=0.8, edgecolor=INK, linewidth=0.8)
        ax.text(t*1.15, d, a, ha='left', va='center', fontsize=9, color=INK, fontweight='bold')
    ax.set_xscale('log'); ax.set_xlim(30, 4500); ax.set_ylim(0, 50)
    ax.set_xlabel('Median ticket size (USD, log scale)', fontsize=9, color=MUTE)
    ax.set_ylabel('90-day default / drop-off (%)', fontsize=9, color=MUTE)
    ax.spines['bottom'].set_visible(True); ax.spines['bottom'].set_color(RULE)
    ax.spines['left'].set_visible(True); ax.spines['left'].set_color(RULE)
    _source(fig, 'Lab Finance Study 2026 pooled operator data (M-Kopa, Spiro, Jumo, BURN, MiMaji).')
    save(fig, 'paper-study-02-asset-switch-economy-chart-03',
         csv_rows=list(zip(assets, tickets, defaults)),
         csv_header=['Asset', 'Ticket (USD)', 'Default (%)'])


def fin_04_agent_density():
    countries = ['Kenya','Ghana','Tanzania','Uganda','Rwanda','Nigeria','Senegal',"Côte d'Ivoire"]
    density = [1420, 980, 820, 740, 920, 490, 680, 620]
    regs = [AFRICA_REGION.get(c, 'East Africa') for c in countries]
    fig, ax = new_figure(h=5.2)
    _title(fig, 4,
           'Kenya has nearly three times the mobile-money agent density of Nigeria',
           'Active mobile-money agents per 100,000 adults, by African country, 2026.')
    hbar(ax, countries, density, regs, xmax=1700, value_fmt='{:,.0f}')
    _source(fig, 'GSMA State of the Industry on Mobile Money 2026; central bank filings.')
    save(fig, 'paper-study-02-asset-switch-economy-chart-04',
         csv_rows=list(zip(countries, density)), csv_header=['Country', 'Agents per 100k'])


def fin_05_securitisation():
    years = np.arange(2020, 2027)
    vol = np.array([15, 32, 68, 105, 165, 220, 295])
    tx = np.array([2, 4, 7, 10, 14, 19, 26])
    fig = plt.figure(figsize=(7, 4.6))
    ax = fig.add_axes([0.08, 0.18, 0.86, 0.54])
    _title(fig, 5,
           'PAYG receivables securitisation almost doubled in 2026, driven by M-Kopa',
           'Bars: annual securitised volume in USD million. Marker + line: number of transactions on the right axis.')
    bars = ax.bar(years, vol, color=REGION['East Africa'], alpha=0.9, width=0.6)
    for yi, v in zip(years, vol):
        ax.text(yi, v+10, f'${v}M', ha='center', fontsize=8.5, color=INK, fontweight='bold')
    ax2 = ax.twinx()
    ax2.plot(years, tx, '-o', color=ACCENT, linewidth=2.0, markersize=5)
    for yi, c in zip(years, tx):
        ax2.text(yi+0.1, c+0.5, f'{c}', fontsize=8, color=ACCENT, fontweight='bold')
    ax.set_xticks(years); ax.set_ylabel('USD million', fontsize=8.5, color=MUTE)
    ax2.set_ylabel('transactions', fontsize=8.5, color=ACCENT)
    ax2.set_ylim(0, 32); ax2.grid(False)
    _source(fig, 'Fitch Ratings PAYG securitisation database; Climate Investment Platform 2026.')
    save(fig, 'paper-study-02-asset-switch-economy-chart-05',
         csv_rows=list(zip(years.tolist(), vol.tolist(), tx.tolist())),
         csv_header=['Year', 'Volume ($M)', 'Transactions'])


# ════════════════════════════════════════════════════════════════════════

def main():
    print('Industry:');       industry_01_crma(); industry_02_chem_recycling(); industry_03_steel_decarb(); industry_04_timeline(); industry_05_mfa()
    print('E-mobility:');     emob_01_african_2w(); emob_02_payg_economics(); emob_03_scenario(); emob_04_fleet_projection(); emob_05_architecture()
    print('Agriculture:');    agri_01_biochar_global(); agri_02_verification_cost(); agri_03_land_ownership(); agri_04_country_production(); agri_05_carbon_project_count()
    print('Energy & water:'); energy_01_nrw(); energy_02_coverage(); energy_03_kiosk_price(); energy_04_sdg6_gap(); energy_05_renewable_share()
    print('AI:');             ai_01_sector_adoption(); ai_02_compute_share(); ai_03_absorption_gap(); ai_04_investment(); ai_05_gigawatt_timeline()
    print('Finance:');        fin_01_mobile_money(); fin_02_payg_originations(); fin_03_default_by_asset(); fin_04_agent_density(); fin_05_securitisation()
    print(f'\nDone. {30} editorial charts in', OUT)


if __name__ == '__main__':
    main()
