"""Maps and graphs added to balance Report No. 01 geographically (ASEAN, Asia, Latin America and the Caribbean, Europe, North America).
All data: World Bank WDI (cached JSON, latest year 2023 to 2025 unless stated) and Our World in Data. Called from make_figs.py."""
import os, sys
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, regionmap as gm

COB = '#1F3A60'
COBALTS = ['#E3E8F0', '#B3C0D4', '#7D93B3', '#47628A', '#1F3A60']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
GREYS = ['#E6E4DE', '#CFC9BD', '#A89F8E', '#6E6658', '#3A352D']
FORESTS = ['#E3ECE7', '#B4CDBF', '#7DA591', '#3F7A62', '#1D473A']
NAMES = {'VNM': 'Vietnam', 'IDN': 'Indonesia', 'THA': 'Thailand', 'MYS': 'Malaysia', 'PHL': 'Philippines', 'SGP': 'Singapore',
         'KHM': 'Cambodia', 'LAO': 'Laos', 'MMR': 'Myanmar', 'CHN': 'China', 'IND': 'India', 'KOR': 'Korea', 'JPN': 'Japan',
         'MEX': 'Mexico', 'BRA': 'Brazil', 'CHL': 'Chile', 'PER': 'Peru', 'ARG': 'Argentina', 'COL': 'Colombia', 'CRI': 'Costa Rica',
         'DOM': 'Dominican Rep.', 'JAM': 'Jamaica', 'TTO': 'Trinidad & Tobago', 'GUY': 'Guyana', 'PAN': 'Panama', 'USA': 'United States',
         'CAN': 'Canada', 'DEU': 'Germany', 'POL': 'Poland', 'CZE': 'Czechia', 'IRL': 'Ireland', 'HUN': 'Hungary', 'ESP': 'Spain',
         'ITA': 'Italy', 'FRA': 'France', 'TUR': 'Turkey', 'AUS': 'Australia', 'BGD': 'Bangladesh', 'BOL': 'Bolivia', 'ECU': 'Ecuador',
         'URY': 'Uruguay', 'PRY': 'Paraguay', 'GTM': 'Guatemala', 'HND': 'Honduras', 'SLV': 'El Salvador', 'NIC': 'Nicaragua',
         'HTI': 'Haiti', 'CUB': 'Cuba', 'BHS': 'Bahamas', 'BRB': 'Barbados', 'BLZ': 'Belize', 'SUR': 'Suriname', 'VEN': 'Venezuela',
         'MNG': 'Mongolia', 'PNG': 'Papua New Guinea', 'SWE': 'Sweden', 'FIN': 'Finland', 'NLD': 'Netherlands', 'AUT': 'Austria',
         'BEL': 'Belgium', 'SVK': 'Slovakia', 'SVN': 'Slovenia', 'ROU': 'Romania', 'GBR': 'United Kingdom', 'NOR': 'Norway',
         'CHE': 'Switzerland', 'PRT': 'Portugal', 'GRC': 'Greece', 'DNK': 'Denmark', 'BGR': 'Bulgaria', 'LTU': 'Lithuania',
         'SAU': 'Saudi Arabia', 'IRN': 'Iran', 'RUS': 'Russia', 'PAK': 'Pakistan', 'LKA': 'Sri Lanka', 'NPL': 'Nepal', 'KAZ': 'Kazakhstan'}
CONT = {}
for c in 'VNM IDN THA MYS PHL SGP KHM LAO MMR CHN IND KOR JPN BGD MNG PAK LKA NPL KAZ'.split(): CONT[c] = 'Asia'
for c in 'MEX BRA CHL PER ARG COL CRI DOM JAM TTO GUY PAN BOL ECU URY PRY GTM HND SLV NIC HTI CUB BHS BRB BLZ SUR VEN'.split(): CONT[c] = 'Latin America'
for c in 'DEU POL CZE IRL HUN ESP ITA FRA TUR SWE FIN NLD AUT BEL SVK SVN ROU GBR NOR CHE PRT GRC DNK BGR LTU'.split(): CONT[c] = 'Europe'
for c in 'USA CAN'.split(): CONT[c] = 'North America'
rc.REGION_COLOURS['North America'] = '#C99531'
rc.COMPARATORS.update({k: v for k, v in CONT.items()})
rc.COMPARATORS.update({'AUS': 'Other', 'SAU': 'Other', 'IRN': 'Other', 'RUS': 'Other'})
AC = {'Asia': '#3E5BA9', 'Latin America': '#4A8C98', 'Europe': '#111110', 'North America': '#C99531', 'Other': '#8A877F'}

ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
pct = lambda b: (f'{round(b):g}' if abs(b - round(b)) < 0.05 else f'{b:g}')


def build(F):
    co = rc.owid_co2(); en = rc.owid_energy()
    def latest(ind):
        d = rc.wb(ind, ALL, mrnev=1); return dict(zip(d.iso3, d.value)), d
    def ser(ind, codes, a, b):
        d = rc.wb(ind, list(codes), start=a, end=b); d['name'] = d.iso3.map(NAMES); return d
    def bars(vals, out, isos, **kw):
        d = pd.DataFrame({'iso3': isos, 'value': [vals[i] for i in isos]}); d['country'] = d.iso3.map(NAMES)
        rc.hbar(d, 'value', F(out), **kw)

    # -------------------- maps --------------------
    mva, mvad = latest('NV.IND.MANF.ZS')
    gm.region_grid(mva, F('fig-map-mva-regions'), ['asean', 'latam'], [0, 10, 15, 20, 25, 100], COBALTS,
                   'MANUFACTURING VALUE ADDED, % OF GDP, LATEST YEAR (2023 TO 2025)', lambda v: f'{v:.0f}%', 'NO DATA',
                   titles=['South-East Asia', 'Latin America and the Caribbean'], ncols=2,
                   labels={'asean': {'VNM': (118, 21, 'left'), 'THA': (94, 23, 'left'), 'IDN': (126, -9, 'left')},
                           'latam': {'MEX': (-116, 31, 'left'), 'BRA': (-33, -45, 'right'), 'CHL': (-84, -45, 'right')}})
    ore, ored = latest('TX.VAL.MMTL.ZS.UN')
    gm.region_grid(ore, F('fig-map-ores-regions'), ['asean', 'latam'], [0, 2, 5, 15, 30, 101], CORALS,
                   'ORES AND METALS, % OF MERCHANDISE EXPORTS, LATEST YEAR (2023 TO 2025)', lambda v: f'{v:.0f}%', 'NO DATA',
                   titles=['South-East Asia', 'Latin America and the Caribbean'], ncols=2,
                   labels={'asean': {'IDN': (118, -11), 'PHL': (141, 5, 'right'), 'LAO': (93, 24, 'left')},
                           'latam': {'CHL': (-84, -45, 'right'), 'PER': (-100, -20, 'right'), 'JAM': (-80, 28, 'left')}})
    hte, hted = latest('TX.VAL.TECH.MF.ZS')
    gm.region_grid(hte, F('fig-map-hightech-regions'), ['asia', 'europe'], [0, 5, 15, 30, 50, 100], COBALTS,
                   'HIGH-TECHNOLOGY EXPORTS, % OF MANUFACTURED EXPORTS, LATEST YEAR', lambda v: f'{v:.0f}%', 'NO DATA',
                   titles=['Asia', 'Europe'], ncols=2,
                   labels={'asia': {'PHL': (146, 2, 'right'), 'MYS': (92, 0, 'right'), 'CHN': (80, 46)},
                           'europe': {'IRL': (-24, 50, 'right'), 'HUN': (30, 41)}})
    mx, mxd = latest('TX.VAL.MANF.ZS.UN')
    gm.region_grid(mx, F('fig-map-manuf-americas'), ['caribbean', 'namerica'], [0, 10, 25, 50, 75, 101], COBALTS,
                   'MANUFACTURES, % OF MERCHANDISE EXPORTS, LATEST YEAR (2023 TO 2025)', lambda v: f'{v:.0f}%', 'NO DATA',
                   titles=['Central America and the Caribbean', 'North America'], ncols=2,
                   labels={'caribbean': {'DOM': (-70, 10, 'right'), 'GTM': (-92, 8, 'left')}, 'namerica': {'MEX': (-62, 20, 'right'), 'CAN': (-62, 56, 'right'), 'USA': (-62, 32, 'right')}})
    ip, ipd = latest('EN.GHG.CO2.IP.MT.CE.AR5')
    gm.region_map(ip, F('fig-map-process-co2-asia'), 'asia', [0, 5, 20, 60, 300, 100000], CORALS,
                  'CO2 FROM INDUSTRIAL PROCESSES, MILLION TONNES, 2024', lambda v: f'{v:,.0f} Mt', 'NO DATA',
                  focus=('CHN', 'IND', 'IDN', 'VNM'), labels={'CHN': (84, 46), 'IND': (66, 6, 'left'), 'IDN': (128, -9, 'left'), 'VNM': (122, 16, 'left')})
    print('maps done', flush=True)

    # -------------------- graphs --------------------
    asean = ['VNM', 'KHM', 'MMR', 'THA', 'MYS', 'IDN', 'SGP', 'PHL', 'LAO']
    bars(mva, 'fig-asean-mva', asean + ['CHN', 'IND'], highlight=('VNM', 'THA', 'MYS', 'IDN'), unit='%', fmt='{:.1f}', height_per=0.3)
    m = ser('NV.IND.MANF.ZS', ['VNM', 'THA', 'MYS', 'IDN', 'PHL'], 1997, 2025)
    rc.lines(m, 'year', 'value', 'name', F('fig-asean-mva-series'), highlight=('Vietnam', 'Thailand', 'Malaysia', 'Indonesia', 'Philippines'),
             colours={'Vietnam': '#3E5BA9', 'Thailand': '#C99531', 'Malaysia': '#4A8C98', 'Indonesia': '#B4552F', 'Philippines': '#8A877F'},
             ylabel='manufacturing value added, % of GDP', unit='%', fmt='{:.1f}')
    mf = ser('TX.VAL.MANF.ZS.UN', ['VNM', 'THA', 'IDN', 'IND', 'MEX'], 2000, 2025)
    rc.lines(mf, 'year', 'value', 'name', F('fig-manuf-exports-series'), highlight=tuple(mf.name.unique()),
             colours={'Vietnam': '#3E5BA9', 'Thailand': '#C99531', 'Indonesia': '#B4552F', 'India': '#6B3F87', 'Mexico': '#3A352D'},
             ylabel='manufactures, % of merchandise exports', unit='%', fmt='{:.0f}')
    mm = ser('TX.VAL.MMTL.ZS.UN', ['IDN', 'CHL', 'PER', 'AUS', 'BRA'], 2000, 2025)
    rc.lines(mm, 'year', 'value', 'name', F('fig-ores-exports-series'), highlight=tuple(mm.name.unique()),
             colours={'Indonesia': '#B4552F', 'Chile': '#4A8C98', 'Peru': '#3E5BA9', 'Australia': '#C99531', 'Brazil': '#3A352D'},
             ylabel='ores and metals, % of merchandise exports', unit='%', fmt='{:.0f}')
    lat = ['MEX', 'BRA', 'ARG', 'CHL', 'PER', 'COL', 'ECU', 'URY', 'PRY', 'BOL', 'CRI', 'DOM', 'GTM', 'PAN', 'JAM', 'TTO', 'GUY']
    bars(mva, 'fig-latam-mva', [c for c in lat if c in mva], highlight=('MEX', 'BRA', 'CHL', 'PER', 'DOM', 'TTO'), unit='%', fmt='{:.1f}', height_per=0.24)
    latt = ['MEX', 'CRI', 'BRA', 'DOM', 'COL', 'CHL', 'PER', 'ARG', 'URY', 'PRY', 'ECU', 'GTM', 'PAN', 'JAM', 'BOL']
    bars(hte, 'fig-latam-hightech', [c for c in latt if c in hte], highlight=('MEX', 'CRI', 'BRA', 'DOM'), unit='%', fmt='{:.1f}', height_per=0.26)
    ex = ser('TX.VAL.MRCH.CD.WT', ['MEX', 'VNM', 'IND', 'IDN', 'BRA'], 1995, 2025); ex['bn'] = ex.value / 1e9
    rc.lines(ex, 'year', 'bn', 'name', F('fig-goods-exports-series'), highlight=tuple(ex.name.unique()),
             colours={'Mexico': '#3A352D', 'Vietnam': '#3E5BA9', 'India': '#6B3F87', 'Indonesia': '#B4552F', 'Brazil': '#4A8C98'},
             ylabel='merchandise exports, US$ billion', unit='', fmt='{:.0f}')
    top = sorted(ip, key=lambda k: -ip[k] if k in NAMES else 0)[:14]
    bars(ip, 'fig-process-co2-top', top, highlight=('CHN', 'IND', 'IDN', 'VNM', 'USA', 'BRA', 'MEX'), unit=' Mt', fmt='{:,.0f}', height_per=0.27)
    cem = co[co.iso_code.notna() & (co.iso_code.str.len() == 3) & co.cement_co2.notna() & (co.year <= 2025)].sort_values('year').groupby('iso_code').tail(1)
    cem = cem.sort_values('cement_co2', ascending=False).head(14); cem['iso3'] = cem.iso_code
    cem['country'] = cem.iso3.map(NAMES).fillna(cem.country)
    rc.hbar(cem, 'cement_co2', F('fig-cement-top'), highlight=('CHN', 'IND', 'VNM', 'IDN', 'USA', 'BRA'), unit=' Mt', fmt='{:.1f}', height_per=0.27)
    cs = co[co.iso_code.isin(['CHN', 'IND', 'VNM', 'IDN', 'BRA', 'MEX']) & (co.year >= 1990) & (co.year <= 2025)][['iso_code', 'year', 'cement_co2']].copy()
    cs['name'] = cs.iso_code.map(NAMES); cs = cs.rename(columns={'iso_code': 'iso3'})
    cc = {'China': '#C99531', 'India': '#6B3F87', 'Vietnam': '#3E5BA9', 'Indonesia': '#B4552F', 'Brazil': '#4A8C98', 'Mexico': '#8A877F'}
    rc.lines(cs[cs.name != 'China'], 'year', 'cement_co2', 'name', F('fig-cement-asia-americas'), highlight=tuple(c for c in cc if c != 'China'), colours=cc,
             ylabel='million tonnes of CO2 from cement', unit=' Mt', fmt='{:.0f}')
    em = ser('SL.IND.EMPL.ZS', ['VNM', 'IDN', 'MYS', 'MEX', 'BRA'], 1991, 2025)
    rc.lines(em, 'year', 'value', 'name', F('fig-industry-jobs-asean-latam'), highlight=tuple(em.name.unique()),
             colours={'Vietnam': '#3E5BA9', 'Indonesia': '#B4552F', 'Thailand': '#C99531', 'Malaysia': '#4A8C98', 'Mexico': '#3A352D', 'Brazil': '#8A877F'},
             ylabel='employment in industry, % of total', unit='%', fmt='{:.1f}')
    rd = ser('GB.XPD.RSDV.GD.ZS', ['MYS', 'THA', 'VNM', 'BRA', 'MEX', 'POL'], 2000, 2025)
    rc.lines(rd, 'year', 'value', 'name', F('fig-rd-emerging'), highlight=tuple(rd.name.unique()),
             colours={'Malaysia': '#4A8C98', 'Thailand': '#C99531', 'Vietnam': '#3E5BA9', 'Brazil': '#B4552F', 'Mexico': '#3A352D', 'Poland': '#6B3F87'},
             ylabel='R&D spending, % of GDP', unit='%', fmt='{:.2f}')
    fd, fdd = latest('BX.KLT.DINV.WD.GD.ZS')
    fi = ['SGP', 'VNM', 'MYS', 'THA', 'KHM', 'IDN', 'PHL', 'MEX', 'BRA', 'CHL', 'PER', 'CRI', 'DOM', 'PAN', 'COL', 'ARG', 'JAM']
    bars(fd, 'fig-fdi-gdp', fi, highlight=('VNM', 'MYS', 'MEX', 'BRA', 'CHL', 'DOM'), unit='%', fmt='{:.1f}', height_per=0.24)
    fu = ser('BX.KLT.DINV.CD.WD', ['VNM', 'MEX', 'IND', 'BRA'], 2000, 2025); fu['bn'] = fu.value / 1e9
    rc.lines(fu, 'year', 'bn', 'name', F('fig-fdi-series'), highlight=tuple(fu.name.unique()),
             colours={'Vietnam': '#3E5BA9', 'Mexico': '#3A352D', 'India': '#6B3F87', 'Brazil': '#4A8C98'},
             ylabel='net foreign direct investment inflows, US$ billion', unit='', fmt='{:.0f}')
    ee = en[en.iso_code.isin(['CHL', 'BRA', 'MEX', 'PER', 'VNM', 'IDN', 'THA', 'MYS', 'IND', 'CHN', 'DEU', 'USA', 'FRA', 'POL', 'KOR', 'JPN']) & en.low_carbon_share_elec.notna() & (en.year <= 2025)]
    ee = ee.sort_values('year').groupby('iso_code').tail(1).rename(columns={'iso_code': 'iso3'}); ee['country'] = ee.iso3.map(NAMES)
    rc.hbar(ee, 'low_carbon_share_elec', F('fig-lowcarbon-power'), highlight=('CHL', 'BRA', 'MEX', 'VNM', 'IDN', 'CHN', 'IND'), unit='%', fmt='{:.0f}', height_per=0.27, xmax=100)
    mht, mhtd = latest('NV.MNF.TECH.ZS.UN')
    mi = ['SGP', 'KOR', 'JPN', 'DEU', 'CZE', 'HUN', 'IRL', 'USA', 'CHN', 'IND', 'MEX', 'MYS', 'VNM', 'THA', 'BRA', 'IDN', 'PHL', 'CHL', 'PER']
    bars(mht, 'fig-mht-asia-latam', [c for c in mi if c in mht], highlight=('CHN', 'IND', 'MEX', 'MYS', 'VNM', 'THA', 'IDN', 'BRA', 'CHL'), unit='%', fmt='{:.0f}', height_per=0.24)
    d0 = rc.wb('NV.IND.MANF.ZS', ALL, start=1997, end=2025)
    d0 = d0[d0.year == 2005].set_index('iso3')
    dm = [c for c in ['CHN', 'KOR', 'THA', 'IDN', 'MYS', 'VNM', 'IND', 'PHL', 'MEX', 'BRA', 'CHL', 'PER', 'DEU', 'POL', 'ITA', 'FRA', 'USA'] if c in d0.index]
    ds = pd.DataFrame({'iso3': dm, 'country': [NAMES[i] for i in dm], 'a': [d0.loc[i, 'value'] for i in dm], 'b': [mva[i] for i in dm]})
    rc.dumbbell(ds, 'a', 'b', F('fig-mva-then-now'), a_name='2005', b_name='latest year', a_col='#B9B6AE', b_col=COB, unit='%', fmt='{:.0f}',
                highlight=('CHN', 'VNM', 'IDN', 'MEX', 'BRA', 'DEU', 'USA'), xlabel='manufacturing value added, % of GDP')
    rr, rrd = latest('NY.GDP.MINR.RT.ZS')
    ri = ['CHL', 'PER', 'BOL', 'GUY', 'BRA', 'MNG', 'AUS', 'KAZ', 'LAO', 'IDN', 'MMR', 'PHL', 'PNG', 'MEX', 'IND', 'CHN']
    ri = [c for c in ri if c in rr]
    bars(rr, 'fig-mineral-rents', ri, highlight=('CHL', 'PER', 'BRA', 'IDN', 'PHL', 'MEX'), unit='%', fmt='{:.1f}', height_per=0.26)
    it, itd = latest('NV.IND.TOTL.ZS')
    ci = ['GUY', 'TTO', 'DOM', 'PAN', 'CRI', 'GTM', 'JAM', 'MEX', 'HND', 'SLV', 'NIC', 'BLZ', 'CUB', 'HTI', 'BHS', 'BRB', 'SUR']
    ci = [c for c in ci if c in it]
    bars(it, 'fig-caribbean-industry', ci, highlight=('GUY', 'TTO', 'DOM', 'JAM'), unit='%', fmt='{:.1f}', height_per=0.27)
    eu = ['IRL', 'CZE', 'DEU', 'HUN', 'POL', 'ITA', 'SVK', 'SVN', 'AUT', 'SWE', 'FIN', 'ROU', 'ESP', 'FRA', 'NLD', 'PRT', 'GRC', 'GBR']
    bars(mva, 'fig-europe-mva', [c for c in eu if c in mva], highlight=('IRL', 'DEU', 'CZE', 'POL', 'FRA', 'GBR'), unit='%', fmt='{:.1f}', height_per=0.25)
    na = ser('NV.IND.MANF.ZS', ['USA', 'CAN', 'MEX', 'DEU'], 1997, 2025)
    rc.lines(na, 'year', 'value', 'name', F('fig-northamerica-mva'), highlight=tuple(na.name.unique()),
             colours={'United States': '#3A352D', 'Canada': '#C99531', 'Mexico': '#B4552F', 'Germany': '#6B3F87'},
             ylabel='manufacturing value added, % of GDP', unit='%', fmt='{:.1f}')
    pc = co[co.iso_code.isin(['CHN', 'IND', 'VNM', 'IDN', 'THA', 'MYS']) & (co.year >= 1990) & (co.year <= 2025)][['iso_code', 'year', 'co2_per_capita']].copy()
    pc['name'] = pc.iso_code.map(NAMES); pc = pc.rename(columns={'iso_code': 'iso3'})
    rc.lines(pc, 'year', 'co2_per_capita', 'name', F('fig-co2pc-asia'), highlight=tuple(pc.name.unique()),
             colours={'China': '#C99531', 'India': '#6B3F87', 'Vietnam': '#3E5BA9', 'Indonesia': '#B4552F', 'Thailand': '#8A877F', 'Malaysia': '#4A8C98'},
             ylabel='tonnes of CO2 per person', unit=' t', fmt='{:.1f}')
    print('graphs done', flush=True)

if __name__ == '__main__':
    build(lambda n: os.path.join(HERE, 'figs', n))
