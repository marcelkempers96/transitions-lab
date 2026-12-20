#!/usr/bin/env python3
"""RITA-style editorial chart generator for the TLab pilot.

Produces PNG + CSV for each chart. No matplotlib defaults.
"""
import pathlib, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent

INK = '#111110'
MUTE = '#6E6A60'
RULE = '#D8D3C3'
PAPER = '#FAF8F2'
SAND = '#F1EADA'

# Region colours
R = {
    'EA': '#2A5E3F',  # East Africa — dark green
    'SA': '#C99531',  # Southern Africa — amber
    'WA': '#B4552F',  # West Africa — coral
    'CA': '#78926A',  # Central Africa — sage
    'NA': '#5C3B6E',  # North Africa — plum
    'AS': '#2E4C7C',  # Asia — navy
    'EU': '#111110',  # Europe — ink
    'AM': '#4DA3C3',  # Americas — teal
}

plt.rcParams.update({
    'font.family': ['IBM Plex Sans', 'DejaVu Sans'],
    'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.spines.left': False, 'axes.spines.bottom': False,
    'axes.edgecolor': RULE, 'axes.linewidth': 0.6,
    'axes.grid': False,
    'xtick.color': MUTE, 'ytick.color': INK,
    'xtick.major.size': 0, 'ytick.major.size': 0,
    'xtick.labelsize': 8.5, 'ytick.labelsize': 10,
    'figure.facecolor': PAPER, 'axes.facecolor': PAPER, 'savefig.facecolor': PAPER,
    'patch.linewidth': 0,
})


def _mono():
    return ['IBM Plex Mono', 'DejaVu Sans Mono']


def ch1_f1_african_deployment():
    """Six African markets, electric share of new 2W sales 2026."""
    rows = [
        ('Uganda',       20.0, 'EA', True),
        ('Rwanda',       12.1, 'EA', True),
        ('Tanzania',     10.9, 'EA', True),
        ('Kenya',         8.2, 'EA', True),
        ('South Africa',  3.8, 'SA', True),
        ('Nigeria',       1.5, 'WA', True),
        ('Benin',        14.5, 'WA', False),
        ('Egypt',         3.9, 'NA', False),
        ('Ghana',         2.4, 'WA', False),
        ('Zambia',        2.0, 'SA', False),
        ('Zimbabwe',      1.0, 'SA', False),
        ('Angola',        0.4, 'SA', False),
        ('Cameroon',      1.0, 'CA', False),
        ('Mozambique',    0.5, 'SA', False),
        ('Malawi',        0.4, 'SA', False),
        ('Senegal',       1.2, 'WA', False),
        ('Mali',          0.3, 'WA', False),
    ]
    # Sort descending
    rows.sort(key=lambda r: -r[1])
    countries = [r[0] for r in rows]
    values = [r[1] for r in rows]
    regions = [r[2] for r in rows]
    focus = [r[3] for r in rows]

    fig = plt.figure(figsize=(7.3, 6.4))
    ax = fig.add_axes([0.22, 0.20, 0.70, 0.70])

    # Region legend above plot (mono small caps)
    legend_regions = [('EAST AFRICA', 'EA'), ('SOUTHERN AFRICA', 'SA'), ('WEST AFRICA', 'WA'),
                      ('CENTRAL AFRICA', 'CA'), ('NORTH AFRICA', 'NA')]
    x = 0.06
    for lbl, key in legend_regions:
        fig.text(x, 0.96, '■', color=R[key], fontsize=10, ha='left', va='center')
        fig.text(x + 0.015, 0.96, lbl, color=MUTE, fontsize=7, ha='left', va='center',
                 fontfamily=_mono(), fontweight='bold')
        x += 0.017 + len(lbl) * 0.0073 + 0.013

    y = np.arange(len(countries))[::-1]
    for i, (c, v, rg, is_focus) in enumerate(zip(countries, values, regions, focus)):
        yi = y[i]
        alpha = 0.95 if is_focus else 0.38
        ax.barh(yi, v, color=R[rg], alpha=alpha, height=0.72)
        # country label left
        weight = 'bold' if is_focus else 'normal'
        col = INK if is_focus else MUTE
        ax.text(-0.6, yi, c, ha='right', va='center', fontsize=9.5, color=col, fontweight=weight)
        # value label right
        ax.text(v + 0.3, yi, f'{v:.1f}%', ha='left', va='center',
                fontsize=9, color=INK if is_focus else MUTE,
                fontweight=weight)

    ax.set_xlim(0, 25); ax.set_ylim(-0.5, len(countries) - 0.5)
    ax.set_yticks([])
    # African median dashed reference (label at top above bars, RITA style)
    median = float(np.median(values))
    ax.axvline(median, linestyle='--', color=MUTE, linewidth=0.7)
    ax.text(median, len(countries) - 0.1, f'MEDIAN {median:.1f}%',
            ha='center', va='bottom', fontsize=7.5, color=MUTE,
            fontfamily=_mono(), fontweight='bold')
    # x axis label
    ax.set_xlabel('Electric share of new 2W sales, 2026 (%)', fontsize=8.5, color=MUTE, labelpad=10)
    ax.spines['bottom'].set_visible(True)
    ax.spines['bottom'].set_color(RULE)
    ax.tick_params(axis='x', labelsize=8.5, colors=MUTE)

    # Note + source below the chart (inside the figure PNG, RITA style)
    fig.text(0.06, 0.07,
             'Note. African 2W markets with reported or estimated electric share for 2026. Six focus countries\n'
             '(Kenya, Uganda, Tanzania, Rwanda, Nigeria, South Africa) in full colour; the dashed line is the median of the 17 markets shown.',
             fontsize=7.5, color=INK, ha='left')
    fig.text(0.06, 0.015,
             'Source. UN Comtrade 2026; GSMA Mobile for Development 2026; CleanTechnica 2026; operator disclosures (Spiro, Ampersand, M-Kopa).',
             fontsize=7.5, color=MUTE, fontstyle='italic', ha='left')

    out = HERE / 'ch1-f1-african-deployment.png'
    fig.savefig(out, dpi=280, bbox_inches='tight', pad_inches=0.18, facecolor=PAPER)
    plt.close(fig)
    with (HERE / 'ch1-f1-african-deployment.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['Country', 'Electric share 2026 (%)', 'Region', 'Focus country'])
        w.writerows([(r[0], r[1], r[2], r[3]) for r in rows])
    print(f'wrote {out.name}')


if __name__ == '__main__':
    ch1_f1_african_deployment()
