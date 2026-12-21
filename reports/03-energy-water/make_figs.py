"""Charts and maps for Transitions Lab 2026 Report No. 03, Energy and Water Transitions.
Uses the shared RITA-style chart modules (../shared/ritachart.py, ritamap.py, worldmap.py).
Data: World Bank WDI (api.worldbank.org) and Our World in Data (github.com/owid) for every chart not marked UNVERIFIED.
UNVERIFIED values come from the Lab's research compilation (17 Dec 2026) or from Working Paper No. 04 and need a primary
source; see VERIFY.md. Charts copied from RITA White Paper 03 and RITA Study 01 are taken from the RITA repository
(set RITA=path/to/RITA). Run: python3 make_figs.py"""
import os, sys, socket, shutil
import pandas as pd
socket.setdefaulttimeout(60)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, worldmap as wm
F = lambda n: os.path.join(HERE, 'figs', n)
os.makedirs(os.path.join(HERE, 'figs'), exist_ok=True)
FOR, FOR_T, GREY, INK = '#1D473A', '#A9C2B6', '#B9B6AE', '#111110'
SUN = '#C99531'
FORESTS = ['#E3ECE7', '#B4CDBF', '#7DA591', '#3F7A62', '#1D473A']
BLUES = ['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
HL = ('KEN', 'NGA', 'NLD')
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
AGG = {'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific',
       'LCN': 'Latin America', 'NAC': 'North America', 'ECS': 'Europe & Central Asia', 'MEA': 'Middle East & N. Africa'}
AGG_COL = {'World': INK, 'Sub-Saharan Africa': FOR, 'South Asia': '#B4552F', 'East Asia & Pacific': '#3E5BA9',
           'Latin America': '#4A8C98', 'North America': '#6B3F87', 'Europe & Central Asia': '#8A877F', 'Middle East & N. Africa': SUN}

def latest(ind):
    d = rc.wb(ind, ALL, mrnev=1); return dict(zip(d.iso3, d.value)), d
def series(ind, start, end, codes=AGG):
    d = rc.wb(ind, list(codes), start=start, end=end); d['name'] = d.iso3.map(codes); return d
pct = lambda b: (f'{round(b):g}' if abs(b - round(b)) < 0.05 else f'{b:g}')

en = rc.owid_energy()
def owid_latest(col, maxyear=2025):
    d = en[en.iso_code.notna() & (en.iso_code.str.len() == 3) & en[col].notna() & (en.year <= maxyear)]
    d = d.sort_values('year').groupby('iso_code').tail(1)
    return dict(zip(d.iso_code, d[col]))

# ============================ world maps, two per page ============================
acc, accd = latest('EG.ELC.ACCS.ZS'); cook, cookd = latest('EG.CFT.ACCS.ZS')
wm.world_pair(dict(values=acc, bins=[0, 25, 50, 75, 95, 100.01], colours=FORESTS, title='% OF POPULATION, LATEST YEAR', fmt=pct,
                   heading='Access to electricity'),
              dict(values=cook, bins=[0, 10, 30, 60, 90, 100.01], colours=SUNS, title='% OF POPULATION, LATEST YEAR', fmt=pct,
                   heading='Access to clean fuels and technologies for cooking'), F('fig-world-access'), highlight=HL)

smw, _ = latest('SH.H2O.SMDW.ZS'); bas, basd = latest('SH.H2O.BASW.ZS')
wm.world_pair(dict(values=smw, bins=[0, 25, 50, 75, 95, 100.01], colours=BLUES, title='% OF POPULATION, LATEST YEAR', fmt=pct,
                   heading='Safely managed drinking water'),
              dict(values=bas, bins=[0, 50, 70, 85, 95, 100.01], colours=BLUES, title='% OF POPULATION, LATEST YEAR', fmt=pct,
                   heading='At least basic drinking water'), F('fig-world-water'), highlight=HL)

san, _ = latest('SH.STA.SMSS.ZS'); bsan, _ = latest('SH.STA.BASS.ZS')
wm.world_pair(dict(values=san, bins=[0, 25, 50, 75, 95, 100.01], colours=CORALS[::-1][1:] + ['#F7EEE8'] if False else ['#7A3218', '#B4552F', '#D58A6A', '#E8B9A2', '#F4E1D7'],
                   title='% OF POPULATION, LATEST YEAR', fmt=pct, heading='Safely managed sanitation'),
              dict(values=bsan, bins=[0, 25, 50, 75, 95, 100.01], colours=['#7A3218', '#B4552F', '#D58A6A', '#E8B9A2', '#F4E1D7'],
                   title='% OF POPULATION, LATEST YEAR', fmt=pct, heading='At least basic sanitation'), F('fig-world-sanitation'), highlight=HL)

ren = owid_latest('renewables_share_elec'); sw = {k: v for k, v in owid_latest('wind_share_elec').items()}
sol = owid_latest('solar_share_elec'); swsum = {k: sw.get(k, 0) + sol.get(k, 0) for k in set(sw) | set(sol)}
wm.world_pair(dict(values=ren, bins=[0, 10, 25, 50, 75, 100.01], colours=FORESTS, title='% OF ELECTRICITY GENERATION, LATEST YEAR',
                   fmt=pct, heading='Renewables, including hydro'),
              dict(values=swsum, bins=[0, 1, 5, 15, 30, 100.01], colours=SUNS, title='% OF ELECTRICITY GENERATION, LATEST YEAR',
                   fmt=pct, heading='Wind and solar'), F('fig-world-renewables'), highlight=HL)

epc = owid_latest('per_capita_electricity'); ci = owid_latest('carbon_intensity_elec')
wm.world_pair(dict(values=epc, bins=[0, 250, 1000, 3000, 7000, 60000], colours=FORESTS, title='KWH PER PERSON, LATEST YEAR',
                   fmt=lambda b: f'{b:,.0f}' if b < 60000 else '', heading='Electricity generation per person'),
              dict(values=ci, bins=[0, 100, 300, 500, 700, 1200], colours=['#E6E4DE', '#CFC9BD', '#A89F8E', '#6E6658', '#3A352D'],
                   title='GRAMS OF CO2-EQUIVALENT PER KWH, LATEST YEAR', fmt=lambda b: f'{b:g}' if b < 1200 else '',
                   heading='Carbon intensity of electricity'), F('fig-world-elec-use'), highlight=HL)

stress, _ = latest('ER.H2O.FWST.ZS'); fw, _ = latest('ER.H2O.INTR.PC')
wm.world_pair(dict(values=stress, bins=[0, 10, 25, 50, 100, 100000], colours=CORALS, title='% OF AVAILABLE FRESHWATER WITHDRAWN, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 100000 else '', heading='Level of water stress'),
              dict(values=fw, bins=[0, 500, 1700, 5000, 20000, 10**7], colours=BLUES, title='CUBIC METRES PER PERSON A YEAR, LATEST YEAR',
                   fmt=lambda b: f'{b:,.0f}' if b < 10**7 else '', heading='Renewable internal freshwater resources'),
              F('fig-world-water-stress'), highlight=HL)

out_, _ = latest('IC.ELC.OUTG.ZS'); gen, _ = latest('EG.ELC.LOSS.ZS')
wm.world_pair(dict(values=out_, bins=[0, 20, 40, 60, 80, 100.01], colours=CORALS, title='% OF FIRMS, LATEST SURVEY', fmt=pct,
                   heading='Firms experiencing electrical outages'),
              dict(values=gen, bins=[0, 5, 10, 15, 25, 100], colours=CORALS, title='% OF OUTPUT, LATEST YEAR', fmt=pct,
                   heading='Transmission and distribution losses'), F('fig-world-outages'), highlight=HL)
print('world maps done', flush=True)

# ============================ Africa maps ============================
def afr(values, out, bins, colours, title, fmt, focus=('KEN', 'NGA', 'ZAF'), labels=None):
    rm.africa_map({k: v for k, v in values.items() if k in rc.AFRICA}, F(out), bins=bins, colours=colours, legend_title=title,
                  value_fmt=fmt, note_missing='NO DATA', focus=focus, labels=labels or {})
LBL = {'KEN': (48, -2), 'NGA': (-8, 6), 'ZAF': (34, -33)}
racc, _ = latest('EG.ELC.ACCS.RU.ZS')
afr(racc, 'fig-map-rural-access', [0, 10, 25, 50, 75, 100.01], FORESTS, 'RURAL ACCESS TO ELECTRICITY, % OF RURAL POPULATION, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(bas, 'fig-map-basic-water', [0, 50, 60, 70, 85, 100.01], BLUES, 'AT LEAST BASIC DRINKING WATER, % OF POPULATION, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(cook, 'fig-map-clean-cooking', [0, 5, 15, 40, 75, 100.01], SUNS, 'ACCESS TO CLEAN COOKING, % OF POPULATION, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(stress, 'fig-map-water-stress', [0, 10, 25, 50, 100, 100000], CORALS, 'WATER STRESS, % OF AVAILABLE FRESHWATER WITHDRAWN, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
print('africa maps done', flush=True)

# ============================ time series and rankings ============================
a = series('EG.ELC.ACCS.ZS', 2000, 2025)
rc.lines(a, 'year', 'value', 'name', F('fig-access-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'East Asia & Pacific'),
         colours=AGG_COL, ylabel='% of population with electricity', unit='%')
# people without electricity, millions: population x (1 - access)
pop = rc.wb('SP.POP.TOTL', ['SSF', 'SAS', 'WLD'], start=2000, end=2025)
p = pop.merge(rc.wb('EG.ELC.ACCS.ZS', ['SSF', 'SAS', 'WLD'], start=2000, end=2025), on=['iso3', 'year'], suffixes=('_p', '_a'))
p['m'] = p.value_p * (100 - p.value_a) / 100 / 1e6
w = p.pivot_table(index='year', columns='iso3', values='m')
w['Rest of the world'] = w['WLD'] - w['SSF'] - w['SAS']
lp = w.rename(columns={'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia'})[['Sub-Saharan Africa', 'South Asia', 'Rest of the world']].reset_index()
lp = lp.melt(id_vars='year', var_name='name', value_name='m')
rc.lines(lp, 'year', 'm', 'name', F('fig-without-electricity'), highlight=('Sub-Saharan Africa', 'South Asia', 'Rest of the world'),
         colours={'Sub-Saharan Africa': FOR, 'South Asia': '#B4552F', 'Rest of the world': '#8A877F'}, ylabel='million people without electricity', unit='m')
bw = series('SH.H2O.BASW.ZS', 2000, 2025)
rc.lines(bw, 'year', 'value', 'name', F('fig-water-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'Latin America'),
         colours=AGG_COL, ylabel='% with at least basic drinking water', unit='%')
ck = series('EG.CFT.ACCS.ZS', 2000, 2025)
rc.lines(ck, 'year', 'value', 'name', F('fig-cooking-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'East Asia & Pacific'),
         colours=AGG_COL, ylabel='% with clean cooking', unit='%')

# urban vs rural electricity access and basic water, largest African countries
big = ['NGA', 'ETH', 'EGY', 'COD', 'TZA', 'ZAF', 'KEN', 'UGA', 'SDN', 'DZA', 'MOZ', 'GHA', 'AGO', 'MDG', 'CMR', 'CIV', 'NER', 'MWI', 'ZMB', 'RWA']
names = accd[['iso3', 'country']]
def urban_rural(u_ind, r_ind, out, xlabel, hl):
    u = rc.wb(u_ind, big, mrnev=1)[['iso3', 'value']].rename(columns={'value': 'u'})
    r = rc.wb(r_ind, big, mrnev=1)[['iso3', 'value']].rename(columns={'value': 'r'})
    d = u.merge(r, on='iso3').merge(names, on='iso3').dropna()
    rc.dumbbell(d, 'r', 'u', F(out), a_name='rural', b_name='urban', a_col=GREY, b_col=FOR, unit='%', highlight=hl, xlabel=xlabel)
urban_rural('EG.ELC.ACCS.UR.ZS', 'EG.ELC.ACCS.RU.ZS', 'fig-access-urban-rural', '% of population with electricity', ('KEN', 'NGA', 'RWA'))
urban_rural('SH.H2O.BASW.UR.ZS', 'SH.H2O.BASW.RU.ZS', 'fig-water-urban-rural', '% with at least basic drinking water', ('KEN', 'NGA', 'ETH'))

# access to electricity vs basic water, all countries (nexus)
s = accd[['iso3', 'country', 'value']].rename(columns={'value': 'acc'}).merge(basd[['iso3', 'value']].rename(columns={'value': 'water'}), on='iso3')
s = s[s.iso3.isin(ALL)]
rc.scatter(s, 'acc', 'water', F('fig-access-vs-water'), highlight=('KEN', 'NGA', 'ETH', 'COD', 'RWA', 'ZAF', 'IND', 'BGD', 'MOZ', 'NER'),
           xlabel='% of population with electricity', ylabel='% with at least basic drinking water', fit=True)

# Africa generation by source, 2000-2024 (OWID)
af = en[(en.country == 'Africa') & (en.year >= 2000) & (en.year <= 2024)].copy()
src = {'coal_electricity': 'Coal', 'gas_electricity': 'Gas', 'oil_electricity': 'Oil', 'nuclear_electricity': 'Nuclear',
       'hydro_electricity': 'Hydro', 'wind_electricity': 'Wind', 'solar_electricity': 'Solar', 'other_renewable_electricity': 'Other renewables'}
last = af[af.year == 2024].iloc[0]
rc.donut([(v, float(last[k])) for k, v in src.items()], F('fig-africa-mix-2024'), centre=f'{last.electricity_generation:,.0f}',
         centre_sub='TWh, 2024', colours=['#3A352D', '#8A877F', '#B9B6AE', '#6B3F87', '#4A6C8C', '#4A8C98', SUN, FOR])
ag = af[['year'] + list(src)].rename(columns=src).melt(id_vars='year', var_name='source', value_name='twh')
rc.lines(ag, 'year', 'twh', 'source', F('fig-africa-gen-sources'), highlight=('Gas', 'Coal', 'Hydro', 'Solar', 'Wind'),
         colours={'Gas': '#8A877F', 'Coal': '#3A352D', 'Hydro': '#4A6C8C', 'Solar': SUN, 'Wind': '#4A8C98'}, ylabel='terawatt-hours a year', unit=' TWh')

# Kenya generation by source (OWID; geothermal is in other renewables)
ke = en[(en.country == 'Kenya') & (en.year >= 2000) & (en.year <= 2025)].copy()
ksrc = {'other_renewable_electricity': 'Geothermal and other', 'hydro_electricity': 'Hydro', 'wind_electricity': 'Wind',
        'solar_electricity': 'Solar', 'oil_electricity': 'Oil'}
kk = ke[['year'] + list(ksrc)].rename(columns=ksrc)
kk = kk[kk.year.isin([2000, 2005, 2010, 2015, 2020, 2025])]; kk['year'] = kk.year.astype(str)
rc.columns(kk, 'year', list(ksrc.values()), F('fig-kenya-mix'), names=list(ksrc.values()), stacked=True, label_bars=False,
           colours=[FOR, '#4A6C8C', '#4A8C98', SUN, '#8A877F'], ylabel='terawatt-hours a year')

# wind+solar share by world region 2010-2025 (OWID; latest year per region)
regs = {'Africa': FOR, 'Asia': '#3E5BA9', 'Europe': '#8A877F', 'North America': '#6B3F87', 'South America': '#4A8C98', 'World': INK}
r = en[en.country.isin(regs) & (en.year >= 2010) & (en.year <= 2025)][['country', 'year', 'wind_share_elec', 'solar_share_elec']].copy()
r['sw'] = r.wind_share_elec.fillna(0) + r.solar_share_elec.fillna(0)
rc.lines(r, 'year', 'sw', 'country', F('fig-windsolar-regions'), highlight=tuple(regs), colours=regs,
         ylabel='% of electricity from wind and solar', unit='%', fmt='{:.1f}')

# electricity per person vs access, Africa (bar) -- use generation per person latest for Africa + comparators
print('series done', flush=True)

# ============================ Lab compilation and Working Paper 04 values (UNVERIFIED) ============================
mg = pd.DataFrame({'country': ['Nigeria', 'Ethiopia', 'DR Congo', 'Madagascar', 'Sierra Leone', 'Mozambique', 'Kenya', 'Senegal', 'Niger', 'Mali'],
                   'iso3': ['NGA', 'ETH', 'COD', 'MDG', 'SLE', 'MOZ', 'KEN', 'SEN', 'NER', 'MLI'],
                   'k': [3400, 1700, 1300, 820, 680, 610, 540, 460, 370, 320]})
rc.hbar(mg, 'k', F('fig-minigrid-connections'), single=FOR, highlight=('NGA', 'KEN'), fmt='{:,.0f}', unit='k', height_per=0.3)
ne_lab = {rm.feat_iso(f['properties']): (f['properties']['LABEL_X'], f['properties']['LABEL_Y'])
          for f in rm.ne()['features'] if f['properties']['ADM0_A3'] != 'SOL'}
st = {'ZAF': 513, 'EGY': 300, 'MAR': 220, 'NAM': 110, 'SEN': 85, 'KEN': 65, 'NGA': 48, 'MOZ': 42, 'GHA': 36, 'CIV': 24}
rm.africa_circles_map(st, F('fig-map-storage'), {i: ne_lab[i] for i in st}, 'BATTERY STORAGE COMMISSIONED, MEGAWATTS, 2026',
                      [25, 100, 500], lambda v: f'{v:g} MW', 1, None, circle_colour=FOR,
                      labels={'ZAF': (34, -33, 'left'), 'EGY': (34, 30, 'left'), 'MAR': (-8, 33, 'right'), 'NAM': (12, -22, 'right'),
                              'KEN': (46, 0, 'left'), 'SEN': (-17, 18, 'right')},
                      names={'ZAF': 'South Africa', 'EGY': 'Egypt', 'MAR': 'Morocco', 'NAM': 'Namibia', 'KEN': 'Kenya', 'SEN': 'Senegal'})
rc.donut([('Hydro', 32.4), ('Solar PV', 25.5), ('Wind', 8.1), ('Concentrated solar', 0.7)], F('fig-africa-re-capacity'),
         centre='66.7', centre_sub='GW, END-2025', colours=['#4A6C8C', SUN, '#4A8C98', '#8C6517'])
# tariffs and unit economics (compilation)
tf = pd.DataFrame({'type': ['Mini-grid tariff', 'Utility tariff'], 'lo': [0.70, 0.12], 'hi': [1.10, 0.20]}); tf['iso3'] = tf['type']
rc.dumbbell(tf, 'lo', 'hi', F('fig-tariffs'), label='type', a_name='low end', b_name='high end', a_col=GREY, b_col=FOR,
            fmt='${:.2f}', xlabel='US dollars per kilowatt-hour')
ue = pd.DataFrame({'item': ['Operating cost', 'Tariff revenue'], 'lo': [180, 420], 'hi': [340, 810]}); ue['iso3'] = ue['item']
rc.dumbbell(ue, 'lo', 'hi', F('fig-minigrid-economics'), label='item', a_name='low end', b_name='high end', a_col=GREY, b_col=FOR,
            fmt='${:.0f}', xlabel='US dollars per connection per year')
# Mission 300 pace (compilation)
m3 = pd.DataFrame({'y': ['Needed a year\nto 2030', '2025\ndelivered', '2026\n(tracking)'], 'v': [55, 7.1, 10]})
rc.columns(m3, 'y', ['v'], F('fig-mission300'), colours=[FOR], unit='m', fmt='{:g}', ylabel='million new connections a year')
# finance gap (compilation)
fg = pd.DataFrame({'y': ['Mini-grid finance,\n2026', 'Implied need,\nMission 300'], 'lo': [1.6, 8], 'hi': [1.6, 10]})
rc.columns(fg, 'y', ['lo', 'hi'], F('fig-minigrid-finance'), names=['Low end', 'High end'], colours=[FOR_T, FOR], unit='bn',
           fmt='${:g}', ylabel='US$ billion a year')
# water delivery cost per cubic metre (Working Paper 04)
wc = pd.DataFrame({'mode': ['Utility home connection', 'Water mini-grid (piped kiosk)', 'Kiosk (jerrycan)'],
                   'lo': [0.3, 1.5, 2.5], 'hi': [0.8, 3.0, 8.0]}); wc['iso3'] = wc['mode']
rc.dumbbell(wc, 'lo', 'hi', F('fig-water-cost'), label='mode', a_name='low end', b_name='high end', a_col=GREY, b_col='#4A6C8C',
            fmt='${:.1f}', xlabel='US dollars per cubic metre paid by the household')
# non-revenue water by city (Working Paper 04)
nrw = pd.DataFrame({'city': ['Dar es Salaam', 'Lusaka', 'Kampala', 'African average (68 utilities)', 'Kigali', 'Cape Town'],
                    'v': [51, 47, 47, 41, 29, 22]}); nrw['iso3'] = nrw['city']
rc.hbar(nrw, 'v', F('fig-nrw'), label='city', single='#4A6C8C', highlight=('African average (68 utilities)',), unit='%', height_per=0.32,
        ref=(25, 'TARGET'))
# vendors buying daily, by city (compilation)
vd = pd.DataFrame({'city': ['Lagos', 'Nairobi', 'Dar es Salaam'], 'v': [2.1, 1.8, 1.4]}); vd['iso3'] = vd['city']
rc.hbar(vd, 'v', F('fig-vendor-cities'), label='city', single='#4A6C8C', unit='m', fmt='{:.1f}', height_per=0.4)
# MiMaji findings (Working Paper 04)
md = pd.DataFrame({'d': ['400 metres from the kiosk', '90 metres from the kiosk'], 'v': [2.1, 3.4]}); md['iso3'] = md['d']
rc.hbar(md, 'v', F('fig-mimaji-distance'), label='d', single='#4A6C8C', fmt='{:.1f}', unit=' trips a day', height_per=0.42, sort=False,
        highlight=('90 metres from the kiosk',))
vf = pd.DataFrame({'f': ['Posting cut the premium\ncharged to strangers', '... and cut the discount\nto regular buyers',
                         'Resisted at first,\nnow accept it'], 'v': [19, 14, 9]}); vf['iso3'] = vf['f']
rc.hbar(vf, 'v', F('fig-mimaji-vendors'), label='f', single='#4A6C8C', fmt='{:.0f}', unit=' of 23', height_per=0.42, sort=False)
# global renewable additions (Working Paper 04)
rc.columns(pd.DataFrame({'y': ['2024', '2025', '2026', '2027\n(expected)'], 'v': [440, 510, 560, 620]}), 'y', ['v'],
           F('fig-global-additions'), colours=[FOR], unit=' GW', ylabel='gigawatts of renewable capacity added')
print('compilation charts done', flush=True)

# ============================ charts reused from RITA ============================
RITA = os.environ.get('RITA', '/home/user/RITA')
reuse = {'sun-wind-and-hydrogen-africas-green-energy-industries': ['fig-01-africa-solar-wind-generation', 'fig-02-wind-solar-share',
         'fig-03-wind-solar-share-change', 'fig-04-wind-solar-concentration', 'fig-05-electricity-access', 'fig-06-electricity-per-person',
         'fig-08-lending-rates', 'fig-11-fuel-imports', 'fig-map-wind-solar-share'],
         'productive-scars-electricity-crises-south-african-manufacturing': ['fig-01-firms-outages', 'fig-02-outages-change', 'fig-04-generators',
         'fig-05-sa-generation-mix', 'fig-06-sa-mix-donuts', 'fig-07-generation-index', 'fig-08-consumption-change', 'fig-09-td-losses',
         'fig-12-vulnerability', 'fig-13-magnitudes', 'fig-map-firms-outages']}
pre = {'sun-wind-and-hydrogen-africas-green-energy-industries': 'rita-wp03-', 'productive-scars-electricity-crises-south-african-manufacturing': 'rita-s01-'}
for d, figs in reuse.items():
    for f in figs:
        for ext in ('.pdf', '.png', '.csv'):
            srcf = os.path.join(RITA, 'papers', d, 'figs', f + ext)
            if os.path.exists(srcf): shutil.copy(srcf, F(pre[d] + f + ext))
print('rita charts copied', flush=True)

import fig_growth; fig_growth.growth(F('fig-elec-growth'))

# charts and maps added for global balance (Asia, Latin America and the Caribbean, Europe, North America)
import fig_balance
