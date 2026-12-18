"""World, Europe, United States, China and Asia charts for Report 01 (World Bank WDI via ritachart.wb)."""
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import ritachart as rc

INK, MUTE, LINE = '#111110', '#6E6658', '#E6E4DE'
A6 = ['IDN', 'THA', 'MYS', 'VNM', 'PHL', 'SGP']
COL = {'China': '#B4552F', 'European Union': '#6B3F87', 'United States': '#1F3A60', 'Japan': '#8A877F',
       'ASEAN-6': '#C99531', 'India': '#3F7A62', 'Korea': '#4A8C98', 'Sub-Saharan Africa': '#111110'}
NAME = {'CHN': 'China', 'EUU': 'European Union', 'USA': 'United States', 'JPN': 'Japan', 'A6': 'ASEAN-6',
        'IND': 'India', 'KOR': 'Korea', 'SSF': 'Sub-Saharan Africa'}


def _wide(ind, start, end, codes):
    d = rc.wb(ind, codes, start=start, end=end)
    return d.pivot(index='year', columns='iso3', values='value').sort_index()


def _lines(ax, p, order, scale=1.0, fmt='{:,.0f}', unit='', nudge=None, lw=1.7, marker=False, pos=None, xlab=None):
    nudge = nudge or {}; pos = pos or {}
    for code in order:
        s = (p[code] / scale).dropna()
        c = COL[NAME[code]]
        ax.plot(s.index, s.values, color=c, lw=lw, marker='o' if marker else None, ms=2.2)
        y = pos.get(code, s.values[-1] + nudge.get(code, 0))
        ax.text((xlab or s.index[-1]) + 0.4, y, f'{NAME[code]} {fmt.format(s.values[-1])}{unit}' + (f' ({s.index[-1]})' if marker else ''),
                fontsize=7, color=c, va='center')
    ax.grid(axis='y', color=LINE, lw=0.5); ax.set_axisbelow(True)


def mva_big(out):
    """Manufacturing value added, current US$ billion, 2000-2025, big producers plus ASEAN-6 and sub-Saharan Africa."""
    codes = ['CHN', 'EUU', 'USA', 'JPN', 'IND', 'KOR', 'SSF', 'WLD'] + A6
    p = _wide('NV.IND.MANF.CD', 2000, 2025, codes)
    p['A6'] = p[A6].sum(axis=1, min_count=6)
    order = ['CHN', 'EUU', 'USA', 'JPN', 'A6', 'IND', 'KOR', 'SSF']
    fig, ax = plt.subplots(figsize=(rc.W, 3.6))
    _lines(ax, p, order, scale=1e9, xlab=2025, pos={'CHN': 4823, 'EUU': 3140, 'USA': 2800, 'A6': 960, 'JPN': 760, 'IND': 560, 'KOR': 380, 'SSF': 190})
    ax.set_xlim(2000, 2031.5); ax.set_ylim(0, 5200)
    ax.set_ylabel('US$ BILLION, CURRENT PRICES', color=MUTE, fontsize=7, family=rc.MONO)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    i10 = p['CHN'].loc[2010] / 1e9
    ax.annotate('China passes the\nUnited States, 2010', xy=(2010, i10), xytext=(2003.2, 3000), fontsize=6.6, color=MUTE,
                family=rc.MONO, arrowprops=dict(arrowstyle='-', color=MUTE, lw=0.6))
    fig.tight_layout()
    d = (p[order + ['WLD']] / 1e9).round(1).reset_index().rename(columns={**NAME, 'WLD': 'World'})
    rc.save(fig, d, out)
    return p


def rd_big(out):
    """R&D spending as % of GDP, 2000-latest, big economies plus Thailand and Malaysia."""
    codes = ['KOR', 'JPN', 'USA', 'CHN', 'EUU', 'IND']
    p = _wide('GB.XPD.RSDV.GD.ZS', 2000, 2025, codes)
    fig, ax = plt.subplots(figsize=(rc.W, 3.0))
    _lines(ax, p, codes, fmt='{:.2f}', unit='%', xlab=2023, pos={'KOR': 4.94, 'USA': 3.6, 'JPN': 3.2, 'CHN': 2.62, 'EUU': 2.2, 'IND': 0.82})
    ax.set_xlim(2000, 2030.5); ax.set_ylim(0, 5.4)
    ax.set_ylabel('% OF GDP', color=MUTE, fontsize=7, family=rc.MONO)
    fig.tight_layout()
    rc.save(fig, p[codes].round(2).reset_index().rename(columns=NAME), out)
    return p


def fdi_asia(out):
    """A: FDI net inflows, US$ bn, China vs ASEAN-6 vs India vs sub-Saharan Africa. B: ASEAN-6 by country, latest year."""
    codes = ['CHN', 'IND', 'SSF'] + A6
    p = _wide('BX.KLT.DINV.CD.WD', 2005, 2025, codes)
    p['A6'] = p[A6].sum(axis=1, min_count=6)
    fig = plt.figure(figsize=(rc.W, 3.3))
    ax = fig.add_axes([0.08, 0.13, 0.50, 0.74]); bx = fig.add_axes([0.73, 0.13, 0.25, 0.74])
    order = ['CHN', 'A6', 'IND', 'SSF']
    for code in order:
        s = (p[code] / 1e9).dropna(); c = COL[NAME[code]]
        ax.plot(s.index, s.values, color=c, lw=1.7)
    yl = p.index.max()
    lab = {'CHN': (2012.2, 330), 'A6': (2005.3, 190), 'IND': (2005.3, 70), 'SSF': (2012.5, -45)}
    for code in order:
        ax.text(*lab[code], NAME[code], color=COL[NAME[code]], fontsize=7, fontweight='bold')
    for code, ty in [('CHN', 95), ('A6', 262), ('IND', 22), ('SSF', 58)]:
        v = p[code].loc[yl] / 1e9
        ax.text(yl + 0.3, ty, f'{v:,.0f}', color=COL[NAME[code]], fontsize=6.8, va='center')
    pk = p['CHN'].idxmax(); pv = p['CHN'].max() / 1e9
    ax.annotate(f'{pk}: {pv:,.0f}', xy=(pk, pv), xytext=(pk - 6.5, pv + 8), fontsize=6.6, color=COL['China'], family=rc.MONO,
                arrowprops=dict(arrowstyle='-', color=COL['China'], lw=0.6))
    ax.axhline(0, color=MUTE, lw=0.6)
    ax.set_xlim(2005, yl + 2.2); ax.set_ylim(-60, 400)
    ax.grid(axis='y', color=LINE, lw=0.5); ax.set_axisbelow(True)
    ax.set_ylabel('US$ BILLION A YEAR', color=MUTE, fontsize=7, family=rc.MONO)
    fig.text(0.0, 0.95, 'A  FOREIGN DIRECT INVESTMENT, NET INFLOWS', fontsize=7, family=rc.MONO, color=INK, fontweight='bold')
    b = (p.loc[yl, A6] / 1e9).sort_values()
    names = {'IDN': 'Indonesia', 'THA': 'Thailand', 'MYS': 'Malaysia', 'VNM': 'Vietnam', 'PHL': 'Philippines', 'SGP': 'Singapore'}
    bx.barh(range(len(b)), b.values, color=COL['ASEAN-6'], height=0.62)
    for i, v in enumerate(b.values): bx.text(v + 3, i, f'{v:,.0f}', va='center', fontsize=6.8)
    bx.set_yticks(range(len(b))); bx.set_yticklabels([names[c] for c in b.index], fontsize=7)
    bx.spines['left'].set_visible(False); bx.tick_params(axis='y', length=0)
    bx.set_xlim(0, b.max() * 1.3); bx.set_xticks([])
    for s in ('bottom', 'top', 'right'): bx.spines[s].set_visible(False)
    fig.text(0.63, 0.95, f'B  ASEAN-6 BY COUNTRY, {yl}', fontsize=7, family=rc.MONO, color=INK, fontweight='bold')
    d = (p[order + A6] / 1e9).round(1).reset_index().rename(columns=NAME)
    rc.save(fig, d, out)
    return p


def asia_africa_mva(out):
    """Dumbbell, log scale: manufacturing value added in 2010 and the latest year, Asian and African economies."""
    asia = {'IDN': 'Indonesia', 'THA': 'Thailand', 'VNM': 'Vietnam', 'MYS': 'Malaysia', 'SGP': 'Singapore', 'PHL': 'Philippines',
            'BGD': 'Bangladesh', 'IND': 'India'}
    africa = {'EGY': 'Egypt', 'ZAF': 'South Africa', 'NGA': 'Nigeria', 'MAR': 'Morocco', 'ETH': 'Ethiopia', 'KEN': 'Kenya'}
    names = {**asia, **africa}
    p = _wide('NV.IND.MANF.CD', 2010, 2025, list(names))
    rows = []
    for c, n in names.items():
        s = p[c].dropna()
        rows.append(dict(iso3=c, country=n, group='Asia' if c in asia else 'Africa', v2010=s.loc[2010] / 1e9,
                         latest=s.iloc[-1] / 1e9, year=int(s.index[-1])))
    d = pd.DataFrame(rows)
    d['growth'] = d.latest / d.v2010
    d = pd.concat([d[d.group == 'Africa'].sort_values('latest'), d[d.group == 'Asia'].sort_values('latest')])
    n = len(d); y = np.arange(n) + np.where(d.group.values == 'Asia', 0.8, 0)
    fig, ax = plt.subplots(figsize=(rc.W, 3.9))
    for yi, (_, r) in zip(y, d.iterrows()):
        c = COL['ASEAN-6'] if r.group == 'Asia' else COL['United States']
        ax.plot([r.v2010, r.latest], [yi, yi], color='#CFCCC5', lw=1.2, zorder=1)
        ax.scatter([r.v2010], [yi], s=16, color='white', edgecolor=c, lw=1.1, zorder=2)
        ax.scatter([r.latest], [yi], s=18, color=c, zorder=3)
        ax.text(max(r.v2010, r.latest) * 1.12, yi, f'{r.latest:,.0f}  (×{r.growth:.1f})', fontsize=6.8, va='center', color=INK)
    ax.set_xscale('log'); ax.set_xlim(0.8, 1500)
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]); ax.set_xticklabels(['1', '2', '5', '10', '20', '50', '100', '200', '500', '1,000'], fontsize=7)
    ax.set_yticks(y); ax.set_yticklabels(d.country, fontsize=7.4)
    ax.spines['left'].set_visible(False); ax.tick_params(axis='y', length=0)
    ax.grid(axis='x', color=LINE, lw=0.5); ax.set_axisbelow(True)
    ax.set_xlabel('US$ BILLION, CURRENT PRICES, LOG SCALE', color=MUTE, fontsize=7, family=rc.MONO)
    na = (d.group == 'Africa').sum()
    ax.text(0.85, y[na - 1] + 0.55, 'AFRICA', fontsize=6.8, family=rc.MONO, color=COL['United States'], fontweight='bold')
    ax.text(0.85, y[-1] + 0.55, 'ASIA', fontsize=6.8, family=rc.MONO, color=COL['ASEAN-6'], fontweight='bold')
    ax.set_ylim(-0.7, y[-1] + 1.1)
    h = [plt.Line2D([0], [0], marker='o', ls='', ms=5, mfc='white', mec=MUTE), plt.Line2D([0], [0], marker='o', ls='', ms=5, color=MUTE)]
    fig.legend(h, ['2010', 'LATEST YEAR'], loc='upper right', bbox_to_anchor=(1, 1.0), ncol=2, prop={'family': rc.MONO, 'size': 6.6},
               frameon=False, borderaxespad=0)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    rc.save(fig, d.round(2), out)
    return d
