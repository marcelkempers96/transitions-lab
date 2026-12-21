"""Battery-electric car exports (HS 870380), UN Comtrade 2020 and 2025: who exports and where China's and Germany's go."""
import os
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, FancyArrowPatch
import ritachart as rc, ritamap as rm
from worldmap import equal_earth, _paths, _land_x

HERE = os.path.dirname(os.path.abspath(__file__))
CN, DE = '#B4552F', '#1F3A60'
HUB = {'Europe': (-8, 38), 'North America': (-97, 41), 'Latin America': (-58, -14), 'Asia-Pacific': (128, -18),
       'Middle East & Central Asia': (50, 30), 'Africa': (22, 2)}
ORIG = {'China': (114, 31), 'Germany': (11, 51.5)}


def _region_of():
    out = {}
    for f in rm.ne()['features']:
        p = f['properties']
        try: n3 = int(p.get('ISO_N3_EH') or p.get('ISO_N3'))
        except (TypeError, ValueError): continue
        c, wb = p.get('CONTINENT'), p.get('REGION_WB')
        if c == 'Europe': r = 'Europe'
        elif c == 'Africa': r = 'Africa'
        elif wb == 'North America': r = 'North America'
        elif wb == 'Latin America & Caribbean': r = 'Latin America'
        elif wb in ('East Asia & Pacific', 'South Asia') or c == 'Oceania': r = 'Asia-Pacific'
        else: r = 'Middle East & Central Asia'
        out[n3] = r
    out.update({842: 'North America', 251: 'Europe', 579: 'Europe', 757: 'Europe', 699: 'Asia-Pacific', 344: 'Asia-Pacific',
                490: 'Asia-Pacific', 446: 'Asia-Pacific'})
    return out


def _arc(ax, a, b, w, c, bend=0.25):
    (x0, y0), (x1, y1) = equal_earth(*a), equal_earth(*b)
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), connectionstyle=f'arc3,rad={bend}', arrowstyle='-|>,head_length=2.2,head_width=1.4',
                                 mutation_scale=1, lw=w, color=c, alpha=0.82, zorder=4, shrinkA=0, shrinkB=2))


def flows(out):
    bi = pd.read_csv(os.path.join(HERE, 'data', 'ev_bilateral_2025.csv'))
    ex = pd.read_csv(os.path.join(HERE, 'data', 'ev_exporters.csv'))
    reg = _region_of()
    bi['region'] = bi['partner_m49'].map(reg).fillna('Middle East & Central Asia')
    g = bi[bi.exporter.isin(['China', 'Germany'])].groupby(['exporter', 'region'])['value_usd_m'].sum().unstack(0).fillna(0) / 1000
    fig = plt.figure(figsize=(rc.W, 5.6))
    ax = fig.add_axes([0.0, 0.40, 1.0, 0.56])
    for iso, name, path in _paths():
        ax.add_patch(PathPatch(path, facecolor='#ECEAE4', edgecolor='white', lw=0.25, zorder=1))
    bends = {('China', 'Europe'): 0.3, ('China', 'North America'): 0.3, ('China', 'Latin America'): 0.25, ('China', 'Asia-Pacific'): 0.35,
             ('China', 'Middle East & Central Asia'): 0.2, ('China', 'Africa'): 0.25,
             ('Germany', 'Europe'): 0.55, ('Germany', 'North America'): 0.25, ('Germany', 'Latin America'): 0.3,
             ('Germany', 'Asia-Pacific'): -0.25, ('Germany', 'Middle East & Central Asia'): 0.25, ('Germany', 'Africa'): -0.3}
    for exp, c in (('China', CN), ('Germany', DE)):
        for r, v in g[exp].items():
            if v < 0.05: continue
            _arc(ax, ORIG[exp], HUB[r], max(0.5, v * 0.32), c, bends[(exp, r)])
        x, y = equal_earth(*ORIG[exp]); ax.plot(x, y, 'o', ms=5, color=c, zorder=6, mec='white', mew=0.8)
    lab = {'Europe': (-24, 27, 'center'), 'North America': (-100, 56, 'center'), 'Latin America': (-62, -30, 'center'),
           'Asia-Pacific': (150, -40, 'center'), 'Middle East & Central Asia': (58, 12, 'center'), 'Africa': (18, -14, 'center')}
    for r, (lo, la, ha) in lab.items():
        x, y = equal_earth(lo, la)
        ax.text(x, y, r.upper(), family=rc.MONO, fontsize=5.8, color='#45433F', ha=ha, va='bottom', zorder=7)
        ax.text(x, y - 0.012, f"China {g.loc[r, 'China']:.1f}  ·  Germany {g.loc[r, 'Germany']:.1f}", fontsize=6.2, ha=ha, va='top', zorder=7,
                color=rc.INK)
    for exp, (dx, dy) in (('China', (8, 4)), ('Germany', (14, 9))):
        x, y = equal_earth(ORIG[exp][0] + dx, ORIG[exp][1] + dy)
        ax.text(x, y, exp, fontsize=7.4, fontweight='bold', color=CN if exp == 'China' else DE, zorder=7, ha='left')
    x0, x1 = _land_x(); _, y0 = equal_earth(0, -50); _, y1 = equal_earth(0, 78)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal'); ax.axis('off')
    ax.text(0.0, 1.02, 'WHERE THE CARS GO, 2025, US$ BILLION (LINE WIDTH = VALUE)', transform=ax.transAxes, family=rc.MONO, fontsize=6.4, color='#45433F')
    # bottom: exporters 2020 vs 2025
    bx = fig.add_axes([0.2, 0.05, 0.44, 0.30])
    e = ex.pivot(index='exporter', columns='year', values='value_usd_bn').fillna(0)
    e = e.rename(index={'Rep. of Korea': 'Korea', 'Czechia': 'Czechia', 'United Kingdom': 'UK', 'USA': 'United States'})
    e = e.sort_values(2025).iloc[-11:]
    if 'South Africa' not in e.index: e.loc['South Africa'] = ex[ex.exporter == 'South Africa'].set_index('year')['value_usd_bn']
    e = e.sort_values(2025)
    y = np.arange(len(e))
    cols = [CN if n == 'China' else DE if n == 'Germany' else '#8A877F' for n in e.index]
    bx.barh(y, e[2025], color=cols, height=0.62)
    z = e[2020] > 0
    bx.scatter(e[2020][z], y[z], s=9, facecolor='white', edgecolor=rc.INK, lw=0.6, zorder=3)
    for i, (n, r) in enumerate(e.iterrows()):
        bx.text(-0.6, i, n, ha='right', va='center', fontsize=6.6, color=rc.INK)
        bx.text(max(r[2025], r[2020]) + 0.8, i, f'{r[2025]:.1f}' if r[2025] >= 0.05 else 'under 0.01', va='center', fontsize=6.2, color=rc.INK)
    bx.set_xlim(0, 47); bx.set_yticks([]); bx.spines[['left', 'top', 'right']].set_visible(False)
    bx.tick_params(axis='x', labelsize=6); bx.spines['bottom'].set_color(rc.LINE)
    bx.set_title('EXPORTS OF BATTERY-ELECTRIC CARS, US$ BILLION\nBARS 2025, OPEN DOTS 2020', loc='left', family=rc.MONO, fontsize=6.2, color='#45433F', pad=3)
    # right: units and unit value
    tx = fig.add_axes([0.70, 0.05, 0.29, 0.30]); tx.axis('off')
    b24 = ex[ex.year == 2025].set_index('exporter')
    tx.text(0, 1.0, 'CARS SHIPPED, 2025', family=rc.MONO, fontsize=6.2, color='#45433F', va='top')
    yy = 0.80
    for n, c in (('China', CN), ('Germany', DE), ('Rep. of Korea', '#8A877F')):
        u, v = b24.loc[n, 'units'], b24.loc[n, 'value_usd_bn'] * 1e9
        tx.text(0, yy, n.replace('Rep. of ', ''), fontsize=7.2, fontweight='bold', color=c, va='top')
        tx.text(0, yy - 0.09, f'{u / 1e6:.2f} million cars', fontsize=6.6, color=rc.INK, va='top')
        tx.text(0, yy - 0.17, f'US${v / u / 1000:.1f}k a car on average', fontsize=6.6, color=rc.INK, va='top')
        yy -= 0.30
    data = g.reset_index().rename(columns={'China': 'China_usd_bn', 'Germany': 'Germany_usd_bn'})
    rc.save(fig, data.round(2), out)
    return g, e
