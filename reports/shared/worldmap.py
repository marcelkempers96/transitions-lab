"""Whole-world choropleth maps in the RITA chart style (Equal Earth projection, Natural Earth 1:50m).
world_pair(): two maps stacked in one figure, so that two whole-world maps fit on one page."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path
import pandas as pd
import ritachart as rc
import ritamap as rm

A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
M = np.sqrt(3) / 2


def equal_earth(lon, lat):
    lam, phi = np.radians(lon), np.radians(lat)
    th = np.arcsin(M * np.sin(phi)); t2 = th * th; t6 = t2 ** 3
    x = lam * np.cos(th) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = th * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y


def _paths():
    out = []
    for f in rm.ne()['features']:
        p = f['properties']; iso = rm.feat_iso(p)
        if p.get('CONTINENT') == 'Antarctica': continue
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        verts, codes = [], []
        for poly in polys:
            for ring in poly:
                a = np.array(ring); x, y = equal_earth(a[:, 0], a[:, 1])
                verts += list(zip(x, y)); codes += [Path.MOVETO] + [Path.LINETO] * (len(a) - 2) + [Path.CLOSEPOLY]
        out.append((iso, p.get('NAME', iso), Path(verts, codes)))
    return out


_LX = None
def _land_x():
    """Horizontal extent of the land actually drawn (west tip of Alaska to Fiji), so the map sits centred with equal margins.
    Small islands and land west of 170 W (the tip of Chukotka, which wraps around) do not set the edges."""
    global _LX
    if _LX is None:
        lo, hi = 0.0, 0.0
        for f in rm.ne()['features']:
            if f['properties'].get('CONTINENT') == 'Antarctica': continue
            g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
            for poly in polys:
                a = np.array(poly[0])
                if len(a) < 60: continue  # small islands do not set the frame
                x, _ = equal_earth(a[:, 0], a[:, 1])
                keep = a[:, 0] > -170
                if keep.any(): lo = min(lo, x[keep].min())
                hi = max(hi, x.max())
        pad = 0.01 * (hi - lo); _LX = (lo - pad, hi + pad)
    return _LX


def _panel(ax, values, bins, colours, title, labels_fmt, highlight=()):
    hl = set(highlight)
    def col(v):
        if v is None or pd.isna(v): return None
        for i in range(len(colours)):
            if v < bins[i + 1] or i == len(colours) - 1: return colours[i]
    for iso, name, path in _paths():
        c = col(values.get(iso))
        ax.add_patch(PathPatch(path, facecolor=c or rm.NODATA, hatch=None if c else '//////', edgecolor='white' if c else '#C9C6BE',
                               lw=0.25, zorder=1))
        if iso in hl:
            ax.add_patch(PathPatch(path, facecolor='none', edgecolor=rc.INK, lw=0.55, zorder=3))
    x0, x1 = _land_x(); _, y0 = equal_earth(0, -58); _, y1 = equal_earth(0, 84)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal'); ax.axis('off')
    # legend: small binned bar at bottom left
    lx, ly, w, h = 0.015, -0.02, 0.055, 0.035
    ax.text(lx, ly + h + 0.04, title, transform=ax.transAxes, family=rc.MONO, fontsize=6.4, color='#45433F', va='bottom')
    for i, c in enumerate(colours):
        ax.add_patch(Rectangle((lx + i * w, ly), w, h, transform=ax.transAxes, facecolor=c, edgecolor='white', lw=0.5, clip_on=False))
    for i, b in enumerate(bins):
        ax.text(lx + i * w, ly - 0.012, labels_fmt(b), transform=ax.transAxes, fontsize=5.8, ha='center', va='top', color=rc.INK)
    ax.add_patch(Rectangle((lx + len(colours) * w + 0.02, ly), w * 0.6, h, transform=ax.transAxes, facecolor=rm.NODATA, hatch='//////',
                           edgecolor='#C9C6BE', lw=0.3, clip_on=False))
    ax.text(lx + len(colours) * w + 0.02 + w * 0.7, ly + h / 2, 'NO DATA', transform=ax.transAxes, family=rc.MONO, fontsize=5.6,
            va='center', color='#45433F')


def world_pair(top, bottom, out, highlight=()):
    """top/bottom: dicts with keys values (iso3 -> value), bins, colours, title, fmt (callable for bin labels), heading.
    Saves out.pdf/png and a CSV with both series."""
    fig, axes = plt.subplots(2, 1, figsize=(rc.W, 7.0))
    for ax, spec in zip(axes, (top, bottom)):
        _panel(ax, spec['values'], spec['bins'], spec['colours'], spec['title'], spec['fmt'], highlight)
        ax.set_title(spec['heading'], loc='left', fontsize=8.6, fontweight='bold', color=rc.INK, pad=4)
    fig.subplots_adjust(left=0.0, right=1.0, top=0.965, bottom=0.04, hspace=0.2)
    isos = sorted(set(top['values']) | set(bottom['values']))
    kt = top.get('heading', top['title']); kb = bottom.get('heading', bottom['title'])
    data = pd.DataFrame({'iso3': isos, kt: [top['values'].get(i) for i in isos],
                         kb: [bottom['values'].get(i) for i in isos]})
    rc.save(fig, data, out)
