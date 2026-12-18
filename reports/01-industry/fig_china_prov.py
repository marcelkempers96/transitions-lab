"""China by province, 2023: where industry and key products are made (NBS China Statistical Yearbook 2024,
tables 3-9 and 13-13; boundaries Natural Earth 1:10m admin-1). Column sums match the national totals."""
import os, json
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path
import ritachart as rc

HERE = os.path.dirname(os.path.abspath(__file__))
K = np.cos(np.radians(35))
SHORT = {'Inner Mongol': 'Inner Mongolia'}
LABEL = {'Guangdong': (113.4, 23.3), 'Jiangsu': (119.6, 33.0), 'Hebei': (115.0, 38.6), 'Chongqing': (107.8, 30.0),
         'Sichuan': (102.8, 30.4), 'Henan': (113.6, 33.8), 'Gansu': (103.0, 35.6), 'Shanghai': (121.5, 31.2),
         'Beijing': (116.4, 40.2), 'Shandong': (118.2, 36.3), 'Anhui': (117.2, 31.8), 'Liaoning': (122.6, 41.3),
         'Zhejiang': (120.1, 29.2), 'Jiangxi': (115.7, 27.6), 'Inner Mongolia': (111.5, 42.5), 'Hubei': (112.3, 30.9),
         'Fujian': (118.0, 26.0), 'Shanxi': (112.3, 37.6), 'Jilin': (126.2, 43.6)}
# where the label text sits (lon, lat, ha) when it needs to be pulled off the map
OFF = {'Shanghai': (128.5, 31.2, 'left'), 'Jiangsu': (128.5, 34.2, 'left'), 'Zhejiang': (128.5, 28.0, 'left'),
       'Beijing': (128.5, 42.0, 'left'), 'Shandong': (128.5, 37.6, 'left'), 'Guangdong': (122.0, 20.2, 'left'),
       'Hebei': (128.5, 39.8, 'left'), 'Liaoning': (128.5, 44.0, 'left'), 'Fujian': (124.5, 24.2, 'left'),
       'Chongqing': (88.0, 26.2, 'right'), 'Sichuan': (88.0, 29.6, 'right'), 'Gansu': (88.0, 38.6, 'right'),
       'Henan': (105.0, 22.5, 'right'), 'Anhui': (128.5, 32.6, 'left'), 'Shanxi': (100.0, 44.5, 'right'),
       'Jiangxi': (124.5, 25.6, 'left'), 'Hubei': (100.5, 22.6, 'right'), 'Inner Mongolia': (100.0, 46.5, 'right'),
       'Jilin': (128.5, 46.0, 'left')}


def _paths():
    js = json.load(open(os.path.join(HERE, 'data', 'china_provinces.geojson')))
    out = {}
    for f in js['features']:
        name = SHORT.get(f['properties']['name'], f['properties']['name'])
        verts, codes = [], []
        for poly in f['geometry']['coordinates']:
            for ring in poly:
                a = np.array(ring)
                verts += list(zip(a[:, 0] * K, a[:, 1])); codes += [Path.MOVETO] + [Path.LINETO] * (len(a) - 2) + [Path.CLOSEPOLY]
        out[name] = Path(verts, codes)
    return out


def _panel(ax, paths, share, colours, bins, title, top=3):
    def col(v):
        if pd.isna(v) or v <= 0: return '#EFEDE8'
        for i in range(len(colours)):
            if v < bins[i + 1] or i == len(colours) - 1: return colours[i]
    for name, p in paths.items():
        ax.add_patch(PathPatch(p, facecolor=col(share.get(name, np.nan)), edgecolor='white', lw=0.3))
    lines = []
    for i, name in enumerate(share.nlargest(top).index, 1):
        lon, lat = LABEL[name]
        ax.plot(lon * K, lat, 'o', ms=6.2, mfc='white', mec=rc.INK, mew=0.6, zorder=5)
        ax.text(lon * K, lat - 0.15, str(i), fontsize=4.9, ha='center', va='center', color=rc.INK, zorder=6, fontweight='bold')
        lines.append(f'{i} {name} {share[name]:.0f}%')
    ax.text(0.0, 0.995, '\n'.join(lines), transform=ax.transAxes, family=rc.MONO, fontsize=5.7, color='#45433F', va='top', linespacing=1.35)
    ax.set_xlim(73 * K, 135 * K); ax.set_ylim(17.5, 54); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, loc='left', fontsize=7.6, fontweight='bold', color=rc.INK, pad=1)


def provinces(out, ncols=3, specs_idx=None):
    d = pd.read_csv(os.path.join(HERE, 'data', 'china_provinces_2023.csv')).set_index('province')
    paths = _paths()
    specs = [('industry_va_100m_yuan', 'Industrial value added', '#B4552F'),
             ('crude_steel_10kt', 'Crude steel', '#45433F'),
             ('motor_vehicles_10k', 'Motor vehicles', '#1F3A60'),
             ('mobile_phones_10k', 'Mobile phones', '#3F7A62'),
             ('microcomputers_10k', 'Computers', '#6B3F87'),
             ('integrated_circuits_100m', 'Integrated circuits (chips)', '#C99531')]
    if specs_idx: specs = [specs[i] for i in specs_idx]
    bins = [0, 2, 5, 10, 20, 100]
    nrows = -(-len(specs) // ncols)
    fig, axes = plt.subplots(nrows, ncols, figsize=(rc.W, 3.75 if ncols == 3 else 1.95 * nrows + 0.3))
    axes = np.atleast_1d(axes)
    shares = {}
    for ax, (k, t, c) in zip(axes.flat, specs):
        s = d[k] / d[k].sum() * 100; shares[t] = s.round(1)
        cols = [rc.tint(c, f) for f in (0.85, 0.65, 0.42, 0.18)] + [c]
        _panel(ax, paths, s, cols, bins, t)
    # shared legend
    lg = fig.add_axes([0.02, 0.0, 0.75, 0.05]); lg.axis('off'); lg.set_xlim(0, 1); lg.set_ylim(0, 1)
    lg.text(0, 0.5, 'SHARE OF CHINA\'S OUTPUT, 2023', family=rc.MONO, fontsize=6.0, color='#45433F', va='center')
    labs = ['<2%', '2-5%', '5-10%', '10-20%', '20%+']
    for i, l in enumerate(labs):
        lg.add_patch(Rectangle((0.36 + i * 0.12, 0.15), 0.03, 0.7, facecolor=rc.tint('#6E6658', [0.85, 0.65, 0.42, 0.18, 0][i]), edgecolor='none'))
        lg.text(0.36 + i * 0.12 + 0.037, 0.5, l, fontsize=6.0, va='center', color=rc.INK)
    fig.subplots_adjust(left=0.0, right=1.0, top=0.95 if ncols == 3 else 1 - 0.1 / fig.get_figheight(), bottom=0.07 if ncols == 3 else 0.16 / fig.get_figheight(), wspace=0.02, hspace=0.12)
    rc.save(fig, pd.DataFrame(shares).reset_index().rename(columns={'index': 'province'}), out)
    return shares
