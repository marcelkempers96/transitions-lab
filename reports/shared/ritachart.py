"""RITA chart kit: data fetchers (World Bank WDI, Our World in Data) and charts in the RITA report style.

Style: IBM Plex Sans labels, IBM Plex Mono uppercase legend, direct value labels, no grid, light axis,
key countries in full regional colour and bold, the rest in pale tints of their region.
Every chart is saved as PDF (for LaTeX) and the data behind it as CSV next to it.

Usage from a paper folder:
    import sys; sys.path.insert(0, '../shared'); import ritachart as rc
    df = rc.wb('EG.ELC.ACCS.ZS', rc.AFRICA, mrnev=1)          # latest value per country
    rc.hbar(df, 'value', 'figs/access', highlight={'KEN','NGA'}, xmax=100, unit='%')
"""
import json, os, time, urllib.request, io
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.colors import to_rgb

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, '..', 'data', 'cache')
os.makedirs(CACHE, exist_ok=True)

# ---------- fonts and palette ----------
SANS = 'IBM Plex Sans'; MONO = 'IBM Plex Mono'
plt.rcParams.update({
    'font.family': SANS, 'font.size': 8.5, 'axes.edgecolor': '#9A978F', 'axes.linewidth': 0.6,
    'xtick.color': '#6B6963', 'ytick.color': '#111110', 'xtick.major.width': 0.6, 'ytick.major.size': 0,
    'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42, 'svg.fonttype': 'none',
    'axes.titlesize': 9, 'legend.frameon': False,
})
INK = '#111110'; MUTE = '#6B6963'; LINE = '#DCDAD4'
REGION_COLOURS = {
    'East Africa': '#2F6B57', 'Southern Africa': '#D9A441', 'Central Africa': '#7FA33B',
    'West Africa': '#C2502A', 'North Africa': '#6B3F87', 'Asia': '#3E5BA9', 'Latin America': '#4A8C98',
    'Europe': '#111110', 'World': '#111110', 'Other': '#8A877F',
}
PROG = {'IND': '#1D6B55', 'MIN': '#C2502A', 'EN': '#E2A93B', 'INN': '#111110'}

def tint(hex_colour, f=0.62):
    """Pale version of a colour (mix with white by f)."""
    r, g, b = to_rgb(hex_colour)
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)

# ---------- African regions (AU regional groupings, ISO3) ----------
REGIONS = {
    'East Africa': 'BDI COM DJI ERI ETH KEN MDG MUS RWA SYC SOM SSD SDN TZA UGA',
    'Southern Africa': 'AGO BWA SWZ LSO MWI MOZ NAM ZAF ZMB ZWE',
    'Central Africa': 'CMR CAF TCD COG COD GNQ GAB STP',
    'West Africa': 'BEN BFA CPV CIV GMB GHA GIN GNB LBR MLI MRT NER NGA SEN SLE TGO',
    'North Africa': 'DZA EGY LBY MAR TUN',
}
REGION_OF = {c: r for r, cs in REGIONS.items() for c in cs.split()}
AFRICA = sorted(REGION_OF)
COMPARATORS = {'CHN': 'Asia', 'IND': 'Asia', 'VNM': 'Asia', 'IDN': 'Asia', 'BGD': 'Asia', 'THA': 'Asia', 'MYS': 'Asia',
               'BRA': 'Latin America', 'MEX': 'Latin America', 'CHL': 'Latin America', 'EUU': 'Europe', 'WLD': 'World',
               'SSF': 'Other'}
def region(iso3): return REGION_OF.get(iso3, COMPARATORS.get(iso3, 'Other'))

SHORT = {'Congo, Dem. Rep.': 'DR Congo', 'Congo, Rep.': 'Congo', "Cote d'Ivoire": "Côte d'Ivoire", 'Egypt, Arab Rep.': 'Egypt',
         'Gambia, The': 'Gambia', 'Central African Republic': 'CAR', 'Sao Tome and Principe': 'São Tomé & Príncipe',
         'Sub-Saharan Africa': 'Sub-Saharan Africa', 'European Union': 'European Union', 'Eswatini': 'Eswatini',
         'Equatorial Guinea': 'Eq. Guinea', 'South Sudan': 'South Sudan', 'Viet Nam': 'Vietnam', 'Somalia, Fed. Rep.': 'Somalia', 'Cabo Verde': 'Cabo Verde', 'Tanzania': 'Tanzania'}

# ---------- data ----------
def _get(url, cache_name):
    p = os.path.join(CACHE, cache_name)
    if os.path.exists(p): return open(p, 'rb').read()
    for i in range(4):
        try:
            data = urllib.request.urlopen(url, timeout=90).read(); open(p, 'wb').write(data); return data
        except Exception as e:
            if i == 3: raise
            time.sleep(2 * (i + 1))

def wb(indicator, countries=None, start=None, end=None, mrnev=None):
    """World Bank WDI via api.worldbank.org. Returns DataFrame iso3, country, year, value, indicator, source, url.
    mrnev=1 gives the most recent non-empty value per country. countries: ISO3 list to keep (default: all Africa).
    Fetches all economies in one call (lists of many countries make the API hang) and filters locally."""
    countries = set(countries or AFRICA)
    q = 'format=json&per_page=20000'
    if mrnev: q += f'&mrnev={mrnev}'
    if start: q += f'&date={start}:{end or start}'
    url = f'https://api.worldbank.org/v2/country/all/indicator/{indicator}?{q}'
    js = json.loads(_get(url, f'wb_{indicator}_{q.replace("&", "_").replace("=", "-")}.json'))
    if len(js) < 2 or not js[1]: return pd.DataFrame(columns=['iso3', 'country', 'year', 'value'])
    rows = [{'iso3': r['countryiso3code'], 'country': SHORT.get(r['country']['value'], r['country']['value']), 'year': int(r['date']),
             'value': r['value'], 'indicator': r['indicator']['value']} for r in js[1]
            if r['value'] is not None and r['countryiso3code'] in countries]
    df = pd.DataFrame(rows)
    df['source'] = f'World Bank, World Development Indicators ({indicator}), accessed {time.strftime("%B %Y")}'
    df['url'] = f'https://data.worldbank.org/indicator/{indicator}'
    return df

def owid_energy():
    """Our World in Data energy dataset (country-year), from github.com/owid/energy-data."""
    raw = _get('https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv', 'owid-energy.csv')
    return pd.read_csv(io.BytesIO(raw))

def owid_co2():
    raw = _get('https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv', 'owid-co2.csv')
    return pd.read_csv(io.BytesIO(raw))


# ---------- world regions (used automatically when a chart has many non-African countries) ----------
WORLD_COLOURS = {'Sub-Saharan Africa': '#2F6B57', 'Middle East & North Africa': '#6B3F87', 'Asia & Pacific': '#3E5BA9',
                 'Europe & Central Asia': '#111110', 'Latin America & Caribbean': '#4A8C98', 'North America': '#C2502A'}
_WR = None
def world_region(iso3):
    global _WR
    if _WR is None:
        import ritamap as _rm
        m = {'East Asia & Pacific': 'Asia & Pacific', 'South Asia': 'Asia & Pacific', 'Europe & Central Asia': 'Europe & Central Asia',
             'Latin America & Caribbean': 'Latin America & Caribbean', 'Middle East & North Africa': 'Middle East & North Africa',
             'North America': 'North America', 'Sub-Saharan Africa': 'Sub-Saharan Africa'}
        _WR = {}
        for f in _rm.ne()['features']:
            p = f['properties']; r = m.get(p.get('REGION_WB'))
            if r: _WR.setdefault(_rm.feat_iso(p), r)
        for c in 'DZA EGY LBY MAR TUN'.split(): _WR[c] = 'Middle East & North Africa'
        _WR['USA'] = _WR['CAN'] = 'North America'; _WR['MEX'] = 'Latin America & Caribbean'
    return _WR.get(iso3)

def _regionise(d):
    """Adds d['region'] and returns the colour map. Switches to world regions when 8+ non-African countries are shown."""
    isos = [i for i in d['iso3'] if isinstance(i, str)]
    nonaf = [i for i in isos if i not in REGION_OF and world_region(i)]
    if len(nonaf) >= 8:
        d['region'] = d['iso3'].map(lambda i: world_region(i) or ('World' if i == 'WLD' else 'Other'))
        cols = dict(WORLD_COLOURS); cols.update({'World': INK, 'Other': REGION_COLOURS['Other']}); return cols
    d['region'] = d['iso3'].map(region); return REGION_COLOURS

def _legend_cols(fig, regions, cols, y=1.0):
    handles = [plt.Line2D([0], [0], marker='s', ls='', ms=6, color=cols[r]) for r in regions]
    nc = len(regions) if sum(len(r) + 4 for r in regions) <= 95 else -(-len(regions) // 2)
    leg = fig.legend(handles, [r.upper() for r in regions], loc='upper left', bbox_to_anchor=(0.0, y), ncol=nc,
                     prop={'family': MONO, 'size': 6.6}, handletextpad=0.3, columnspacing=1.4, borderaxespad=0)
    for t in leg.get_texts(): t.set_color('#45433F')
    return -(-len(regions) // nc)

def _spread(ys, gap, lo, hi):
    """Moves label positions apart so that neighbours are at least gap apart, staying within lo..hi."""
    order = sorted(range(len(ys)), key=lambda i: ys[i]); v = [ys[i] for i in order]
    for _ in range(200):
        moved = False
        for k in range(1, len(v)):
            if v[k] - v[k - 1] < gap:
                mid = (v[k] + v[k - 1]) / 2; v[k - 1] = mid - gap / 2; v[k] = mid + gap / 2; moved = True
        if v and v[0] < lo: sh = lo - v[0]; v = [x + sh for x in v]
        if v and v[-1] > hi: sh = v[-1] - hi; v = [x - sh for x in v]
        if not moved: break
    out = [0] * len(ys)
    for i, val in zip(order, v): out[i] = val
    return out

# ---------- charts ----------
MAXH = 6.9  # inches: tallest chart that fits on a page with headline and notes
W = 6.1  # inches, ≈ text width of the papers (156 mm)

def _legend(fig, regions, y=1.0):
    """Region legend as coloured squares with mono uppercase labels, above the plot."""
    handles = [plt.Line2D([0], [0], marker='s', ls='', ms=6, color=REGION_COLOURS[r]) for r in regions]
    leg = fig.legend(handles, [r.upper() for r in regions], loc='upper left', bbox_to_anchor=(0.0, y), ncol=min(len(regions), 6),
                     prop={'family': MONO, 'size': 6.6}, handletextpad=0.3, columnspacing=1.4, borderaxespad=0)
    for t in leg.get_texts(): t.set_color('#45433F')

def hbar(df, value, out, label='country', highlight=(), xmax=None, unit='', fmt='{:.0f}', regions=None,
         sort=True, height_per=0.165, note_marks=None, colour_by='region', single=None, ref=None):
    """Ranked horizontal bars. highlight: iso3 codes drawn in full colour and bold; others pale tints.
    single: a hex colour to use instead of region colours. ref: (value, label) for a dashed reference line."""
    d = df.dropna(subset=[value]).copy()
    if sort: d = d.sort_values(value, ascending=True)
    rcols = _regionise(d)
    n = len(d); height_per = min(height_per, (MAXH - 0.6) / max(n, 1)); fig_h = max(1.6, 0.6 + n * height_per)
    fs = 7.4 if height_per >= 0.15 else 6.4
    plt.rcParams['ytick.labelsize'] = fs + 0.6
    fig, ax = plt.subplots(figsize=(W, fig_h))
    hl = set(highlight)
    cols = []
    for _, r in d.iterrows():
        base = single or rcols.get(r['region'], REGION_COLOURS['Other'])
        cols.append(base if (not hl or r['iso3'] in hl) else tint(base))
    y = range(n)
    ax.barh(list(y), d[value], color=cols, height=0.72)
    labels = [f"{r[label]}{(' ' + note_marks.get(r['iso3'], '')) if note_marks else ''}" for _, r in d.iterrows()]
    ax.set_yticks(list(y)); ax.set_yticklabels(labels)
    for t, (_, r) in zip(ax.get_yticklabels(), d.iterrows()):
        if r['iso3'] in hl: t.set_fontweight('bold')
    xm = xmax or d[value].max() * 1.12
    for yi, v in zip(y, d[value]):
        ax.text(v + xm * 0.008, yi, fmt.format(v) + unit, va='center', ha='left', fontsize=fs, color=INK)
    ax.set_xlim(0, xm); ax.set_ylim(-0.6, n - 0.4)
    ax.spines['left'].set_visible(False)
    if ref:
        ax.axvline(ref[0], color=MUTE, lw=0.7, ls=(0, (3, 2)))
        ax.text(ref[0], n - 0.2, ' ' + ref[1], fontsize=6.8, color=MUTE, va='bottom', family=MONO)
    if not single:
        rows = 1
        if rcols is REGION_COLOURS: _legend(fig, regions or [r for r in REGION_COLOURS if r in set(d['region'])], y=1.0)
        else: rows = _legend_cols(fig, [r for r in rcols if r in set(d['region'])], rcols, y=1.0)
    fig.tight_layout(rect=(0, 0, 1, 0.995 if single else 1 - (0.32 + 0.16 * (rows - 1)) / fig_h))
    save(fig, d, out)

def lines(df, x, y, group, out, highlight=(), ylabel='', unit='', fmt='{:.0f}', ylim=None, colours=None, label_end=True, annotate=None):
    """Line chart, one line per group; highlighted groups in colour with end labels, others light grey."""
    fig, ax = plt.subplots(figsize=(W, 2.9))
    hl = set(highlight); labs = []
    for g, s in df.dropna(subset=[y]).sort_values(x).groupby(group):
        on = not hl or g in hl
        c = (colours or {}).get(g) or (REGION_COLOURS.get(region(s['iso3'].iloc[0]), INK) if 'iso3' in s else INK)
        ax.plot(s[x], s[y], color=c if on else '#CFCCC5', lw=1.6 if on else 0.8, zorder=3 if on else 1)
        if on and label_end:
            labs.append((s[x].iloc[-1], s[y].iloc[-1], f"{g} {fmt.format(s[y].iloc[-1])}{unit}", c))
    ax.set_ylabel(ylabel, color=MUTE, fontsize=7.5)
    if ylim: ax.set_ylim(*ylim)
    if labs:
        lo, hi = ax.get_ylim(); ax.set_ylim(lo, hi)
        gap = (hi - lo) * 9.0 / (ax.get_window_extent().height / fig.dpi * 72)
        ys = _spread([l[1] for l in labs], gap, lo, hi)
        xr = ax.get_xlim(); dx = (xr[1] - xr[0]) * 0.008
        for (lx, ly, t, c), y2 in zip(labs, ys):
            ax.text(lx + dx, y2, t, fontsize=7.2, va='center', color=c, clip_on=False)
    ax.grid(axis='y', color=LINE, lw=0.5); ax.set_axisbelow(True)
    if annotate:
        for xv, text in annotate: ax.axvline(xv, color=MUTE, lw=0.6, ls=(0, (3, 2))); ax.text(xv, ax.get_ylim()[1], ' ' + text, fontsize=6.6, color=MUTE, va='top', family=MONO)
    fig.tight_layout(); save(fig, df, out)

def scatter(df, x, y, out, label='country', highlight=(), xlabel='', ylabel='', logx=False, size=None, fit=False, label_all=False):
    """Scatter by region colour; highlighted points labelled."""
    d = df.dropna(subset=[x, y]).copy(); rcols = _regionise(d)
    fig, ax = plt.subplots(figsize=(W, 3.6)); hl = set(highlight)
    for reg, s in d.groupby('region'):
        ax.scatter(s[x], s[y], s=(s[size] if size else 22), color=rcols.get(reg, REGION_COLOURS['Other']), alpha=0.85, lw=0, label=reg.upper())
    if logx: ax.set_xscale('log')
    if fit:
        import numpy as np
        xs = np.log10(d[x]) if logx else d[x]; b = np.polyfit(xs, d[y], 1); xx = np.linspace(xs.min(), xs.max(), 50)
        ax.plot(10 ** xx if logx else xx, b[0] * xx + b[1], color=MUTE, lw=0.8, ls=(0, (3, 2)))
    ax.set_xlabel(xlabel, color=MUTE, fontsize=7.5); ax.set_ylabel(ylabel, color=MUTE, fontsize=7.5)
    ax.grid(color=LINE, lw=0.4); ax.set_axisbelow(True)
    if rcols is REGION_COLOURS: _legend(fig, [r for r in REGION_COLOURS if r in set(d['region'])], y=1.0)
    else: _legend_cols(fig, [r for r in rcols if r in set(d['region'])], rcols, y=1.0)
    regs = [r for r in rcols if r in set(d['region'])]; top = 0.95 if (rcols is REGION_COLOURS or sum(len(r) + 4 for r in regs) <= 95) else 0.91
    fig.tight_layout(rect=(0, 0, 1, top))
    # labels: try several positions around each point, keep the one that hits fewest dots and earlier labels
    fig.canvas.draw(); rend = fig.canvas.get_renderer()
    pts = ax.transData.transform(d[[x, y]].values.astype(float)); placed = []
    axbox = ax.get_window_extent()
    cands = [(4, 2, 'left', 'bottom'), (4, -2, 'left', 'top'), (-4, 2, 'right', 'bottom'), (-4, -2, 'right', 'top'),
             (0, 5, 'center', 'bottom'), (0, -5, 'center', 'top'), (8, 8, 'left', 'bottom'), (-8, -8, 'right', 'top')]
    for i, (_, r) in enumerate(d.iterrows()):
        if not (label_all or r['iso3'] in hl): continue
        best = None
        for dxp, dyp, ha, va in cands:
            t = ax.annotate(r[label], (r[x], r[y]), xytext=(dxp, dyp), textcoords='offset points', fontsize=6.8, color=INK,
                            fontweight='bold' if r['iso3'] in hl else 'normal', ha=ha, va=va)
            bb = t.get_window_extent(rend).expanded(1.05, 1.15)
            hits = sum(1 for j, p in enumerate(pts) if j != i and bb.contains(*p)) + 3 * sum(1 for q in placed if bb.overlaps(q))
            if bb.x0 < axbox.x0 or bb.x1 > axbox.x1 or bb.y0 < axbox.y0 or bb.y1 > axbox.y1: hits += 5
            if best is None or hits < best[0]:
                if best: best[1].remove()
                best = (hits, t, bb)
            else: t.remove()
            if hits == 0: break
        placed.append(best[2])
    save(fig, d, out)

def dumbbell(df, a, b, out, label='country', a_name='', b_name='', a_col='#C2502A', b_col='#2F6B57', unit='', fmt='{:.0f}', highlight=(), sort_by=None, xlabel=''):
    """Two dots per country joined by a line (e.g. 2010 vs latest, petrol vs electric); value of b labelled."""
    d = df.dropna(subset=[a, b]).sort_values(sort_by or b).copy(); n = len(d)
    fig, ax = plt.subplots(figsize=(W, min(MAXH, max(1.8, 0.7 + n * 0.17)))); hl = set(highlight)
    for i, (_, r) in enumerate(d.iterrows()):
        ax.plot([r[a], r[b]], [i, i], color='#CFCCC5', lw=1.1, zorder=1)
    ax.scatter(d[a], range(n), color=a_col, s=16, zorder=2, label=a_name.upper())
    ax.scatter(d[b], range(n), color=b_col, s=16, zorder=3, label=b_name.upper())
    for i, (_, r) in enumerate(d.iterrows()):
        ax.text(max(r[a], r[b]) + (d[[a, b]].max().max() * 0.012), i, fmt.format(r[b]) + unit, va='center', fontsize=7, color=INK)
    ax.set_yticks(range(n)); ax.set_yticklabels(d[label])
    for t, (_, r) in zip(ax.get_yticklabels(), d.iterrows()):
        if r.get('iso3') in hl: t.set_fontweight('bold')
    ax.spines['left'].set_visible(False); ax.set_ylim(-0.7, n - 0.3); ax.set_xlabel(xlabel, color=MUTE, fontsize=7.5)
    leg = fig.legend(loc='upper left', bbox_to_anchor=(0, 1.0), ncol=2, prop={'family': MONO, 'size': 6.6}, handletextpad=0.3, borderaxespad=0)
    fig.tight_layout(rect=(0, 0, 1, 0.97)); save(fig, d, out)

def donut(parts, out, centre='', centre_sub='', colours=None, size=1.9):
    """Composition donut: parts = [(label, value), ...]; legend to the right with values."""
    fig, ax = plt.subplots(figsize=(size * 2.1, size))
    vals = [v for _, v in parts]; cols = colours or ['#3E5BA9', '#D9A441', '#C2502A', '#DCDAD4', '#7FA33B'][:len(parts)]
    ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops=dict(width=0.28, linewidth=0))
    ax.text(0, 0.08, centre, ha='center', va='center', fontsize=12, fontweight='bold', color=INK)
    ax.text(0, -0.22, centre_sub.upper(), ha='center', va='center', fontsize=5.6, family=MONO, color=MUTE)
    ax.set_aspect('equal')
    handles = [plt.Line2D([0], [0], marker='s', ls='', ms=6, color=c) for c in cols]
    fig.legend(handles, [l for l, _ in parts], loc='center left', bbox_to_anchor=(0.5, 0.5), prop={'size': 7}, handletextpad=0.4)
    fig.subplots_adjust(left=0, right=0.5); save(fig, pd.DataFrame(parts, columns=['part', 'value']), out)

def columns(df, x, ys, out, names=None, colours=None, unit='', fmt='{:.0f}', stacked=False, ylabel='', label_bars=True):
    """Vertical (grouped or stacked) columns, e.g. a few countries or years; values labelled on top."""
    import numpy as np
    d = df.copy(); n = len(d); k = len(ys); fig, ax = plt.subplots(figsize=(W, 2.8))
    cols = colours or ['#2F6B57', '#B9B6AE', '#C2502A', '#D9A441'][:k]; xs = np.arange(n); wdt = 0.8 / (1 if stacked else k)
    bottom = np.zeros(n)
    for j, y in enumerate(ys):
        pos = xs if stacked else xs - 0.4 + wdt * (j + 0.5)
        ax.bar(pos, d[y], wdt * 0.92, bottom=bottom if stacked else None, color=cols[j], label=(names or ys)[j].upper())
        if label_bars and not stacked:
            for px, v in zip(pos, d[y]): ax.text(px, v, fmt.format(v) + unit, ha='center', va='bottom', fontsize=6.8)
        if stacked: bottom = bottom + d[y].fillna(0).values
    if stacked and label_bars:
        for px, v in zip(xs, bottom): ax.text(px, v, fmt.format(v) + unit, ha='center', va='bottom', fontsize=6.8, fontweight='bold')
    ax.set_xticks(xs); ax.set_xticklabels(d[x], fontsize=7.4); ax.set_ylabel(ylabel, color=MUTE, fontsize=7.5)
    ax.grid(axis='y', color=LINE, lw=0.5); ax.set_axisbelow(True)
    nc = k if k <= 5 else (k + 1) // 2
    if k > 1: fig.legend(loc='upper left', bbox_to_anchor=(0, 1.0), ncol=nc, prop={'family': MONO, 'size': 6.6}, borderaxespad=0)
    fig.tight_layout(rect=(0, 0, 1, (0.95 if k <= 5 else 0.9) if k > 1 else 1)); save(fig, d, out)

def save(fig, data, out):
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    fig.savefig(out + '.pdf'); fig.savefig(out + '.png', dpi=160); plt.close(fig)
    data.to_csv(out + '.csv', index=False)
