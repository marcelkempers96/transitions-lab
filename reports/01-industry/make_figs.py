"""Charts and maps for Transitions Lab 2026 Report No. 01, Industry Transitions.
Uses the shared RITA-style chart modules (../shared/ritachart.py, ritamap.py, worldmap.py).
Data: World Bank WDI (api.worldbank.org) and Our World in Data (github.com/owid) for every chart not marked UNVERIFIED.
Values marked SOURCED-LAB come from the Lab's published insight notes, which cite their primary sources.
UNVERIFIED values come from the Lab's research compilation (17 Dec 2026), Working Paper No. 02 or Study No. 03 and need a
primary source; see VERIFY.md. Charts copied from RITA papers are taken from the RITA repository (set RITA=path/to/RITA).
Run: python3 make_figs.py"""
import os, sys, socket, shutil
import pandas as pd
socket.setdefaulttimeout(60)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, worldmap as wm
F = lambda n: os.path.join(HERE, 'figs', n)
os.makedirs(os.path.join(HERE, 'figs'), exist_ok=True)
COB, COB_T, GREY, INK = '#1F3A60', '#9FB0C8', '#B9B6AE', '#111110'
COBALTS = ['#E3E8F0', '#B3C0D4', '#7D93B3', '#47628A', '#1F3A60']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
GREYS = ['#E6E4DE', '#CFC9BD', '#A89F8E', '#6E6658', '#3A352D']
FORESTS = ['#E3ECE7', '#B4CDBF', '#7DA591', '#3F7A62', '#1D473A']
HL = ('ZAF', 'COD', 'NLD')
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
AGG = {'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific',
       'LCN': 'Latin America', 'EUU': 'European Union', 'MEA': 'Middle East & N. Africa', 'NAC': 'North America'}
AGG_COL = {'World': INK, 'Sub-Saharan Africa': COB, 'South Asia': '#B4552F', 'East Asia & Pacific': '#C99531',
           'Latin America': '#4A8C98', 'European Union': '#6B3F87', 'Middle East & N. Africa': '#8A877F', 'North America': '#3A352D'}

def latest(ind, codes=None):
    d = rc.wb(ind, codes or ALL, mrnev=1); return dict(zip(d.iso3, d.value)), d
def series(ind, start, end, codes=AGG):
    d = rc.wb(ind, list(codes), start=start, end=end); d['name'] = d.iso3.map(codes); return d
pct = lambda b: (f'{round(b):g}' if abs(b - round(b)) < 0.05 else f'{b:g}')

co = rc.owid_co2()
def owid_latest(col, maxyear=2025):
    d = co[co.iso_code.notna() & (co.iso_code.str.len() == 3) & co[col].notna() & (co.year <= maxyear)]
    d = d.sort_values('year').groupby('iso_code').tail(1)
    return dict(zip(d.iso_code, d[col]))

# ============================ world maps, two per page ============================
mva, mvad = latest('NV.IND.MANF.ZS'); ije, ijed = latest('SL.IND.EMPL.ZS')
wm.world_pair(dict(values=mva, bins=[0, 5, 10, 15, 20, 100], colours=COBALTS, title='% OF GDP, LATEST YEAR', fmt=pct,
                   heading='Manufacturing value added'),
              dict(values=ije, bins=[0, 10, 15, 20, 30, 100], colours=SUNS, title='% OF TOTAL EMPLOYMENT, LATEST YEAR', fmt=pct,
                   heading='Employment in industry (mining, manufacturing, construction, utilities)'), F('fig-world-mva'), highlight=HL)

mht, mhtd = latest('NV.MNF.TECH.ZS.UN'); hte, hted = latest('TX.VAL.TECH.MF.ZS')
wm.world_pair(dict(values=mht, bins=[0, 10, 20, 30, 45, 100], colours=COBALTS, title='% OF MANUFACTURING VALUE ADDED, LATEST YEAR',
                   fmt=pct, heading='Medium and high-tech industry'),
              dict(values=hte, bins=[0, 2, 5, 10, 20, 100], colours=CORALS, title='% OF MANUFACTURED EXPORTS, LATEST YEAR', fmt=pct,
                   heading='High-technology exports'), F('fig-world-tech'), highlight=HL)

cpc = owid_latest('co2_per_capita'); cpg = owid_latest('co2_per_gdp')
wm.world_pair(dict(values=cpc, bins=[0, 1, 3, 6, 10, 100], colours=GREYS, title='TONNES OF CO2 PER PERSON, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 100 else '', heading='Fossil and industrial CO2 per person'),
              dict(values=cpg, bins=[0, 0.1, 0.2, 0.3, 0.5, 10], colours=GREYS, title='KG OF CO2 PER INTERNATIONAL DOLLAR OF GDP, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 10 else '', heading='Carbon intensity of the economy'), F('fig-world-co2'), highlight=HL)

ore, ored = latest('TX.VAL.MMTL.ZS.UN'); rent, rentd = latest('NY.GDP.MINR.RT.ZS')
wm.world_pair(dict(values=ore, bins=[0, 2, 5, 15, 30, 101], colours=CORALS, title='% OF MERCHANDISE EXPORTS, LATEST YEAR', fmt=pct,
                   heading='Ores and metals exports'),
              dict(values=rent, bins=[0, 0.1, 1, 3, 10, 100], colours=SUNS, title='% OF GDP, 2021', fmt=pct,
                   heading='Mineral rents'), F('fig-world-minerals'), highlight=HL)

mfx, mfxd = latest('TX.VAL.MANF.ZS.UN'); lpi, lpid = latest('LP.LPI.OVRL.XQ')
wm.world_pair(dict(values=mfx, bins=[0, 10, 25, 50, 75, 101], colours=COBALTS, title='% OF MERCHANDISE EXPORTS, LATEST YEAR', fmt=pct,
                   heading='Manufactures exports'),
              dict(values=lpi, bins=[1, 2.4, 2.8, 3.2, 3.6, 5], colours=FORESTS, title='SCORE FROM 1 (LOW) TO 5 (HIGH), 2023 EDITION',
                   fmt=lambda b: f'{b:g}', heading='Logistics Performance Index'), F('fig-world-trade'), highlight=HL)

icb, icbd = latest('EN.GHG.CO2.IC.MT.CE.AR5'); ipr, iprd = latest('EN.GHG.CO2.IP.MT.CE.AR5')
wm.world_pair(dict(values=icb, bins=[0, 1, 5, 25, 100, 100000], colours=GREYS, title='MILLION TONNES OF CO2, 2024',
                   fmt=lambda b: f'{b:g}' if b < 100000 else '', heading='CO2 from fuel burned in industry'),
              dict(values=ipr, bins=[0, 0.5, 2, 10, 50, 100000], colours=CORALS, title='MILLION TONNES OF CO2, 2024',
                   fmt=lambda b: f'{b:g}' if b < 100000 else '', heading='CO2 from industrial processes (cement, chemicals, metals)'),
              F('fig-world-industrial-co2'), highlight=HL)

crd, crdd = latest('FS.AST.PRVT.GD.ZS'); lend, lendd = latest('FR.INR.LEND')
wm.world_pair(dict(values=crd, bins=[0, 15, 30, 60, 100, 1000], colours=COBALTS, title='% OF GDP, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Domestic credit to the private sector'),
              dict(values=lend, bins=[0, 5, 8, 12, 18, 100], colours=CORALS, title='% A YEAR, NOMINAL, LATEST YEAR', fmt=pct,
                   heading='Bank lending interest rate'), F('fig-world-finance'), highlight=HL)
print('world maps done', flush=True)

# ============================ Africa maps ============================
def afr(values, out, bins, colours, title, fmt, focus=('ZAF', 'COD', 'MAR', 'GHA'), labels=None):
    rm.africa_map({k: v for k, v in values.items() if k in rc.AFRICA}, F(out), bins=bins, colours=colours, legend_title=title,
                  value_fmt=fmt, note_missing='NO DATA', focus=focus, labels=labels or {})
LBL = {'ZAF': (34, -33), 'COD': (8, -6, 'right'), 'MAR': (-17, 34, 'right'), 'GHA': (-12, 2, 'right')}
afr(mva, 'fig-map-mva', [0, 5, 7.5, 10, 15, 100], COBALTS, 'MANUFACTURING VALUE ADDED, % OF GDP, LATEST YEAR', lambda v: f'{v:.1f}%', labels=LBL)
afr(ije, 'fig-map-industry-jobs', [0, 7.5, 12.5, 17.5, 25, 100], SUNS, 'EMPLOYMENT IN INDUSTRY, % OF TOTAL EMPLOYMENT, LATEST YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(cpc, 'fig-map-co2pc', [0, 0.25, 0.5, 1, 3, 100], GREYS, 'CO2 PER PERSON, TONNES, LATEST YEAR', lambda v: f'{v:.1f} t', labels=LBL)
afr(ore, 'fig-map-ores', [0, 1, 5, 15, 25, 101], CORALS, 'ORES AND METALS, % OF MERCHANDISE EXPORTS, LATEST YEAR', lambda v: f'{v:.0f}%',
    labels={'ZAF': (34, -33), 'COD': (8, -6, 'right'), 'ZMB': (40, -18, 'left'), 'GIN': (-20, 4, 'right')})
mcd, mcdd = latest('NV.IND.MANF.CD', rc.AFRICA)
ne_lab = {rm.feat_iso(f['properties']): (f['properties']['LABEL_X'], f['properties']['LABEL_Y'])
          for f in rm.ne()['features'] if f['properties']['ADM0_A3'] != 'SOL'}
mbn = {k: v / 1e9 for k, v in mcd.items() if v and v > 0 and k in ne_lab}
rm.africa_circles_map(mbn, F('fig-map-mva-circles'), {i: ne_lab[i] for i in mbn}, 'MANUFACTURING VALUE ADDED, US$ BILLION, LATEST YEAR',
                      [5, 20, 50], lambda v: f'${v:.0f}bn', 1, None, circle_colour=COB,
                      labels={'EGY': (36, 31, 'left'), 'NGA': (-4, 4, 'right'), 'ZAF': (33, -34, 'left'), 'DZA': (8, 37, 'left'),
                              'MAR': (-17, 30, 'right'), 'ETH': (46, 11, 'left')},
                      names={'EGY': 'Egypt', 'NGA': 'Nigeria', 'ZAF': 'South Africa', 'DZA': 'Algeria', 'MAR': 'Morocco', 'ETH': 'Ethiopia'})
print('africa maps done', flush=True)

# ============================ series and rankings (WDI, OWID) ============================
m = series('NV.IND.MANF.ZS', 1997, 2025)
rc.lines(m, 'year', 'value', 'name', F('fig-mva-regions'), highlight=('Sub-Saharan Africa', 'East Asia & Pacific', 'World', 'European Union'),
         colours=AGG_COL, ylabel='manufacturing value added, % of GDP', unit='%', fmt='{:.1f}')
j = series('SL.IND.EMPL.ZS', 1991, 2025)
rc.lines(j, 'year', 'value', 'name', F('fig-industry-jobs-regions'), highlight=('Sub-Saharan Africa', 'East Asia & Pacific', 'World', 'European Union', 'South Asia'),
         colours=AGG_COL, ylabel='employment in industry, % of total', unit='%', fmt='{:.1f}')
gpc, gpcd = latest('NY.GDP.PCAP.CD')
s = mvad[['iso3', 'country', 'value']].rename(columns={'value': 'mva'}).merge(gpcd[['iso3', 'value']].rename(columns={'value': 'gdppc'}), on='iso3')
s = s[s.iso3.isin(ALL) & (s.mva > 0)]
rc.scatter(s, 'gdppc', 'mva', F('fig-mva-vs-income'), highlight=('ZAF', 'NGA', 'ETH', 'MAR', 'KEN', 'GHA', 'EGY', 'CHN', 'VNM', 'BGD', 'IND', 'DEU', 'NLD', 'USA', 'COD'),
           xlabel='GDP per person, current US$ (log scale)', ylabel='manufacturing, % of GDP', logx=True)
comp = ['CHN', 'VNM', 'IND', 'IDN', 'MYS', 'THA', 'BGD']
ht = hted[hted.iso3.isin(rc.AFRICA + comp)].copy()
ht = ht[ht.year >= 2018]
rc.hbar(ht, 'value', F('fig-hightech-exports'), highlight=('ZAF', 'MAR', 'TUN', 'EGY', 'KEN', 'NGA', 'GHA') + tuple(comp), unit='%', fmt='{:.1f}')

# CO2 by economy (OWID, Mt)
ec = {'China': '#C99531', 'United States': '#3A352D', 'European Union (27)': '#6B3F87', 'India': '#B4552F', 'Africa': COB}
c = co[co.country.isin(ec) & (co.year >= 1990)][['country', 'year', 'co2']].copy()
rc.lines(c, 'year', 'co2', 'country', F('fig-co2-economies'), highlight=tuple(ec), colours=ec, ylabel='million tonnes of CO2 a year', unit=' Mt', fmt='{:,.0f}')
w = co[(co.country == 'World') & co.cement_co2.notna()].sort_values('year').iloc[-1]
wy = int(w.year)
rc.donut([('Coal', w.coal_co2), ('Oil', w.oil_co2), ('Gas', w.gas_co2), ('Cement', w.cement_co2), ('Flaring', w.flaring_co2),
          ('Other industry', w.other_industry_co2)], F('fig-co2-sources'), centre=f'{w.co2 / 1000:.1f}', centre_sub=f'BN T CO2, {wy}',
         colours=['#3A352D', '#8A877F', '#B9B6AE', COB, '#C99531', '#B4552F'])
cm = co[co.country.isin(ec) & (co.year >= 1990)][['country', 'year', 'cement_co2']].copy()
rc.lines(cm, 'year', 'cement_co2', 'country', F('fig-cement-co2'), highlight=tuple(ec), colours=ec, ylabel='million tonnes of CO2 from cement', unit=' Mt', fmt='{:,.0f}')
ca = co[co.iso_code.isin(rc.AFRICA) & co.cement_co2.notna()].sort_values('year').groupby('iso_code').tail(1)
ca = ca.rename(columns={'iso_code': 'iso3'}); ca['country'] = ca.country.replace({'Democratic Republic of Congo': 'DR Congo'})
ca = ca.sort_values('cement_co2', ascending=False).head(16)
rc.hbar(ca, 'cement_co2', F('fig-cement-africa'), highlight=('EGY', 'DZA', 'NGA', 'MAR', 'ZAF', 'ETH'), unit=' Mt', fmt='{:.1f}', height_per=0.26)

# industrial CO2, Africa vs comparators (WDI, EDGAR-based)
ic = icbd[icbd.iso3.isin(rc.AFRICA)].sort_values('value', ascending=False).head(14)
rc.hbar(ic, 'value', F('fig-industry-co2-africa'), highlight=('ZAF', 'EGY', 'DZA', 'NGA', 'MAR'), unit=' Mt', fmt='{:.1f}', height_per=0.26)

# R&D intensity (WDI)
rd = rc.wb('GB.XPD.RSDV.GD.ZS', ['USA', 'EUU', 'CHN', 'KOR', 'ZAF', 'IND'], start=2000, end=2025)
rd['name'] = rd.iso3.map({'USA': 'United States', 'EUU': 'European Union', 'CHN': 'China', 'KOR': 'Korea', 'ZAF': 'South Africa', 'IND': 'India'})
rc.lines(rd, 'year', 'value', 'name', F('fig-rd-economies'), highlight=('United States', 'European Union', 'China', 'Korea', 'South Africa', 'India'),
         colours={'United States': '#3A352D', 'European Union': '#6B3F87', 'China': '#C99531', 'Korea': '#4A8C98', 'South Africa': COB, 'India': '#B4552F'},
         ylabel='R&D spending, % of GDP', unit='%', fmt='{:.2f}')
print('series done', flush=True)

# ============================ Lab insights (SOURCED-LAB; primary sources cited in the insight notes) ============================
rc.columns(pd.DataFrame({'s': ['Share of world copper\nmined in Africa', 'Share of world copper\nrefined in Africa'], 'v': [17, 9]}), 's', ['v'],
           F('fig-copper-africa'), colours=[COB], unit='%', ylabel='% of world total')
fd = pd.DataFrame({'m': ['Cobalt', 'Lithium', 'Nickel', 'Platinum'], 'v': [71, 47, 41, 34]}); fd['iso3'] = fd['m']
rc.hbar(fd, 'v', F('fig-fdi-control'), label='m', single=COB, unit='%', height_per=0.42)
from fig_recycling import recycling_ceiling; recycling_ceiling(F('fig-recycling-ceiling'))
rc.columns(pd.DataFrame({'m': ['Solar, MW peak', 'Battery, MWh', 'Firm supply, MW'], 'v': [233, 526, 30]}), 'm', ['v'], F('fig-kamoa'),
           colours=[COB], ylabel='size of each component')
pl = pd.DataFrame({'plant': ['BYD Szeged (Hungary)', 'Chery-Ebro Barcelona (Spain)', 'BYD Camaçari (Brazil)', 'BYD Rayong (Thailand)',
                             'BYD Subang (Indonesia)', 'GWM Tula (Russia)', 'Volvo Ridgeville (US, Geely)', 'SAIC Galicia (Spain, 2028)',
                             'GWM Rayong (Thailand)', 'GWM Iracemápolis (Brazil)'],
                   'v': [200, 200, 150, 150, 150, 150, 150, 120, 80, 50]}); pl['iso3'] = pl['plant']
rc.hbar(pl, 'v', F('fig-chinese-plants'), label='plant', single=COB, highlight=tuple(p for p in pl.plant if '2028' not in p),
        fmt='{:,.0f}', unit='k', height_per=0.3)
from fig_china import china_share; china_share(F('fig-chinese-share'))
import fig_china_prov, fig_ev; fig_china_prov.provinces(F('fig-china-provinces')); fig_ev.flows(F('fig-ev-flows'))
import fig_world as fw
fw.mva_big(F('fig-mva-big')); fw.rd_big(F('fig-rd-big')); fw.fdi_asia(F('fig-fdi-asia')); fw.asia_africa_mva(F('fig-asia-africa-mva'))
rc.columns(pd.DataFrame({'m': ['United States', 'Europe'], 'v': [29, 11]}), 'm', ['v'], F('fig-climate-funds'), colours=[COB],
           ylabel='climate funds above US$500m, 2020-25')
rc.columns(pd.DataFrame({'m': ['Designated strategic\nprojects', 'Warned they may not\nreach investment decision'], 'v': [60, 23]}), 'm', ['v'],
           F('fig-crma-warned'), colours=[COB], ylabel='number of projects')
print('lab charts done', flush=True)

# ============================ compilation, WP02 and Study 03 values (UNVERIFIED) ============================
h2 = pd.DataFrame({'p': ['Stegra, Boden (SE)', 'SSAB HYBRIT, Luleå (SE)', 'ThyssenKrupp, Duisburg (DE)', 'ArcelorMittal, Dunkirk (FR)',
                         'Salzgitter SALCOS (DE)'], 'v': [5.0, 3.0, 2.5, 2.1, 1.3]}); h2['iso3'] = h2['p']
rc.hbar(h2, 'v', F('fig-h2dri'), label='p', single=COB, unit=' Mt', fmt='{:.1f}', height_per=0.4)
cc = pd.DataFrame({'p': ['Mannersdorf (Holcim, AT)', 'Lixhe (Heidelberg, BE)', 'Rohrdorf (DE)', 'Brevik (Heidelberg, NO)'],
                   'v': [1500, 800, 700, 400]}); cc['iso3'] = cc['p']
rc.hbar(cc, 'v', F('fig-cement-ccs'), label='p', single='#8A877F', unit=' kt', fmt='{:,.0f}', height_per=0.42)
cr = pd.DataFrame({'p': ['Lithium refining', 'Cobalt refining', 'Graphite processing', 'Rare-earth separation', 'Rare-earth magnets'],
                   'v': [72, 68, 84, 89, 90]}); cr['iso3'] = cr['p']
rc.hbar(cr, 'v', F('fig-china-processing'), label='p', single='#C99531', unit='%', height_per=0.4, xmax=100)
ct = pd.DataFrame({'m': ['Lithium extracted', 'Cobalt extracted', 'Nickel extracted', 'Processed in the EU', 'Recycled in the EU'],
                   'now': [2.1, 3.4, 5.8, 22.1, 11.4], 'tgt': [10, 10, 10, 40, 25]}); ct['iso3'] = ct['m']
rc.dumbbell(ct, 'now', 'tgt', F('fig-crma-targets'), label='m', a_name='2026', b_name='2030 target', a_col='#B4552F', b_col=COB, unit='%',
            fmt='{:.0f}', xlabel='% of annual EU demand', sort_by='tgt')
ch = pd.DataFrame({'p': ['Netherlands', 'Germany', 'France', 'Belgium', 'Spain', 'Italy'], 'v': [180, 95, 60, 55, 25, 15]})
ch['iso3'] = ch['p']
rc.hbar(ch, 'v', F('fig-chem-recycling'), label='p', single=COB, highlight=('Netherlands',), unit=' kt', height_per=0.38)
we = pd.DataFrame({'p': ['Croatia', 'Austria', 'Finland', 'Sweden', 'Netherlands', 'Czechia', 'Germany', 'France', 'Poland', 'Italy', 'Spain',
                         'Bulgaria', 'Portugal', 'Greece'], 'v': [73, 62, 58, 56, 55, 53, 51, 50, 47, 46, 44, 42, 39, 36]}); we['iso3'] = we['p']
rc.hbar(we, 'v', F('fig-weee'), label='p', single='#4A8C98', highlight=('Netherlands', 'Germany'), unit='%', height_per=0.27, ref=(65, 'TARGET 65%'), xmax=80)
rc.columns(pd.DataFrame({'y': ['2023', '2026\n(preliminary)', '2030\ntarget'], 'v': [11.8, 12.3, 23.4]}), 'y', ['v'], F('fig-cmu'),
           colours=['#4A8C98'], unit='%', fmt='{:.1f}', ylabel='circular material use rate, EU')
mw = pd.DataFrame({'p': ['Spain', 'Poland', 'Portugal', 'Sweden', 'Finland'], 'v': [1862, 1104, 712, 583, 357]}); mw['iso3'] = mw['p']
rc.hbar(mw, 'v', F('fig-minewaste-sites'), label='p', single='#8A877F', fmt='{:,.0f}', height_per=0.42)
rc.donut([('Leave and monitor', 61), ('Rehabilitate', 23), ('Reprocess and rehabilitate', 16)], F('fig-minewaste-pathways'),
         centre='4,618', centre_sub='SITES, FIVE COUNTRIES', colours=['#B9B6AE', '#8A877F', COB])
print('compilation charts done', flush=True)

# ============================ charts reused from RITA ============================
RITA = os.environ.get('RITA', '/home/user/RITA')
reuse = {'from-geology-to-value-chains-africas-transition-minerals': ['fig-ores-vs-manufactures', 'fig-cobalt', 'fig-power-use',
         'fig-exports-ssa', 'fig-indonesia-exports', 'fig-demand', 'fig-map-transport'],
         'the-learning-economy-africas-green-industrialisation': ['mva-2000-latest', 'mht-share', 'firm-training', 'unemployment-education',
         'rd-expenditure', 'manufactures-trade'],
         'who-builds-africas-green-industry-private-sector-and-finance': ['fig-03-lending-rate', 'fig-04-credit-constrained',
         'fig-09-credit-manufacturing', 'fig-08-energy-management', 'fig-map-gov-effectiveness'],
         'productive-scars-electricity-crises-south-african-manufacturing': ['fig-10-sa-manufacturing', 'fig-14-coefficients']}
pre = {'from-geology-to-value-chains-africas-transition-minerals': 'rita-wp02-', 'the-learning-economy-africas-green-industrialisation': 'rita-wp01-',
       'who-builds-africas-green-industry-private-sector-and-finance': 'rita-wp04-',
       'productive-scars-electricity-crises-south-african-manufacturing': 'rita-s01-'}
for d, figs in reuse.items():
    for f in figs:
        for ext in ('.pdf', '.png', '.csv'):
            srcf = os.path.join(RITA, 'papers', d, 'figs', f + ext)
            if os.path.exists(srcf): shutil.copy(srcf, F(pre[d] + f + ext))
            elif ext == '.pdf': print('MISSING', srcf)
print('rita charts copied', flush=True)

# ============================ global-balance additions (ASEAN, Asia, Latin America, Caribbean, Europe, North America) ============================
import fig_balance; fig_balance.build(F)
print("balance charts done", flush=True)
