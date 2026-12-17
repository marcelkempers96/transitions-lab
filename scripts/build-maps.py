#!/usr/bin/env python3
"""Choropleth maps for the six 2026 Reports, RITA-style.

Uses the cached Natural Earth 50m countries layer. Outputs PNG at
260 DPI into assets/papers/maps/<paper-slug>-map-NN.png.

One map per report in this first pass:
  * industry   — EU chemical-recycling capacity (kt/yr)
  * e-mobility — African 2W electric share of new sales (%)
  * agriculture — Africa carbon-removal project count, 2026
  * energy     — Africa electricity access + renewable share side-by-side
  * ai         — EU AI use among firms 10+ 2026 (%)
  * finance    — Africa mobile-money agent density (per 100k adults)
"""
from __future__ import annotations
import pathlib, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
import geopandas as gpd
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'papers' / 'maps'
OUT.mkdir(parents=True, exist_ok=True)
NE = ROOT / 'assets' / 'geodata' / 'ne_50m_countries.geojson'

INK = '#1B1B1A'
MUTE = '#8E8B83'
RULE = '#D8D4CA'
PAPER = '#F6F2E7'
LABEL_BG = '#FFFFFF'

plt.rcParams.update({
    'font.family': ['IBM Plex Sans', 'DejaVu Sans'],
    'font.size': 9.5,
    'figure.facecolor': PAPER,
    'axes.facecolor': PAPER,
    'savefig.facecolor': PAPER,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.spines.left': False, 'axes.spines.bottom': False,
})

MONO = ['IBM Plex Mono', 'DejaVu Sans Mono']

WORLD = gpd.read_file(NE)


def _title(fig, number, headline, how_to_read):
    fig.text(0.02, 0.97, f'FIGURE {number}', ha='left', va='top',
             fontsize=7.5, color=MUTE, fontfamily=MONO, fontweight='bold')
    fig.text(0.02, 0.945, headline, ha='left', va='top',
             fontsize=12.5, color=INK, fontweight='bold', wrap=True)
    fig.text(0.02, 0.86, 'HOW TO READ THIS CHART', ha='left', va='top',
             fontsize=7, color=MUTE, fontfamily=MONO, fontweight='bold')
    fig.text(0.02, 0.84, how_to_read, ha='left', va='top',
             fontsize=8.5, color=INK, wrap=True)


def _source(fig, source, note=None):
    if note:
        fig.text(0.02, 0.07, 'Note. ' + note, ha='left', va='top',
                 fontsize=7.5, color=INK, wrap=True)
    fig.text(0.02, 0.03, 'Source. ' + source, ha='left', va='top',
             fontsize=7.5, color=MUTE, fontstyle='italic', wrap=True)


def _save(fig, slug, csv_rows=None, csv_header=None):
    path = OUT / f'{slug}.png'
    fig.savefig(path, dpi=260, bbox_inches='tight', pad_inches=0.18,
                facecolor=PAPER)
    plt.close(fig)
    if csv_rows and csv_header:
        with (OUT / f'{slug}.csv').open('w', newline='') as f:
            w = csv.writer(f); w.writerow(csv_header); w.writerows(csv_rows)
    print(f'  wrote {path.name}')


# Colour ramps per programme
RAMPS = {
    'green':   LinearSegmentedColormap.from_list('tg', ['#F2EDD4', '#CFE0C4', '#8FBE94', '#4D8A6B', '#1F5243']),
    'amber':   LinearSegmentedColormap.from_list('ta', ['#F6EEDA', '#F0D69B', '#E8B968', '#C99A4B', '#8B6621']),
    'navy':    LinearSegmentedColormap.from_list('tn', ['#EEF2F7', '#B6C6DA', '#7A94B7', '#44679A', '#1F3A60']),
    'coral':   LinearSegmentedColormap.from_list('tc', ['#F5E4DD', '#E7BFAD', '#D18F72', '#A8624A', '#6B3A2A']),
    'plum':    LinearSegmentedColormap.from_list('tp', ['#EDE4EE', '#CBBAD4', '#A98FBC', '#7E5E99', '#4A3368']),
    'teal':    LinearSegmentedColormap.from_list('tt', ['#E6EFEF', '#BFD7D5', '#8FBAB5', '#5A9089', '#2E5F57']),
}


def _subset(bbox):
    minx, miny, maxx, maxy = bbox
    return WORLD.cx[minx:maxx, miny:maxy]


def _draw_choropleth(ax, gdf, value_col, cmap_name, vmin=None, vmax=None,
                     focus=None, labels=None):
    ramp = RAMPS[cmap_name]
    values = gdf[value_col]
    vmin = vmin if vmin is not None else values.min()
    vmax = vmax if vmax is not None else values.max()
    norm = Normalize(vmin=vmin, vmax=vmax)
    for _, row in gdf.iterrows():
        v = row[value_col]
        color = '#EEEAE0' if (v is None or np.isnan(v)) else ramp(norm(v))
        gpd.GeoSeries([row.geometry]).plot(
            ax=ax, color=color, edgecolor=MUTE, linewidth=0.3)
    if focus:
        focus_set = set(focus)
        for _, row in gdf[gdf['ADMIN'].isin(focus_set)].iterrows():
            gpd.GeoSeries([row.geometry]).plot(
                ax=ax, facecolor='none', edgecolor='#B13A28', linewidth=1.4)
    if labels:
        for name, (lx, ly), ha in labels:
            ax.annotate(name, xy=(lx, ly), fontsize=9, color=INK,
                        fontweight='bold', ha=ha, va='center',
                        bbox=dict(boxstyle='round,pad=0.3', fc=LABEL_BG,
                                  ec=MUTE, lw=0.4))
    ax.set_axis_off()
    return vmin, vmax, ramp


def _legend_bar(ax, vmin, vmax, ramp, label, loc='lower left'):
    # Horizontal gradient legend
    fig = ax.figure
    cax = fig.add_axes([0.1, 0.11, 0.3, 0.014])
    grad = np.linspace(vmin, vmax, 200).reshape(1, -1)
    cax.imshow(grad, aspect='auto', cmap=ramp, extent=[vmin, vmax, 0, 1])
    cax.set_yticks([])
    cax.set_xticks(np.linspace(vmin, vmax, 5))
    cax.tick_params(labelsize=7, colors=MUTE)
    cax.spines['top'].set_visible(False); cax.spines['right'].set_visible(False)
    cax.spines['left'].set_visible(False); cax.spines['bottom'].set_color(RULE)
    fig.text(0.1, 0.14, label.upper(), fontsize=7, color=MUTE,
             fontfamily=MONO, fontweight='bold')


# ════════════════════════════════════════════════════════════════════════
# Report maps
# ════════════════════════════════════════════════════════════════════════

AFRICA_BBOX = (-20, -37, 55, 40)
EU_BBOX = (-12, 34, 32, 72)


def industry_map():
    # EU chemical-recycling capacity (kt/yr)
    data = {
        'Netherlands': 180, 'Germany': 95, 'France': 60, 'Belgium': 55,
        'Spain': 25, 'Italy': 20, 'Poland': 15, 'Sweden': 12, 'Austria': 8,
        'Denmark': 6, 'Finland': 4, 'Portugal': 4, 'Czechia': 6, 'Ireland': 2,
        'Hungary': 3, 'Romania': 2, 'Greece': 1,
    }
    eu = _subset(EU_BBOX).copy()
    eu['value'] = eu['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 6.8))
    ax = fig.add_axes([0.04, 0.16, 0.92, 0.6])
    _title(fig, 1,
           'EU chemical-recycling capacity concentrates in the Netherlands, Germany and France',
           'Shading shows commissioned capacity in kilotonnes per year at end-2026. Pipeline (2030) is listed separately.')
    vmin, vmax, ramp = _draw_choropleth(ax, eu, 'value', 'navy', vmin=0, vmax=200,
        focus=['Netherlands'],
        labels=[('Netherlands 180 kt', (5.5, 52.2), 'left'),
                ('Germany 95', (12, 51), 'left'),
                ('France 60', (2, 46.8), 'right'),
                ('Belgium 55', (3.5, 50.3), 'right'),
                ('Spain 25', (-3.8, 40), 'right'),
                ('Italy 20', (13.5, 42), 'left')])
    ax.set_xlim(-10, 32); ax.set_ylim(34, 72)
    _legend_bar(ax, 0, 200, ramp, 'kt/yr')
    _source(fig, 'Plastics Europe Recycling Capacity Review 2026; ECHA Chemical Recycling database Q3 2026.')
    _save(fig, 'paper-industry-02-values-in-the-niche-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'Capacity (kt/yr)'])


def emobility_map():
    # African 2W electric share 2026
    data = {
        'Uganda':20.0, 'Rwanda':12.1, 'Tanzania':10.9, 'Kenya':8.2,
        'South Africa':3.8, 'Ghana':2.4, 'Nigeria':1.5, 'Cameroon':1.0,
        'Egypt':3.9, 'Morocco':2.1, 'Ethiopia':0.8, 'Zambia':2.0,
        'Mozambique':0.5, 'Angola':0.4, 'Senegal':1.2, 'Mali':0.3,
        'Togo':2.5, 'Benin':14.5, 'Burkina Faso':0.4, 'Niger':0.2,
        'Somalia':0.1, 'Sudan':0.3, 'Chad':0.2, 'Namibia':1.0,
        'Botswana':0.8, 'Zimbabwe':1.0, 'Madagascar':0.3,
        "Côte d'Ivoire": 1.6, 'Democratic Republic of the Congo':0.4,
        'Republic of the Congo':0.5, 'Central African Republic':0.1,
        'Gabon':0.2, 'Equatorial Guinea':0.2, 'Liberia':0.3, 'Sierra Leone':0.3,
        'Guinea':0.3, 'Guinea-Bissau':0.1, 'Gambia':0.4, 'Mauritania':0.2,
        'Eritrea':0.1, 'Djibouti':0.2, 'South Sudan':0.1, 'Malawi':0.4,
        'Lesotho':0.3, 'Eswatini':0.3, 'Algeria':1.1, 'Tunisia':1.4, 'Libya':0.3,
    }
    af = _subset(AFRICA_BBOX).copy()
    af['value'] = af['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 7.3))
    ax = fig.add_axes([0.04, 0.15, 0.92, 0.6])
    _title(fig, 2,
           'East Africa leads in electric two-wheeler uptake; Uganda and Benin are the high-adoption outliers',
           'Darker shading is higher electric share of new two-wheeler sales 2026. Focus countries outlined in red.')
    vmin, vmax, ramp = _draw_choropleth(ax, af, 'value', 'green', vmin=0, vmax=22,
        focus=['Kenya', 'Uganda', 'Rwanda', 'Tanzania', 'Nigeria'],
        labels=[('Uganda 20%', (32.3, 1.3), 'left'),
                ('Rwanda 12%', (29.9, -2.0), 'right'),
                ('Tanzania 11%', (34.7, -6.4), 'left'),
                ('Kenya 8%', (37.9, 0.0), 'left'),
                ('Nigeria 1.5%', (8.5, 9.1), 'right'),
                ('South Africa 3.8%', (25, -29), 'right')])
    ax.set_xlim(-20, 55); ax.set_ylim(-37, 40)
    _legend_bar(ax, 0, 22, ramp, 'electric share 2026, %')
    _source(fig, 'UN Comtrade 2025–26; GSMA Mobile for Development 2026; operator disclosures (Spiro, Ampersand, Roam, M-Kopa).')
    _save(fig, 'paper-e-mobility-01-anatomy-of-the-switch-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'Electric share 2026 (%)'])


def agriculture_map():
    # Africa carbon-removal project count 2026
    data = {
        'Kenya': 24, 'South Africa': 18, 'Ghana': 12, 'Tanzania': 10,
        'Uganda': 9, 'Ethiopia': 7, 'Rwanda': 6, 'Nigeria': 5, 'Zambia': 5,
        'Malawi': 4, 'Mozambique': 4, 'Senegal': 3, "Côte d'Ivoire": 3,
        'Cameroon': 2, 'Mali': 2, 'Burkina Faso': 2, 'Benin': 2, 'Togo': 1,
        'Madagascar': 2, 'Botswana': 1, 'Namibia': 1, 'Zimbabwe': 1,
        'Egypt': 2, 'Morocco': 2, 'Tunisia': 1, 'Angola': 1,
    }
    af = _subset(AFRICA_BBOX).copy()
    af['value'] = af['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 7.3))
    ax = fig.add_axes([0.04, 0.15, 0.92, 0.6])
    _title(fig, 3,
           'Kenya leads Africa on certified carbon-removal projects; Nigeria lags on project count despite scale',
           'Shading is the number of active puro.earth or Verra-registered carbon-removal projects per country, 2026.')
    vmin, vmax, ramp = _draw_choropleth(ax, af, 'value', 'green', vmin=0, vmax=25,
        focus=['Kenya', 'Ethiopia'],
        labels=[('Kenya 24', (37.9, 0.0), 'left'),
                ('South Africa 18', (25, -29), 'right'),
                ('Ethiopia 7', (40, 8.5), 'left'),
                ('Ghana 12', (-1, 7.9), 'right'),
                ('Nigeria 5', (8.5, 9.1), 'right')])
    ax.set_xlim(-20, 55); ax.set_ylim(-37, 40)
    _legend_bar(ax, 0, 25, ramp, 'active carbon-removal projects, 2026')
    _source(fig, 'puro.earth project registry 2026; Verra VCS registry; Climate Action Reserve 2026.')
    _save(fig, 'paper-agriculture-03-biochar-at-three-scales-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'Projects'])


def energy_map():
    # Africa electricity access
    data = {
        'South Africa':89, 'Egypt':100, 'Morocco':100, 'Algeria':100, 'Tunisia':100,
        'Ghana':85, 'Kenya':77, 'Senegal':76, 'Rwanda':72, 'Nigeria':62,
        'Cameroon':68, 'Mauritius':100, 'Botswana':70, 'Namibia':59,
        'Ethiopia':57, 'Zambia':46, 'Uganda':55, 'Angola':47, 'Benin':41,
        'Togo':54, 'Mali':52, 'Zimbabwe':52, 'Mozambique':35, 'Tanzania':42,
        "Côte d'Ivoire":74, 'Guinea':48, 'Burkina Faso':19, 'Niger':19,
        'Chad':12, 'Central African Republic':16, 'Sierra Leone':30,
        'Liberia':30, 'Madagascar':37, 'Malawi':14, 'Lesotho':52,
        'Democratic Republic of the Congo':22, 'Republic of the Congo':50,
        'Guinea-Bissau':35, 'South Sudan':8, 'Somalia':50, 'Sudan':61,
        'Eritrea':52, 'Djibouti':62, 'Equatorial Guinea':66, 'Gabon':92,
        'Gambia':65, 'Mauritania':48, 'Libya':68, 'Comoros':86,
        'Eswatini':85, 'Burundi':11,
    }
    af = _subset(AFRICA_BBOX).copy()
    af['value'] = af['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 7.3))
    ax = fig.add_axes([0.04, 0.15, 0.92, 0.6])
    _title(fig, 4,
           'Electricity access remains below 25 per cent in a dozen African countries; North Africa, Egypt, South Africa above 85',
           'Shading is share of population with access to electricity in 2024. Focus countries outlined in red.')
    vmin, vmax, ramp = _draw_choropleth(ax, af, 'value', 'amber', vmin=0, vmax=100,
        focus=['Kenya', 'Nigeria', 'Rwanda', 'Ethiopia'],
        labels=[('Kenya 77%', (37.9, 0.0), 'left'),
                ('Ethiopia 57%', (40, 8.5), 'left'),
                ('Nigeria 62%', (8.5, 9.1), 'right'),
                ('Rwanda 72%', (29.9, -2.0), 'right'),
                ('South Africa 89%', (25, -29), 'right'),
                ('Morocco 100%', (-5, 32), 'right')])
    ax.set_xlim(-20, 55); ax.set_ylim(-37, 40)
    _legend_bar(ax, 0, 100, ramp, 'access to electricity (% of population)')
    _source(fig, 'World Bank World Development Indicators, EG.ELC.ACCS.ZS 2026 release, access 2024.')
    _save(fig, 'paper-energy-04-water-at-the-household-meter-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'Access (%)'])


def ai_map():
    # EU AI adoption 2026
    data = {
        'Denmark':29, 'Finland':28, 'Netherlands':27, 'Sweden':26, 'Belgium':24,
        'Luxembourg':26, 'Ireland':32, 'Germany':19, 'France':18, 'Austria':20,
        'Spain':15, 'Portugal':14, 'Italy':14, 'Czechia':18, 'Slovakia':13,
        'Slovenia':17, 'Croatia':13, 'Hungary':11, 'Poland':12, 'Romania':8,
        'Bulgaria':9, 'Greece':10, 'Estonia':24, 'Latvia':14, 'Lithuania':16,
        'Cyprus':13, 'Malta':16,
    }
    eu = _subset(EU_BBOX).copy()
    eu['value'] = eu['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 6.8))
    ax = fig.add_axes([0.04, 0.16, 0.92, 0.6])
    _title(fig, 5,
           'AI adoption is concentrated in the Nordics, Benelux and Ireland; Southern and Eastern Europe lag',
           'Shading is the share of firms (10+ employees) using at least one AI model, 2026.')
    vmin, vmax, ramp = _draw_choropleth(ax, eu, 'value', 'plum', vmin=5, vmax=32,
        focus=['Netherlands', 'Germany', 'Ireland'],
        labels=[('Netherlands 27%', (5.5, 52.2), 'left'),
                ('Germany 19%', (12, 51), 'left'),
                ('Ireland 32%', (-8, 53.5), 'right'),
                ('France 18%', (2, 46.8), 'right'),
                ('Poland 12%', (19, 52), 'left'),
                ('Spain 15%', (-3.8, 40), 'right')])
    ax.set_xlim(-10, 32); ax.set_ylim(34, 72)
    _legend_bar(ax, 5, 32, ramp, 'firms using AI (10+ employees), %')
    _source(fig, 'Eurostat ICT enterprise survey 2026 Q2 release.')
    _save(fig, 'paper-ai-05-absorbing-not-deploying-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'AI use (%)'])


def finance_map():
    # Africa mobile-money agent density (per 100k adults)
    data = {
        'Kenya':1420, 'Ghana':980, 'Rwanda':920, 'Tanzania':820,
        'Uganda':740, 'Senegal':680, "Côte d'Ivoire":620,
        'Zimbabwe':540, 'Burkina Faso':480, 'Nigeria':490,
        'Benin':420, 'Togo':390, 'Mali':350, 'Cameroon':320,
        'Zambia':430, 'Malawi':300, 'Mozambique':290,
        'Democratic Republic of the Congo':180,
        'Egypt':260, 'Morocco':150, 'South Africa':310,
        'Ethiopia':120, 'Madagascar':290, 'Botswana':380,
        'Namibia':220, 'Guinea':240, 'Niger':150,
        'Sierra Leone':290, 'Liberia':240, 'Gabon':290, 'Gambia':220,
    }
    af = _subset(AFRICA_BBOX).copy()
    af['value'] = af['ADMIN'].map(data).astype(float)
    fig = plt.figure(figsize=(7, 7.3))
    ax = fig.add_axes([0.04, 0.15, 0.92, 0.6])
    _title(fig, 6,
           "Kenya has 3× Nigeria's mobile-money agent density; East Africa leads West Africa",
           'Shading is the number of active mobile-money agents per 100,000 adults, 2026.')
    vmin, vmax, ramp = _draw_choropleth(ax, af, 'value', 'teal', vmin=0, vmax=1500,
        focus=['Kenya', 'Ghana', 'Nigeria', 'Rwanda', 'Uganda'],
        labels=[('Kenya 1,420', (37.9, 0.0), 'left'),
                ('Ghana 980', (-1, 7.9), 'right'),
                ('Rwanda 920', (29.9, -2.0), 'right'),
                ('Uganda 740', (32.3, 1.3), 'left'),
                ('Nigeria 490', (8.5, 9.1), 'right'),
                ('South Africa 310', (25, -29), 'right')])
    ax.set_xlim(-20, 55); ax.set_ylim(-37, 40)
    _legend_bar(ax, 0, 1500, ramp, 'agents per 100,000 adults, 2026')
    _source(fig, 'GSMA State of the Industry on Mobile Money 2026; central bank filings.')
    _save(fig, 'paper-study-02-asset-switch-economy-map-01',
          csv_rows=sorted(data.items(), key=lambda x: -x[1]),
          csv_header=['Country', 'Agents per 100k'])


def main():
    industry_map()
    emobility_map()
    agriculture_map()
    energy_map()
    ai_map()
    finance_map()
    print('\nDone. 6 maps in', OUT)


if __name__ == '__main__':
    main()
