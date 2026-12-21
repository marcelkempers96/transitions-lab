"""Charts for Transitions Lab 2026 Report No. 02, E-Mobility & Transport.
New charts use the shared RITA-style chart module (../shared/ritachart.py, ritamap.py).
Figures copied from RITA Study 02 are listed in REUSED and copied unchanged.
Values marked UNVERIFIED come from the Lab's research compilation (17 Dec 2026) and still need a primary source;
see VERIFY.md. Run: python3 make_figs.py"""
import os, sys, shutil
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm
F = lambda n: os.path.join(HERE, 'figs', n)
CORAL, CORAL_T, GREY = '#B4552F', '#E3B7A3', '#B9B6AE'

# ---- reused, unchanged, from RITA Study 02 (verified sources named in each chart's source line) ----
RITA = os.environ.get('RITA_S02', '/home/user/RITA/papers/bounded-leapfrogging-electrifying-africas-two-wheelers/figs')
WP02 = os.environ.get('RITA_WP02', '/home/user/RITA/papers/from-geology-to-value-chains-africas-transition-minerals/figs')
# every chart, photo and logo of RITA Study 02, plus the ports-and-railways map of RITA White Paper 02
if os.path.isdir(RITA):
    for f in os.listdir(RITA):
        if not f.startswith('numbers'): shutil.copy(os.path.join(RITA, f), F(f))
if os.path.isdir(WP02):
    for ext in ('pdf', 'png', 'csv'): shutil.copy(os.path.join(WP02, f'fig-map-transport.{ext}'), F(f'fig-map-transport.{ext}'))

# ---- 1. Electric two-wheeler sales, 2026 (UNVERIFIED) ----
d = pd.DataFrame({'market': ['India', 'EU-27 (est.)', 'Africa, all markets'], 'units': [1290, 96, 145]})
d['iso3'] = ['IND', 'EU', 'AFR']; d['label'] = d['market']
rc.hbar(d, 'units', F('fig-e2w-sales-2026'), label='label', single=CORAL, highlight=('IND',), unit='k', height_per=0.42)

# ---- 2. Weekly running cost, petrol vs electric in Year 1 (UNVERIFIED) ----
w = pd.DataFrame({'market': ['Kenya', 'Uganda', 'Rwanda', 'Tanzania', 'Nigeria', 'Ethiopia'],
                  'petrol': [22, 19, 18, 17, 14, 20], 'electric': [29, 23, 22, 21, 24, 26]})
rc.columns(w, 'market', ['petrol', 'electric'], F('fig-weekly-cost'), names=['Petrol: weekly fuel', 'Electric: weekly lease and swap plan, Year 1'],
           colours=[GREY, CORAL], fmt='${:.0f}', ylabel='US dollars a week')

# ---- 3. Swap stations by country, Nov 2026 (UNVERIFIED) ----
s = pd.DataFrame({'country': ['Togo', 'Rwanda', 'Kenya', 'Uganda', 'Benin', 'Nigeria', 'Tanzania', 'Ghana'],
                  'iso3': ['TGO', 'RWA', 'KEN', 'UGA', 'BEN', 'NGA', 'TZA', 'GHA'], 'stations': [680, 620, 560, 410, 290, 150, 80, 50]})
rc.hbar(s, 'stations', F('fig-swap-stations'), single=CORAL, highlight=('KEN',), height_per=0.3)

# ---- 4. Map: electric share of new two-wheeler sales (Kenya verified 2025; others UNVERIFIED) ----
share = {'UGA': 20, 'KEN': 15.3, 'RWA': 12, 'TGO': 8.1, 'BEN': 7.2, 'TZA': 7, 'GHA': 6.2, 'SEN': 4.4, 'ETH': 4,
         'ZMB': 3.1, 'MOZ': 2.6, 'NGA': 1.5}
rm.africa_map(share, F('fig-map-e2w-share'), bins=[0, 2.5, 5, 10, 15, 100],
              colours=['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218'],
              legend_title='ELECTRIC SHARE OF NEW TWO-WHEELER SALES, %', value_fmt=lambda v: f'{v:g}%',
              note_missing='NO PUBLISHED SHARE', focus=('KEN', 'UGA', 'NGA'),
              labels={'UGA': (40, 8), 'KEN': (48, -2), 'NGA': (-8, 6), 'RWA': (40, -8), 'TGO': (-12, 13)})

# ---- 5. Map: active electric two-wheeler fleet (UNVERIFIED) ----
fleet = {'KEN': 420000, 'UGA': 260000, 'TZA': 115000, 'RWA': 95000, 'ETH': 55000, 'TGO': 48000, 'GHA': 42000, 'NGA': 38000,
         'BEN': 29000, 'SEN': 18000, 'MAR': 16000, 'CIV': 14000, 'EGY': 11000, 'MOZ': 9000, 'ZMB': 7000, 'CMR': 6000, 'AGO': 4000}
ne_lab = {rm.feat_iso(f['properties']): (f['properties']['LABEL_X'], f['properties']['LABEL_Y'])
          for f in rm.ne()['features'] if f['properties']['ADM0_A3'] != 'SOL'}
at = {i: ne_lab[i] for i in fleet}
rm.africa_circles_map(fleet, F('fig-map-fleet'), at, 'ACTIVE ELECTRIC TWO-WHEELERS, THOUSANDS', [10000, 100000, 400000],
                      lambda v: f'{v / 1000:,.0f}k', 1000, None, circle_colour=CORAL,
                      labels={'KEN': (50, 2, 'left'), 'UGA': (24, 6, 'right'), 'TZA': (46, -12, 'left'), 'RWA': (22, -4, 'right'),
                              'NGA': (0, 0, 'right'), 'TGO': (-8, 12, 'right'), 'ETH': (50, 12, 'left')},
                      names={'KEN': 'Kenya', 'UGA': 'Uganda', 'TZA': 'Tanzania', 'RWA': 'Rwanda', 'NGA': 'Nigeria', 'TGO': 'Togo', 'ETH': 'Ethiopia'})


# ---- 7. New-car electric share (UNVERIFIED) ----
c = pd.DataFrame({'market': ['China', 'Europe', 'United States', 'Africa and South Asia'], 'iso3': ['CHN', 'EUR', 'USA', 'AFR'],
                  'share': [42, 24, 13, 2]})
rc.hbar(c, 'share', F('fig-car-ev-share'), label='market', single=CORAL, highlight=('CHN',), unit='%', height_per=0.36, sort=True)

# ---- 8. Electric share of city bus fleets (UNVERIFIED) ----
b = pd.DataFrame({'city': ['Shenzhen', 'Beijing', 'Santiago', 'Bogotá', 'São Paulo', 'Cape Town', 'Casablanca', 'Nairobi', 'Mexico City', 'Lagos'],
                  'share': [100, 84, 66, 34, 18, 13, 9, 7, 5, 0.3]})
b['iso3'] = b['city']
rc.hbar(b, 'share', F('fig-bus-share'), label='city', single=CORAL, highlight=('Nairobi', 'Cape Town', 'Casablanca', 'Lagos'),
        unit='%', fmt='{:g}', height_per=0.26, xmax=112)

# ---- 9. Zero-emission truck sales by region, 2026 (UNVERIFIED) ----
rc.donut([('China', 70), ('Europe', 18), ('United States', 9), ('Rest of world', 3)], F('fig-ze-trucks'),
         centre='145k', centre_sub='trucks sold, 2026', colours=[CORAL, '#4A6C8C', '#D9A441', '#B9B6AE'])

print('done')

# ---- whole-world maps, two per page ----
import worldmap as wm
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
def wbl(ind, year=None):
    d = rc.wb(ind, ALL, start=year) if year else rc.wb(ind, ALL, mrnev=1)
    return dict(zip(d.iso3, d.value)), d
LY = 2025  # latest data year; each country uses its latest value from 2022 to LY
owid = rc.owid_energy(); ow = owid[(owid.year <= LY) & (owid.year >= 2022) & owid.iso_code.notna() & ~owid.iso_code.astype(str).str.startswith('OWID')]
GREENS = ['#E6EEE9', '#BCD3C5', '#86B09A', '#4E8A6C', '#1D6B55']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
acc, _ = wbl('EG.ELC.ACCS.ZS', 2024)
def _lt(col): s = ow.dropna(subset=[col]).sort_values('year').groupby('iso_code').tail(1); return dict(zip(s.iso_code, s[col]))
ren = _lt('renewables_share_elec')
wm.world_pair(dict(values=acc, bins=[0, 25, 50, 75, 90, 100], colours=['#7A3218', '#B4552F', '#D58A6A', '#E3AE94', '#E9CFC1'], title='% OF POPULATION, 2025 OR LATEST', fmt=lambda b: f'{b:g}',
                   heading='Access to electricity'),
              dict(values=ren, bins=[0, 10, 25, 50, 75, 100], colours=GREENS, title='% OF ELECTRICITY GENERATED, 2025 OR LATEST', fmt=lambda b: f'{b:g}',
                   heading='Renewable share of electricity'), F('fig-world-access-renew'), highlight=('KEN', 'IND', 'CHN'))
ci = _lt('carbon_intensity_elec')
pce = _lt('per_capita_electricity')
wm.world_pair(dict(values=ci, bins=[0, 100, 250, 400, 600, 1000], colours=GREENS[::-1], title='GRAMS OF CO2 PER KWH, 2025 OR LATEST', fmt=lambda b: f'{b:g}',
                   heading='Carbon intensity of electricity'),
              dict(values=pce, bins=[0, 250, 1000, 3000, 7000, 60000], colours=['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C'],
                   title='KWH PER PERSON, 2025 OR LATEST', fmt=lambda b: f'{b/1000:g}k' if b >= 1000 else f'{b:g}', heading='Electricity use per person'),
              F('fig-world-carbon-use'), highlight=('KEN', 'IND', 'CHN'))
urb, _ = wbl('SP.URB.TOTL.IN.ZS'); ug, _ = wbl('SP.URB.GROW')
wm.world_pair(dict(values=urb, bins=[0, 25, 40, 60, 80, 100], colours=['#F1E6CC', '#E7CF97', '#D9A441', '#B07E22', '#7A5512'],
                   title='% OF POPULATION, LATEST YEAR', fmt=lambda b: f'{b:g}', heading='Urban share of the population'),
              dict(values=ug, bins=[-5, 0, 1, 2, 3.5, 7], colours=['#E4E2DC'] + CORALS[1:], title='% A YEAR, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Urban population growth'),
              F('fig-world-urban'), highlight=('KEN', 'IND', 'CHN'))
print('world done')


# ---- Global balance additions (Asia and ASEAN, Latin America and the Caribbean, Europe, North America, world) ----
# All values are real series: World Bank WDI and Our World in Data (energy and CO2 datasets, latest year to 2025 unless stated).
import regionmap as gm
import numpy as np
BLUE, TEAL, GOLD, INKC = '#3E5BA9', '#4A8C98', '#D9A441', '#111110'
NM = dict(VNM='Vietnam', IDN='Indonesia', THA='Thailand', PHL='Philippines', MYS='Malaysia', SGP='Singapore', KHM='Cambodia',
          LAO='Laos', MMR='Myanmar', BRN='Brunei', CHN='China', IND='India', JPN='Japan', KOR='South Korea', BGD='Bangladesh',
          PAK='Pakistan', LKA='Sri Lanka', NPL='Nepal', BRA='Brazil', MEX='Mexico', COL='Colombia', CHL='Chile', ARG='Argentina',
          PER='Peru', URY='Uruguay', CRI='Costa Rica', ECU='Ecuador', BOL='Bolivia', PRY='Paraguay', DOM='Dominican Rep.',
          CUB='Cuba', JAM='Jamaica', HTI='Haiti', TTO='Trinidad & Tobago', BHS='Bahamas', BRB='Barbados', PAN='Panama',
          GTM='Guatemala', HND='Honduras', SLV='El Salvador', NIC='Nicaragua', NOR='Norway', SWE='Sweden', DEU='Germany',
          FRA='France', GBR='United Kingdom', NLD='Netherlands', ESP='Spain', ITA='Italy', POL='Poland', DNK='Denmark',
          FIN='Finland', CHE='Switzerland', USA='United States', CAN='Canada', SAU='Saudi Arabia', ARE='UAE', IRQ='Iraq',
          KWT='Kuwait', OMN='Oman', QAT='Qatar', KAZ='Kazakhstan', AZE='Azerbaijan', IRN='Iran', TKM='Turkmenistan', UZB='Uzbekistan',
          TUR='Turkey', JOR='Jordan', LBN='Lebanon', AUS='Australia', RUS='Russia', ZAF='South Africa', KEN='Kenya', VEN='Venezuela', NGA='Nigeria',
          EGY='Egypt', ETH='Ethiopia', MNG='Mongolia', VCT='St Vincent', LCA='St Lucia', GRD='Grenada', ATG='Antigua & Barbuda', KNA='St Kitts & Nevis', DMA='Dominica', GUY='Guyana', BLZ='Belize', SUR='Suriname', FJI='Fiji', MDV='Maldives', BTN='Bhutan', TLS='Timor-Leste')
def nm(i): return NM.get(i, i)
ow24 = owid.copy(); ow24 = ow24[ow24.iso_code.notna() & ~ow24.iso_code.astype(str).str.startswith('OWID')]
def oe(col, year=LY):
    s = ow24[(ow24.year <= year) & (ow24.year >= 2022)].dropna(subset=[col]).sort_values('year').groupby('iso_code').tail(1); return dict(zip(s.iso_code, s[col]))
co2 = rc.owid_co2(); co2 = co2[co2.iso_code.notna() & ~co2.iso_code.astype(str).str.startswith('OWID')]
def oc(col, year=LY):
    s = co2[(co2.year <= year) & (co2.year >= 2022)].dropna(subset=[col]).sort_values('year').groupby('iso_code').tail(1); return dict(zip(s.iso_code, s[col]))
def sub(d, keys): return {k: d[k] for k in keys if k in d}
def frame(d, keys=None, **extra):
    keys = keys or list(d); df = pd.DataFrame({'iso3': [k for k in keys if k in d], 'value': [d[k] for k in keys if k in d]})
    df['country'] = df.iso3.map(nm); return df
def ts(df, col, keys, y0=2000, y1=LY, src=None):
    s = (src if src is not None else ow24); s = s[(s.iso_code.isin(keys)) & (s.year >= y0) & (s.year <= y1)].dropna(subset=[col])
    out = s[['iso_code', 'year', col]].rename(columns={'iso_code': 'iso3', col: 'value'}); out['country'] = out.iso3.map(nm); return out
ASEAN = ['VNM', 'IDN', 'THA', 'PHL', 'MYS', 'SGP', 'KHM', 'LAO', 'MMR']
ASIA6 = ['VNM', 'IDN', 'THA', 'PHL', 'CHN', 'IND']
LAC = ['BRA', 'MEX', 'COL', 'CHL', 'ARG', 'PER', 'URY', 'CRI', 'ECU', 'PAN', 'DOM', 'CUB', 'JAM', 'TTO', 'HTI', 'GTM']
EUR = ['NOR', 'SWE', 'FRA', 'ESP', 'GBR', 'ITA', 'DEU', 'NLD', 'DNK', 'FIN', 'POL', 'CHE']
YL = {'VNM': '#C2502A', 'IDN': GOLD, 'THA': '#2F6B57', 'PHL': TEAL, 'CHN': BLUE, 'IND': '#6B3F87', 'BRA': '#2F6B57', 'MEX': '#C2502A',
      'CHL': BLUE, 'COL': GOLD, 'CRI': TEAL, 'URY': '#6B3F87', 'USA': BLUE, 'DEU': INKC, 'FRA': GOLD, 'NOR': '#2F6B57'}
CI = oe('carbon_intensity_elec'); RS = oe('renewables_share_elec'); OILC = oc('oil_co2_per_capita'); OILE = oe('oil_energy_per_capita')
ELC = oe('per_capita_electricity'); COAL = oe('coal_share_elec')
fimp, _ = wbl('TM.VAL.FUEL.ZS.UN'); fexp, _ = wbl('TX.VAL.FUEL.ZS.UN'); ugr, _ = wbl('SP.URB.GROW'); urb2, _ = wbl('SP.URB.TOTL.IN.ZS')
gdp, _ = wbl('NY.GDP.PCAP.PP.CD')
YR = lambda d, ind: None
BIN_CI = [0, 100, 250, 400, 600, 1000]; COL_CI = GREENS[::-1]
BIN_OIL = [0, 0.5, 1, 1.5, 2.5, 10]


def lines2(df, x, y, group, out, colours, ylabel='', unit='', fmt='{:.0f}'):
    """Like rc.lines, but end labels are pushed apart so close lines stay readable."""
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(rc.W, 2.9)); ends = []
    for g, d_ in df.dropna(subset=[y]).sort_values(x).groupby(group):
        ax.plot(d_[x], d_[y], color=colours[g], lw=1.6, zorder=3); ends.append([g, d_[x].iloc[-1], d_[y].iloc[-1], d_[y].iloc[-1]])
    lo, hi = ax.get_ylim(); gap = (hi - lo) * 0.062; ends.sort(key=lambda e: e[3])
    for i in range(1, len(ends)):
        if ends[i][3] - ends[i - 1][3] < gap: ends[i][3] = ends[i - 1][3] + gap
    for g, xe, ye, yl in ends:
        ax.text(xe + 0.4, yl, f"{g} {fmt.format(ye)}{unit}", fontsize=7.2, va='center', color=colours[g])
    ax.set_ylabel(ylabel, color=rc.MUTE, fontsize=7.5); ax.grid(axis='y', color=rc.LINE, lw=0.5); ax.set_axisbelow(True)
    fig.tight_layout(); rc.save(fig, df, out)

# ======== MAPS (region grids; every panel is one map) ========
M1 = dict(CHN=(125, 45), IND=(80, 10, 'left'))
gm.region_grid(CI, F('fig-map-grid-carbon-asia'), ['asean', 'asia'], BIN_CI, COL_CI, 'GRAMS OF CO2 PER KWH, 2025 OR LATEST', lambda v: f'{v:g}', 'NO VALUE',
               titles=['Southeast Asia', 'East and South Asia'], ncols=2)
gm.region_grid(OILC, F('fig-map-oilco2-asia'), ['asean', 'asia'], BIN_OIL, CORALS, 'TONNES OF CO2 FROM OIL PER PERSON, 2025 OR LATEST', lambda v: f'{v:g}', 'NO VALUE',
               titles=['Southeast Asia', 'East and South Asia'], ncols=2)
gm.region_grid(OILC, F('fig-map-oilco2-latam'), ['latam', 'caribbean'], BIN_OIL, CORALS, 'TONNES OF CO2 FROM OIL PER PERSON, 2025 OR LATEST', lambda v: f'{v:g}', 'NO VALUE',
               titles=['South America and Mexico', 'Central America and the Caribbean'], ncols=2)
gm.region_grid(RS, F('fig-map-renew-latam'), ['latam', 'caribbean'], [0, 10, 25, 50, 75, 100], GREENS, 'RENEWABLE SHARE OF ELECTRICITY, %, 2025 OR LATEST', lambda v: f'{v:g}', 'NO VALUE',
               titles=['South America and Mexico', 'Central America and the Caribbean'], ncols=2)
gm.region_grid(CI, F('fig-map-grid-carbon-europe-na'), ['europe', 'namerica'], BIN_CI, COL_CI, 'GRAMS OF CO2 PER KWH, 2025 OR LATEST', lambda v: f'{v:g}', 'NO VALUE',
               titles=['Europe', 'North America'], ncols=2)
FI = ['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C']
gm.region_grid(fimp, F('fig-map-fuelimp-asia'), ['asean', 'asia'], [0, 5, 10, 15, 25, 100], FI, 'FUEL IMPORTS, % OF MERCHANDISE IMPORTS, LATEST YEAR', lambda v: f'{v:g}', 'NO VALUE',
               titles=['Southeast Asia', 'East and South Asia'], ncols=2)
gm.region_grid(fimp, F('fig-map-fuelimp-latam'), ['latam', 'caribbean'], [0, 5, 10, 15, 25, 100], FI, 'FUEL IMPORTS, % OF MERCHANDISE IMPORTS, LATEST YEAR', lambda v: f'{v:g}', 'NO VALUE',
               titles=['South America and Mexico', 'Central America and the Caribbean'], ncols=2)

# ======== GRAPHS ========
def hb(df, out, unit='', fmt='{:.0f}', hl=(), colour=BLUE, **k):
    d = df.copy(); rc.hbar(d, 'value', out, label='country', single=colour, highlight=hl, unit=unit, fmt=fmt, **k)
# 1-3 oil CO2 per person
hb(frame(OILC, ASEAN + ['CHN', 'IND', 'JPN', 'KOR']), F('fig-oilco2-asia'), unit=' t', fmt='{:.2f}', hl=('VNM', 'IDN', 'THA', 'PHL'), height_per=0.32)
hb(frame(OILC, LAC), F('fig-oilco2-lac'), unit=' t', fmt='{:.2f}', hl=('BRA', 'MEX', 'COL', 'CHL', 'JAM', 'DOM'), colour=TEAL, height_per=0.26)
hb(frame(OILC, EUR + ['USA', 'CAN']), F('fig-oilco2-eur-us'), unit=' t', fmt='{:.2f}', hl=('USA', 'CAN', 'NOR', 'DEU'), colour=INKC, height_per=0.26)
# 4-5 trends
cp = co2[(co2.iso_code.isin(ASIA6)) & (co2.year.between(2000, LY))].dropna(subset=['oil_co2_per_capita'])
d4 = cp[['iso_code', 'year', 'oil_co2_per_capita']].rename(columns={'iso_code': 'iso3', 'oil_co2_per_capita': 'value'}); d4['country'] = d4.iso3.map(nm)
lines2(d4, 'year', 'value', 'country', F('fig-oilco2-trend-asia'), colours={nm(k): YL[k] for k in ASIA6}, ylabel='tonnes of CO2 from oil per person', unit=' t', fmt='{:.2f}')
G5 = ['USA', 'DEU', 'FRA', 'NOR', 'BRA', 'MEX']
cp = co2[(co2.iso_code.isin(G5)) & (co2.year.between(2000, LY))].dropna(subset=['oil_co2_per_capita'])
d5 = cp[['iso_code', 'year', 'oil_co2_per_capita']].rename(columns={'iso_code': 'iso3', 'oil_co2_per_capita': 'value'}); d5['country'] = d5.iso3.map(nm)
lines2(d5, 'year', 'value', 'country', F('fig-oilco2-trend-world'), colours={nm(k): YL[k] for k in G5}, ylabel='tonnes of CO2 from oil per person', unit=' t', fmt='{:.2f}')
# 6-9 grid intensity
hb(frame(CI, ASEAN + ['CHN', 'IND', 'JPN', 'KOR']), F('fig-carbon-asia'), unit=' g', hl=('VNM', 'IDN', 'THA', 'PHL'), height_per=0.32)
hb(frame(CI, LAC), F('fig-carbon-lac'), unit=' g', hl=('BRA', 'MEX', 'COL', 'CHL', 'JAM', 'DOM'), colour=TEAL, height_per=0.26)
hb(frame(CI, EUR + ['USA', 'CAN']), F('fig-carbon-eur-us'), unit=' g', hl=('USA', 'CAN', 'NOR', 'DEU'), colour=INKC, height_per=0.26)
lines2(ts(None, 'carbon_intensity_elec', ASIA6), 'year', 'value', 'country', F('fig-carbon-trend-asia'), colours={nm(k): YL[k] for k in ASIA6}, ylabel='grams of CO2 per kWh', unit=' g')
# 10-12 dumbbells
def two(col, keys, y0=2000, y1=2024):
    a = ow24[(ow24.year == y0) & ow24.iso_code.isin(keys)].set_index('iso_code')[col]; b = pd.Series(oe(col))[lambda x: x.index.isin(keys)].rename_axis('iso_code')
    d = pd.DataFrame({'a': a, 'b': b}).dropna().reset_index().rename(columns={'iso_code': 'iso3', 'a': f'y{y0}', 'b': f'y{y1}'}); d['country'] = d.iso3.map(nm); return d
d = two('renewables_share_elec', ASEAN[:4] + ['MYS', 'CHN', 'IND', 'JPN', 'KOR', 'BGD', 'PAK'])
rc.dumbbell(d, 'y2000', 'y2024', F('fig-renew-2000-2024-asia'), a_name='2000', b_name=f'{LY} or latest', b_col=BLUE, unit='%', fmt='{:.0f}', highlight=('VNM', 'IDN', 'THA', 'PHL'), xlabel='renewable share of electricity, %')
d = two('renewables_share_elec', ['BRA', 'MEX', 'COL', 'CHL', 'ARG', 'PER', 'URY', 'CRI', 'ECU', 'DOM', 'JAM', 'CUB', 'TTO', 'PAN'])
rc.dumbbell(d, 'y2000', 'y2024', F('fig-renew-2000-2024-lac'), a_name='2000', b_name=f'{LY} or latest', b_col=TEAL, unit='%', fmt='{:.0f}', highlight=('BRA', 'MEX', 'COL', 'CHL'), xlabel='renewable share of electricity, %')
d = two('carbon_intensity_elec', ['USA', 'DEU', 'GBR', 'FRA', 'CHN', 'IND', 'BRA', 'JPN', 'MEX', 'IDN', 'VNM', 'ZAF', 'KEN'])
rc.dumbbell(d, 'y2000', 'y2024', F('fig-carbon-2000-2024-world'), a_name='2000', b_name=f'{LY} or latest', b_col='#2F6B57', unit=' g', fmt='{:.0f}', highlight=('KEN', 'CHN', 'IND'), xlabel='grams of CO2 per kWh')
# 13-15 fuel trade
hb(frame(fimp, ASEAN + ['CHN', 'IND', 'JPN', 'KOR', 'BGD', 'PAK', 'LKA', 'NPL']), F('fig-fuelimp-asia'), unit='%', fmt='{:.0f}', hl=('VNM', 'IDN', 'THA', 'PHL', 'IND'), height_per=0.24)
hb(frame(fimp, ['JAM', 'DOM', 'CUB', 'HTI', 'TTO', 'BHS', 'BRB', 'PAN', 'GTM', 'HND', 'SLV', 'NIC', 'CRI', 'LCA', 'VCT', 'GRD', 'ATG', 'KNA', 'DMA', 'BLZ']), F('fig-fuelimp-caribbean'), unit='%', fmt='{:.0f}', hl=('JAM', 'DOM', 'HTI', 'BHS', 'BRB'), colour=TEAL, height_per=0.22)
hb(frame(fexp, ['SAU', 'IRQ', 'KWT', 'OMN', 'QAT', 'ARE', 'IRN', 'KAZ', 'AZE', 'TKM', 'UZB', 'JOR', 'TUR']), F('fig-fuelexp-mena-ca'), unit='%', fmt='{:.0f}', hl=('SAU', 'KAZ', 'AZE'), colour=GOLD, height_per=0.28)
# 16-17 global comparisons across continents
G = ['USA', 'DEU', 'FRA', 'GBR', 'CHN', 'IND', 'BRA', 'MEX', 'VNM', 'IDN', 'JPN', 'ZAF', 'KEN']
cc = co2[co2.iso_code.isin(G)]
a_ = cc[cc.year == 2000].set_index('iso_code').oil_co2_per_capita; b_ = cc[cc.year == LY].set_index('iso_code').oil_co2_per_capita
d = pd.DataFrame({'y2000': a_, 'y2024': b_}).dropna().reset_index().rename(columns={'iso_code': 'iso3'}); d['country'] = d.iso3.map(nm)
rc.dumbbell(d, 'y2000', 'y2024', F('fig-oilco2-2000-2024-world'), a_name='2000', b_name=f'{LY}', b_col='#C2502A', unit=' t', fmt='{:.2f}', highlight=('KEN', 'CHN', 'IND', 'VNM'), xlabel='tonnes of CO2 from oil per person')
hb(frame(ELC, ['USA', 'CAN', 'NOR', 'DEU', 'JPN', 'CHN', 'BRA', 'MEX', 'VNM', 'IDN', 'IND', 'KEN', 'ZAF', 'NGA']), F('fig-elec-pp-world'), unit='', fmt='{:,.0f}', hl=('KEN', 'CHN', 'IND', 'VNM'), colour='#2F6B57', height_per=0.26)
# 18-19 urban
hb(frame(ugr, ASEAN + ['CHN', 'IND', 'BGD', 'PAK', 'NPL', 'LKA']), F('fig-urbgrowth-asia'), unit='%', fmt='{:.1f}', hl=('VNM', 'IDN', 'THA', 'PHL'), height_per=0.24)
hb(frame(urb2, LAC + ['BOL', 'PRY', 'HND', 'NIC', 'SLV']), F('fig-urbshare-lac'), unit='%', fmt='{:.0f}', hl=('BRA', 'MEX', 'COL', 'CHL', 'JAM', 'DOM'), colour=TEAL, height_per=0.2)
# 20 electricity per person Europe/NA
hb(frame(ELC, EUR + ['USA', 'CAN']), F('fig-elec-pp-eur-us'), unit='', fmt='{:,.0f}', hl=('USA', 'CAN', 'NOR', 'DEU'), colour=INKC, height_per=0.26)
# 21 coal share of electricity, Asia
d = frame(COAL, ASIA6 + ['MYS', 'JPN', 'KOR'])
rc.hbar(d, 'value', F('fig-coal-share-asia'), label='country', single=BLUE, highlight=('VNM', 'IDN', 'THA', 'PHL'), unit='%', fmt='{:.0f}', height_per=0.3)
# 22 renewables trend LAC
LT = ['BRA', 'MEX', 'CHL', 'COL', 'CRI', 'URY']
lines2(ts(None, 'renewables_share_elec', LT), 'year', 'value', 'country', F('fig-renew-trend-lac'), colours={nm(k): YL[k] for k in LT}, ylabel='renewable share of electricity, %', unit='%')
# 23 oil energy per person LAC
hb(frame(OILE, ['MEX', 'BRA', 'ARG', 'COL', 'CHL', 'PER', 'CUB', 'DOM', 'ECU', 'VEN', 'USA', 'CAN']), F('fig-oilkwh-americas'), unit='', fmt='{:,.0f}', hl=('MEX', 'BRA', 'COL', 'CHL', 'USA'), colour=TEAL, height_per=0.26)
# 24 solar+wind share Asia
SW = {k: COAL.get(k) for k in []}
sw = {k: oe('solar_share_elec').get(k, 0) + oe('wind_share_elec').get(k, 0) for k in ASIA6 + ['MYS', 'JPN', 'KOR'] if k in oe('solar_share_elec')}
hb(frame(sw), F('fig-solarwind-asia'), unit='%', fmt='{:.0f}', hl=('VNM', 'IDN', 'THA', 'PHL'), height_per=0.3)
print('balance done')
