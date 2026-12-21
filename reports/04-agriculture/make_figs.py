"""Charts and maps for Transitions Lab 2026 Report No. 04, Agriculture and Ecosystems Transitions.
Uses the shared RITA-style chart modules (../shared/ritachart.py, ritamap.py, worldmap.py).
Data: World Bank WDI (api.worldbank.org) and Our World in Data (github.com/owid) for every chart not marked UNVERIFIED.
Values marked UNVERIFIED come from the Lab's research compilation (17 Dec 2026) or from Working Paper No. 03 and still
need a primary source; see VERIFY.md. Run: python3 make_figs.py"""
import os, sys, socket, shutil
import pandas as pd
socket.setdefaulttimeout(60)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, worldmap as wm
F = lambda n: os.path.join(HERE, 'figs', n)
SUN, SUN_T, GREY, INK = '#C99531', '#E8D3A6', '#B9B6AE', '#111110'
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
GREENS = ['#E6EEE9', '#BCD3C5', '#86B09A', '#4E8A6C', '#1D6B55']
BLUES = ['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
HL = ('KEN', 'IDN', 'NLD')
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
AGG = {'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific',
       'LCN': 'Latin America', 'NAC': 'North America', 'ECS': 'Europe & Central Asia', 'MEA': 'Middle East & N. Africa'}
AGG_COL = {'World': INK, 'Sub-Saharan Africa': SUN, 'South Asia': '#B4552F', 'East Asia & Pacific': '#3E5BA9',
           'Latin America': '#4A8C98', 'North America': '#6B3F87', 'Europe & Central Asia': '#8A877F', 'Middle East & N. Africa': '#7FA33B'}

def latest(ind):
    d = rc.wb(ind, ALL, mrnev=1); return dict(zip(d.iso3, d.value)), d
def series(ind, start, end, codes=AGG):
    d = rc.wb(ind, list(codes), start=start, end=end); d['name'] = d.iso3.map(codes); return d

# ============================ world maps, two per page ============================
emp, _ = latest('SL.AGR.EMPL.ZS'); va, _ = latest('NV.AGR.TOTL.ZS')
wm.world_pair(dict(values=emp, bins=[0, 5, 15, 30, 50, 100], colours=SUNS, title='% OF EMPLOYMENT, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Employment in agriculture, forestry and fishing'),
              dict(values=va, bins=[0, 2.5, 5, 10, 20, 70], colours=GREENS, title='% OF GDP, LATEST YEAR', fmt=lambda b: f'{b:g}',
                   heading='Agriculture, forestry and fishing, value added'), F('fig-world-ag-work'), highlight=HL)

und, _ = latest('SN.ITK.DEFC.ZS'); fi, _ = latest('SN.ITK.MSFI.ZS')
wm.world_pair(dict(values=und, bins=[0, 2.5, 5, 10, 20, 60], colours=CORALS, title='% OF POPULATION, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Prevalence of undernourishment'),
              dict(values=fi, bins=[0, 10, 25, 40, 60, 100], colours=CORALS, title='% OF POPULATION, LATEST YEAR', fmt=lambda b: f'{b:g}',
                   heading='Moderate or severe food insecurity'), F('fig-world-hunger'), highlight=HL)

fert, fertd = latest('AG.CON.FERT.ZS'); yld, yldd = latest('AG.YLD.CREL.KG')
wm.world_pair(dict(values=fert, bins=[0, 25, 75, 150, 300, 5000], colours=BLUES, title='KG PER HECTARE OF ARABLE LAND, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 5000 else '', heading='Fertiliser use'),
              dict(values=yld, bins=[0, 1500, 3000, 4500, 6500, 40000], colours=SUNS, title='KG PER HECTARE, LATEST YEAR',
                   fmt=lambda b: (f'{b/1000:g}k' if b else '0') if b < 40000 else '', heading='Cereal yield'),
              F('fig-world-fert-yield'), highlight=HL)

fa, _ = latest('AG.LND.FRST.ZS')
f00 = rc.wb('AG.LND.FRST.ZS', ALL, start=2000, end=2025)
p = f00.pivot_table(index='iso3', columns='year', values='value')
fchg = (p[2024] - p[2000]).dropna().to_dict() if 2024 in p and 2000 in p else {}
wm.world_pair(dict(values=fa, bins=[0, 10, 25, 40, 60, 100], colours=GREENS, title='% OF LAND AREA, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Forest area'),
              dict(values=fchg, bins=[-30, -5, -1, 1, 5, 30], colours=['#7A3218', '#D58A6A', '#E4E2DC', '#86B09A', '#1D6B55'],
                   title='CHANGE IN FOREST SHARE OF LAND, PERCENTAGE POINTS, 2000 TO 2024', fmt=lambda b: f'{b:+g}' if b else '0',
                   heading='Forest gained and lost since 2000'), F('fig-world-forest'), highlight=HL)

mpa, _ = latest('ER.MRN.PTMR.ZS'); tpa, _ = latest('ER.LND.PTLD.ZS')
wm.world_pair(dict(values=tpa, bins=[0, 5, 10, 17, 30, 100], colours=GREENS, title='% OF LAND AREA, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Terrestrial protected areas'),
              dict(values=mpa, bins=[0, 1, 5, 10, 30, 100], colours=BLUES, title='% OF TERRITORIAL WATERS, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Marine protected areas'), F('fig-world-protected'), highlight=HL)

own, _ = latest('FX.OWN.TOTL.ZS'); net, _ = latest('IT.NET.USER.ZS')
wm.world_pair(dict(values=net, bins=[0, 25, 50, 75, 90, 100], colours=BLUES, title='% OF POPULATION, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Internet users'),
              dict(values=own, bins=[0, 25, 50, 75, 90, 100], colours=GREENS, title='% OF ADULTS (15+), LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Account ownership, including mobile money'), F('fig-world-digital'), highlight=HL)

co2 = rc.owid_co2()
c24 = co2[(co2.year == 2024) & co2.iso_code.notna() & ~co2.iso_code.astype(str).str.startswith('OWID')]
c25 = co2[(co2.year == 2025) & co2.iso_code.notna() & ~co2.iso_code.astype(str).str.startswith('OWID')]
luc = dict(zip(c25.iso_code, c25.land_use_change_co2_per_capita))
meth = dict(zip(c24.iso_code, c24.methane_per_capita))
wm.world_pair(dict(values=luc, bins=[-5, 0, 0.5, 1, 3, 100], colours=['#86B09A', '#E4E2DC', '#E8B9A2', '#D58A6A', '#7A3218'],
                   title='TONNES OF CO2 PER PERSON, 2025', fmt=lambda b: f'{b:g}' if b < 100 else '', heading='CO2 from land-use change'),
              dict(values=meth, bins=[0, 0.5, 1, 2, 4, 100], colours=SUNS, title='TONNES OF CO2-EQUIVALENT PER PERSON, 2024',
                   fmt=lambda b: f'{b:g}' if b < 100 else '', heading='Methane emissions, all sources'),
              F('fig-world-land-methane'), highlight=HL)
print('world maps done', flush=True)

# ============================ Africa maps ============================
def afr(values, out, bins, colours, title, fmt, focus=('KEN', 'NGA', 'ETH'), labels=None):
    rm.africa_map({k: v for k, v in values.items() if k in rc.AFRICA}, F(out), bins=bins, colours=colours, legend_title=title,
                  value_fmt=fmt, note_missing='NO DATA', focus=focus, labels=labels or {})
LBL = {'KEN': (48, -2), 'NGA': (-8, 6), 'ETH': (52, 12)}
afr(emp, 'fig-map-ag-employment', [0, 15, 30, 45, 60, 100], SUNS, 'EMPLOYMENT IN AGRICULTURE, % OF ALL JOBS, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(yld, 'fig-map-cereal-yield', [0, 1000, 1500, 2000, 3000, 9000], SUNS, 'CEREAL YIELD, KG PER HECTARE, LATEST YEAR',
    lambda v: f'{v:,.0f} kg', labels=LBL)
afr(fert, 'fig-map-fertiliser', [0, 10, 25, 50, 100, 1000], BLUES, 'FERTILISER USE, KG PER HECTARE OF ARABLE LAND, LATEST YEAR',
    lambda v: f'{v:.0f} kg', labels=LBL)
irr, _ = latest('AG.LND.IRIG.AG.ZS')
afr(irr, 'fig-map-irrigation', [0, 0.5, 2, 5, 15, 100], BLUES, 'IRRIGATED SHARE OF AGRICULTURAL LAND, %, LATEST YEAR',
    lambda v: f'{v:.1f}%', labels=LBL)
mob, _ = latest('IT.CEL.SETS.P2')
afr(mob, 'fig-map-mobile', [0, 50, 80, 100, 120, 250], GREENS, 'MOBILE SUBSCRIPTIONS PER 100 PEOPLE, LATEST YEAR',
    lambda v: f'{v:.0f}', labels=LBL)
fim, _ = latest('TM.VAL.FOOD.ZS.UN')
afr(fim, 'fig-map-food-imports', [0, 10, 15, 20, 30, 100], CORALS, 'FOOD, % OF MERCHANDISE IMPORTS, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
print('africa maps done', flush=True)

# ============================ time series and rankings ============================
y = series('AG.YLD.CREL.KG', 1961, 2024); y['t'] = y['value'] / 1000
rc.lines(y, 'year', 't', 'name', F('fig-yield-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific', 'World', 'North America'),
         colours=AGG_COL, ylabel='tonnes per hectare', fmt='{:.1f}', unit=' t')
fs = series('AG.CON.FERT.ZS', 2002, 2024)
rc.lines(fs, 'year', 'value', 'name', F('fig-fert-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific', 'World', 'Latin America'),
         colours=AGG_COL, ylabel='kg per hectare of arable land')
un = series('SN.ITK.DEFC.ZS', 2001, 2024)
rc.lines(un, 'year', 'value', 'name', F('fig-hunger-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'Latin America'),
         colours=AGG_COL, ylabel='% of population undernourished', fmt='{:.1f}', unit='%')

# fertiliser vs yield scatter (latest)
s = fertd[['iso3', 'country', 'value']].rename(columns={'value': 'fert'}).merge(
    yldd[['iso3', 'value']].rename(columns={'value': 'yield'}), on='iso3')
s = s[(s.fert > 0.5) & (s.fert < 2000)]; s['yield_t'] = s['yield'] / 1000
rc.scatter(s, 'fert', 'yield_t', F('fig-fert-vs-yield'), highlight=('KEN', 'ETH', 'NGA', 'IND', 'CHN', 'IDN', 'NLD', 'BRA', 'ZAF', 'RWA'),
           xlabel='fertiliser use, kg per hectare of arable land (log scale)', ylabel='cereal yield, tonnes per hectare', logx=True, fit=True)

# arable land per person, Africa + comparators
ar = rc.wb('AG.LND.ARBL.HA.PC', rc.AFRICA + ['IND', 'CHN', 'IDN', 'NLD', 'WLD'], mrnev=1)
big = ['NGA', 'ETH', 'EGY', 'COD', 'TZA', 'KEN', 'UGA', 'SDN', 'ZAF', 'GHA', 'MOZ', 'MDG', 'CIV', 'CMR', 'NER', 'MLI', 'RWA', 'MWI', 'ZMB', 'SEN']
ar = ar[ar.iso3.isin(big + ['IND', 'CHN', 'IDN', 'NLD', 'WLD'])]
ar['country'] = ar['country'].replace({'World': 'World average'})
rc.hbar(ar, 'value', F('fig-arable-pc'), highlight=('KEN', 'RWA', 'WLD', 'NGA'), fmt='{:.2f}', unit=' ha', height_per=0.2)

# agricultural share of jobs vs of GDP: Africa's largest economies
j = pd.DataFrame({'iso3': list(emp)}).assign(emp=lambda d: d.iso3.map(emp), va=lambda d: d.iso3.map(va))
j = j[j.iso3.isin(big[:16] + ['IND', 'IDN', 'CHN'])].dropna()
names = rc.wb('SL.AGR.EMPL.ZS', ALL, mrnev=1)[['iso3', 'country']]
j = j.merge(names, on='iso3')
rc.dumbbell(j, 'va', 'emp', F('fig-jobs-vs-gdp'), a_name='share of GDP', b_name='share of jobs', a_col=GREY, b_col=SUN,
            unit='%', highlight=('KEN', 'IDN', 'ETH'), xlabel='per cent')

# land-use-change CO2 by OWID region, 1990-2025
regs = ['Africa', 'Asia', 'South America', 'North America', 'Europe', 'Oceania']
lu = co2[co2.country.isin(regs) & (co2.year >= 1990) & (co2.year <= 2025)][['country', 'year', 'land_use_change_co2']].copy()
lu['gt'] = lu['land_use_change_co2'] / 1000
rc.lines(lu, 'year', 'gt', 'country', F('fig-luc-regions'), highlight=('Africa', 'South America', 'Asia'),
         colours={'Africa': SUN, 'South America': '#4A8C98', 'Asia': '#3E5BA9', 'Europe': '#8A877F', 'North America': '#6B3F87', 'Oceania': '#7FA33B'},
         ylabel='billion tonnes of CO2 a year', fmt='{:.1f}', unit=' Gt')
print('series done', flush=True)

# ============================ Lab compilation and Working Paper 03 values (UNVERIFIED) ============================
# biochar production 2024 -> 2026 by region (compilation)
rc.columns(pd.DataFrame({'region': ['North America\nand Europe', 'Asia (China,\nIndia)', 'Africa', 'Rest of world'],
                         'y2026': [298, 106, 62, 14]}), 'region', ['y2026'], F('fig-biochar-regions'),
           colours=[SUN], unit=' kt', ylabel='thousand tonnes of biochar, 2026')
# African smallholder-sourced biochar by country (compilation)
bc = {'KEN': 24, 'UGA': 16, 'ETH': 14, 'RWA': 9, 'TZA': 7, 'GHA': 5, 'MWI': 4, 'NGA': 3.5, 'ZMB': 2.5, 'MOZ': 2, 'CMR': 1.5, 'CIV': 1.5}
ne_lab = {rm.feat_iso(f['properties']): (f['properties']['LABEL_X'], f['properties']['LABEL_Y'])
          for f in rm.ne()['features'] if f['properties']['ADM0_A3'] != 'SOL'}
rm.africa_circles_map(bc, F('fig-map-biochar'), {i: ne_lab[i] for i in bc}, 'SMALLHOLDER-SOURCED BIOCHAR, THOUSAND TONNES, 2026',
                      [2, 10, 24], lambda v: f'{v:g} kt', 1, None, circle_colour=SUN,
                      labels={'KEN': (50, 2, 'left'), 'UGA': (24, 6, 'right'), 'ETH': (50, 12, 'left'), 'RWA': (22, -4, 'right'),
                              'TZA': (46, -12, 'left'), 'GHA': (-8, 12, 'right')},
                      names={'KEN': 'Kenya', 'UGA': 'Uganda', 'ETH': 'Ethiopia', 'RWA': 'Rwanda', 'TZA': 'Tanzania', 'GHA': 'Ghana'})
# kiln unit economics, US$ per kg (compilation; midpoints of ranges)
ke = pd.DataFrame({'kiln': ['Individual drum kiln\n(18-24 kg a burn)', 'Collective kiln\n(340-420 kg a burn)'],
                   'cost': [0.25, 0.11], 'credit': [0.17, 0.17]})
rc.columns(ke, 'kiln', ['cost', 'credit'], F('fig-kiln-economics'), names=['Net production cost', 'Carbon-credit revenue'],
           colours=[GREY, SUN], fmt='${:.2f}', ylabel='US dollars per kg of biochar')
# SMS advisory reach by provider (compilation)
sm = pd.DataFrame({'provider': ['Precision Agriculture\nfor Development', 'Digital Green', 'iCow', 'Esoko', 'One Acre Fund (digital)', 'Agrilife'],
                   'reach': [34, 18, 9, 7, 6, 3]}); sm['iso3'] = sm['provider']
rc.hbar(sm, 'reach', F('fig-sms-reach'), label='provider', single=SUN, unit='m', height_per=0.34)
# reach versus uptake (compilation)
rc.columns(pd.DataFrame({'g': ['Continental average,\n2022', 'Continental average,\n2026', 'Rwanda bundled pilot,\nBugesera, 2026'],
                         'v': [14, 18, 42]}), 'g', ['v'], F('fig-uptake'), colours=[SUN], unit='%',
           ylabel='% of advised farmers adopting the input package')
# coastal MRV coverage (compilation)
cm = pd.DataFrame({'country': ['Indonesia', 'Mozambique', 'Mexico', 'Philippines', 'Vietnam', 'Brazil', 'Madagascar', 'Senegal', 'Kenya', 'Thailand'],
                   'iso3': ['IDN', 'MOZ', 'MEX', 'PHL', 'VNM', 'BRA', 'MDG', 'SEN', 'KEN', 'THA'],
                   'ha': [34200, 12800, 9600, 8400, 6800, 5900, 4300, 3400, 2800, 2600]})
rc.hbar(cm, 'ha', F('fig-coastal-mrv'), single='#4A6C8C', highlight=('IDN', 'KEN', 'MOZ'), fmt='{:,.0f}', unit=' ha', height_per=0.3)
# carbon credit price ranges (compilation)
pr = pd.DataFrame({'type': ['Direct air capture', 'Enhanced rock weathering', 'Biochar (CCP-labelled)', 'Afforestation, 100-year',
                            'REDD+ (CCP-labelled)', 'REDD+ (not labelled)', 'Cookstoves'],
                   'lo': [290, 95, 58, 42, 18, 6, 4], 'hi': [520, 145, 82, 68, 28, 14, 11]})
pr['iso3'] = pr['type']
rc.dumbbell(pr, 'lo', 'hi', F('fig-credit-prices'), label='type', a_name='low end', b_name='high end', a_col=GREY, b_col=SUN,
            fmt='${:.0f}', highlight=('Biochar (CCP-labelled)',), xlabel='US dollars per tonne of CO2-equivalent, fourth quarter 2026')
# verification cost per tonne by setting (Working Paper 03; midpoints)
vc = pd.DataFrame({'setting': ['Smallholder, standard protocol', 'Smallholder, association-pooled', 'Remote-sensing primary (Boomitra)',
                               'Industrial farm, US Midwest'], 'cost': [85, 12, 8, 6]}); vc['iso3'] = vc['setting']
rc.hbar(vc, 'cost', F('fig-verification-cost'), label='setting', single=SUN, highlight=('Smallholder, association-pooled',),
        fmt='${:.0f}', height_per=0.4, ref=(90, 'TYPICAL CREDIT PRICE'), xmax=100)
# market retirements (compilation)
rt = pd.DataFrame({'year': ['2024', '2026'], 'high': [182 * 0.22, 168 * 0.44], 'low': [182 * 0.78, 168 * 0.56]})
rc.columns(rt, 'year', ['high', 'low'], F('fig-retirements'), names=['High-integrity', 'Other credits'], colours=[SUN, GREY],
           stacked=True, unit='m', ylabel='million credits retired')
# biochar trajectory to 2028 (compilation)
rc.columns(pd.DataFrame({'year': ['2026', '2027 (expected)', '2028 (expected)'], 'low': [63, 95, 140], 'high': [63, 120, 180]}),
           'year', ['low', 'high'], F('fig-biochar-outlook'), names=['Low end of range', 'High end of range'], colours=[SUN_T, SUN],
           unit=' kt', ylabel='thousand tonnes a year')
print('compilation charts done', flush=True)

# ============================ photos (Lab cases; reef photos courtesy of the Niru Foundation) ============================
IMG = os.path.join(HERE, '..', '..', 'assets', 'img')
for f in ['case-pyropower-kiln-demo', 'case-pyropower-village-meeting', 'case-pyropower-programme', 'case-pyropower-soil',
          'case-pyropower-fieldwork', 'insight-values-niche-biochar', 'case-reef-support-hero', 'case-reef-support-globe',
          'case-reef-support-coral-work', 'case-reef-support-mou', 'case-reef-support-amba', 'case-reef-support-data-layers']:
    if os.path.exists(os.path.join(IMG, f + '.jpg')): shutil.copy(os.path.join(IMG, f + '.jpg'), F('photo-' + f + '.jpg'))
print('done')

# ============================ balance additions: Asia, ASEAN, Latin America, Caribbean, Europe, North America ============================
print('balance additions start', flush=True)
FOC = ('IDN', 'VNM', 'IND', 'BRA', 'HTI', 'USA', 'NLD')
emp_ = emp; 
region_grid = __import__('regionmap').region_grid
import regionmap as gm
gm.region_grid(yld, F('fig-grid-yield-asia'), ['asia', 'asean'], [0, 3000, 4500, 6000, 8000, 40000], SUNS,
               'CEREAL YIELD, KG PER HECTARE, LATEST YEAR', lambda v: f'{v/1000:g}k' if v < 40000 else '', 'NO DATA', titles=['South and East Asia', 'South-East Asia'], focus=('IDN', 'VNM', 'IND', 'CHN'))
gm.region_grid(emp, F('fig-grid-employment-asia'), ['asia', 'asean'], [0, 10, 20, 30, 45, 100], SUNS,
               'EMPLOYMENT IN AGRICULTURE, % OF ALL JOBS, LATEST YEAR', lambda v: f'{v:g}', 'NO DATA', titles=['South and East Asia', 'South-East Asia'], focus=('IDN', 'VNM', 'IND', 'CHN'))
gm.region_grid(fim, F('fig-grid-food-imports-latam'), ['latam', 'caribbean'], [0, 8, 12, 16, 20, 100], CORALS,
               'FOOD, % OF MERCHANDISE IMPORTS, LATEST YEAR', lambda v: f'{v:g}', 'NO DATA', titles=['Latin America', 'Central America and Caribbean'], focus=('BRA', 'HTI', 'CUB', 'JAM'))
gm.region_grid(fchg, F('fig-grid-forest-latam'), ['latam', 'caribbean'], [-30, -5, -1, 1, 5, 30],
               ['#7A3218', '#D58A6A', '#E4E2DC', '#86B09A', '#1D6B55'], 'CHANGE IN FOREST SHARE OF LAND, PERCENTAGE POINTS, 2000 TO 2024',
               lambda v: f'{v:+g}' if v else '0', 'NO DATA', titles=['Latin America', 'Central America and Caribbean'], focus=('BRA', 'PRY', 'BOL', 'HTI'))
gm.region_grid(fert, F('fig-grid-fert-europe-namerica'), ['europe', 'namerica'], [0, 50, 100, 150, 250, 5000], BLUES,
               'KG PER HECTARE OF ARABLE LAND, LATEST YEAR', lambda v: f'{v:g}' if v < 5000 else '', 'NO DATA', titles=['Europe', 'North America'], focus=('NLD', 'USA', 'FRA'))

# graphs
CY = {'VNM': 'Vietnam', 'IDN': 'Indonesia', 'THA': 'Thailand', 'PHL': 'Philippines', 'IND': 'India', 'CHN': 'China'}
cy = rc.wb('AG.YLD.CREL.KG', list(CY), start=1961, end=2024); cy = cy[cy.year >= 1990].copy(); cy['name'] = cy.iso3.map(CY); cy['t'] = cy['value'] / 1000
rc.lines(cy, 'year', 't', 'name', F('fig-yield-asia'), highlight=('Vietnam', 'Indonesia', 'India', 'China'),
         colours={'Vietnam': '#3E5BA9', 'Indonesia': '#B4552F', 'India': '#7FA33B', 'China': INK, 'Thailand': '#8A877F', 'Philippines': '#6B3F87'},
         ylabel='tonnes per hectare', fmt='{:.1f}', unit=' t')

fc = ['CHN', 'IND', 'IDN', 'VNM', 'BGD', 'BRA', 'COL', 'ARG', 'MEX', 'USA', 'NLD', 'FRA', 'DEU', 'KEN', 'NGA', 'ETH', 'EGY', 'BOL', 'CAN']
fb = fertd[fertd.iso3.isin(fc)].copy(); fb['country'] = fb['country'].replace({'World': 'World'})
rc.hbar(fb, 'value', F('fig-fert-countries'), highlight=('IDN', 'BRA', 'ARG', 'USA', 'KEN'), fmt='{:.0f}', unit=' kg', height_per=0.2)

jg = pd.DataFrame({'iso3': ['IDN', 'VNM', 'PHL', 'IND', 'CHN', 'BGD', 'BRA', 'ARG', 'COL', 'MEX', 'GTM', 'HTI', 'USA', 'FRA', 'POL']})
jg['emp'] = jg.iso3.map(emp); jg['va'] = jg.iso3.map(va); jg = jg.merge(names, on='iso3').dropna()
rc.dumbbell(jg, 'va', 'emp', F('fig-jobs-vs-gdp-world'), a_name='share of GDP', b_name='share of jobs', a_col=GREY, b_col=SUN,
            unit='%', highlight=('IDN', 'BRA', 'HTI'), xlabel='per cent')

cc = ['HTI', 'CUB', 'JAM', 'DOM', 'TTO', 'BRB', 'GTM', 'HND', 'SLV', 'NIC', 'PAN', 'CRI', 'BRA', 'ARG', 'MEX', 'COL', 'PER']
fl = fim_d = rc.wb('TM.VAL.FOOD.ZS.UN', ALL, mrnev=1); fl = fl[fl.iso3.isin(cc)].copy()
rc.hbar(fl, 'value', F('fig-food-imports-latam'), highlight=('HTI', 'JAM', 'BRA'), fmt='{:.0f}', unit='%', height_per=0.2)

lc = ['BOL', 'PRY', 'BRA', 'COL', 'PER', 'IDN', 'MYS', 'MMR', 'KHM', 'PHL', 'VNM', 'THA', 'IND', 'CHN', 'USA', 'ARG', 'MEX', 'COD', 'KEN']
lcd = pd.DataFrame({'iso3': lc, 'v': [luc.get(i) for i in lc]}).dropna()
lcd['country'] = lcd.iso3.map(lambda i: rc.wb('AG.YLD.CREL.KG', ALL, mrnev=1).set_index('iso3').country.get(i, i)) if False else lcd.iso3
nm = dict(zip(names.iso3, names.country)); lcd['country'] = lcd.iso3.map(nm)
rc.hbar(lcd, 'v', F('fig-luc-percap'), highlight=('BOL', 'BRA', 'IDN', 'KEN'), fmt='{:.1f}', unit=' t', height_per=0.2)
print(lcd.sort_values('v').to_string()); print('balance done')
