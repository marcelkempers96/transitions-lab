"""Charts and maps for Transitions Lab 2026 Report No. 05, AI and Digital Transitions.
Uses the shared RITA-style chart modules (../shared/ritachart.py, ritamap.py, worldmap.py).
Data: World Bank WDI (api.worldbank.org) and Our World in Data (github.com/owid) for every chart not marked UNVERIFIED.
UNVERIFIED values come from the Lab's research compilation (17 Dec 2026) or from Working Paper No. 05 and need a primary
source; see VERIFY.md. Values taken from published Lab insight notes (which cite JRC, IEA, company and press sources) are
marked as such. Charts copied from RITA Study 03 (Connected but informal) come from the RITA repository (set RITA=path).
Writes figs/numbers.txt with the values quoted in the text. Run: python3 make_figs.py"""
import os, sys, socket, shutil
import pandas as pd
socket.setdefaulttimeout(60)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, worldmap as wm
F = lambda n: os.path.join(HERE, 'figs', n)
os.makedirs(os.path.join(HERE, 'figs'), exist_ok=True)
NUM = open(F('numbers.txt'), 'w')
def note(*a):
    print(*a, file=NUM, flush=True); print(*a, flush=True)

PLUM, PLUM_T, GREY, INK = '#4A1F58', '#C9B3D1', '#B9B6AE', '#111110'
SUN, CORAL, TEAL, BLUE = '#C99531', '#B4552F', '#4A8C98', '#3E5BA9'
PLUMS = ['#F1E9F3', '#D7C2DE', '#AC86B9', '#74488A', '#4A1F58']
BLUES = ['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
TEALS = ['#E2EFF1', '#B5D3D8', '#7FB0B9', '#4A8C98', '#25606B']
GREYS = ['#E6E4DE', '#CFC9BD', '#A89F8E', '#6E6658', '#3A352D']
HL = ('KEN', 'NGA', 'NLD')
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
AGG = {'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific',
       'LCN': 'Latin America', 'NAC': 'North America', 'ECS': 'Europe & Central Asia', 'MEA': 'Middle East & N. Africa'}
AGG_COL = {'World': INK, 'Sub-Saharan Africa': PLUM, 'South Asia': CORAL, 'East Asia & Pacific': BLUE,
           'Latin America': TEAL, 'North America': '#8A877F', 'Europe & Central Asia': '#8A877F', 'Middle East & N. Africa': SUN}
INC = {'HIC': 'High income', 'UMC': 'Upper middle income', 'LMC': 'Lower middle income', 'LIC': 'Low income'}
INC_COL = {'High income': INK, 'Upper middle income': BLUE, 'Lower middle income': SUN, 'Low income': PLUM}

def latest(ind, extra=()):
    d = rc.wb(ind, ALL + list(extra), mrnev=1); return dict(zip(d.iso3, d.value)), d
def series(ind, start, end, codes=AGG):
    d = rc.wb(ind, list(codes), start=start, end=end); d['name'] = d.iso3.map(codes); return d
import json
IDS = {'XD': 'HIC', 'XT': 'UMC', 'XN': 'LMC', 'XM': 'LIC'}
def wb_groups(ind, codes=INC, start=None, end=None, mrnev=None):
    """Income-group aggregates have no ISO3 code in the API, so rc.wb drops them; read the same all-economies
    download (cached by rc.wb) and keep rows by the API's own country id."""
    q = 'format=json&per_page=20000'
    if mrnev: q += f'&mrnev={mrnev}'
    if start: q += f'&date={start}:{end or start}'
    js = json.loads(rc._get(f'https://api.worldbank.org/v2/country/all/indicator/{ind}?{q}', f'wb_{ind}_{q.replace("&", "_").replace("=", "-")}.json'))
    rows = [{'iso3': r['country']['id'], 'country': r['country']['value'], 'year': int(r['date']), 'value': r['value']}
            for r in (js[1] or []) if r['value'] is not None and IDS.get(r['country']['id']) in codes]
    d = pd.DataFrame(rows); d['iso3'] = d.iso3.map(IDS); d['name'] = d.iso3.map(codes); return d
pct = lambda b: (f'{round(b):g}' if abs(b - round(b)) < 0.05 else f'{b:g}')
def show(d, codes, label='value'):
    s = d[d.iso3.isin(codes)][['iso3', 'year', 'value']]
    return '; '.join(f'{r.iso3} {r.value:.1f} ({r.year})' for r in s.itertuples())
AGGS = list(AGG) + list(INC)

# ============================ world maps, two per page ============================
net, netd = latest('IT.NET.USER.ZS', AGGS); cel, celd = latest('IT.CEL.SETS.P2', AGGS)
note('internet income latest:', wb_groups('IT.NET.USER.ZS', mrnev=1)[['iso3','year','value']].values.tolist())
note('internet latest:', show(netd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'CHN', 'USA', 'ZAF', 'ETH', 'GHA', 'EGY', 'MAR']))
note('mobile subs latest:', show(celd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'ETH', 'ZAF']))
nn = {k: v for k, v in net.items() if k in ALL}
note('internet: countries', len(nn), 'below 25%:', sum(v < 25 for v in nn.values()), 'above 90%:', sum(v >= 90 for v in nn.values()))
wm.world_pair(dict(values=net, bins=[0, 25, 50, 75, 90, 100.01], colours=PLUMS, title='% OF POPULATION, LATEST YEAR', fmt=pct,
                   heading='Individuals using the internet'),
              dict(values=cel, bins=[0, 50, 80, 100, 125, 400], colours=BLUES, title='SUBSCRIPTIONS PER 100 PEOPLE, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 400 else '', heading='Mobile cellular subscriptions'), F('fig-world-internet'), highlight=HL)

bb, bbd = latest('IT.NET.BBND.P2', AGGS); sec, secd = latest('IT.NET.SECR.P6', AGGS)
note('fixed broadband latest:', show(bbd, AGGS + ['KEN', 'NGA', 'NLD', 'ZAF', 'EGY', 'MAR', 'IND', 'CHN']))
note('secure servers latest:', show(secd, AGGS + ['KEN', 'NGA', 'NLD', 'ZAF', 'IRL', 'USA', 'IND', 'CHN', 'MUS', 'SYC']))
wm.world_pair(dict(values=bb, bins=[0, 1, 5, 15, 30, 100], colours=TEALS, title='SUBSCRIPTIONS PER 100 PEOPLE, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 100 else '', heading='Fixed broadband subscriptions'),
              dict(values=sec, bins=[0, 100, 1000, 10000, 50000, 10**7], colours=PLUMS, title='PER MILLION PEOPLE, 2024',
                   fmt=lambda b: f'{b:,.0f}' if b < 10**7 else '', heading='Secure internet servers'), F('fig-world-broadband'), highlight=HL)

fe, fed = latest('IT.NET.USER.FE.ZS', AGGS); ma, mad = latest('IT.NET.USER.MA.ZS', AGGS)
gd = fed[['iso3', 'country', 'year', 'value']].rename(columns={'value': 'female'}).merge(
    mad[['iso3', 'year', 'value']].rename(columns={'value': 'male', 'year': 'myear'}), on='iso3')
gd = gd[gd.year == gd.myear].copy(); gd['gap'] = gd.male - gd.female
gap = dict(zip(gd.iso3, gd.gap))
note('gender latest:', '; '.join(f'{r.iso3} F{r.female:.1f} M{r.male:.1f} gap {r.gap:.1f} ({r.year})' for r in gd[gd.iso3.isin(AGGS + ['KEN', 'NGA', 'IND', 'EGY', 'ETH', 'PAK', 'BGD', 'ZAF', 'GHA', 'UGA'])].itertuples()))
gc = gd[gd.iso3.isin(ALL)]
note('gender gap countries', len(gc), 'gap>5:', (gc.gap > 5).sum(), 'gap<0:', (gc.gap < 0).sum(), 'Africa:', gc.iso3.isin(rc.AFRICA).sum(),
     'Africa gap>5', (gc[gc.iso3.isin(rc.AFRICA)].gap > 5).sum())
note('largest gaps:', gc.sort_values('gap', ascending=False).head(10)[['country', 'year', 'female', 'male', 'gap']].round(1).values.tolist())
wm.world_pair(dict(values=fe, bins=[0, 25, 50, 75, 90, 100.01], colours=PLUMS, title='% OF FEMALE POPULATION, LATEST YEAR', fmt=pct,
                   heading='Women using the internet'),
              dict(values={k: v for k, v in gap.items()}, bins=[-60, 0, 2.5, 5, 10, 60], colours=['#E2EFF1', GREYS[0], CORALS[1], CORALS[2], CORALS[4]],
                   title='MEN MINUS WOMEN ONLINE, PERCENTAGE POINTS, LATEST YEAR', fmt=lambda b: f'{b:g}' if abs(b) < 60 else '',
                   heading='Gender gap in internet use'), F('fig-world-gender'), highlight=HL)

ict, ictd = latest('BX.GSR.CCIS.ZS', AGGS); ht, htd = latest('TX.VAL.TECH.MF.ZS', AGGS)
note('ICT service exports % of services:', show(ictd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'IRL', 'ISR', 'RWA', 'MAR', 'EGY', 'ZAF', 'GHA', 'SEN', 'TUN', 'MUS', 'CHN', 'USA', 'PHL']))
note('high-tech exports % of manuf:', show(htd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'IRL', 'CHN', 'MYS', 'VNM', 'PHL', 'ZAF', 'MAR', 'TUN', 'EGY']))
wm.world_pair(dict(values=ict, bins=[0, 5, 10, 20, 40, 100.01], colours=PLUMS, title='% OF SERVICE EXPORTS, LATEST YEAR', fmt=pct,
                   heading='ICT service exports'),
              dict(values=ht, bins=[0, 2, 5, 15, 30, 100.01], colours=BLUES, title='% OF MANUFACTURED EXPORTS, LATEST YEAR', fmt=pct,
                   heading='High-technology exports'), F('fig-world-ict-exports'), highlight=HL)

rd, rdd = latest('GB.XPD.RSDV.GD.ZS', AGGS); rs, rsd = latest('SP.POP.SCIE.RD.P6', AGGS)
rd = {k: v for k, v in rd.items() if v <= 10}   # drop impossible values (Venezuela is reported as 7.85 billion % of GDP)
note('R&D % GDP:', show(rdd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'IRL', 'ISR', 'KOR', 'USA', 'CHN', 'ZAF', 'EGY', 'ETH', 'SEN', 'GHA', 'MAR', 'TUN', 'RWA', 'UGA', 'TZA', 'DEU', 'EUU']))
note('researchers per million:', show(rsd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'KOR', 'USA', 'CHN', 'ZAF', 'EGY', 'ETH', 'SEN', 'GHA', 'MAR', 'TUN', 'DEU']))
note('R&D Africa countries with data:', len([k for k in rd if k in rc.AFRICA]), 'researchers Africa:', len([k for k in rs if k in rc.AFRICA]))
wm.world_pair(dict(values=rd, bins=[0, 0.25, 0.5, 1, 2, 10], colours=PLUMS, title='% OF GDP, LATEST YEAR', fmt=lambda b: f'{b:g}' if b < 10 else '',
                   heading='Research and development expenditure'),
              dict(values=rs, bins=[0, 100, 500, 1500, 4000, 20000], colours=SUNS, title='RESEARCHERS PER MILLION PEOPLE, LATEST YEAR',
                   fmt=lambda b: f'{b:,.0f}' if b < 20000 else '', heading='Researchers in R&D'), F('fig-world-rd'), highlight=HL)

acc, accd = latest('FX.OWN.TOTL.ZS', AGGS); vul, vuld = latest('SL.EMP.VULN.ZS', AGGS)
note('account ownership:', show(accd, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'GHA', 'SEN', 'ETH', 'UGA', 'TZA', 'ZAF', 'EGY', 'MAR']))
note('vulnerable employment:', show(vuld, AGGS + ['KEN', 'NGA', 'NLD', 'IND', 'GHA', 'SEN', 'ETH']))
wm.world_pair(dict(values=acc, bins=[0, 25, 50, 75, 90, 100.01], colours=TEALS, title='% OF ADULTS (15+), LATEST FINDEX YEAR', fmt=pct,
                   heading='Account at a bank or mobile money provider'),
              dict(values=vul, bins=[0, 10, 25, 50, 75, 100.01], colours=CORALS, title='% OF TOTAL EMPLOYMENT, MODELLED ILO ESTIMATE', fmt=pct,
                   heading='Vulnerable employment (own-account and family workers)'), F('fig-world-accounts-work'), highlight=HL)

en = rc.owid_energy()
def owid_latest(col, maxyear=2025):
    d = en[en.iso_code.notna() & (en.iso_code.str.len() == 3) & en[col].notna() & (en.year <= maxyear)]
    d = d.sort_values('year').groupby('iso_code').tail(1)
    return dict(zip(d.iso_code, d[col])), d
epc, epcd = owid_latest('per_capita_electricity'); ci, cid = owid_latest('carbon_intensity_elec')
for c in ['KEN', 'NGA', 'NLD', 'IRL', 'USA', 'MYS', 'IND', 'ZAF', 'ETH', 'NOR', 'SWE', 'FRA', 'DEU', 'CHN', 'ISL']:
    note(f'OWID {c}: kWh/person {epc.get(c, float("nan")):.0f}, gCO2/kWh {ci.get(c, float("nan")):.0f}')
wm.world_pair(dict(values=epc, bins=[0, 250, 1000, 3000, 7000, 60000], colours=PLUMS, title='KWH PER PERSON, LATEST YEAR',
                   fmt=lambda b: f'{b:,.0f}' if b < 60000 else '', heading='Electricity generation per person'),
              dict(values=ci, bins=[0, 100, 300, 500, 700, 1200], colours=GREYS, title='GRAMS OF CO2-EQUIVALENT PER KWH, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1200 else '', heading='Carbon intensity of electricity'), F('fig-world-electricity'), highlight=HL)
print('world maps done', flush=True)

# ============================ Africa maps ============================
def afr(values, out, bins, colours, title, fmt, focus=('KEN', 'NGA', 'ZAF'), labels=None):
    rm.africa_map({k: v for k, v in values.items() if k in rc.AFRICA}, F(out), bins=bins, colours=colours, legend_title=title,
                  value_fmt=fmt, note_missing='NO DATA', focus=focus, labels=labels or {})
LBL = {'KEN': (48, -2), 'NGA': (-8, 6), 'ZAF': (34, -33)}
afr(cel, 'fig-map-mobile', [0, 50, 80, 100, 125, 400], BLUES, 'MOBILE CELLULAR SUBSCRIPTIONS PER 100 PEOPLE, LATEST YEAR',
    lambda v: f'{v:.0f}', labels=LBL)
afr(bb, 'fig-map-broadband', [0, 0.5, 1, 2.5, 5, 100], TEALS, 'FIXED BROADBAND SUBSCRIPTIONS PER 100 PEOPLE, LATEST YEAR',
    lambda v: f'{v:.1f}', labels=LBL)
afr(gap, 'fig-map-gender-gap', [-60, 0, 2.5, 5, 10, 60], ['#E2EFF1', GREYS[0], CORALS[1], CORALS[2], CORALS[4]],
    'GAP, MEN MINUS WOMEN ONLINE (PP)', lambda v: f'{v:+.1f} pp',
    focus=('KEN', 'EGY', 'ETH'), labels={'KEN': (46, -6), 'EGY': (40, 33, 'left'), 'ETH': (50, 12, 'left')})
afr(acc, 'fig-map-accounts', [0, 25, 50, 75, 90, 100.01], TEALS, 'ADULTS WITH A BANK OR MOBILE MONEY ACCOUNT, %, LATEST FINDEX YEAR',
    lambda v: f'{v:.0f}%', labels=LBL)
afr(ict, 'fig-map-ict-exports', [0, 2.5, 5, 10, 20, 100.01], PLUMS, 'ICT SERVICE EXPORTS, % OF SERVICE EXPORTS, LATEST YEAR',
    lambda v: f'{v:.1f}%', focus=('KEN', 'NGA', 'MAR'), labels={'KEN': (48, -2), 'NGA': (-8, 6), 'MAR': (-16, 36)})
afrcel = {k: v for k, v in cel.items() if k in rc.AFRICA}; afrbb = {k: v for k, v in bb.items() if k in rc.AFRICA}
note('Africa mobile subs: n', len(afrcel), '>=100:', sum(v >= 100 for v in afrcel.values()), 'below 50:', sorted([(round(v), k) for k, v in afrcel.items() if v < 50]))
note('Africa broadband: n', len(afrbb), 'below 1:', sum(v < 1 for v in afrbb.values()), 'top:', sorted([(round(v, 1), k) for k, v in afrbb.items()])[-6:])
africt = {k: v for k, v in ict.items() if k in rc.AFRICA}
note('Africa ICT exports top:', sorted([(round(v, 1), k) for k, v in africt.items()])[-8:], 'n', len(africt))
afracc = {k: v for k, v in acc.items() if k in rc.AFRICA}
note('Africa accounts: n', len(afracc), 'top', sorted([(round(v), k) for k, v in afracc.items()])[-6:], 'bottom', sorted([(round(v), k) for k, v in afracc.items()])[:6])
print('africa maps done', flush=True)

# ============================ time series and rankings ============================
a = series('IT.NET.USER.ZS', 2000, 2025)
rc.lines(a, 'year', 'value', 'name', F('fig-internet-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'East Asia & Pacific', 'Middle East & N. Africa'),
         colours=AGG_COL, ylabel='% of population using the internet', unit='%')
note('internet regions 2000/2010/2015/2020/2025:', a[a.year.isin([2000, 2010, 2015, 2020, 2025])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
ig = wb_groups('IT.NET.USER.ZS', start=2000, end=2025)
rc.lines(ig, 'year', 'value', 'name', F('fig-internet-income'), highlight=tuple(INC.values()), colours=INC_COL,
         ylabel='% of population using the internet', unit='%')
note('internet income groups:', ig[ig.year.isin([2010, 2020, 2023, 2024, 2025])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
# people offline, millions: population x (1 - internet share)
pop = rc.wb('SP.POP.TOTL', ['SSF', 'SAS', 'WLD', 'EAS'], start=2005, end=2025)
p = pop.merge(rc.wb('IT.NET.USER.ZS', ['SSF', 'SAS', 'WLD', 'EAS'], start=2005, end=2025), on=['iso3', 'year'], suffixes=('_p', '_a'))
p['m'] = p.value_p * (100 - p.value_a) / 100 / 1e6
w = p.pivot_table(index='year', columns='iso3', values='m')
w['Rest of the world'] = w['WLD'] - w['SSF'] - w['SAS'] - w['EAS']
lp = w.rename(columns={'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific'})[['Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific', 'Rest of the world']].reset_index()
note('offline millions:', lp[lp.year.isin([2005, 2010, 2015, 2020, 2023, 2024, 2025])].round(0).to_dict('records'))
lp = lp.melt(id_vars='year', var_name='name', value_name='m')
rc.lines(lp, 'year', 'm', 'name', F('fig-offline'), highlight=('Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific', 'Rest of the world'),
         colours={'Sub-Saharan Africa': PLUM, 'South Asia': CORAL, 'East Asia & Pacific': BLUE, 'Rest of the world': '#8A877F'}, ylabel='million people not using the internet', unit='m')
b2 = series('IT.NET.BBND.P2', 2005, 2025)
rc.lines(b2, 'year', 'value', 'name', F('fig-broadband-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'East Asia & Pacific', 'Europe & Central Asia'),
         colours={**AGG_COL, 'Europe & Central Asia': '#8A877F'}, ylabel='fixed broadband subscriptions per 100 people', unit='', fmt='{:.1f}')
note('broadband regions:', b2[b2.year.isin([2010, 2015, 2020, 2025])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
# secure servers by income group (columns, log is not possible: show per million)
sv = pd.concat([wb_groups('IT.NET.SECR.P6', mrnev=1), secd[secd.iso3.isin(['WLD', 'SSF'])]]).copy()
note('servers by income:', sv[['iso3', 'year', 'value']].round(0).values.tolist())
sv['name'] = sv.iso3.map({**INC, 'WLD': 'World', 'SSF': 'Sub-Saharan\nAfrica'}).str.replace(' income', '\nincome')
sv = sv.set_index('iso3').loc[['HIC', 'UMC', 'WLD', 'LMC', 'SSF', 'LIC']].reset_index()
rc.columns(sv, 'name', ['value'], F('fig-servers-income'), colours=[PLUM], fmt='{:,.0f}', ylabel='secure internet servers per million people')
# gender dumbbell: Africa plus comparators with both values in the same year
gsel = gd[gd.iso3.isin(rc.AFRICA + ['IND', 'PAK', 'BGD', 'IDN', 'BRA', 'WLD', 'SSF', 'SAS'])].copy()
gsel['country'] = gsel.apply(lambda r: f"{r.country} ({r.year})", axis=1)
rc.dumbbell(gsel, 'female', 'male', F('fig-gender-dumbbell'), a_name='women', b_name='men', a_col=CORAL, b_col=PLUM, unit='%',
            highlight=('KEN', 'NGA', 'EGY', 'SSF', 'WLD', 'IND'), xlabel='% of women and of men using the internet, latest year')
def late_series():
    # ICT service exports over time, selected
    ie = rc.wb('BX.GSR.CCIS.ZS', ['IND', 'IRL', 'KEN', 'WLD', 'SSF', 'NGA', 'MAR', 'RWA'], start=2005, end=2025)
    nm = {'IND': 'India', 'IRL': 'Ireland', 'KEN': 'Kenya', 'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'NGA': 'Nigeria', 'MAR': 'Morocco', 'RWA': 'Rwanda'}
    ie['name'] = ie.iso3.map(nm)
    rc.lines(ie, 'year', 'value', 'name', F('fig-ict-exports-lines'), highlight=('India', 'Ireland', 'Kenya', 'World', 'Sub-Saharan Africa', 'Rwanda'),
             colours={'India': CORAL, 'Ireland': TEAL, 'Kenya': PLUM, 'World': INK, 'Sub-Saharan Africa': SUN, 'Rwanda': BLUE},
             ylabel='ICT services, % of service exports', unit='%')
    note('ICT exports lines:', ie[ie.year.isin([2005, 2010, 2015, 2020, 2024, 2025])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
    # ICT service exports in US$, top 15 world + Africa
    icd = rc.wb('BX.GSR.CCIS.CD', ALL, mrnev=1)
    top = icd.sort_values('value', ascending=False).head(15).copy(); top['bn'] = top.value / 1e9
    rc.hbar(top, 'bn', F('fig-ict-exports-top'), single=PLUM, highlight=('IND', 'IRL', 'CHN', 'USA'), fmt='${:,.0f}', unit='bn', height_per=0.26)
    note('ICT exports US$ top15:', top[['country', 'year', 'bn']].round(1).values.tolist())
    afrus = icd[icd.iso3.isin(rc.AFRICA)].copy(); note('Africa ICT exports US$ bn sum', round(afrus.value.sum() / 1e9, 1), 'top', afrus.sort_values('value').tail(6)[['country', 'year', 'value']].assign(value=lambda x: (x.value / 1e9).round(2)).values.tolist())
    # high-tech exports by region
    hx = series('TX.VAL.TECH.MF.ZS', 2007, 2025)
    rc.lines(hx, 'year', 'value', 'name', F('fig-hightech-regions'), highlight=('Sub-Saharan Africa', 'East Asia & Pacific', 'World', 'South Asia', 'Latin America'),
             colours=AGG_COL, ylabel='high-tech, % of manufactured exports', unit='%')
    note('hightech regions:', hx[hx.year.isin([2010, 2015, 2020, 2023, 2024])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
    # R&D, selected countries bar
    rsel = rdd[rdd.iso3.isin(rc.AFRICA + ['KOR', 'ISR', 'USA', 'CHN', 'DEU', 'NLD', 'IND', 'BRA', 'WLD', 'EUU'])].copy()
    rsel['country'] = rsel.apply(lambda r: f"{r.country} ({r.year})", axis=1)
    rc.hbar(rsel, 'value', F('fig-rd-countries'), highlight=('KEN', 'NGA', 'EGY', 'ZAF', 'NLD', 'WLD', 'KOR', 'USA', 'CHN'), fmt='{:.2f}', unit='%')
    note('R&D Africa list:', rsel[rsel.iso3.isin(rc.AFRICA)].sort_values('value')[['country', 'value']].round(2).values.tolist())
    # internet vs income
    gdp, gdpd = latest('NY.GDP.PCAP.PP.KD')
    s = netd[['iso3', 'country', 'value']].rename(columns={'value': 'net'}).merge(gdpd[['iso3', 'value']].rename(columns={'value': 'gdp'}), on='iso3')
    s = s[s.iso3.isin(ALL)]
    rc.scatter(s, 'gdp', 'net', F('fig-internet-gdp'), highlight=('KEN', 'NGA', 'ETH', 'RWA', 'GHA', 'SEN', 'ZAF', 'IND', 'BGD', 'VNM', 'EGY', 'MAR', 'NLD', 'USA'),
               xlabel='GDP per person, constant 2021 international $ (PPP), log scale', ylabel='% of population using the internet', logx=True, fit=True)
    import numpy as np
    note('internet vs log gdp corr', round(np.corrcoef(np.log10(s.gdp), s.net)[0, 1], 2), 'n', len(s))
    # Africa internet and mobile money vs vulnerable employment scatter: reuse RITA f04 instead
try:
    late_series()
except Exception as e:
    print('LATE SERIES FAILED (World Bank API); rerun later:', e, flush=True)
print('series done', flush=True)

# ============================ figures from published Lab insights (sourced as reported there) ============================
# JRC strategic sectors (Lab insight 'Europe picked ten strategic sectors', citing JRC 14 Oct 2026; Eurostat ICT survey 2021 and 2025)
jrc = pd.DataFrame({'g': ['Ten strategic\nsectors', 'Rest of the\neconomy', 'Energy', 'Electronic\ncommunications'],
                    'y2021': [7, 8, 18, 12], 'y2025': [18, 20, 34, 30]})
rc.columns(jrc, 'g', ['y2021', 'y2025'], F('fig-jrc-strategic'), names=['2021', '2025'], colours=[PLUM_T, PLUM], unit='%', ylabel='% of firms using AI')
# IEA data-centre electricity (Lab insight 'Standing in the same queue', citing IEA Energy and AI)
rc.columns(pd.DataFrame({'y': ['2025', '2030\n(IEA projection)'], 'v': [485, 950]}), 'y', ['v'], F('fig-dc-electricity'), colours=[PLUM],
           unit=' TWh', ylabel='data-centre electricity use, TWh a year')
# transformer lead times (Lab insight 'Standing in the same queue', citing IEA 2025 and CWIEME)
tl = pd.DataFrame({'item': ['Large power transformer,\nbefore 2020', 'Power transformer,\n2025 survey average', 'Generator step-up unit,\n2025 survey average',
                            'Specialised units,\nupper range'], 'lo': [7, 29.5, 33, 36], 'hi': [14, 29.5, 33, 48]}); tl['iso3'] = tl['item']
rc.dumbbell(tl, 'lo', 'hi', F('fig-transformers'), label='item', a_name='low end', b_name='high end', a_col=GREY, b_col=PLUM,
            fmt='{:g}', unit=' months', sort_by='hi', xlabel='months from order to delivery')
# Malaysia data-centre share of electricity (Lab insight 'The load that grows when it is hot', as reported)
rc.columns(pd.DataFrame({'y': ['Annual average,\n2026', 'One hot week,\nAugust 2026', 'Peninsular Malaysia,\n2035 (upper estimate)'], 'v': [7, 9.3, 31]}),
           'y', ['v'], F('fig-malaysia'), colours=[PLUM], unit='%', fmt='{:g}', ylabel='data centres, % of electricity consumption')
# speech recognition error rates (Koenecke et al. 2020, PNAS; average across five commercial systems)
rc.columns(pd.DataFrame({'y': ['White speakers', 'Black speakers'], 'v': [0.19, 0.35]}), 'y', ['v'], F('fig-asr'), colours=[PLUM],
           fmt='{:.2f}', ylabel='average word error rate')
# Indonesia FOLU community grants (Lab insight 'The right exists where it can be counted')
ig2 = pd.DataFrame({'y': ['Phases 1-3\n(561 groups)', 'Phase 5\n(about 300 groups)'], 'v': [19.31e9 / 561 / 1e6, 20e9 / 300 / 1e6]})
rc.columns(ig2, 'y', ['v'], F('fig-folu-grants'), colours=[TEAL], fmt='{:.0f}', unit='m', ylabel='IDR million per community group')
note('FOLU per group:', ig2.v.round(1).tolist())
print('insight charts done', flush=True)

# ============================ Lab compilation and Working Paper 05 values (UNVERIFIED) ============================
dc = pd.DataFrame({'y': ['2020', '2021', '2022', '2023', '2024', '2025', '2026', '2027p', '2028p'],
                   'v': [58, 62, 68, 76, 88, 99, 112, 135, 155]})
rc.columns(dc, 'y', ['v'], F('fig-eu-dc-demand'), colours=[PLUM], fmt='{:g}', ylabel='EU data-centre electricity, TWh a year')
q = pd.DataFrame({'hub': ['Amsterdam', 'Dublin', 'Frankfurt', 'Milan', 'Madrid', 'Athens', 'Lisbon', 'Stockholm', 'Helsinki'],
                  'y23': [1.9, 1.7, 2.1, 1.5, 1.1, 1.3, 0.9, 1.0, 1.0], 'y26': [5.8, 5.1, 4.9, 4.3, 2.6, 2.1, 1.8, 1.5, 1.3]}); q['iso3'] = q['hub']
rc.dumbbell(q, 'y23', 'y26', F('fig-queue-hubs'), label='hub', a_name='2023', b_name='2026', a_col=GREY, b_col=PLUM, fmt='{:.1f}', unit=' yrs',
            xlabel='years to a grid connection for a new data-centre load above 50 MW')
cap = pd.DataFrame({'country': ['Netherlands', 'Germany', 'United Kingdom', 'Ireland', 'France', 'Spain', 'Italy', 'Sweden', 'Finland', 'Switzerland',
                                'Belgium', 'Poland', 'Denmark', 'Norway', 'Austria', 'Portugal', 'Czechia', 'Romania', 'Hungary', 'Greece'],
                    'iso3': ['NLD', 'DEU', 'GBR', 'IRL', 'FRA', 'ESP', 'ITA', 'SWE', 'FIN', 'CHE', 'BEL', 'POL', 'DNK', 'NOR', 'AUT', 'PRT', 'CZE', 'ROU', 'HUN', 'GRC'],
                    'mw': [1950, 1680, 1210, 1140, 680, 670, 440, 420, 310, 290, 240, 220, 190, 180, 160, 95, 85, 72, 54, 48]})
rc.hbar(cap, 'mw', F('fig-eu-dc-capacity'), single=PLUM, highlight=('NLD', 'IRL', 'DEU'), fmt='{:,.0f}', unit=' MW', height_per=0.22)
rc.donut([('United States', 58), ('China', 18), ('European Union', 13), ('United Kingdom', 5), ('India', 2), ('Rest of the world', 4)],
         F('fig-hyperscale-regions'), centre='42 GW', centre_sub='hyperscale, 2026', colours=[INK, CORAL, PLUM, BLUE, SUN, GREY])
inv = pd.DataFrame({'y': ['2020', '2021', '2022', '2023', '2024', '2025', '2026'], 'US': [35, 58, 78, 95, 140, 210, 310], 'China': [13, 22, 35, 48, 72, 105, 148],
                    'EU': [5, 9, 15, 20, 30, 45, 68], 'UK': [3, 5, 8, 11, 17, 24, 32], 'Other': [3, 5, 9, 14, 22, 32, 46]})
rc.columns(inv, 'y', ['US', 'China', 'EU', 'UK', 'Other'], F('fig-ai-investment'), names=['United States', 'China', 'EU', 'UK', 'Other'],
           colours=[INK, CORAL, PLUM, BLUE, GREY], stacked=True, fmt='{:.0f}', ylabel='private AI investment, US$ billion (WP05 series)')
sec5 = pd.DataFrame({'country': ['Telecoms', 'Financial services', 'Pharmaceuticals', 'Electrical equipment', 'Automotive', 'Chemicals', 'Utilities',
                                 'Transport', 'Construction', 'Agriculture'], 'y23': [30, 26, 22, 18, 17, 15, 9, 8, 5, 3], 'y26': [42, 37, 31, 28, 26, 24, 15, 13, 8, 6]})
sec5['iso3'] = sec5['country']
rc.dumbbell(sec5, 'y23', 'y26', F('fig-wp05-sectors'), a_name='2023', b_name='2026', a_col=PLUM_T, b_col=PLUM, unit='%',
            highlight=('Utilities', 'Transport', 'Construction', 'Agriculture'), xlabel='% of EU firms using AI, by sector (Working Paper 05)')
arc = pd.DataFrame({'country': ['Integrated utility', 'Automotive engineering', 'Grid operator', 'Clean-tech scale-up', 'Specialist mobility'],
                    'dep': [42, 68, 35, 72, 54], 'abs': [8, 22, 12, 24, 26]}); arc['iso3'] = arc['country']
rc.dumbbell(arc, 'abs', 'dep', F('fig-deploy-absorb'), a_name='absorbed', b_name='deployed', a_col=SUN, b_col=PLUM, unit='%', sort_by='dep',
            xlabel='% of use cases, by firm archetype (Lab interviews, n = 22)')
comp = pd.DataFrame({'c': ['Capability (C1)', 'Regulation (C3)', 'Integration cost (C2)', 'Management time (C4)'], 'v': [8, 11, 14, 19]}); comp['iso3'] = comp['c']
rc.hbar(comp, 'v', F('fig-four-components'), label='c', single=PLUM, highlight=('Management time (C4)',), fmt='{:.0f}', unit=' of 22', sort=False, height_per=0.4)
import fig_aipower; fig_aipower.open_models(F('fig-open-models')); fig_aipower.compute(F('fig-ai-compute'))
print('compilation charts done', flush=True)

# ============================ charts reused from RITA Study 03 ============================
RITA = os.environ.get('RITA', '/home/user/RITA')
d = 'digital-technology-informality-and-jobs-in-africa'
for f in ['f01-internet-users', 'f02-internet-change', 'f03-ssa-trend', 'f04-internet-vulnerable', 'f05-informal-employment',
          'f06-mobile-vs-internet', 'f07-account-ownership', 'f09-firms-email-website', 'f10-informal-competition', 'f11-internet-map']:
    for ext in ('.pdf', '.png', '.csv'):
        srcf = os.path.join(RITA, 'papers', d, 'figs', f + ext)
        if os.path.exists(srcf): shutil.copy(srcf, F('rita-s03-' + f + ext))
print('rita charts copied', flush=True)

# ============================ balance additions: ASEAN, Asia, Latin America, Caribbean, Europe, US ============================
import regionmap as gm
print('balance block start', flush=True)
def bw(ind, codes):
    d = rc.wb(ind, ALL, mrnev=1); d = d[d.iso3.isin(codes)].copy(); return d
ASEAN = ['VNM', 'PHL', 'MYS', 'IDN', 'SGP', 'THA', 'KHM', 'LAO', 'MMR', 'BRN']
def ctab(d, codes, label):
    s = d[d.iso3.isin(codes)][['iso3', 'year', 'value']]
    note(label + ':', '; '.join(f'{r.iso3} {r.value:.1f} ({r.year})' for r in s.sort_values('value').itertuples()))
NOTE_M = 'NO DATA'
# ---- maps: internet use in ASEAN, Latin America (with the Caribbean) and Europe
net_ok = {k: v for k, v in net.items() if v > 0}   # drops a zero placeholder for Turks and Caicos
gm.region_grid(net_ok, F('fig-map-internet-regions'), ['asean', 'latam', 'europe'], [0, 25, 50, 75, 90, 100.01], PLUMS,
               'POPULATION USING THE INTERNET, %, LATEST YEAR', lambda v: f'{v:.0f}%', NOTE_M,
               titles=['SOUTHEAST ASIA', 'LATIN AMERICA AND THE CARIBBEAN', 'EUROPE'])
# ---- maps: secure servers per million in Asia, Central America and the Caribbean, Europe
gm.region_grid(sec, F('fig-map-servers-regions'), ['asia', 'caribbean', 'europe'], [0, 100, 1000, 10000, 50000, 10**7], PLUMS,
               'SECURE INTERNET SERVERS PER MILLION PEOPLE, 2024', lambda v: (f'{v/1000:g}k' if v >= 10000 else f'{v:,.0f}'), NOTE_M,
               titles=['ASIA', 'CENTRAL AMERICA, CARIBBEAN', 'EUROPE'])
# ---- map: high-technology exports in Southeast Asia
gm.region_map(ht, F('fig-map-hightech-asean'), 'asean', [0, 2, 5, 15, 30, 100.01], BLUES, 'HIGH-TECHNOLOGY EXPORTS, % OF MANUFACTURED EXPORTS, LATEST YEAR',
              lambda v: f'{v:.0f}%', NOTE_M, focus=('VNM', 'MYS', 'PHL'),
              labels={'VNM': (112, 20), 'MYS': (124, -4, 'left'), 'PHL': (132, 17)})
# ---- maps: R&D spending in Asia and Latin America
rd_ok = {k: v for k, v in rd.items() if v <= 10}   # drops one implausible unit-error value (Venezuela)
gm.region_grid(rd_ok, F('fig-map-rd-regions'), ['asia', 'latam'], [0, 0.25, 0.5, 1, 2, 10], PLUMS, 'R&D EXPENDITURE, % OF GDP, LATEST YEAR',
               lambda v: f'{v:.1f}%', NOTE_M, titles=['ASIA', 'LATIN AMERICA AND THE CARIBBEAN'])
for _r, _v, _lab in [('asean', net_ok, 'internet'), ('latam', net_ok, 'internet'), ('europe', net_ok, 'internet'), ('asia', sec, 'servers'), ('caribbean', sec, 'servers'), ('europe', sec, 'servers'), ('asia', rd_ok, 'rd'), ('latam', rd_ok, 'rd')]:
    _m = {rm.feat_iso(f['properties']) for f in rm.ne()['features'] if gm.REGIONS[_r][3](f['properties'])}; _x = {k: _v[k] for k in _m if k in _v}
    note('balance map', _r, _lab, 'n with data', len(_x), 'min', sorted(_x.items(), key=lambda t: t[1])[:3], 'max', sorted(_x.items(), key=lambda t: t[1])[-3:],
         'n>=90', sum(v >= 90 for v in _x.values()), 'n<1000', sum(v < 1000 for v in _x.values()), 'n<0.5', sum(v < 0.5 for v in _x.values()), 'n>=1', sum(v >= 1 for v in _x.values()), 'n>=2', sum(v >= 2 for v in _x.values()))
ctab(netd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'PER', 'CUB', 'DOM', 'JAM', 'HTI', 'TTO', 'BHS', 'BRB', 'GTM', 'HND', 'CRI', 'PAN', 'SLV', 'NIC', 'USA', 'DEU', 'FRA', 'GBR'], 'internet')
ctab(secd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'PER', 'CUB', 'DOM', 'JAM', 'HTI', 'TTO', 'BHS', 'BRB', 'CRI', 'PAN', 'USA', 'DEU', 'FRA', 'GBR', 'NLD', 'IRL', 'KOR', 'JPN'], 'servers')
ctab(htd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'USA', 'DEU', 'FRA', 'KOR', 'JPN', 'IRL', 'NLD'], 'hightech')
ctab(rdd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'PER', 'CRI', 'CUB', 'USA', 'DEU', 'FRA', 'KOR', 'JPN', 'IRL', 'NLD', 'SWE'], 'rd')
ctab(ictd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'CRI', 'USA', 'DEU', 'FRA', 'KOR', 'JPN', 'IRL', 'NLD', 'ISR'], 'ict')
ctab(celd, ASEAN + ['IND', 'CHN', 'BRA', 'MEX', 'CHL', 'COL', 'ARG', 'CUB', 'DOM', 'JAM', 'HTI', 'TTO', 'USA', 'DEU', 'FRA', 'GBR'], 'mobile')

def lab(d, f=lambda r: f"{r.country} ({r.year})"):
    d = d.copy(); d['country'] = d.apply(f, axis=1); return d
# ---- graph: internet use in ASEAN, India and China
a1 = lab(bw('IT.NET.USER.ZS', ASEAN + ['IND', 'CHN']))
rc.hbar(a1, 'value', F('fig-internet-asean'), single=PLUM, highlight=('VNM', 'PHL', 'IDN', 'IND', 'CHN', 'MYS'), fmt='{:.0f}', unit='%', height_per=0.3)
# ---- graph: internet use in Latin America and the Caribbean
LAC = ['BRA', 'MEX', 'CHL', 'COL', 'ARG', 'PER', 'CUB', 'DOM', 'JAM', 'HTI', 'TTO', 'BHS', 'BRB', 'GTM', 'HND', 'CRI', 'PAN', 'SLV', 'NIC']
a2 = lab(bw('IT.NET.USER.ZS', LAC))
rc.hbar(a2, 'value', F('fig-internet-latam'), single=TEAL, highlight=('BRA', 'MEX', 'CHL', 'COL', 'HTI', 'JAM', 'CUB'), fmt='{:.0f}', unit='%', height_per=0.2)
# ---- graph: Caribbean islands, internet users against mobile subscriptions
CAR = ['CUB', 'DOM', 'JAM', 'HTI', 'TTO', 'BHS', 'BRB']
ci_ = bw('IT.NET.USER.ZS', CAR)[['iso3', 'country', 'year', 'value']].rename(columns={'value': 'net'})
cm_ = bw('IT.CEL.SETS.P2', CAR)[['iso3', 'year', 'value']].rename(columns={'value': 'mob', 'year': 'myear'})
cc = ci_.merge(cm_, on='iso3'); cc['country'] = cc.apply(lambda r: f"{r.country} ({r.year})", axis=1)
rc.dumbbell(cc, 'net', 'mob', F('fig-caribbean-mobile'), a_name='internet users per 100 people', b_name='mobile subscriptions per 100 people', a_col=PLUM_T, b_col=TEAL, unit='', fmt='{:.0f}',
            highlight=('HTI', 'CUB'), xlabel='per 100 people, latest year')
note('caribbean net/mob:', cc[['iso3', 'year', 'myear', 'net', 'mob']].round(1).values.tolist())
# ---- graph: mobile subscriptions in 19 countries on four continents
MOB = ['IND', 'CHN', 'IDN', 'PHL', 'VNM', 'MYS', 'SGP', 'BRA', 'MEX', 'CHL', 'COL', 'USA', 'DEU', 'FRA', 'GBR']
g3 = lab(bw('IT.CEL.SETS.P2', MOB))
rc.hbar(g3, 'value', F('fig-mobile-selected'), single=PLUM, highlight=('IND', 'IDN', 'BRA', 'MEX', 'USA', 'VNM'), fmt='{:.0f}', unit='', height_per=0.22)
# ---- graph: secure servers per million people
SRV = ['IND', 'CHN', 'IDN', 'PHL', 'VNM', 'MYS', 'SGP', 'BRA', 'MEX', 'CHL', 'COL', 'USA', 'DEU', 'FRA', 'GBR', 'NLD', 'JPN', 'KOR']
g4 = lab(bw('IT.NET.SECR.P6', SRV), lambda r: f"{r.country}")
rc.hbar(g4, 'value', F('fig-servers-selected'), single=PLUM, highlight=('IND', 'CHN', 'IDN', 'BRA', 'MEX', 'USA', 'SGP'), fmt='{:,.0f}', unit='', height_per=0.2)
# ---- graph: ICT service exports as a share of service exports, Asia and Latin America
ie2 = rc.wb('BX.GSR.CCIS.ZS', ['IND', 'PHL', 'MYS', 'IDN', 'BRA', 'COL', 'MEX', 'CRI'], start=2005, end=2025)
nm2 = {'IND': 'India', 'PHL': 'Philippines', 'MYS': 'Malaysia', 'IDN': 'Indonesia', 'BRA': 'Brazil', 'COL': 'Colombia', 'MEX': 'Mexico', 'CRI': 'Costa Rica'}
ie2['name'] = ie2.iso3.map(nm2)
rc.lines(ie2, 'year', 'value', 'name', F('fig-ict-asia-latam'), highlight=('India', 'Philippines', 'Brazil', 'Mexico'),
         colours={'India': CORAL, 'Philippines': BLUE, 'Brazil': TEAL, 'Mexico': PLUM},
         ylabel='ICT services, % of service exports', unit='%')
note('ICT asia latam:', ie2[ie2.year.isin([2005, 2010, 2015, 2020, 2024, 2025])].pivot_table(index='name', columns='year', values='value').round(1).to_dict('index'))
# ---- graph: high-technology exports 2010 and latest
hx2 = rc.wb('TX.VAL.TECH.MF.ZS', ALL, start=2007, end=2025)
HX = ['VNM', 'MYS', 'PHL', 'IDN', 'THA', 'IND', 'CHN', 'KOR', 'MEX', 'BRA', 'CHL', 'COL', 'USA', 'DEU']
hrows = []
for c in HX:
    s_ = hx2[hx2.iso3 == c].sort_values('year')
    if s_.empty or 2010 not in set(s_.year): continue
    l_ = s_.iloc[-1]; hrows.append({'iso3': c, 'country': f"{s_.iloc[0].country} ({int(l_.year)})", 'y2010': float(s_[s_.year == 2010].value.iloc[0]), 'latest': float(l_.value)})
hh = pd.DataFrame(hrows)
rc.dumbbell(hh, 'y2010', 'latest', F('fig-hightech-countries'), a_name='2010', b_name='latest year', a_col=GREY, b_col=PLUM, unit='%', fmt='{:.0f}',
            highlight=('VNM', 'PHL', 'MYS', 'MEX', 'CHN', 'IND'), xlabel='high-technology exports, % of manufactured exports')
note('hightech countries:', hh.round(1).values.tolist())
# ---- graph: R&D spending as a share of GDP outside Africa
RDL = ['KOR', 'USA', 'SWE', 'DEU', 'JPN', 'CHN', 'NLD', 'FRA', 'SGP', 'IRL', 'BRA', 'MYS', 'THA', 'IND', 'ARG', 'VNM', 'CHL', 'COL', 'MEX', 'IDN', 'PHL', 'PER']
g7 = lab(bw('GB.XPD.RSDV.GD.ZS', RDL))
rc.hbar(g7, 'value', F('fig-rd-selected'), single=PLUM, highlight=('KOR', 'USA', 'CHN', 'BRA', 'IND', 'VNM', 'MEX', 'IDN', 'PHL'), fmt='{:.1f}', unit='%', height_per=0.2)
note('rd selected:', g7[['iso3', 'year', 'value']].round(2).values.tolist())
print('balance block done', flush=True)
NUM.close()
