"""Regional choropleth maps outside Africa, in the same style as ritamap.africa_map (import as gm).

region_map(values, out, region, bins, colours, legend_title, value_fmt, note_missing, ...)
Regions: 'asia' (South, Southeast and East Asia), 'asean' (Southeast Asia), 'latam' (Latin America and the Caribbean),
'caribbean' (Central America and the Caribbean), 'europe' (Europe, with Turkey and the Caucasus), 'namerica' (Canada,
United States, Mexico), 'mena' (Middle East and North Africa), 'centralasia' (Central Asia with neighbours).
Country polygons: Natural Earth 1:50m (public domain); membership from its REGION_WB / SUBREGION fields.
Projection: Lambert azimuthal equal-area centred on the region. Small island states get a marker so their colour shows.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch, Rectangle
import ritachart as rc
import ritamap as rm

NODATA = rm.NODATA

def _sub(*s): return lambda p: p['SUBREGION'] in s
def _wb(*s): return lambda p: p['REGION_WB'] in s

EU_EXTRA = {'TUR', 'GEO', 'ARM', 'AZE', 'CYP'}
REGIONS = {
    # name: (lon0, lat0, (lon_min, lon_max, lat_min, lat_max), member predicate, small-island markers, legend corner)
    'asia': (100, 22, (62, 146, -11, 53),
             lambda p: p['SUBREGION'] in ('Southern Asia', 'South-Eastern Asia', 'Eastern Asia'),
             {'SGP', 'BRN', 'MDV'}, 'll'),
    'asean': (114, 6, (92, 141, -12, 25), _sub('South-Eastern Asia'), {'SGP', 'BRN'}, 'll'),
    'latam': (-72, -12, (-118, -33, -56, 33), _wb('Latin America & Caribbean'),
              {'BRB', 'TTO', 'LCA', 'VCT', 'GRD', 'DMA', 'ATG', 'KNA', 'BHS'}, 'll'),
    'caribbean': (-76, 17, (-93, -58, 6, 27.5), _sub('Caribbean', 'Central America'),
                  {'BRB', 'LCA', 'VCT', 'GRD', 'DMA', 'ATG', 'KNA'}, 'll'),
    'europe': (14, 53, (-24, 46, 34, 71),
               lambda p: (p['REGION_WB'] == 'Europe & Central Asia' and p['SUBREGION'] in
                          ('Eastern Europe', 'Northern Europe', 'Southern Europe', 'Western Europe'))
               or rm.feat_iso(p) in EU_EXTRA or p['ADM0_A3'] in ('MLT', 'CYN', 'KOS'), {'MLT', 'LUX'}, 'll'),
    'namerica': (-100, 45, (-135, -60, 14, 62), lambda p: rm.feat_iso(p) in ('USA', 'CAN', 'MEX'), set(), 'll'),
    'mena': (30, 28, (-17, 63, 12, 42), _wb('Middle East & North Africa'), {'BHR'}, 'll'),
    'centralasia': (68, 42, (44, 92, 33, 56),
                    lambda p: p['SUBREGION'] == 'Central Asia' or rm.feat_iso(p) in ('AFG', 'AZE', 'MNG'), set(), 'll'),
}


def _proj(lon0, lat0):
    L0, P0 = np.radians(lon0), np.radians(lat0)
    def f(lon, lat):
        lam, phi = np.radians(np.asarray(lon, float)), np.radians(np.asarray(lat, float))
        k = np.sqrt(2 / (1 + np.sin(P0) * np.sin(phi) + np.cos(P0) * np.cos(phi) * np.cos(lam - L0)))
        return k * np.cos(phi) * np.sin(lam - L0), k * (np.cos(P0) * np.sin(phi) - np.sin(P0) * np.cos(phi) * np.cos(lam - L0))
    return f


def _path(geom, pr):
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    verts, codes = [], []
    for poly in polys:
        for ring in poly:
            r = np.array(ring)
            if np.abs(r[:, 0] - r[0, 0]).max() > 180: continue   # skip rings that wrap the antimeridian
            x, y = pr(r[:, 0], r[:, 1])
            verts += list(zip(x, y)); codes += [MPath.MOVETO] + [MPath.LINETO] * (len(r) - 2) + [MPath.CLOSEPOLY]
    return MPath(verts, codes) if verts else None


def _near(geom, win):
    lo0, lo1, la0, la1 = win
    polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
    pts = np.vstack([np.array(p[0]) for p in polys])
    return ((pts[:, 0] > lo0 - 25) & (pts[:, 0] < lo1 + 25) & (pts[:, 1] > la0 - 20) & (pts[:, 1] < la1 + 20)).any()


def _draw(ax, values, region, bins, colours, value_fmt, focus=(), labels=None, names=None, suffix=None, title=None, small=False):
    lon0, lat0, win, member, islands, _ = REGIONS[region]
    pr = _proj(lon0, lat0)
    labels, names, suffix = labels or {}, names or {}, suffix or {}
    gl, gt = np.meshgrid(np.linspace(win[0], win[1], 80), np.linspace(win[2], win[3], 80)); gx, gy = pr(gl, gt)
    X0, X1, Y0, Y1 = gx.min(), gx.max(), gy.min(), gy.max()
    ax.set_facecolor('#F3F6F7')

    def colour(v):
        if v is None or pd.isna(v): return None
        for lo, hi, c in zip(bins[:-1], bins[1:], colours):
            if v <= hi: return c
        return colours[-1]
    cents, ne_names = {}, {}
    for f in rm.ne()['features']:
        p, g = f['properties'], f['geometry']
        if g is None or not _near(g, win): continue
        path = _path(g, pr)
        if path is None: continue
        iso = rm.feat_iso(p)
        if member(p):
            c = colour(values.get(iso))
            if c is None: ax.add_patch(PathPatch(path, facecolor=NODATA, edgecolor='white', lw=0.45, hatch='////', zorder=2))
            else: ax.add_patch(PathPatch(path, facecolor=c, edgecolor='white', lw=0.45, zorder=2))
            ax.add_patch(PathPatch(path, facecolor='none', edgecolor='#8D8A83', lw=0.25, zorder=2.5))
            if iso in focus: ax.add_patch(PathPatch(path, facecolor='none', edgecolor=rc.INK, lw=1.3, zorder=4))
            if iso not in cents:
                cents[iso] = pr(p['LABEL_X'], p['LABEL_Y']); ne_names[iso] = p['NAME']
        else:
            ax.add_patch(PathPatch(path, facecolor='#E7E5E0', edgecolor='white', lw=0.4, zorder=1))
    for iso in islands:
        if iso not in cents: continue
        c = colour(values.get(iso)); x, y = cents[iso]
        ax.scatter([x], [y], s=18 if small else 34, facecolor=c or NODATA, edgecolor=rc.INK, lw=0.5, zorder=5, hatch=None if c else '////')
    for iso, pos in labels.items():
        if iso not in cents: continue
        tx, ty = pr(*pos[:2]); x, y = cents[iso]; v = values.get(iso)
        ha = pos[2] if len(pos) > 2 else ('left' if tx > x else 'right')
        txt = value_fmt(v) if v is not None and not pd.isna(v) else 'no data'
        ax.annotate(f'{names.get(iso, ne_names[iso])}  {txt}{suffix.get(iso, "")}', (x, y), xytext=(tx, ty), textcoords='data',
                    fontsize=6.4 if small else 7.4, fontweight='bold', color=rc.INK, ha=ha, va='center', zorder=6,
                    bbox=dict(facecolor='white', edgecolor='none', pad=0.6, alpha=0.9),
                    arrowprops=dict(arrowstyle='-', color=rc.INK, lw=0.5, shrinkA=0, shrinkB=1))
    ax.set_xlim(X0, X1); ax.set_ylim(Y0, Y1); ax.set_aspect('equal', adjustable='box'); ax.set_xticks([]); ax.set_yticks([])
    for s_ in ax.spines.values(): s_.set_visible(False)
    if title: ax.set_title(title, loc='left', fontsize=7.6, fontweight='bold', color=rc.INK, pad=2)
    return (X1 - X0) / (Y1 - Y0)


def _legend(ax, bins, colours, legend_title, note_missing, box, note_box=None):
    lax = ax.inset_axes(box); lax.set_facecolor('white')
    for i, c in enumerate(colours): lax.add_patch(Rectangle((i, 0), 1, 1, facecolor=c, edgecolor='white', lw=0.6))
    lax.set_xlim(0, len(colours)); lax.set_ylim(0, 1); lax.set_yticks([])
    lax.set_xticks(range(len(bins))); lax.set_xticklabels([('' if b >= 10000 else f'{(round(b) if abs(b - round(b)) < 0.05 else b):g}') for b in bins], fontsize=6.6); lax.tick_params(length=2, pad=1.5)
    for s_ in lax.spines.values(): s_.set_visible(False)
    lax.set_title(legend_title, loc='left', family=rc.MONO, fontsize=6.2, color=rc.MUTE, pad=3,
                  bbox=dict(facecolor='#F3F6F7', edgecolor='none', pad=1.2))
    x, y, w, h = box
    nax = ax.inset_axes(note_box or [x, y - 0.065 * (h / 0.045), w, 0.028 * (h / 0.045)]); nax.add_patch(Rectangle((0, 0), 0.07, 1, facecolor=NODATA, hatch='////', edgecolor='white'))
    nax.text(0.1, 0.5, note_missing, fontsize=6.0, family=rc.MONO, color=rc.MUTE, va='center',
             bbox=dict(facecolor='#F3F6F7', edgecolor='none', pad=0.6)); nax.set_xlim(0, 1); nax.set_ylim(0, 1); nax.axis('off')


def region_map(values, out, region, bins, colours, legend_title, value_fmt, note_missing, focus=(), labels=None,
               names=None, suffix=None, data=None, height=None):
    """Binned choropleth of one world region; same arguments as ritamap.africa_map plus region.
    labels: dict iso3 -> (lon, lat) or (lon, lat, ha) for the label box (leader line to the country's label point)."""
    lon0, lat0, win, *_ = REGIONS[region]
    pr = _proj(lon0, lat0)
    gl, gt = np.meshgrid(np.linspace(win[0], win[1], 80), np.linspace(win[2], win[3], 80)); gx, gy = pr(gl, gt)
    asp = (gx.max() - gx.min()) / (gy.max() - gy.min())
    fig, ax = plt.subplots(figsize=(rc.W, height or min(4.7, rc.W / asp)))
    ax.set_position([0, 0, 1, 1])
    _draw(ax, values, region, bins, colours, value_fmt, focus, labels, names, suffix)
    ax.set_aspect('equal', adjustable='datalim')
    _legend(ax, bins, colours, legend_title, note_missing, [0.03, 0.075, 0.34, 0.045])
    if data is None: data = pd.DataFrame([{'iso3': k, 'value': v} for k, v in values.items()])
    rc.save(fig, data, out)


def region_grid(values, out, regions, bins, colours, legend_title, value_fmt, note_missing, titles=None, labels=None,
                focus=(), ncols=None, height=None, data=None):
    """Several regions side by side with one shared colour scale (each panel counts as a map of that region).
    regions: list of region keys, e.g. ['asean', 'latam', 'europe']; titles: list of panel titles;
    labels: dict region -> {iso3: (lon, lat[, ha])}; ncols defaults to len(regions) up to 3."""
    n = len(regions); ncols = ncols or min(n, 3); nrows = int(np.ceil(n / ncols))
    titles = titles or [None] * n; labels = labels or {}
    def asp(r):
        lon0, lat0, win, *_ = REGIONS[r]; pr = _proj(lon0, lat0)
        gl, gt = np.meshgrid(np.linspace(win[0], win[1], 40), np.linspace(win[2], win[3], 40)); gx, gy = pr(gl, gt)
        return (gx.max() - gx.min()) / (gy.max() - gy.min())
    gap, tt, leg = 0.06, 0.2, 0.55          # inches: gap between panels, title strip, legend strip
    pw = (rc.W - gap * (ncols - 1)) / ncols
    rows = [regions[i:i + ncols] for i in range(0, n, ncols)]
    rh = [max(pw / asp(r) for r in row) for row in rows]
    H = height or (sum(rh) + tt * nrows + gap * (nrows - 1) + leg)
    fig = plt.figure(figsize=(rc.W, H)); y = H
    for ri, row in enumerate(rows):
        y -= tt + rh[ri]
        for ci, r in enumerate(row):
            i = ri * ncols + ci; ph = pw / asp(r)
            ax = fig.add_axes([ci * (pw + gap) / rc.W, (y + rh[ri] - ph) / H, pw / rc.W, ph / H])
            _draw(ax, values, r, bins, colours, value_fmt, focus, labels.get(r), title=titles[i], small=True)
        y -= gap
    lax = fig.add_axes([0, 0, 1, leg / H]); lax.axis('off')
    _legend(lax, bins, colours, legend_title, note_missing, [0.02, 0.38, 0.4, 0.26], note_box=[0.46, 0.38, 0.3, 0.26])
    if data is None: data = pd.DataFrame([{'iso3': k, 'value': v} for k, v in values.items()])
    rc.save(fig, data, out)
