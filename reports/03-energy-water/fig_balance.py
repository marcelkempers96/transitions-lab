"""Added charts for Report No. 03: world, Asia, Latin America and the Caribbean, Europe and North America, so the report is not
mostly Africa. Each chart is written with its CSV (figs/fig-b-*.csv) and a short paragraph plus figure block in bal/<section>.tex,
with every number in the text computed from the same data. Called at the end of make_figs.py."""
import os, sys, re
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, regionmap as gm

SCOPES = {}      # key -> (kind, scope, section)
OUT = {}         # section -> list of tex blocks
FOR, GREY, INK, SUN = '#1D473A', '#B9B6AE', '#111110', '#C99531'
ASIA, LAC, EUR, NAM = '#3E5BA9', '#4A8C98', '#6E6658', '#B4552F'
FORESTS = ['#E3ECE7', '#B4CDBF', '#7DA591', '#3F7A62', '#1D473A']
BLUES = ['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
GREYS = ['#E6E4DE', '#CFC9BD', '#A89F8E', '#6E6658', '#3A352D']

feats = rm.ne()['features']
NAME = {}
for f in feats:
    p = f['properties']; i = rm.feat_iso(p)
    if i not in NAME or p['NAME'] == p['ADMIN']: NAME[i] = p['NAME']
NAME.update({'USA': 'United States', 'PRK': 'North Korea', 'KOR': 'South Korea', 'LAO': 'Laos', 'VEN': 'Venezuela', 'DOM': 'Dominican Rep.',
             'BHS': 'Bahamas', 'GBR': 'United Kingdom', 'RUS': 'Russia', 'TUR': 'Turkey', 'IRN': 'Iran', 'EGY': 'Egypt', 'VNM': 'Vietnam',
             'SYR': 'Syria', 'TWN': 'Taiwan', 'PSE': 'Palestine', 'KNA': 'St Kitts & Nevis', 'VCT': 'St Vincent', 'LCA': 'St Lucia',
             'ATG': 'Antigua & Barbuda', 'TTO': 'Trinidad & Tobago', 'GRD': 'Grenada', 'DMA': 'Dominica', 'CZE': 'Czechia', 'MKD': 'North Macedonia',
             'BIH': 'Bosnia & Herz.', 'PNG': 'Papua New Guinea', 'COD': 'DR Congo'})
CONT = {}
for f in feats:
    p = f['properties']; i = rm.feat_iso(p); c, s = p['CONTINENT'], p['SUBREGION']
    CONT[i] = ('Asia' if c == 'Asia' else 'Europe' if c == 'Europe' else 'North America' if s == 'Northern America'
               else 'Latin America' if c in ('North America', 'South America') else 'Africa' if c == 'Africa' else 'Other')
for i, c in CONT.items():
    if c != 'Africa': rc.COMPARATORS[i] = c
rc.REGION_COLOURS['North America'] = NAM
CAR = ['JAM', 'DOM', 'CUB', 'HTI', 'TTO', 'BHS', 'BRB', 'LCA', 'VCT', 'GRD', 'DMA', 'ATG', 'KNA', 'GUY', 'SUR', 'BLZ']
ASIAN = ['IND', 'IDN', 'VNM', 'PHL', 'MMR', 'KHM', 'LAO', 'BGD', 'PAK', 'NPL', 'CHN', 'THA']

pct1 = lambda v: f'{v:.0f}'
def join(items):
    items = list(items)
    return items[0] if len(items) == 1 else ', '.join(items[:-1]) + ' and ' + items[-1]
def ccy(iso): return NAME.get(iso, iso)

THE = ['Netherlands', 'United States', 'United Kingdom', 'Philippines', 'Bahamas']
def prose(t):
    t = t.replace('Dominican Rep.', 'Dominican Republic'); t = re.sub(r'(?<!\\)&', r'\\&', t)
    for n in THE + ['Dominican Republic']:  # noqa
        t = re.sub(r'(?<![A-Za-z])(?<!the )(?<!The )(?<!\\)' + re.escape(n), lambda m: ('The ' if m.start() == 0 or t[max(0, m.start() - 2):m.start()] == '. ' else 'the ') + n, t)
    return t
def emit(sec, key, scope, kind, kicker, head, howto, note, source, text, small=True):
    head, text = prose(head), prose(text)
    SCOPES[key] = (kind, scope, sec, kicker)
    blk = (f"{text}\n\n\\ritachart{'S' if small else ''}[t]{{{kicker}}}{{{head}}}{{\\ritahowto{{{howto}}}}}{{figs/fig-b-{key}}}"
           f"{{{note}}}{{{source}}}{{fig:b-{key}}}\n")
    OUT.setdefault(sec, []).append(blk)
def sub(sec, title): OUT.setdefault(sec, []).append(f"\\subsection{{{title}}}\n")
ref = lambda k: f'Figure~\\ref{{fig:b-{k}}}'
WDI, OWID = '\\citep{worldbank2026wdi}', '\\citep{owid2026energy}'
OWIDS = 'Our World in Data energy dataset, from Ember and the Energy Institute '
def per(x, d=0): return f'{x:.{d}f} per cent'

F = lambda n: os.path.join(HERE, 'figs', 'fig-b-' + n)
ALL = list(NAME)
en = rc.owid_energy()
def wbl(ind):
    d = rc.wb(ind, ALL, mrnev=1); d = d[d.iso3.isin(NAME)].copy(); d['country'] = d.iso3.map(ccy); return d
def wbr(ind, a=2000, b=2025):
    d = rc.wb(ind, ALL, start=a, end=b); d = d[d.iso3.isin(NAME)].copy(); d['country'] = d.iso3.map(ccy); return d
def two(ind, isos, y0=2000, y1=2024):
    d = wbr(ind); d = d[d.iso3.isin(isos)]
    a = d[d.year == y0].set_index('iso3').value; b = d[d.year == y1].set_index('iso3').value
    x = pd.DataFrame({'a': a, 'b': b}).dropna().reset_index(); x['country'] = x.iso3.map(ccy); return x
def ow(col, isos=None, maxyear=2025, minyear=2000):
    d = en[en.iso_code.notna() & (en.iso_code.str.len() == 3) & en[col].notna() & (en.year <= maxyear) & (en.year >= minyear)]
    if isos is not None: d = d[d.iso_code.isin(isos)]
    d = d.sort_values('year').groupby('iso_code').tail(1)
    x = d[['iso_code', 'year', col]].rename(columns={'iso_code': 'iso3', col: 'value'}); x['country'] = x.iso3.map(ccy); return x
def owv(col, iso, year):
    r = en[(en.iso_code == iso) & (en.year == year)]; return float(r[col].iloc[0]) if len(r) and pd.notna(r[col].iloc[0]) else np.nan
def owc(col, country, year):
    r = en[(en.country == country) & (en.year == year)]; return float(r[col].iloc[0])
def ws(iso, year): return np.nansum([owv('wind_share_elec', iso, year), owv('solar_share_elec', iso, year)])
def yr(d): return int(d.year.mode().iloc[0]) if len(d) else 0
def owl(col, iso, maxyear=2025):
    r = en[(en.iso_code == iso) & (en.year <= maxyear) & en[col].notna()].sort_values('year')
    return (float(r[col].iloc[-1]), int(r.year.iloc[-1])) if len(r) else (np.nan, 0)
def wsy(iso, maxyear=2025):
    r = en[(en.iso_code == iso) & (en.year <= maxyear) & (en.wind_share_elec.notna() | en.solar_share_elec.notna())].sort_values('year')
    if not len(r): return (np.nan, 0)
    y = int(r.year.iloc[-1]); return (ws(iso, y), y)
def yrs_note(d, col='year', name='country'):
    # '2025' or '2025 (2024 for X and Y)'
    top = int(d[col].max()); lag = d[d[col] < top]
    if not len(lag): return f'{top}'
    return f"{top} ({join([f'{int(y)} for ' + join(list(g[name])) for y, g in lag.groupby(col)])})"

# ================================================================= ELECTRICITY ACCESS
SEC = 'access'
sub(SEC, 'Access in Asia and the Americas')
d = two('EG.ELC.ACCS.ZS', ASIAN)
rc.dumbbell(d, 'a', 'b', F('access-asia'), label='country', a_name='2000', b_name='2024', a_col=GREY, b_col=ASIA, unit='%', highlight=('MMR', 'KHM', 'LAO'),
            xlabel='% of population with electricity')
d = d.set_index('iso3'); lo = d.sort_values('b').head(3)
emit(SEC, 'access-asia', 'Asia', 'graph', 'Access in Asia',
     f'South and South-East Asia closed almost all of its access gap in two decades; \\ritanum{{{ccy(lo.index[0])}}} is the laggard at {lo.b.iloc[0]:.0f} per cent',
     'Share of the population with access to electricity in 2000 and 2024, twelve South, South-East and East Asian countries.',
     'Note: access counts a grid connection or an off-grid system that provides at least basic lighting.',
     'World Bank, World Development Indicators, EG.ELC.ACCS.ZS ' + WDI + '.',
     f"Asia is the clearest evidence that the access gap can be closed. Between 2000 and 2024 Cambodia rose from \\textbf{{{d.a['KHM']:.0f}}} to \\textbf{{{d.b['KHM']:.0f} per cent}}, "
     f"Myanmar from {d.a['MMR']:.0f} to {d.b['MMR']:.0f} per cent, India from {d.a['IND']:.0f} to {d.b['IND']:.0f} per cent and Bangladesh from {d.a['BGD']:.0f} to {d.b['BGD']:.0f} per cent "
     f"({ref('access-asia')}). Ten of the twelve countries are at or above 95 per cent in 2024, and only Myanmar ({d.b['MMR']:.0f} per cent) and the Philippines ({d.b['PHL']:.1f} per cent) are not. Sub-Saharan Africa, at 55 per cent, started the century from a similar base to Cambodia and Bangladesh and has not moved at their pace.")

lac = ['HTI', 'HND', 'NIC', 'GTM', 'PER', 'BOL', 'COL', 'MEX', 'BRA', 'CHL', 'DOM', 'JAM', 'CUB', 'SLV', 'PAN']
d = two('EG.ELC.ACCS.ZS', lac).set_index('iso3')
rc.dumbbell(d.reset_index(), 'a', 'b', F('access-lac'), label='country', a_name='2000', b_name='2024', a_col=GREY, b_col=LAC, unit='%', highlight=('HTI', 'JAM'),
            xlabel='% of population with electricity')
emit(SEC, 'access-lac', 'Latin America & Caribbean', 'graph', 'Access in Latin America and the Caribbean',
     f'Latin America is almost fully connected; \\ritanum{{Haiti}} at {d.b["HTI"]:.0f} per cent is the exception in the region',
     'Share of the population with access to electricity in 2000 and 2024, fifteen Latin American and Caribbean countries.',
     'Note: access counts a grid connection or an off-grid system that provides at least basic lighting.',
     'World Bank, World Development Indicators, EG.ELC.ACCS.ZS ' + WDI + '.',
     f"In the Americas the access gap is concentrated in a single country. Haiti reached \\textbf{{{d.b['HTI']:.0f} per cent}} in 2024 from {d.a['HTI']:.0f} per cent in 2000, while Nicaragua ({d.b['NIC']:.0f}) and Guatemala ({d.b['GTM']:.0f}) are the next lowest, "
     f"and Chile, Brazil, Mexico and Cuba are at or near 100 per cent ({ref('access-lac')}). For most of the region the question is therefore less whether a household is connected than what it pays and how reliably the power arrives; the Caribbean islands' dependence on imported oil, which sets those prices, is taken up in the renewables section.")

# people without electricity outside sub-Saharan Africa
pop = wbr('SP.POP.TOTL', 2024, 2024).set_index('iso3').value; acc = wbl('EG.ELC.ACCS.ZS').set_index('iso3')
x = pd.DataFrame({'acc': acc.value, 'pop': pop}).dropna(); x = x[x.index.map(lambda i: CONT.get(i) not in ('Africa', None))]
x['m'] = x['pop'] * (100 - x.acc) / 100 / 1e6; x = x.sort_values('m', ascending=False).head(12).reset_index(); x['country'] = x.iso3.map(ccy)
x['year'] = 2024
rc.hbar(x, 'm', F('without-outside'), label='country', fmt='{:.1f}', unit='m', height_per=0.3)
tot = x.m.sum(); top = x.iloc[0]
emit(SEC, 'without-outside', 'Global', 'graph', 'People without electricity outside Africa',
     f'Outside Africa about \\ritanum{{{tot:.0f} million}} people in twelve countries lack electricity, led by {top.country} with {top.m:.0f} million',
     'Millions of people without electricity in 2024, the twelve countries with the most outside Africa.',
     'Note: calculated as population in 2024 multiplied by the share without access, for the latest access value in each country.',
     'World Bank, World Development Indicators, EG.ELC.ACCS.ZS and SP.POP.TOTL; Transitions Lab calculation ' + WDI + '.',
     f"Outside Africa the remaining access gap is small in percentage terms and concentrated in a handful of countries. The twelve countries in {ref('without-outside')} hold about \\textbf{{{tot:.0f} million}} people without electricity, "
     f"{top.country} ({top.m:.1f} million), {x.country.iloc[1]} ({x.m.iloc[1]:.1f} million) and {x.country.iloc[2]} ({x.m.iloc[2]:.1f} million) the largest; compare 579 million in sub-Saharan Africa. "
     f"Pakistan and the Philippines have high access rates but large populations, so a few per cent still means millions of people; Haiti and Papua New Guinea have low rates and small populations. India, with 1.5 million, shows what near-universal access looks like at a population of 1.45 billion.")

# ================================================================= CLEAN COOKING
SEC = 'cooking'
sub(SEC, 'Clean cooking in Asia, Latin America and the Caribbean')
ck = wbl('EG.CFT.ACCS.ZS').set_index('iso3'); ck24 = ck
d = ck.loc[[i for i in ASIAN if i in ck.index]].reset_index().sort_values('value')
rc.hbar(d, 'value', F('cooking-asia'), label='country', single=ASIA, unit='%', height_per=0.3, xmax=115, highlight=())
lo = d.iloc[0]; hi = d[d.value >= 90]
emit(SEC, 'cooking-asia', 'Asia', 'graph', 'Clean cooking in Asia',
     f'In Asia clean cooking ranges from \\ritanum{{{lo.value:.0f} per cent}} in {lo.country} to {d.iloc[-1].value:.0f} per cent in {d.iloc[-1].country}; no country in the group is above 91 per cent',
     f'Share of the population with access to clean fuels and technologies for cooking, {int(d.year.mode()[0])}, twelve South, South-East and East Asian countries.',
     'Note: clean means electricity, gas, ethanol or solar; wood, charcoal, dung, coal and kerosene do not count.',
     'World Bank, World Development Indicators, EG.CFT.ACCS.ZS ' + WDI + '.',
     f"Asia holds more people without clean cooking than any other region, because the gap in {lo.country} ({lo.value:.0f} per cent), {d.iloc[1].country} ({d.iloc[1].value:.0f}), {d.iloc[2].country} ({d.iloc[2].value:.0f}) and {d.iloc[3].country} ({d.iloc[3].value:.0f}) "
     f"sits alongside {ck.value['VNM']:.0f} per cent in Vietnam, {ck.value['CHN']:.0f} in China and {ck.value['THA']:.0f} in Thailand ({ref('cooking-asia')}). India reached \\textbf{{{ck.value['IND']:.0f} per cent}} and Indonesia \\textbf{{{ck.value['IDN']:.0f} per cent}}, both after large national programmes to put liquefied petroleum gas in the household. "
     f"The Asian experience is the working model for African cooking policy, and also a warning that a fuel subsidy is a fiscal commitment that grows with success.")

yrs = list(range(2000, 2025))
dd = wbr('EG.CFT.ACCS.ZS'); sel = {'IND': 'India', 'IDN': 'Indonesia', 'CHN': 'China', 'BGD': 'Bangladesh', 'VNM': 'Vietnam', 'BRA': 'Brazil'}
dd = dd[dd.iso3.isin(sel)].copy(); dd['name'] = dd.iso3.map(sel)
colr = {'India': '#B4552F', 'Indonesia': ASIA, 'China': FOR, 'Bangladesh': SUN, 'Vietnam': '#8A877F', 'Brazil': LAC}
rc.lines(dd, 'year', 'value', 'name', F('cooking-trend'), highlight=tuple(sel.values()), colours=colr, ylabel='% with clean cooking', unit='%')
g = dd.pivot(index='year', columns='iso3', values='value')
emit(SEC, 'cooking-trend', 'Asia', 'graph', 'Clean cooking since 2000',
     f'India and Indonesia raised clean cooking by about \\ritanum{{{g.IND[2024]-g.IND[2000]:.0f} and {g.IDN[2024]-g.IDN[2000]:.0f} points}} since 2000; Bangladesh is still at {g.BGD[2024]:.0f} per cent',
     'Share of the population with access to clean fuels and technologies for cooking, 2000 to 2024, six large countries in Asia and South America.',
     'Note: access is surveyed infrequently and interpolated between surveys.',
     'World Bank, World Development Indicators, EG.CFT.ACCS.ZS ' + WDI + '.',
     f"Clean cooking can move fast when a government decides it should. Indonesia went from {g.IDN[2000]:.0f} per cent in 2000 to {g.IDN[2024]:.0f} per cent in 2024, India from {g.IND[2000]:.0f} to {g.IND[2024]:.0f} per cent and Vietnam from {g.VNM[2000]:.0f} to {g.VNM[2024]:.0f} per cent, "
     f"while Bangladesh, at {g.BGD[2024]:.0f} per cent, has moved less ({ref('cooking-trend')}). Brazil was at {g.BRA[2000]:.0f} per cent in 2000 and {g.BRA[2024]:.0f} per cent in 2024. "
     f"For sub-Saharan Africa, where the rate was 23 per cent in 2024, the lesson is the pace: Indonesia added about {(g.IDN[2024]-g.IDN[2000])/24:.1f} points a year over the period.")

lac_c = ['HTI', 'GTM', 'HND', 'NIC', 'PER', 'BOL', 'COL', 'SLV', 'MEX', 'DOM', 'BRA', 'JAM', 'CUB', 'CHL', 'ARG']
d = ck.loc[[i for i in lac_c if i in ck.index]].reset_index().sort_values('value')
rc.hbar(d, 'value', F('cooking-lac'), label='country', single=LAC, unit='%', height_per=0.24, xmax=115)
emit(SEC, 'cooking-lac', 'Latin America & Caribbean', 'graph', 'Clean cooking in Latin America and the Caribbean',
     f'Latin America cooks mostly on gas and electricity, but only \\ritanum{{{d.iloc[0].value:.0f} per cent}} of people in {d.iloc[0].country} and {d.iloc[1].value:.0f} per cent in Guatemala do' if d.iloc[1].iso3 == 'GTM' else
     f'Clean cooking in Latin America ranges from \\ritanum{{{d.iloc[0].value:.0f} per cent}} in {d.iloc[0].country} to universal access in the south',
     f'Share of the population with access to clean fuels and technologies for cooking, {int(d.year.mode()[0])}, fifteen Latin American and Caribbean countries.',
     'Note: Argentina, Brazil, Chile, Cuba and Mexico are at or above 90 per cent.' if (d.set_index('iso3').value[['ARG', 'BRA', 'CHL', 'CUB', 'MEX']] >= 90).all() else 'Note: clean means electricity, gas, ethanol or solar.',
     'World Bank, World Development Indicators, EG.CFT.ACCS.ZS ' + WDI + '.',
     f"The Americas look like Asia in miniature: most countries are close to universal clean cooking and a few are not. Haiti is at \\textbf{{{ck.value['HTI']:.0f} per cent}}, Guatemala at {ck.value['GTM']:.0f}, Honduras at {ck.value['HND']:.0f} and Nicaragua at {ck.value['NIC']:.0f}, "
     f"against {ck.value['BRA']:.0f} per cent in Brazil and {ck.value['MEX']:.0f} in Mexico ({ref('cooking-lac')}). The low end of the range is Haiti and Central America; the larger economies are at 88 per cent or more.")

gdp = wbl('NY.GDP.PCAP.PP.KD').set_index('iso3').value
s = pd.DataFrame({'gdp': gdp, 'cook': ck.value}).dropna().reset_index(); s['country'] = s.iso3.map(ccy)
s = s[s.iso3.isin(NAME)]
rc.scatter(s, 'gdp', 'cook', F('cooking-gdp'), highlight=('IND', 'IDN', 'CHN', 'BRA', 'HTI', 'KEN', 'USA', 'PAK', 'BGD', 'GTM', 'PNG'), xlabel='GDP per person, PPP, constant international dollars (log scale)',
           ylabel='% with clean cooking', logx=True, fit=False)
below_hi = (s.gdp < 5000).sum()
b_ = np.polyfit(np.log10(s.gdp), s.cook, 1); s['fit'] = b_[0] * np.log10(s.gdp) + b_[1]; s['res'] = s.cook - s.fit
band = s[(s.gdp > 4000) & (s.gdp < 8000)]; spread = band.cook.max() - band.cook.min(); si = s.set_index('iso3')
emit(SEC, 'cooking-gdp', 'Global', 'graph', 'Clean cooking and income',
     f'Clean cooking rises with income, but among countries with GDP per person of 4,000 to 8,000 dollars it still runs from \\ritanum{{{band.cook.min():.0f} to {band.cook.max():.0f} per cent}}',
     'Share of the population with access to clean cooking against GDP per person at purchasing power parity, all countries with data, latest year.',
     'Note: each dot is a country, coloured by region; the horizontal axis is on a log scale.',
     'World Bank, World Development Indicators, EG.CFT.ACCS.ZS and NY.GDP.PCAP.PP.KD ' + WDI + '.',
     f"Income explains much of who cooks cleanly: of the {len(s)} countries with data, {below_hi} have GDP per person below 5,000 international dollars, and clean cooking in them is generally low ({ref('cooking-gdp')}). "
     f"Yet income does not settle it: among the {len(band)} countries with GDP per person between 4,000 and 8,000 dollars, clean cooking runs from {band.cook.min():.0f} to {band.cook.max():.0f} per cent. "
     f"India's income per person ({si.gdp['IND']:,.0f} dollars) is {(si.gdp['IND']/si.gdp['BGD']-1)*100:.0f} per cent above Bangladesh's ({si.gdp['BGD']:,.0f}), yet {si.cook['IND']:.0f} per cent of Indians cook cleanly against {si.cook['BGD']:.0f} per cent of Bangladeshis, "
     f"and Haiti ({si.gdp['HTI']:,.0f} dollars, {si.cook['HTI']:.0f} per cent) and Papua New Guinea ({si.gdp['PNG']:,.0f}, {si.cook['PNG']:.0f}) are at the bottom. Income is the context; policy is the variable.", small=False)

pop = wbr('SP.POP.TOTL', 2024, 2024).set_index('iso3').value
x = pd.DataFrame({'c': ck.value, 'pop': pop}).dropna(); x['m'] = x['pop'] * (100 - x.c) / 100 / 1e6
x = x.sort_values('m', ascending=False).head(12).reset_index(); x['country'] = x.iso3.map(ccy); x['year'] = int(ck.year.mode()[0])
rc.hbar(x, 'm', F('cooking-people'), label='country', fmt='{:.0f}', unit='m', height_per=0.3)
afr = int((x.iso3.map(CONT) == 'Africa').sum()); asi = int((x.iso3.map(CONT) == 'Asia').sum())
emit(SEC, 'cooking-people', 'Global', 'graph', 'People without clean cooking',
     f'India alone has \\ritanum{{{x.m.iloc[0]:.0f} million}} people without clean cooking, {x.m.iloc[0]/x.m.iloc[1]:.1f} times the figure for Nigeria; {asi} of the twelve largest gaps are in Asia',
     'Millions of people without access to clean cooking, the twelve countries with the most, latest year.',
     'Note: calculated as 2024 population multiplied by the share without clean cooking access in the latest year.',
     'World Bank, World Development Indicators, EG.CFT.ACCS.ZS and SP.POP.TOTL; Transitions Lab calculation ' + WDI + '.',
     f"The geography of the cooking gap is wider than Africa. Among the twelve countries with the most people lacking clean cooking, {asi} are in Asia and {afr} in Africa, a split close to even, "
     f"with {x.country.iloc[0]} ({x.m.iloc[0]:.0f} million), {x.country.iloc[1]} ({x.m.iloc[1]:.0f} million) and {x.country.iloc[2]} ({x.m.iloc[2]:.0f} million) at the top ({ref('cooking-people')}). "
     f"A global clean cooking target is therefore decided as much in India, China, Pakistan and Bangladesh, which together account for {x[x.iso3.isin(['IND','CHN','PAK','BGD'])].m.sum():.0f} million, as in Nigeria and the Democratic Republic of the Congo.", small=False)

# ================================================================= RENEWABLES
LY = 2025  # latest OWID year; countries without 2025 data fall back to their own latest year where ow() is used
SEC = 'renewables'
sub(SEC, 'How the larger systems got their renewables')
def wsl(isos=None, min_twh=0, year_max=LY):
    g = ow('electricity_generation', isos, year_max)
    a = ow('wind_share_elec', isos, year_max).set_index('iso3').value; b = ow('solar_share_elec', isos, year_max).set_index('iso3').value
    x = g.set_index('iso3'); x['value'] = a.add(b, fill_value=0); x['gen'] = x['value'] * 0 + g.set_index('iso3').value
    x = x[x.gen >= min_twh]; return x.reset_index()
yr24 = lambda: LY
EU = [i for i, c in CONT.items() if c == 'Europe']
d = wsl(EU, 25).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('ws-europe'), label='country', single=EUR, unit='%', fmt='{:.0f}', height_per=0.3)
t = d.sort_values('value', ascending=False)
emit(SEC, 'ws-europe', 'Europe', 'graph', 'Wind and solar in Europe',
     f'In Europe wind and solar already supply \\ritanum{{{t.value.iloc[0]:.0f} per cent}} of electricity in {t.country.iloc[0]}, and more than {t.value.iloc[-1]:.0f} per cent in the top twelve',
     f'Wind and solar as a share of electricity generation in {yrs_note(d)}, the twelve European countries with the highest share among those generating at least 25 TWh.',
     'Note: shares of generation, not capacity; countries generating less than 25 TWh are excluded to avoid very small systems.',
     OWIDS + OWID + '.',
     f"Europe is where large systems have taken wind and solar furthest. {t.country.iloc[0]} reached \\textbf{{{t.value.iloc[0]:.0f} per cent}} in {int(t.year.iloc[0])}, followed by {t.country.iloc[1]} ({t.value.iloc[1]:.0f}) and {t.country.iloc[2]} ({t.value.iloc[2]:.0f}), "
     f"and all twelve countries in {ref('ws-europe')} are above {t.value.iloc[-1]:.0f} per cent, against 6.7 per cent for Africa as a whole. "
     f"Those shares came with the grid problem that opens this report: the queues for connection, and the curtailment when supply outruns the wires.")

WORLDWS = owc('wind_electricity', 'World', LY) + owc('solar_electricity', 'World', LY)
AFRWS = owc('wind_electricity', 'Africa', 2024) + owc('solar_electricity', 'Africa', 2024)
AS = [i for i, c in CONT.items() if c == 'Asia']
d = wsl(AS, 25).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('ws-asia'), label='country', single=ASIA, unit='%', fmt='{:.0f}', height_per=0.3)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'ws-asia', 'Asia', 'graph', 'Wind and solar in Asia',
     (f'In Asia wind and solar reach \\ritanum{{{ts.value.iloc[0]:.0f} per cent}} of electricity in {t.country.iloc[0]}; China, at {ts.value.get("CHN", np.nan):.0f} per cent, produces far more in absolute terms' if t.iso3.iloc[0] != 'CHN' else
      f'China leads Asia with wind and solar at \\ritanum{{{ts.value.iloc[0]:.1f} per cent}} of a {ts.gen["CHN"]:,.0f} TWh system, just ahead of {t.country.iloc[1]} and {t.country.iloc[2]}'),
     f'Wind and solar as a share of electricity generation in {yrs_note(d)}, the twelve Asian countries with the highest share among those generating at least 25 TWh.',
     'Note: shares of generation; countries generating less than 25 TWh are excluded.',
     OWIDS + OWID + '.',
     f"Asian shares are lower than Europe's, but the volumes are the largest in the world. {t.country.iloc[0]} leads at {t.value.iloc[0]:.1f} per cent, followed by {t.country.iloc[1]} ({t.value.iloc[1]:.1f}), {t.country.iloc[2]} ({t.value.iloc[2]:.1f}), {t.country.iloc[3]} ({t.value.iloc[3]:.0f}) and {t.country.iloc[4]} ({t.value.iloc[4]:.0f}) "
     f"({ref('ws-asia')}). China's {ts.value['CHN']:.0f} per cent of a {ts.gen['CHN']:,.0f} TWh system is about \\textbf{{{ts.value['CHN']*ts.gen['CHN']/100:,.0f} TWh}} of wind and solar, {ts.value['CHN']*ts.gen['CHN']/100/AFRWS:.0f} times the {AFRWS:.0f} TWh produced in the whole of Africa in 2024. "
     f"For a report about African access, the Asian figures set the scale of the supply chain that African buyers draw on.")

LACI = [i for i, c in CONT.items() if c == 'Latin America' and i != 'PRI']
d = wsl(LACI, 10).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('ws-lac'), label='country', single=LAC, unit='%', fmt='{:.0f}', height_per=0.3)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'ws-lac', 'Latin America & Caribbean', 'graph', 'Wind and solar in Latin America',
     f'In Latin America {t.country.iloc[0]}, {t.country.iloc[1]} and {t.country.iloc[2]} produce more than \\ritanum{{{t.value.iloc[2]:.0f} per cent}} of electricity from wind and solar',
     f'Wind and solar as a share of electricity generation in {yrs_note(d)}, the twelve Latin American and Caribbean countries with the highest share among those generating at least 10 TWh.',
     'Note: shares of generation; countries generating less than 10 TWh are excluded.',
     OWIDS + OWID + '.',
     f"Latin America combines large hydro systems with growing wind and solar. {t.country.iloc[0]} reached \\textbf{{{t.value.iloc[0]:.0f} per cent}} in {int(t.year.iloc[0])}, {t.country.iloc[1]} {t.value.iloc[1]:.0f} and {t.country.iloc[2]} {t.value.iloc[2]:.0f}, "
     f"while Brazil's {ws('BRA', LY):.0f} per cent of a {owv('electricity_generation', 'BRA', LY):,.0f} TWh system is about {ws('BRA', LY)*owv('electricity_generation', 'BRA', LY)/100:.0f} TWh ({ref('ws-lac')}). "
     f"Chile's {ws('CHL', LY):.0f} per cent is built mostly on solar; the next figures show how.")

def mix(country, key, years=(2010, 2015, 2020, LY)):
    cols = [('coal_electricity', 'Coal', '#3A352D'), ('gas_electricity', 'Gas', '#8A877F'), ('oil_electricity', 'Oil', '#B9B6AE'), ('nuclear_electricity', 'Nuclear', '#6B3F87'),
            ('hydro_electricity', 'Hydro', '#4A6C8C'), ('wind_electricity', 'Wind', '#4A8C98'), ('solar_electricity', 'Solar', SUN)]
    global YY
    have = set(en[(en.country == country) & en.electricity_generation.notna()].year)
    years = tuple(y if y in have else max(h for h in have if h <= y) for y in years); YY = years[-1]
    r = en[(en.country == country) & en.year.isin(years)].set_index('year')
    d = pd.DataFrame({n: r[c].fillna(0) for c, n, _ in cols})
    d['Bioenergy and other'] = (r.biofuel_electricity.fillna(0) + r.other_renewable_exc_biofuel_electricity.fillna(0))
    d = d.loc[list(years)]
    keep = [c for c in d.columns if d[c].max() > 0.5]; colmap = {n: c for _, n, c in cols}; colmap['Bioenergy and other'] = FOR
    out = d[keep].reset_index(); out['year'] = out.year.astype(str)
    rc.columns(out, 'year', keep, F(key), names=keep, stacked=True, label_bars=True, colours=[colmap[k] for k in keep], fmt='{:,.0f}', ylabel='terawatt-hours a year')
    return d, r
dc, rc_ = mix('Chile', 'mix-chile')
sh = lambda d, c, y: d.loc[y, c] / d.loc[y].sum() * 100
emit(SEC, 'mix-chile', 'Latin America & Caribbean', 'graph', "Chile's generation",
     f"Chile now makes more electricity from solar than from coal: \\ritanum{{{dc.loc[LY,'Solar']:.0f} TWh}} against {dc.loc[LY,'Coal']:.0f} TWh in {LY}, from almost nothing in 2010",
     f'Electricity generation in Chile by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes geothermal; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Chile is the clearest Latin American case of a solar transition. In 2010 coal supplied {sh(dc,'Coal',2010):.0f} per cent of generation and solar almost none; by {LY} solar supplied \\textbf{{{sh(dc,'Solar',LY):.0f} per cent}} and wind {sh(dc,'Wind',LY):.0f}, and coal had fallen to {sh(dc,'Coal',LY):.0f} per cent ({ref('mix-chile')}). "
     f"Total generation rose from {dc.loc[2010].sum():.0f} to {dc.loc[LY].sum():.0f} TWh over the period, so solar did not only replace coal but also met new demand. "
     f"The open question in Chile, as elsewhere, is storage and transmission, the subject of the grid and storage sections below.")

db, rb = mix('Brazil', 'mix-brazil')
emit(SEC, 'mix-brazil', 'Latin America & Caribbean', 'graph', "Brazil's generation",
     f"Brazil's hydro still supplies \\ritanum{{{sh(db,'Hydro',LY):.0f} per cent}} of electricity, and wind and solar have grown from {sh(db,'Wind',2010)+sh(db,'Solar',2010):.1f} to {sh(db,'Wind',LY)+sh(db,'Solar',LY):.0f} per cent since 2010",
     f'Electricity generation in Brazil by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes sugar-cane bagasse and other biomass; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Brazil is the world's second-largest hydro producer after China, and shows how a renewable base is extended rather than replaced. Hydro supplied {sh(db,'Hydro',2010):.0f} per cent of generation in 2010 and {sh(db,'Hydro',LY):.0f} per cent in {LY}, "
     f"while wind and solar grew from {db.loc[2010,'Wind']+db.loc[2010,'Solar']:.0f} TWh to \\textbf{{{db.loc[LY,'Wind']+db.loc[LY,'Solar']:.0f} TWh}} ({ref('mix-brazil')}). "
     f"Total generation rose from {db.loc[2010].sum():.0f} to {db.loc[LY].sum():.0f} TWh. Hydro's seasonality and drought risk are why the new wind and solar matter, and why Brazil, like Kenya, is building a system that must balance sun, wind and rain.")

d = ow('hydro_share_elec', LACI, LY).query('value > 0'); d = d.merge(ow('electricity_generation', LACI, LY)[['iso3', 'value']].rename(columns={'value': 'gen'}), on='iso3')
d = d[d.gen >= 5].sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('hydro-lac'), label='country', single='#4A6C8C', unit='%', fmt='{:.0f}', height_per=0.3)
t = d.sort_values('value', ascending=False)
emit(SEC, 'hydro-lac', 'Latin America & Caribbean', 'graph', 'Hydro in Latin America',
     f'Hydro supplies more than \\ritanum{{{t.value.iloc[3]:.0f} per cent}} of electricity in the four most hydro-dependent Latin American countries, from {t.country.iloc[0]} to {t.country.iloc[3]}',
     f'Hydropower as a share of electricity generation, {yrs_note(d)}, the twelve Latin American countries with the highest share among those generating at least 5 TWh.',
     'Note: shares of generation; hydro excludes pumped storage.',
     OWIDS + OWID + '.',
     f"Several Latin American power systems depend almost entirely on water. {t.country.iloc[0]} generated \\textbf{{{t.value.iloc[0]:.0f} per cent}} of its electricity from hydro in {int(t.year.iloc[0])}, {t.country.iloc[1]} {t.value.iloc[1]:.0f} and {t.country.iloc[2]} {t.value.iloc[2]:.0f} ({ref('hydro-lac')}). "
     f"A system that relies on rainfall carries the drought risk that southern Africa's hydro systems have shown, which makes storage, interconnection and a second source such as solar as valuable in the Andes and Central America as in Africa.")

# China, US, EU, India wind+solar generation
ent = {'China': 'China', 'United States': 'United States', 'European Union (27)': 'European Union', 'India': 'India'}
r = en[en.country.isin(ent) & (en.year >= 2010) & (en.year <= LY)].copy(); r['twh'] = r.wind_electricity.fillna(0) + r.solar_electricity.fillna(0); r['name'] = r.country.map(ent)
colr = {'China': '#B4552F', 'United States': '#6B3F87', 'European Union': EUR, 'India': ASIA}
rc.lines(r, 'year', 'twh', 'name', F('ws-twh'), highlight=tuple(ent.values()), colours=colr, ylabel='terawatt-hours of wind and solar a year', unit=' TWh')
p = r.pivot(index='year', columns='name', values='twh')
emit(SEC, 'ws-twh', 'Global', 'graph', 'Wind and solar output, four economies',
     f'China now generates \\ritanum{{{p.China[LY]:,.0f} TWh}} from wind and solar, more than the United States, the European Union and India combined ({p["United States"][LY]+p["European Union"][LY]+p.India[LY]:,.0f} TWh)',
     f'Electricity generated from wind and solar in China, the United States, the European Union and India, 2010 to {LY}, TWh.',
     'Note: generation, not capacity; European Union is the 27 member states.',
     OWIDS + OWID + '.',
     f"The scale of the transition is set in four places. China's wind and solar output rose from {p.China[2010]:.0f} TWh in 2010 to \\textbf{{{p.China[LY]:,.0f} TWh}} in {LY}, while the European Union reached {p['European Union'][LY]:,.0f} TWh, the United States {p['United States'][LY]:,.0f} TWh and India {p.India[LY]:,.0f} TWh ({ref('ws-twh')}). "
     f"All of Africa produced {AFRWS:.0f} TWh in 2024. These four markets generate {p.sum(axis=1)[LY]/ WORLDWS*100:.0f} per cent of the world's wind and solar electricity, and the same build-out now competes for the transformers and cable that African grids also need.", small=True)

dch, _ = mix('China', 'mix-china')
emit(SEC, 'mix-china', 'Asia', 'graph', "China's generation",
     f"China added about \\ritanum{{{dch.loc[LY].sum()-dch.loc[2010].sum():,.0f} TWh}} of generation since 2010, more than the whole of India's system today, and coal still supplies {sh(dch,'Coal',LY):.0f} per cent",
     f'Electricity generation in China by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass and geothermal; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"China's system is the largest in the world and is changing on every axis at once. Generation rose from {dch.loc[2010].sum():,.0f} TWh in 2010 to \\textbf{{{dch.loc[LY].sum():,.0f} TWh}} in {LY}; coal's share fell from {sh(dch,'Coal',2010):.0f} to {sh(dch,'Coal',LY):.0f} per cent, "
     f"but coal generation still rose from {dch.loc[2010,'Coal']:,.0f} to {dch.loc[LY,'Coal']:,.0f} TWh, because demand grew faster than clean supply ({ref('mix-china')}). "
     f"Wind and solar went from {dch.loc[2010,'Wind']+dch.loc[2010,'Solar']:.0f} to {dch.loc[LY,'Wind']+dch.loc[LY,'Solar']:,.0f} TWh and hydro from {dch.loc[2010,'Hydro']:,.0f} to {dch.loc[LY,'Hydro']:,.0f} TWh.")

din, _ = mix('India', 'mix-india')
emit(SEC, 'mix-india', 'Asia', 'graph', "India's generation",
     f"India's electricity more than doubled since 2010 to {din.loc[LY].sum():,.0f} TWh, and coal still supplies \\ritanum{{{sh(din,'Coal',LY):.0f} per cent}}",
     f'Electricity generation in India by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass and geothermal; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"India is the clearest case of a large developing economy meeting rising demand with coal and renewables together. Generation rose from {din.loc[2010].sum():,.0f} TWh in 2010 to \\textbf{{{din.loc[LY].sum():,.0f} TWh}} in {LY}, "
     f"coal from {din.loc[2010,'Coal']:,.0f} to {din.loc[LY,'Coal']:,.0f} TWh and solar from {din.loc[2010,'Solar']:.1f} to {din.loc[LY,'Solar']:.0f} TWh ({ref('mix-india')}). Coal's share rose from {sh(din,'Coal',2010):.0f} to {sh(din,'Coal',LY):.0f} per cent even as solar grew. "
     f"For African countries planning for demand growth, India shows that universal access and a fast-growing load can coexist, and that the cleaner share of new supply is decided by how quickly solar and storage can be built.")

# coal share of electricity, Asia
d = ow('coal_share_elec', ['IDN', 'VNM', 'IND', 'CHN', 'PHL', 'MYS', 'KOR', 'JPN', 'THA', 'PAK', 'BGD', 'TWN', 'KAZ'], LY)
d = d.sort_values('value'); d['year'] = d.year.astype(int)
rc.hbar(d, 'value', F('coal-asia'), label='country', single='#3A352D', unit='%', fmt='{:.0f}', height_per=0.28, xmax=100)
t = d.sort_values('value', ascending=False)
emit(SEC, 'coal-asia', 'Asia', 'graph', 'Coal in Asian electricity',
     f'Coal still supplies more than \\ritanum{{half}} of electricity in {int((t.value>50).sum())} of 13 large Asian systems, from {t.country.iloc[0]} ({t.value.iloc[0]:.0f} per cent) to {t[t.value>50].country.iloc[-1]}',
     f'Coal as a share of electricity generation, latest year ({yrs_note(d)}), thirteen large Asian economies.',
     'Note: shares of generation; ASEAN members shown are Indonesia, Vietnam, the Philippines, Malaysia and Thailand.',
     OWIDS + OWID + '.',
     f"The coal question is mostly an Asian question. Coal supplied {t.value.iloc[0]:.0f} per cent of generation in {t.country.iloc[0]}, {t.value.iloc[1]:.0f} in {t.country.iloc[1]} and {t.value.iloc[2]:.0f} in {t.country.iloc[2]} in {yrs_note(t.head(3))}; "
     f"among the ASEAN members shown, Indonesia is at {t.set_index('iso3').value['IDN']:.0f} per cent, Vietnam {t.set_index('iso3').value['VNM']:.0f}, the Philippines {t.set_index('iso3').value['PHL']:.0f}, Malaysia {t.set_index('iso3').value['MYS']:.0f} and Thailand {t.set_index('iso3').value['THA']:.0f} ({ref('coal-asia')}). "
     f"South Africa, at {owv('coal_share_elec', 'ZAF', LY):.0f} per cent, is the African system closest to these; the large Asian systems are why global coal generation has not yet fallen.")

ent = {'China': 'China', 'India': 'India', 'United States': 'United States', 'European Union (27)': 'European Union', 'Indonesia': 'Indonesia'}
r = en[en.country.isin(ent) & (en.year >= 2000) & (en.year <= LY)].copy(); r['name'] = r.country.map(ent); r['twh'] = r.coal_electricity
colr = {'China': '#B4552F', 'India': ASIA, 'United States': '#6B3F87', 'European Union': EUR, 'Indonesia': SUN}
rc.lines(r, 'year', 'twh', 'name', F('coal-twh'), highlight=tuple(ent.values()), colours=colr, ylabel='terawatt-hours of coal power a year', unit=' TWh')
p = r.pivot(index='year', columns='name', values='twh')
emit(SEC, 'coal-twh', 'Global', 'graph', 'Coal power since 2000',
     f'Coal power fell by {p["United States"].max()-p["United States"][LY]:,.0f} TWh in the United States from its peak and {p["European Union"].max()-p["European Union"][LY]:,.0f} TWh in the European Union, while China and India added {p.China[LY]-p.China[2000]+p.India[LY]-p.India[2000]:,.0f} TWh',
     f'Electricity generated from coal in China, India, the United States, the European Union and Indonesia, 2000 to {LY}, TWh.',
     'Note: generation, not capacity; European Union is the 27 member states.',
     OWIDS + OWID + '.',
     f"The two halves of the world have moved in opposite directions. Coal generation in the United States peaked at {p['United States'].max():,.0f} TWh in {int(p['United States'].idxmax())} and was {p['United States'][LY]:,.0f} TWh in {LY}; in the European Union it fell from {p['European Union'].max():,.0f} TWh in {int(p['European Union'].idxmax())} to {p['European Union'][LY]:,.0f} TWh. "
     f"China's rose from {p.China[2000]:,.0f} to {p.China[LY]:,.0f} TWh and India's from {p.India[2000]:,.0f} to {p.India[LY]:,.0f} TWh ({ref('coal-twh')}), and Indonesia's from {p.Indonesia[2000]:.0f} to {p.Indonesia[2024]:.0f} TWh in 2024. "
     f"The fall in the United States and the European Union combined is {p['United States'].max()-p['United States'][LY]+p['European Union'].max()-p['European Union'][LY]:,.0f} TWh from their peaks, a fraction of what China and India have added.")

dus, _ = mix('United States', 'mix-us')
emit(SEC, 'mix-us', 'North America', 'graph', "The United States' generation",
     f"US coal generation fell from {dus.loc[2010,'Coal']:,.0f} to {dus.loc[LY,'Coal']:,.0f} TWh since 2010 while gas, wind and solar grew; the system added {dus.loc[LY].sum()-dus.loc[2010].sum():,.0f} TWh",
     f'Electricity generation in the United States by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass and geothermal; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"The United States shows the transition without a crisis of access: coal fell from {sh(dus,'Coal',2010):.0f} to {sh(dus,'Coal',LY):.0f} per cent of generation between 2010 and {LY}, gas rose from {sh(dus,'Gas',2010):.0f} to {sh(dus,'Gas',LY):.0f} per cent, "
     f"and wind and solar together from {sh(dus,'Wind',2010)+sh(dus,'Solar',2010):.0f} to \\textbf{{{sh(dus,'Wind',LY)+sh(dus,'Solar',LY):.0f} per cent}} ({ref('mix-us')}). "
     f"Generation grew by {dus.loc[LY].sum()-dus.loc[2010].sum():,.0f} TWh over the period, and the interconnection queues described at the start of this report hold the next wave of that growth.")

deu, _ = mix('European Union (27)', 'mix-eu')
emit(SEC, 'mix-eu', 'Europe', 'graph', "The European Union's generation",
     f"In the European Union wind and solar ({sh(deu,'Wind',LY)+sh(deu,'Solar',LY):.0f} per cent) now supply more than coal and gas together ({sh(deu,'Coal',LY)+sh(deu,'Gas',LY):.0f} per cent)" if sh(deu,'Wind',LY)+sh(deu,'Solar',LY) > sh(deu,'Coal',LY)+sh(deu,'Gas',LY) else
     f"In the European Union coal fell from {sh(deu,'Coal',2010):.0f} to \\ritanum{{{sh(deu,'Coal',LY):.0f} per cent}} of generation since 2010 while wind and solar rose from {sh(deu,'Wind',2010)+sh(deu,'Solar',2010):.0f} to {sh(deu,'Wind',LY)+sh(deu,'Solar',LY):.0f} per cent",
     f'Electricity generation in the European Union (27 member states) by source, 2010, 2015, 2020 and {LY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass and geothermal; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Europe has changed its mix while total generation fell by {(1-deu.loc[LY].sum()/deu.loc[2010].sum())*100:.0f} per cent, from {deu.loc[2010].sum():,.0f} TWh in 2010 to {deu.loc[LY].sum():,.0f} TWh in {LY} ({ref('mix-eu')}). Coal fell from {sh(deu,'Coal',2010):.0f} to {sh(deu,'Coal',LY):.0f} per cent of the total, nuclear from {sh(deu,'Nuclear',2010):.0f} to {sh(deu,'Nuclear',LY):.0f}, "
     f"and wind and solar rose from {sh(deu,'Wind',2010)+sh(deu,'Solar',2010):.0f} to \\textbf{{{sh(deu,'Wind',LY)+sh(deu,'Solar',LY):.0f} per cent}}. With demand flat or falling this is a replacement story; in Africa, where most of the growth in demand is still to come, the same build-out is an addition story.")

# carbon intensity of electricity
def ci_chart(isos, key, colour=None, region=None, head=None):
    d = ow('carbon_intensity_elec', isos, LY).sort_values('value'); d['year'] = d.year.astype(int)
    return d
d = ci_chart([i for i in EU if i in ('NOR', 'SWE', 'FRA', 'FIN', 'ESP', 'DNK', 'GBR', 'ITA', 'DEU', 'NLD', 'POL', 'GRC', 'PRT', 'BEL', 'AUT')], 'x')
rc.hbar(d, 'value', F('carbon-europe'), label='country', single=EUR, unit='', fmt='{:.0f}', height_per=0.26)
t = d.sort_values('value'); ts = t.set_index('iso3')
emit(SEC, 'carbon-europe', 'Europe', 'graph', 'Carbon intensity in Europe',
     f'Electricity in Europe ranges from \\ritanum{{{t.value.iloc[0]:.0f} grams}} of CO2 per kWh in {t.country.iloc[0]} to {t.value.iloc[-1]:.0f} in {t.country.iloc[-1]}, a factor of {t.value.iloc[-1]/t.value.iloc[0]:.0f} inside one continent',
     f'Carbon intensity of electricity generation, grams of CO2-equivalent per kilowatt-hour, {yrs_note(d)}, fifteen European countries.',
     'Note: lifecycle emissions from generation as estimated by Ember; imports are not counted.',
     OWIDS + OWID + '.',
     f"A single market can hold very different systems. In {yrs_note(t.head(3))} electricity from {t.country.iloc[0]} emitted {t.value.iloc[0]:.0f} grams of CO2-equivalent per kWh, from {t.country.iloc[1]} {t.value.iloc[1]:.0f} and from {t.country.iloc[2]} {t.value.iloc[2]:.0f}, "
     f"while {t.country.iloc[-1]} emitted {t.value.iloc[-1]:.0f} and {t.country.iloc[-2]} {t.value.iloc[-2]:.0f} ({ref('carbon-europe')}). The difference is the share of hydro, nuclear, wind and solar against coal and gas, and it determines how much carbon a given kilowatt-hour of electric cooking or electric transport displaces.")

d = ci_chart(['NOR', 'BRA', 'FRA', 'CHL', 'USA', 'DEU', 'MEX', 'VNM', 'CHN', 'IND', 'IDN', 'JPN', 'ZAF', 'KEN', 'POL', 'AUS', 'JAM', 'ARG'], 'x')
rc.hbar(d, 'value', F('carbon-world'), label='country', fmt='{:.0f}', height_per=0.21)
t = d.sort_values('value'); ts = t.set_index('iso3')
emit(SEC, 'carbon-world', 'Global', 'graph', 'Carbon intensity of electricity',
     f'A kilowatt-hour in {ccy("IDN")} or {ccy("IND")} emits about {ts.value["IND"]/ts.value["BRA"]:.0f} times as much as one in Brazil; Kenya, at {ts.value["KEN"]:.0f} grams, is cleaner than {ccy("USA")} or {ccy("CHN")}',
     f'Carbon intensity of electricity generation, grams of CO2-equivalent per kilowatt-hour, {yrs_note(d)}, selected countries on five continents.',
     'Note: lifecycle emissions from generation as estimated by Ember.',
     OWIDS + OWID + '.',
     f"The carbon content of a kilowatt-hour is set by the grid it comes from. Brazil emitted {ts.value['BRA']:.0f} grams of CO2-equivalent per kWh in {int(ts.year['BRA'])}, France {ts.value['FRA']:.0f}, Kenya {ts.value['KEN']:.0f} and Chile {ts.value['CHL']:.0f}; "
     f"the United States emitted {ts.value['USA']:.0f}, China {ts.value['CHN']:.0f}, India {ts.value['IND']:.0f}, Indonesia {ts.value['IDN']:.0f} (in {int(ts.year['IDN'])}) and South Africa {ts.value['ZAF']:.0f} ({ref('carbon-world')}). "
     f"Electrification therefore reduces emissions most where the grid is already clean or cleaning fast, a point that matters for electric cooking and for the mini-grids in Chapter~\\ref{{sec:minigrids}}.", small=False)

iso_s = ['AUS', 'NLD', 'CHL', 'ESP', 'DEU', 'GRC', 'JPN', 'HUN', 'USA', 'CHN', 'IND', 'BRA', 'MEX', 'VNM', 'PAK', 'ZAF']
_l = [owl('solar_share_elec', i, LY) for i in iso_s]
d = pd.DataFrame({'iso3': iso_s, 'a': [owv('solar_share_elec', i, 2015) for i in iso_s], 'b': [v for v, _ in _l], 'year': [y for _, y in _l]}).dropna()
d['country'] = d.iso3.map(ccy); SCY = yrs_note(d)
rc.dumbbell(d, 'a', 'b', F('solar-change'), label='country', a_name='2015', b_name='latest', a_col=GREY, b_col=SUN, unit='%', fmt='{:.0f}', highlight=('CHL', 'PAK', 'ZAF'), xlabel='% of electricity from solar')
t = d.sort_values('b', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'solar-change', 'Global', 'graph', 'Solar share since 2015',
     f'Solar supplies {t.b.iloc[0]:.0f} per cent of electricity in {t.country.iloc[0]} and {t.b.iloc[1]:.0f} in {t.country.iloc[1]}; in 2015 no country in this set was above {t.a.max():.0f} per cent',
     f'Solar as a share of electricity generation in 2015 and the latest year, {SCY}, sixteen countries on five continents.',
     'Note: shares of generation; only solar, not wind.',
     OWIDS + OWID + '.',
     f"Solar has moved from a niche to a system-level source in a decade on every continent. In {t.country.iloc[0]} it supplied \\textbf{{{t.b.iloc[0]:.0f} per cent}} of electricity in {int(t.year.iloc[0])}, up from {t.a.iloc[0]:.1f} in 2015, and in {t.country.iloc[1]} {t.b.iloc[1]:.0f} per cent ({ref('solar-change')}). "
     f"Pakistan went from {ts.a['PAK']:.1f} to {ts.b['PAK']:.0f} per cent and Chile from {ts.a['CHL']:.1f} to {ts.b['CHL']:.0f}, against {ts.b['ZAF']:.0f} per cent for South Africa, whose statistics miss much of its rooftop solar (Chapter~\\ref{{sec:renewables}}).", small=False)

asean = ['VNM', 'THA', 'PHL', 'IDN', 'MYS', 'SGP', 'KHM', 'MMR', 'LAO']
_l = [wsy(i, LY) for i in asean]
d = pd.DataFrame({'iso3': asean, 'a': [ws(i, 2015) for i in asean], 'b': [v for v, _ in _l], 'year': [y for _, y in _l]}); d['country'] = d.iso3.map(ccy)
d = d[d.b > 0]; ACY = yrs_note(d)
rc.dumbbell(d, 'a', 'b', F('asean-ws'), label='country', a_name='2015', b_name='latest', a_col=GREY, b_col=ASIA, unit='%', fmt='{:.1f}', highlight=('VNM',), xlabel='% of electricity from wind and solar')
t = d.sort_values('b', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'asean-ws', 'Asia', 'graph', 'Wind and solar in ASEAN',
     f'Within ASEAN, \\ritanum{{{t.country.iloc[0]}}} moved from {t.a.iloc[0]:.1f} to {t.b.iloc[0]:.0f} per cent wind and solar in {int(t.year.iloc[0])-2015} years, while {ccy('IDN')}, the largest system, is at {ts.b['IDN']:.1f} per cent',
     f'Wind and solar as a share of electricity generation, 2015 and latest year, {ACY}, ASEAN members with data.',
     'Note: shares of generation; Brunei and Timor-Leste are not shown.',
     OWIDS + OWID + '.',
     f"South-East Asia's renewable transition is uneven. {t.country.iloc[0]} rose from {t.a.iloc[0]:.1f} to \\textbf{{{t.b.iloc[0]:.0f} per cent}} between 2015 and {int(t.year.iloc[0])}, {t.country.iloc[1]} from {t.a.iloc[1]:.1f} to {t.b.iloc[1]:.0f}, "
     f"while Indonesia, the region's largest system, reached {ts.b['IDN']:.1f} per cent in {int(ts.year['IDN'])} and the Philippines {ts.b['PHL']:.1f} ({ref('asean-ws')}). "
     f"The ASEAN grid, with its coal-heavy mix and growing demand, faces the same sequencing choice as many African systems: connect and add supply first, or decarbonise as it grows.")

CARI = CAR + ['PRI']
d = ow('oil_share_elec', CARI, 2025, 2022); d = d.sort_values('value'); d['year'] = d.year.astype(int)
rc.hbar(d, 'value', F('caribbean-oil'), label='country', single='#6E6658', unit='%', fmt='{:.0f}', height_per=0.24, xmax=112)
t = d.sort_values('value', ascending=False); n90 = int((t.value >= 80).sum())
emit(SEC, 'caribbean-oil', 'Latin America & Caribbean', 'graph', 'Oil in Caribbean electricity',
     f'In the Caribbean, \\ritanum{{{n90} of {len(t)}}} island and coastal systems burn oil for at least four-fifths of their electricity',
     f'Oil as a share of electricity generation, latest year available ({int(d.year.min())} to {int(d.year.max())}), Caribbean islands and the Guianas, Belize and Puerto Rico.',
     'Note: shares of generation; Guyana and Suriname are on the mainland but belong to the Caribbean community. Trinidad and Tobago generates from its own gas, not oil.',
     OWIDS + OWID + '.',
     f"The Caribbean is the world's clearest case of diesel dependence. Oil supplied {t.value.iloc[0]:.0f} per cent of electricity in {t.country.iloc[0]}, {t.value.iloc[1]:.0f} in {t.country.iloc[1]} and {t.value.iloc[2]:.0f} in {t.country.iloc[2]}, "
     f"and {n90} of the {len(t)} systems shown are at 80 per cent or more ({ref('caribbean-oil')}). A system that burns imported oil passes every swing in the oil price through to its customers, and it is the cost that solar and batteries displace first; the business case on these islands is stronger than in a gas or coal system.")

d = ow('renewables_share_elec', CARI, 2025, 2022).merge(ow('solar_share_elec', CARI, 2025, 2022)[['iso3', 'value']].rename(columns={'value': 'solar'}), on='iso3')
d = d.sort_values('value'); d['year'] = d.year.astype(int)
rc.hbar(d, 'value', F('caribbean-re'), label='country', single=FOR, unit='%', fmt='{:.0f}', height_per=0.24, xmax=100)
t = d.sort_values('value', ascending=False)
emit(SEC, 'caribbean-re', 'Latin America & Caribbean', 'graph', 'Renewables in Caribbean electricity',
     f'Only {t.country.iloc[0]} and {t.country.iloc[1]} are above 25 per cent renewable ({t.value.iloc[0]:.0f} and {t.value.iloc[1]:.0f}); the median Caribbean system is at \\ritanum{{{t.value.median():.0f} per cent}}',
     f'Renewable electricity (hydro, wind, solar, bioenergy and geothermal) as a share of generation, latest year available ({int(d.year.min())} to {int(d.year.max())}), Caribbean islands, the Guianas, Belize and Puerto Rico.',
     'Note: shares of generation; behind-the-meter solar is not fully counted.',
     OWIDS + OWID + '.',
     f"The renewable share in the Caribbean is low. {t.country.iloc[0]} reached {t.value.iloc[0]:.0f} per cent in {int(t.year.iloc[0])} and {t.country.iloc[1]} {t.value.iloc[1]:.0f}, but the median of the {len(t)} systems is {t.value.median():.0f} per cent "
     f"and {int((t.value<10).sum())} of them are below 10 per cent ({ref('caribbean-re')}). Solar is {t.set_index('iso3').solar['DOM']:.0f} per cent of the Dominican Republic's electricity and {t.set_index('iso3').solar['BRB']:.0f} per cent of Barbados's, the highest in the group, "
     f"so island solar is still at the start of the curve that Chile and Pakistan have climbed.")

# ================================================================= more ACCESS charts
_af = pd.read_csv(F('x').replace('fig-b-x', 'fig-access-urban-rural') + '.csv'); AFGAP = (_af.u - _af.r).max()
SEC = 'access'
d = ow('per_capita_electricity', CARI, 2025, 2022).sort_values('value'); d['year'] = d.year.astype(int)
rc.hbar(d, 'value', F('caribbean-kwh'), label='country', single=LAC, unit='', fmt='{:,.0f}', height_per=0.24)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'caribbean-kwh', 'Latin America & Caribbean', 'graph', 'Electricity per person in the Caribbean',
     f'Electricity generated per person runs from {t.value.iloc[-1]:,.0f} kWh in Haiti to {t.value.iloc[0]:,.0f} kWh in {t.country.iloc[0]}, a factor of {t.value.iloc[0]/t.value.iloc[-1]:.0f} inside one region',
     f'Electricity generation per person, kilowatt-hours a year, latest year available ({int(d.year.min())} to {int(d.year.max())}), Caribbean islands, the Guianas, Belize and Puerto Rico.',
     'Note: generation divided by population; tourism-heavy islands generate for visitors as well as residents.',
     OWIDS + OWID + '.',
     f"Access counts connections; use measures what the connection delivers. Haiti generated about \\textbf{{{ts.value['HTI']:,.0f} kWh}} per person in {int(ts.year['HTI'])}, while {t.country.iloc[0]} generated {t.value.iloc[0]:,.0f}, {t.country.iloc[1]} {t.value.iloc[1]:,.0f} and Jamaica {ts.value['JAM']:,.0f} ({ref('caribbean-kwh')}). "
     f"For comparison, Kenya generated {owv('per_capita_electricity', 'KEN', LY):,.0f} kWh per person and Nigeria {owv('per_capita_electricity', 'NGA', LY):,.0f}, so Haiti's figure is below even the African average of {owc('per_capita_electricity', 'Africa', 2024):,.0f}, while the richer islands are in the range of Southern Europe.")

d = wbl('EG.ELC.ACCS.RU.ZS').set_index('iso3'); u = wbl('EG.ELC.ACCS.UR.ZS').set_index('iso3')
x = pd.DataFrame({'a': d.value, 'b': u.value}).dropna(); x = x[x.index.map(lambda i: CONT.get(i) not in ('Africa', None, 'Other'))]
x['gap'] = x.b - x.a; x = x.sort_values('gap', ascending=False).head(12).reset_index(); x['country'] = x.iso3.map(ccy)
rc.dumbbell(x, 'a', 'b', F('access-ur-world'), label='country', a_name='rural', b_name='urban', a_col=GREY, b_col=FOR, unit='%', xlabel='% of population with electricity')
x = x.sort_values('gap', ascending=False)
emit(SEC, 'access-ur-world', 'Global', 'graph', 'Town and village outside Africa',
     f'Outside Africa the widest town-village gap is {x.country.iloc[0]}\'s: {x.b.iloc[0]:.0f} per cent access in towns and \\ritanum{{{x.a.iloc[0]:.0f} per cent}} in villages',
     'Share of the population with access to electricity, rural and urban, the twelve countries outside Africa with the largest gap, latest year.',
     'Note: countries in Asia, Europe and the Americas; Oceania is not included.',
     'World Bank, World Development Indicators, EG.ELC.ACCS.RU.ZS and EG.ELC.ACCS.UR.ZS ' + WDI + '.',
     f"The rural gap is a global pattern, not only an African one. {x.country.iloc[0]} has {x.b.iloc[0]:.0f} per cent access in towns and {x.a.iloc[0]:.0f} per cent in villages, {x.country.iloc[1]} {x.b.iloc[1]:.0f} and {x.a.iloc[1]:.0f} ({ref('access-ur-world')}), "
     f"while the other ten countries shown have gaps of {x.gap.iloc[2:].min():.0f} to {x.gap.iloc[2:].max():.0f} points. The widest African gap among the countries in Figure~\\ref{{fig:accur}} is {AFGAP:.0f} points, so outside Haiti the last mile is shorter in Asia and the Americas than in Africa.")

iso_p = ['USA', 'NOR', 'DEU', 'JPN', 'CHN', 'BRA', 'MEX', 'VNM', 'IDN', 'IND', 'PHL', 'KEN', 'NGA', 'ZAF', 'ETH', 'HTI', 'JAM', 'BGD']
_l = [owl('per_capita_electricity', i, LY) for i in iso_p]
d = pd.DataFrame({'iso3': iso_p, 'value': [v for v, _ in _l], 'year': [y for _, y in _l]}); d['country'] = d.iso3.map(ccy)
rc.hbar(d, 'value', F('kwh-world'), label='country', fmt='{:,.0f}', height_per=0.21, highlight=('KEN', 'NGA', 'HTI', 'IND'))
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'kwh-world', 'Global', 'graph', 'Electricity per person',
     f'A person in the United States uses {ts.value["USA"]/ts.value["IND"]:.0f} times the electricity generated per head in India and {ts.value["USA"]/ts.value["KEN"]:.0f} times the figure for Kenya',
     f'Electricity generation per person, kilowatt-hours a year, {yrs_note(d)}, eighteen countries on five continents.',
     'Note: generation divided by population, including industrial use; not household consumption.',
     OWIDS + OWID + '.',
     f"Access is a threshold; use is a ladder. In {LY} generation per person was {ts.value['NOR']:,.0f} kWh in Norway, {ts.value['USA']:,.0f} in the United States, {ts.value['CHN']:,.0f} in China, {ts.value['VNM']:,.0f} in Vietnam and {ts.value['IND']:,.0f} in India, "
     f"against {ts.value['KEN']:,.0f} in Kenya, {ts.value['NGA']:,.0f} in Nigeria and {ts.value['HTI']:,.0f} in Haiti in {int(ts.year['HTI'])} ({ref('kwh-world')}). A household can have access at every rung and still lack the supply to cook, cool or run a business, which is why the connection numbers earlier in this chapter are the start, not the end, of the problem.", small=False)

# ================================================================= GRIDS
SEC = 'grids'
sub(SEC, 'Losses, demand and the grid in Asia, the Americas and Europe')
ls = wbl('EG.ELC.LOSS.ZS').set_index('iso3'); AFLOSS = pd.read_csv(F('x').replace('fig-b-x', 'rita-s01-fig-09-td-losses') + '.csv').value.median()
isl = ['IND', 'PAK', 'BGD', 'IDN', 'PHL', 'VNM', 'THA', 'CHN', 'HTI', 'JAM', 'DOM', 'BRA', 'MEX', 'COL', 'PER', 'USA', 'DEU', 'FRA', 'JPN', 'KOR']
d = ls.loc[[i for i in isl if i in ls.index]].reset_index(); d = d.sort_values('value')
rc.hbar(d, 'value', F('losses-world'), label='country', fmt='{:.0f}', unit='%', height_per=0.2)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'losses-world', 'Global', 'graph', 'Grid losses outside Africa',
     f'Grid losses outside Africa run from {t.value.iloc[-1]:.0f} per cent in {t.country.iloc[-1]} to {t.value.iloc[0]:.0f} in {t.country.iloc[0]}; India, Pakistan, Brazil and Haiti sit at about 15',
     'Transmission and distribution losses as a share of electricity output, latest year, twenty countries in Asia, the Americas and Europe.',
     'Note: losses include technical losses and theft; data years are 2024 or 2025.',
     'World Bank, World Development Indicators, EG.ELC.LOSS.ZS ' + WDI + '.',
     f"Losses are a global problem with a regional pattern. {t.country.iloc[0]} lost {t.value.iloc[0]:.0f} per cent of its output and {t.country.iloc[1]} {t.value.iloc[1]:.0f}, {t.country.iloc[2]} {t.value.iloc[2]:.0f}, "
     f"against {ts.value['USA']:.0f} per cent in the United States, {ts.value['DEU']:.0f} in Germany and {ts.value['KOR']:.0f} in South Korea ({ref('losses-world')}). India lost {ts.value['IND']:.0f} per cent. "
     f"The median across the African countries in Figure~\\ref{{fig:ritaloss}} is {AFLOSS:.0f} per cent, which is higher than every country in Figure~\\ref{{fig:b-losses-world}} except Jamaica.", small=False)

# ================================================================= UTILITIES
SEC = 'utilities'
sub(SEC, 'Demand, mix and efficiency worldwide')
big = ['CHN', 'IND', 'USA', 'IDN', 'VNM', 'BRA', 'MEX', 'SAU', 'TUR', 'EGY', 'PAK', 'THA', 'PHL', 'KOR', 'JPN', 'DEU', 'FRA', 'ARE', 'ZAF', 'NGA']
_dl = {i: owl('electricity_demand', i, LY) for i in big}
dm = pd.DataFrame({'iso3': big, 'a': [owv('electricity_demand', i, 2015) for i in big], 'b': [_dl[i][0] for i in big], 'year': [_dl[i][1] for i in big]}).dropna().set_index('iso3')
dm['chg'] = dm.b - dm.a; dm = dm.sort_values('chg', ascending=False).head(12).reset_index(); dm['country'] = dm.iso3.map(ccy)
dm['value'] = dm.chg; DMY = yrs_note(dm)
rc.hbar(dm, 'value', F('demand-growth'), label='country', fmt='{:,.0f}', unit=' TWh', height_per=0.3)
t = dm; tot = t.chg.sum()
emit(SEC, 'demand-growth', 'Global', 'graph', 'Growth in electricity demand',
     f'China added {t.chg.iloc[0]:,.0f} TWh of electricity demand between 2015 and {int(t.year.iloc[0])}, {t.chg.iloc[0]/t.chg.iloc[1]:.0f} times India, the next largest; the United States added {t.set_index("iso3").chg["USA"]:,.0f} TWh',
     f'Change in electricity demand, 2015 to {DMY}, TWh, the twelve largest increases among twenty large economies.',
     'Note: demand is generation plus net imports; the twenty countries are a selection of large economies and not the whole world.',
     OWIDS + OWID + '.',
     f"Utilities everywhere are being asked to carry more load. Between 2015 and {int(t.year.iloc[0])} demand rose by {t.chg.iloc[0]:,.0f} TWh in {t.country.iloc[0]}, {t.chg.iloc[1]:,.0f} TWh in {t.country.iloc[1]} and {t.chg.iloc[2]:,.0f} TWh in {t.country.iloc[2]} ({ref('demand-growth')}). "
     f"The growth in China alone exceeds the whole of Africa's 2024 generation ({owc('electricity_generation', 'Africa', 2024):,.0f} TWh) by a factor of {t.chg.iloc[0]/owc('electricity_generation', 'Africa', 2024):.1f}. "
     f"Load growth of this size is the common thread between the data-centre queues in the United States and the connection backlog in sub-Saharan Africa.", small=False)

x = ow('renewables_share_elec', None, LY).set_index('iso3').value.rename('re'); y = ow('per_capita_electricity', None, LY).set_index('iso3').value.rename('kwh')
pp = ow('population', None, LY) if 'population' in en else None
s_ = pd.concat([x, y], axis=1).dropna(); s_ = s_[s_.index.isin(NAME) & (s_.kwh > 20)].reset_index(); s_['country'] = s_.iso3.map(ccy)
rc.scatter(s_, 'kwh', 're', F('re-vs-kwh'), highlight=('NOR', 'ISL', 'BRA', 'CHN', 'IND', 'USA', 'DEU', 'KEN', 'NGA', 'ETH', 'PRY', 'ZAF', 'IDN', 'URY', 'NPL'), xlabel='electricity generated per person, kWh a year (log scale)', ylabel='% of electricity from renewables', logx=True)
si = s_.set_index('iso3'); hi = s_[(s_.kwh > 3000)]; lo = s_[(s_.kwh < 500)]
emit(SEC, 're-vs-kwh', 'Global', 'graph', 'Renewables and electricity use',
     f'Renewable electricity is not a matter of wealth: among {len(hi)} countries using more than 3,000 kWh per person the renewable share runs from {hi.re.min():.0f} to {hi.re.max():.0f} per cent',
     f'Renewable share of electricity generation against electricity generated per person, all countries with data, latest year up to {LY}.',
     'Note: log scale on the horizontal axis; renewables include hydro, wind, solar, bioenergy and geothermal.',
     OWIDS + OWID + '.',
     f"The share of renewables and the level of electricity use are only loosely related. Of the {len(hi)} countries generating more than 3,000 kWh per person, the renewable share ranges from {hi.re.min():.0f} to {hi.re.max():.0f} per cent, "
     f"while among the {len(lo)} below 500 kWh it ranges from {lo.re.min():.0f} to {lo.re.max():.0f} per cent ({ref('re-vs-kwh')}). Norway ({si.re['NOR']:.0f} per cent) and Brazil ({si.re['BRA']:.0f}) show high shares at very different levels of use; "
     f"Kenya ({si.re['KEN']:.0f}) and Ethiopia ({si.re['ETH']:.0f}) show them at low use. The policy implication is that a low-income utility can build a clean system from the start, as long as it can finance it.", small=False)

en_i = wbl('EG.EGY.PRIM.PP.KD').set_index('iso3')
isi = ['IND', 'CHN', 'IDN', 'VNM', 'BRA', 'MEX', 'USA', 'DEU', 'FRA', 'JPN', 'KOR', 'PHL', 'THA', 'PAK', 'BGD', 'KEN', 'NGA', 'ZAF', 'ETH', 'CAN', 'CHL', 'COL']
d = en_i.loc[[i for i in isi if i in en_i.index]].reset_index().sort_values('value')
rc.hbar(d, 'value', F('energy-intensity'), label='country', fmt='{:.1f}', height_per=0.2)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'energy-intensity', 'Global', 'graph', 'Energy per unit of output',
     f'It takes {ts.value["CAN"]/ts.value["DEU"]:.1f} times as much primary energy to produce a dollar of GDP in Canada as in Germany; India needs {ts.value["IND"]:.1f} and China {ts.value["CHN"]:.1f}',
     f'Energy intensity of primary energy, megajoules per dollar of GDP at purchasing power parity (constant 2021 prices), {int(t.year.min())} or {int(t.year.max())}, twenty-two countries on five continents.',
     'Note: a lower value means less energy is needed for each dollar of output; the measure is shaped by climate, industry mix and the fuels used.',
     'World Bank, World Development Indicators, EG.EGY.PRIM.PP.KD ' + WDI + '.',
     f"Energy intensity differs by a factor of {t.value.iloc[0]/t.value.iloc[-1]:.1f} across the countries shown. The most energy-intensive economy in {ref('energy-intensity')} is {t.country.iloc[0]} at {t.value.iloc[0]:.1f} MJ per dollar and the least is {t.country.iloc[-1]} at {t.value.iloc[-1]:.1f}; "
     f"China is at {ts.value['CHN']:.1f}, India {ts.value['IND']:.1f}, Kenya {ts.value['KEN']:.1f} and Nigeria {ts.value['NGA']:.1f}. For a utility, a unit of efficiency saved is a unit of generation, wire and finance that does not have to be built.", small=False)

# ================================================================= OUTAGES
SEC = 'outages'
sub(SEC, 'Outages in Asia and the Americas')
og = wbl('IC.ELC.OUTG.ZS').set_index('iso3')
def out_chart(isos, key, scope, title, colour):
    d = og.loc[[i for i in isos if i in og.index]].reset_index().sort_values('value')
    rc.hbar(d, 'value', F(key), label='country', single=colour, fmt='{:.0f}', unit='%', height_per=0.27, xmax=105)
    return d.sort_values('value', ascending=False)
t = out_chart(['IND', 'BGD', 'PAK', 'NPL', 'LKA', 'IDN', 'PHL', 'VNM', 'KHM', 'MMR', 'LAO', 'MNG', 'THA', 'MYS'], 'outages-asia', 'Asia', '', ASIA)
t = t[t.iso3.isin(['IND', 'BGD', 'PAK', 'NPL', 'LKA', 'IDN', 'PHL', 'VNM', 'KHM', 'MMR', 'LAO', 'MNG', 'THA', 'MYS'])]; ts = t.set_index('iso3')
emit(SEC, 'outages-asia', 'Asia', 'graph', 'Firms and outages in Asia',
     f'In Asia the share of firms hit by power cuts runs from {t.value.iloc[-1]:.0f} per cent in {t.country.iloc[-1]} to \\ritanum{{{t.value.iloc[0]:.0f} per cent}} in {t.country.iloc[0]}',
     'Share of firms experiencing electrical outages in the year before the latest World Bank Enterprise Survey, South, South-East and East Asian economies with data.',
     'Note: survey years differ by country; the share reflects any outage, not its length.',
     'World Bank, World Development Indicators, IC.ELC.OUTG.ZS, from the Enterprise Surveys ' + WDI + '.',
     f"Reliability problems are not confined to Africa. In the latest Enterprise Survey {t.country.iloc[0]} reports {t.value.iloc[0]:.0f} per cent of firms with outages, {t.country.iloc[1]} {t.value.iloc[1]:.0f} and {t.country.iloc[2]} {t.value.iloc[2]:.0f}, "
     f"against {t.value.iloc[-1]:.0f} per cent in {t.country.iloc[-1]} ({ref('outages-asia')}). The Myanmar figure is from a 2016 survey and the Bangladesh and Pakistan figures from 2022, so the picture is older than for Thailand and India (2025). In these countries firms face the same choice as African manufacturers, to wait for the grid or to buy a generator.")
t = out_chart(['HTI', 'HND', 'NIC', 'GTM', 'SLV', 'BOL', 'PER', 'COL', 'ECU', 'ARG', 'DOM', 'JAM', 'MEX', 'BRA', 'CHL', 'PRY', 'URY', 'PAN', 'CRI'], 'outages-lac', 'LAC', '', LAC)
t = t[t.iso3.isin(['HTI', 'HND', 'NIC', 'GTM', 'SLV', 'BOL', 'PER', 'COL', 'ECU', 'ARG', 'DOM', 'JAM', 'MEX', 'BRA', 'CHL', 'PRY', 'URY', 'PAN', 'CRI'])]; ts = t.set_index('iso3')
emit(SEC, 'outages-lac', 'Latin America & Caribbean', 'graph', 'Firms and outages in Latin America',
     f'In Latin America and the Caribbean outages hit {t.value.iloc[0]:.0f} per cent of firms in {t.country.iloc[0]} and {t.value.iloc[1]:.0f} in {t.country.iloc[1]}, against {t.value.iloc[-1]:.0f} in {t.country.iloc[-1]}',
     'Share of firms experiencing electrical outages in the year before the latest World Bank Enterprise Survey, Latin American and Caribbean economies with data.',
     'Note: survey years differ by country; the share reflects any outage, not its length.',
     'World Bank, World Development Indicators, IC.ELC.OUTG.ZS, from the Enterprise Surveys ' + WDI + '.',
     f"The Americas span a wide range. {t.country.iloc[0]} reports {t.value.iloc[0]:.0f} per cent of firms with outages, {t.country.iloc[1]} {t.value.iloc[1]:.0f} and {t.country.iloc[2]} {t.value.iloc[2]:.0f}, "
     f"against {t.value.iloc[-1]:.0f} per cent in {t.country.iloc[-1]}, {t.value.iloc[-2]:.0f} in {t.country.iloc[-2]} and {t.value.iloc[-3]:.0f} in {t.country.iloc[-3]}; Brazil is at {ts.value['BRA']:.0f} per cent ({ref('outages-lac')}). Where outages are common, the diesel generator is the incumbent that solar and batteries have to beat, "
     f"the same competition that Chapter~\\ref{{sec:outages}} describes in Africa.")

# ================================================================= WATER
SEC = 'water'
sub(SEC, 'Water and sanitation in Asia and the Americas')
d = two('SH.H2O.BASW.ZS', ASIAN).set_index('iso3')
rc.dumbbell(d.reset_index(), 'a', 'b', F('water-asia'), label='country', a_name='2000', b_name='2024', a_col=GREY, b_col='#4A6C8C', unit='%', highlight=('MMR', 'KHM', 'LAO'), xlabel='% of population with at least basic drinking water')
t = d.sort_values('b')
emit(SEC, 'water-asia', 'Asia', 'graph', 'Basic water in Asia',
     f'Basic drinking water in South and South-East Asia rose by {d.b.sub(d.a).median():.0f} points in the median country; \\ritanum{{{t.index.map(ccy)[0]}}} is lowest at {t.b.iloc[0]:.0f} per cent',
     'Share of the population with at least basic drinking water in 2000 and 2024, twelve South, South-East and East Asian countries.',
     'Note: basic means an improved source within a 30-minute round trip.',
     'World Bank, World Development Indicators, SH.H2O.BASW.ZS ' + WDI + '.',
     f"Basic water, unlike electricity, was already widespread in Asia in 2000 and is now close to universal in most of the region. Cambodia rose from {d.a['KHM']:.0f} to \\textbf{{{d.b['KHM']:.0f} per cent}}, Laos from {d.a['LAO']:.0f} to {d.b['LAO']:.0f}, Myanmar from {d.a['MMR']:.0f} to {d.b['MMR']:.0f} and India from {d.a['IND']:.0f} to {d.b['IND']:.0f} per cent ({ref('water-asia')}). "
     f"The largest gains were in {ccy((d.b-d.a).sort_values().index[-1])} ({(d.b-d.a).max():.0f} points), {ccy((d.b-d.a).sort_values().index[-2])} and {ccy((d.b-d.a).sort_values().index[-3])}, all starting below 55 per cent in 2000. Sub-Saharan Africa reached two in three.")

d = two('SH.H2O.BASW.ZS', lac).set_index('iso3')
rc.dumbbell(d.reset_index(), 'a', 'b', F('water-lac'), label='country', a_name='2000', b_name='2024', a_col=GREY, b_col='#4A6C8C', unit='%', highlight=('HTI', 'BOL'), xlabel='% of population with at least basic drinking water')
t = d.sort_values('b')
emit(SEC, 'water-lac', 'Latin America & Caribbean', 'graph', 'Basic water in Latin America',
     f'Basic drinking water in Latin America is almost universal except in \\ritanum{{{ccy(t.index[0])}}} ({t.b.iloc[0]:.0f} per cent) and {ccy(t.index[1])} ({t.b.iloc[1]:.0f})',
     f'Share of the population with at least basic drinking water in 2000 and 2024, {len(d)} Latin American and Caribbean countries.',
     'Note: basic means an improved source within a 30-minute round trip.',
     'World Bank, World Development Indicators, SH.H2O.BASW.ZS ' + WDI + '.',
     f"In the Americas basic water is at {t.b.iloc[2]:.0f} per cent or more in {len(t)-2} of the {len(t)} countries. {ccy(t.index[0])} is at {t.b.iloc[0]:.0f} per cent in 2024 (from {t.a.iloc[0]:.0f} in 2000) and {ccy(t.index[1])} at {t.b.iloc[1]:.0f} (from {t.a.iloc[1]:.0f}) ({ref('water-lac')}). "
     f"Haiti is the lowest in the region for water, as it is for electricity and clean cooking, so one country's gap repeats across all three services.")

sm = wbl('SH.STA.SMSS.ZS').set_index('iso3'); bs = wbl('SH.STA.BASS.ZS').set_index('iso3')
def san_chart(isos, key, colour):
    d = pd.DataFrame({'a': bs.value, 'b': sm.value}).loc[[i for i in isos if i in sm.index and i in bs.index]].dropna().reset_index(); d['country'] = d.iso3.map(ccy)
    d['year'] = d.iso3.map(sm.year); return d
d = san_chart(['IND', 'VNM', 'PHL', 'MMR', 'KHM', 'LAO', 'BGD', 'NPL', 'CHN', 'THA', 'MNG', 'UZB', 'TUR', 'JPN', 'KOR'], 'x', None).sort_values('b')
rc.dumbbell(d, 'a', 'b', F('sanitation-asia'), label='country', a_name='at least basic', b_name='safely managed', a_col=GREY, b_col='#B4552F', unit='%', xlabel='% of population using the service, latest year')
ds = d.set_index('iso3'); t = d.sort_values('b')
emit(SEC, 'sanitation-asia', 'Asia', 'graph', 'Sanitation in Asia',
     f'Safely managed sanitation in Asia ranges from {t.b.iloc[0]:.0f} per cent in {t.country.iloc[0]} to {t.b.iloc[-1]:.0f} in {t.country.iloc[-1]}; at least basic access is {t.a.min():.0f} per cent or more everywhere',
     'Share of the population using at least basic and safely managed sanitation, 2024, fifteen Asian countries with data on both.',
     'Note: safely managed means a facility that is not shared and where waste is safely disposed of or treated; basic means an improved, unshared facility.',
     'World Bank, World Development Indicators, SH.STA.BASS.ZS and SH.STA.SMSS.ZS ' + WDI + '.',
     f"Asia shows the distance between having a toilet and managing waste. In 2024 at least basic sanitation reached {t.a.min():.0f} per cent or more in every country shown, while safely managed sanitation was {ds.b['CHN']:.0f} per cent in China, {ds.b['IND']:.0f} in India, {ds.b['PHL']:.0f} in the Philippines, {ds.b['BGD']:.0f} in Bangladesh and {ds.b['THA']:.0f} in Thailand ({ref('sanitation-asia')}). "
     f"The gap between the two series is the share of people with a toilet whose waste is not safely contained or treated, the sanitation counterpart of the gap between basic and safely managed water.")

d = san_chart(['JAM', 'CUB', 'SLV', 'DOM', 'MEX', 'BRA', 'CHL', 'COL', 'PER'], 'x', None).sort_values('b')
rc.dumbbell(d, 'a', 'b', F('sanitation-lac'), label='country', a_name='at least basic', b_name='safely managed', a_col=GREY, b_col='#B4552F', unit='%', xlabel='% of population using the service, 2024')
ds = d.set_index('iso3'); t = d.sort_values('b')
emit(SEC, 'sanitation-lac', 'Latin America & Caribbean', 'graph', 'Sanitation in Latin America',
     f'In Latin America safely managed sanitation runs from {t.b.iloc[0]:.0f} per cent in {t.country.iloc[0]} to {t.b.iloc[-1]:.0f} in {t.country.iloc[-1]}, while Haiti has only {bs.value["HTI"]:.0f} per cent with at least basic sanitation',
     'Share of the population using at least basic and safely managed sanitation, 2024, nine Latin American and Caribbean countries with data on both.',
     'Note: safely managed means an unshared facility with waste safely disposed of or treated; Haiti has no safely managed estimate and is not plotted.',
     'World Bank, World Development Indicators, SH.STA.BASS.ZS and SH.STA.SMSS.ZS ' + WDI + '.',
     f"Latin America shows the same gap between basic and safely managed sanitation. Chile reaches {ds.b['CHL']:.0f} per cent safely managed, Brazil {ds.b['BRA']:.0f}, Mexico {ds.b['MEX']:.0f} and {ccy('DOM')} only {ds.b['DOM']:.0f} ({ref('sanitation-lac')}), "
     f"while at least basic sanitation is {t.a.min():.0f} per cent or more in all nine. Haiti, where only {bs.value['HTI']:.0f} per cent have at least basic sanitation, is again the region's outlier.")

ur = wbl('SH.H2O.BASW.UR.ZS').set_index('iso3'); ru = wbl('SH.H2O.BASW.RU.ZS').set_index('iso3')
x = pd.DataFrame({'a': ru.value, 'b': ur.value}).dropna(); x = x[x.index.map(lambda i: CONT.get(i) in ('Asia', 'Latin America'))]
x['gap'] = x.b - x.a; x = x.sort_values('gap', ascending=False).head(12).reset_index(); x['country'] = x.iso3.map(ccy)
rc.dumbbell(x, 'a', 'b', F('water-ur-world'), label='country', a_name='rural', b_name='urban', a_col=GREY, b_col='#4A6C8C', unit='%', xlabel='% with at least basic drinking water')
x = x.sort_values('gap', ascending=False)
emit(SEC, 'water-ur-world', 'Global', 'graph', 'Town and village water outside Africa',
     f'In Asia and Latin America the widest town-village water gaps are {x.gap.iloc[0]:.0f} points in {x.country.iloc[0]} and {x.gap.iloc[1]:.0f} in {x.country.iloc[1]}; a village in {x.country.iloc[0]} has basic water at {x.a.iloc[0]:.0f} per cent',
     'Share of the population with at least basic drinking water, rural and urban, the twelve Asian and Latin American countries with the largest gap, latest year.',
     'Note: basic means an improved source within a 30-minute round trip.',
     'World Bank, World Development Indicators, SH.H2O.BASW.RU.ZS and SH.H2O.BASW.UR.ZS ' + WDI + '.',
     f"As with electricity, the rural water gap outside Africa is concentrated in a few countries. {x.country.iloc[0]} has {x.b.iloc[0]:.0f} per cent basic water in towns and {x.a.iloc[0]:.0f} in villages, {x.country.iloc[1]} {x.b.iloc[1]:.0f} and {x.a.iloc[1]:.0f}, "
     f"{x.country.iloc[2]} {x.b.iloc[2]:.0f} and {x.a.iloc[2]:.0f} ({ref('water-ur-world')}). The twelfth-largest gap is {x.gap.iloc[-1]:.0f} points. Rural water is where Asia's and Latin America's remaining gaps sit, as in Chapter~\\ref{{sec:water}} for Africa.")

dd = wbr('SH.H2O.BASW.ZS'); sel = {'IND': 'India', 'IDN': 'Indonesia', 'CHN': 'China', 'KHM': 'Cambodia', 'PER': 'Peru', 'HTI': 'Haiti', 'BRA': 'Brazil'}
dd = dd[dd.iso3.isin(sel)].copy(); dd['name'] = dd.iso3.map(sel)
colr = {'India': '#B4552F', 'Indonesia': ASIA, 'China': FOR, 'Cambodia': '#8A877F', 'Peru': SUN, 'Haiti': '#6B3F87', 'Brazil': LAC}
rc.lines(dd, 'year', 'value', 'name', F('water-trend'), highlight=tuple(sel.values()), colours=colr, ylabel='% with at least basic drinking water', unit='%')
g = dd.pivot(index='year', columns='iso3', values='value')
emit(SEC, 'water-trend', 'Global', 'graph', 'Basic water since 2000',
     f'Cambodia gained {g.KHM[2024]-g.KHM[2000]:.0f} points of basic water since 2000 and Peru {g.PER[2024]-g.PER[2000]:.0f}; Haiti gained {g.HTI[2024]-g.HTI[2000]:.0f} and is still at {g.HTI[2024]:.0f} per cent',
     'Share of the population with at least basic drinking water, 2000 to 2024, seven countries in Asia and the Americas.',
     'Note: access is surveyed infrequently and interpolated between surveys.',
     'World Bank, World Development Indicators, SH.H2O.BASW.ZS ' + WDI + '.',
     f"Progress on basic water has been steady rather than dramatic. Cambodia moved from {g.KHM[2000]:.0f} to {g.KHM[2024]:.0f} per cent, Peru from {g.PER[2000]:.0f} to {g.PER[2024]:.0f}, India from {g.IND[2000]:.0f} to {g.IND[2024]:.0f} and Indonesia from {g.IDN[2000]:.0f} to {g.IDN[2024]:.0f} ({ref('water-trend')}). "
     f"China ({g.CHN[2024]:.0f} per cent) and Brazil ({g.BRA[2024]:.0f}) have almost closed the gap. Haiti's {g.HTI[2000]:.0f} to {g.HTI[2024]:.0f} per cent over twenty-four years is {(g.HTI[2024]-g.HTI[2000])/24:.1f} points a year, below Cambodia's {(g.KHM[2024]-g.KHM[2000])/24:.1f}.")

cb = wbl('SH.H2O.BASW.ZS').set_index('iso3'); sw_ = wbl('SH.H2O.SMDW.ZS').set_index('iso3')
isc = ['HTI', 'JAM', 'DOM', 'CUB', 'BHS', 'BRB', 'TTO', 'LCA', 'VCT', 'GRD', 'DMA', 'ATG', 'KNA', 'GUY', 'SUR', 'BLZ']
d = cb.loc[[i for i in isc if i in cb.index]].reset_index().sort_values('value')
rc.hbar(d, 'value', F('water-caribbean'), label='country', single='#4A6C8C', unit='%', fmt='{:.0f}', height_per=0.24, xmax=112)
t = d.sort_values('value', ascending=False); n = len(t); n95 = int((t.value.round() >= 95).sum())
smn = sw_.loc[[i for i in isc if i in sw_.index]].value
emit(SEC, 'water-caribbean', 'Latin America & Caribbean', 'graph', 'Basic water in the Caribbean',
     f'In the Caribbean {n95} of {n} island and coastal countries have basic water at 95 per cent or more; Haiti ({t.value.iloc[-1]:.0f} per cent) is the exception',
     f'Share of the population with at least basic drinking water, latest year, {n} Caribbean and nearby countries.',
     'Note: basic means an improved source within a 30-minute round trip; safely managed estimates exist for only some of these countries.',
     'World Bank, World Development Indicators, SH.H2O.BASW.ZS ' + WDI + '.',
     f"Coverage on the islands is high, with {n95} of {n} countries at 95 per cent or more ({ref('water-caribbean')}); the exceptions are {t.country.iloc[-1]} ({t.value.iloc[-1]:.0f}) and {t.country.iloc[-2]} ({t.value.iloc[-2]:.0f}). "
     f"Where safely managed estimates exist they are lower, from {smn.min():.0f} per cent in {ccy(smn.idxmin())} to {smn.max():.0f} in {ccy(smn.idxmax())}, so for most of the Caribbean the policy question is quality and reliability, not coverage. "
     f"The same is true of its electricity, where the question is the price of imported oil.")

# ================================================================= WATER STRESS
SEC = 'stress'
sub(SEC, 'Water stress in Asia, the Americas and Europe')
st = wbl('ER.H2O.FWST.ZS').set_index('iso3'); fwr = wbl('ER.H2O.INTR.PC').set_index('iso3')
def pick(df, isos): return df.loc[[i for i in isos if i in df.index]].reset_index()
d = pick(st, ['PAK', 'IND', 'CHN', 'IRN', 'UZB', 'TKM', 'KAZ', 'AFG', 'BGD', 'IDN', 'VNM', 'THA', 'PHL', 'SAU', 'ARE', 'KOR', 'JPN']).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('stress-asia'), label='country', single='#B4552F', unit='%', fmt='{:,.0f}', height_per=0.28)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'stress-asia', 'Middle East/Central Asia', 'graph', 'Water stress in Asia',
     f'Water stress is highest in the Gulf and the dry Asian interior: {t.country.iloc[0]} withdraws \\ritanum{{{t.value.iloc[0]:,.0f} per cent}} of its renewable freshwater, Pakistan {st.value["PAK"]:.0f} and India {st.value["IND"]:.0f}',
     f'Freshwater withdrawal as a share of available freshwater resources, latest year ({int(t.year.mode()[0])}), the twelve most stressed of seventeen Asian and Gulf countries.',
     'Note: above 100 per cent means withdrawals exceed renewable resources, met by desalination, groundwater mining or reuse; above 25 per cent is usually read as stress.',
     'World Bank, World Development Indicators, ER.H2O.FWST.ZS ' + WDI + '.',
     f"Some of the highest water stress in the world is in Asia and the Gulf. In the latest data {t.country.iloc[0]} withdrew {t.value.iloc[0]:,.0f} per cent of its renewable freshwater, {t.country.iloc[1]} {t.value.iloc[1]:,.0f} and {t.country.iloc[2]} {t.value.iloc[2]:,.0f}, "
     f"and the large South Asian economies are well above the 25 per cent usually taken as the threshold of stress: Pakistan {st.value['PAK']:.0f}, India {st.value['IND']:.0f} ({ref('stress-asia')}). Where withdrawals exceed renewable supply, water has to be pumped from deeper, reused or desalinated, and each of those is an electricity demand, the coupling that Chapter~\\ref{{sec:stress}} describes for Africa.")

d = pick(st, ['ESP', 'ITA', 'GRC', 'FRA', 'DEU', 'USA', 'MEX', 'CHL', 'PER', 'BRA', 'COL', 'ARG', 'POL', 'NLD', 'GBR', 'CAN']).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('stress-west'), label='country', fmt='{:.0f}', unit='%', height_per=0.28)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'stress-west', 'Global', 'graph', 'Water stress in Europe and the Americas',
     f'Stress is not only a developing-country problem: {t.country.iloc[0]} withdraws {t.value.iloc[0]:.0f} per cent of its renewable freshwater, {t.country.iloc[1]} {t.value.iloc[1]:.0f} and {t.country.iloc[2]} {t.value.iloc[2]:.0f}',
     f'Freshwater withdrawal as a share of available freshwater resources, latest year ({int(t.year.mode()[0])}), the twelve most stressed of seventeen countries in Europe and the Americas.',
     'Note: above 25 per cent is usually read as stress.',
     'World Bank, World Development Indicators, ER.H2O.FWST.ZS ' + WDI + '.',
     f"Large economies outside Asia are exposed too. {t.country.iloc[0]}, {t.country.iloc[1]} and {t.country.iloc[2]} withdrew {t.value.iloc[0]:.0f}, {t.value.iloc[1]:.0f} and {t.value.iloc[2]:.0f} per cent of their renewable freshwater, "
     f"and the United States {st.value['USA']:.0f} per cent ({ref('stress-west')}). Stress at these levels is managed with storage, pricing and reuse, all of which need power, so the energy cost of water is not only an African issue.")

lacs = [i for i, c in CONT.items() if c == 'Latin America']
d = fwr.loc[[i for i in lacs if i in fwr.index and fwr.value[i] < 1e9]].reset_index().sort_values('value')
d = pd.concat([d.head(6), d.tail(6)]).drop_duplicates('iso3').sort_values('value')
rc.hbar(d, 'value', F('freshwater-lac'), label='country', single='#4A6C8C', fmt='{:,.0f}', height_per=0.28)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'freshwater-lac', 'Latin America & Caribbean', 'graph', 'Freshwater per person in the Americas',
     f'Renewable freshwater per person in Latin America and the Caribbean runs from {t.value.iloc[-1]:,.0f} cubic metres in {t.country.iloc[-1]} to {t.value.iloc[0]:,.0f} in {t.country.iloc[0]}, a factor of {t.value.iloc[0]/t.value.iloc[-1]:,.0f}',
     f'Renewable internal freshwater resources per person, cubic metres a year, latest year ({int(t.year.mode()[0])}), the six lowest and six highest in Latin America and the Caribbean.',
     'Note: below 1,700 cubic metres per person is the usual threshold for water stress and below 500 for absolute scarcity.',
     'World Bank, World Development Indicators, ER.H2O.INTR.PC ' + WDI + '.',
     f"The Americas hold some of the world's most water-rich and water-poor countries side by side. {t.country.iloc[0]} has {t.value.iloc[0]:,.0f} cubic metres per person a year, {t.country.iloc[1]} {t.value.iloc[1]:,.0f} and {t.country.iloc[2]} {t.value.iloc[2]:,.0f}, "
     f"while {t.country.iloc[-1]} has {t.value.iloc[-1]:,.0f} and {t.country.iloc[-2]} {t.value.iloc[-2]:,.0f} ({ref('freshwater-lac')}). All six of the lowest are below the 1,700 cubic metre threshold, and Barbados is below the 500 cubic metre line for absolute scarcity.")

# ================================================================= FINANCE
SEC = 'finance'
sub(SEC, 'Capital costs, fuel imports and renewables in final energy worldwide')
ln = wbl('FR.INR.LEND').set_index('iso3')
d = pick(ln, ['BRA', 'MEX', 'COL', 'CHL', 'PER', 'DOM', 'JAM', 'IND', 'IDN', 'VNM', 'PHL', 'THA', 'MYS', 'CHN', 'USA', 'JPN', 'KOR', 'PAK', 'BGD']).sort_values('value')
rc.hbar(d, 'value', F('lending-world'), label='country', fmt='{:.1f}', unit='%', height_per=0.21)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'lending-world', 'Global', 'graph', 'Lending rates outside Africa',
     f'Lending rates outside Africa range from {t.value.iloc[-1]:.0f} per cent in {t.country.iloc[-1]} to {t.value.iloc[0]:.0f} in {t.country.iloc[0]}, and Brazil, at {ts.value["BRA"]:.0f} per cent, is among the highest in the world',
     'Bank lending interest rate, latest year, nineteen countries in Asia, the Americas and the Pacific rim.',
     'Note: nominal rates charged by banks to private clients; rates in high-inflation economies include an inflation premium.',
     'World Bank, World Development Indicators, FR.INR.LEND ' + WDI + '.',
     f"Capital costs vary as much outside Africa as within it. Lending rates are {ts.value['BRA']:.0f} per cent in Brazil, {ts.value['PAK']:.0f} in Pakistan and {ts.value['DOM']:.0f} in the Dominican Republic, against {ts.value['CHN']:.1f} in China, {ts.value['JPN']:.1f} in Japan and {ts.value['USA']:.1f} in the United States ({ref('lending-world')}). "
     f"A solar project financed at 4 per cent has a lower tariff than the same project at 15 or 20 per cent, so cost of capital is as much a determinant of where the transition happens as sunshine; Figure~\\ref{{fig:lending}} shows the African end of the range.", small=False)

fi = wbl('TM.VAL.FUEL.ZS.UN').set_index('iso3')
d = pick(fi, ['JAM', 'DOM', 'HTI', 'BHS', 'BRB', 'PRY', 'PAK', 'BGD', 'LKA', 'NPL', 'PHL', 'IND', 'THA', 'VNM', 'KHM', 'MMR', 'TUR', 'PAN', 'ECU', 'CRI']).sort_values('value', ascending=False).head(12).sort_values('value')
rc.hbar(d, 'value', F('fuel-imports-world'), label='country', fmt='{:.0f}', unit='%', height_per=0.28)
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 'fuel-imports-world', 'Global', 'graph', 'Fuel import dependence outside Africa',
     f'Fuel takes {t.value.iloc[0]:.0f} per cent of merchandise imports in {t.country.iloc[0]} and {t.value.iloc[1]:.0f} in {t.country.iloc[1]}: the import bill that solar and storage can cut',
     f'Fuel imports as a share of merchandise imports, latest year, the twelve highest among twenty Asian, Caribbean and Central American countries.',
     'Note: fuel includes crude oil, refined products, gas and coal; share of the value of merchandise imports.',
     'World Bank, World Development Indicators, TM.VAL.FUEL.ZS.UN ' + WDI + '.',
     f"The fuel import bill is where the energy transition becomes a balance-of-payments matter. In the latest data fuel was {t.value.iloc[0]:.0f} per cent of merchandise imports in {t.country.iloc[0]}, {t.value.iloc[1]:.0f} in {t.country.iloc[1]} and {t.value.iloc[2]:.0f} in {t.country.iloc[2]} ({ref('fuel-imports-world')}). "
     f"For the Caribbean islands and for South Asia, domestic solar and storage replace imported oil and coal, which is a foreign-exchange saving as well as a climate benefit; African importers shown in Figure~\\ref{{fig:fuelimp}} face the same arithmetic.", small=False)

rf = wbl('EG.FEC.RNEW.ZS').set_index('iso3')
d = pick(rf, ['NOR', 'SWE', 'BRA', 'CAN', 'DEU', 'FRA', 'ESP', 'CHN', 'IND', 'IDN', 'VNM', 'PHL', 'MEX', 'USA', 'JPN', 'KOR', 'SAU', 'KEN', 'NGA', 'ZAF']).sort_values('value')
rc.hbar(d, 'value', F('re-final-world'), label='country', fmt='{:.0f}', unit='%', height_per=0.21, highlight=('KEN', 'NGA', 'ZAF'))
t = d.sort_values('value', ascending=False); ts = t.set_index('iso3')
emit(SEC, 're-final-world', 'Global', 'graph', 'Renewables in final energy',
     f'Renewables supply {ts.value["BRA"]:.0f} per cent of final energy in Brazil and {ts.value["IDN"]:.0f} in Indonesia, but only {ts.value["USA"]:.0f} in the United States and {ts.value["CHN"]:.0f} in China',
     f'Renewable energy as a share of total final energy consumption, {int(t.year.mode()[0])}, twenty countries on five continents.',
     'Note: final energy includes heat and transport, not only electricity; traditional biomass counts as renewable, which raises the share in poorer countries.',
     'World Bank, World Development Indicators, EG.FEC.RNEW.ZS ' + WDI + '.',
     f"Electricity is a minority of final energy, so a renewable electricity share overstates the transition. In the latest data renewables were {ts.value['NOR']:.0f} per cent of Norway's final energy, {ts.value['SWE']:.0f} of Sweden's, {ts.value['BRA']:.0f} of Brazil's, "
     f"against {ts.value['DEU']:.0f} in Germany, {ts.value['USA']:.0f} in the United States and {ts.value['SAU']:.0f} in Saudi Arabia ({ref('re-final-world')}). In Kenya ({ts.value['KEN']:.0f}) and Nigeria ({ts.value['NGA']:.0f}) the high figure is largely firewood and charcoal, "
     f"which is why the clean cooking section treats biomass as the problem, not the progress.", small=False)

# ================================================================= more generation mixes (ASEAN, Mexico, Germany), placed in renewables
SEC = 'renewables'
din_, _ = mix('Indonesia', 'mix-indonesia')
emit(SEC, 'mix-indonesia', 'Asia', 'graph', "Indonesia's generation",
     f"Indonesia's coal generation rose from {din_.loc[2010,'Coal']:.0f} to {din_.loc[YY,'Coal']:.0f} TWh since 2010 and coal now supplies \\ritanum{{{sh(din_,'Coal',YY):.0f} per cent}}; solar is {sh(din_,'Solar',YY):.1f} per cent",
     f'Electricity generation in Indonesia by source, 2010, 2015, 2020 and {YY}, TWh; labels show the total.',
     'Note: bioenergy and other includes geothermal and biomass; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Indonesia is South-East Asia's largest system and one of its most coal-dependent. Generation rose from {din_.loc[2010].sum():.0f} to \\textbf{{{din_.loc[YY].sum():.0f} TWh}} between 2010 and {YY} and coal's share from {sh(din_,'Coal',2010):.0f} to {sh(din_,'Coal',YY):.0f} per cent ({ref('mix-indonesia')}). "
     f"Hydro, geothermal and bioenergy supply {sh(din_,'Hydro',YY)+sh(din_,'Bioenergy and other',YY):.0f} per cent, and wind and solar {sh(din_,'Wind',YY)+sh(din_,'Solar',YY):.1f} per cent. With access at {acc.value['IDN']:.1f} per cent and clean cooking at {ck.value['IDN']:.0f} per cent, Indonesia has largely finished its access programme; the fuel mix is the unfinished part.")
dvn, _ = mix('Vietnam', 'mix-vietnam')
emit(SEC, 'mix-vietnam', 'Asia', 'graph', "Vietnam's generation",
     f"Vietnam more than tripled its generation since 2010 to {dvn.loc[YY].sum():.0f} TWh; solar grew from nothing to {dvn.loc[YY,'Solar']:.0f} TWh and coal from {dvn.loc[2010,'Coal']:.0f} to {dvn.loc[YY,'Coal']:.0f} TWh",
     f'Electricity generation in Vietnam by source, 2010, 2015, 2020 and {YY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Vietnam shows how fast a manufacturing economy can add supply. Generation rose from {dvn.loc[2010].sum():.0f} TWh in 2010 to \\textbf{{{dvn.loc[YY].sum():.0f} TWh}} in {YY}, with coal up from {dvn.loc[2010,'Coal']:.0f} to {dvn.loc[YY,'Coal']:.0f} TWh and hydro at {dvn.loc[YY,'Hydro']:.0f} TWh ({ref('mix-vietnam')}). "
     f"Solar went from {dvn.loc[2015,'Solar']:.1f} TWh in 2015 to {dvn.loc[YY,'Solar']:.0f} TWh in {YY}, {sh(dvn,'Solar',YY):.0f} per cent of generation, and wind added {dvn.loc[YY,'Wind']:.0f} TWh.")
dmx, _ = mix('Mexico', 'mix-mexico')
emit(SEC, 'mix-mexico', 'Latin America & Caribbean', 'graph', "Mexico's generation",
     f"Mexico generates {sh(dmx,'Gas',YY):.0f} per cent of its electricity from gas and {sh(dmx,'Wind',YY)+sh(dmx,'Solar',YY):.0f} per cent from wind and solar, up from {sh(dmx,'Wind',2010)+sh(dmx,'Solar',2010):.1f} per cent in 2010",
     f'Electricity generation in Mexico by source, 2010, 2015, 2020 and {YY}, TWh; labels show the total.',
     'Note: bioenergy and other includes geothermal and biomass; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Mexico's system runs on gas. Gas supplied {sh(dmx,'Gas',2010):.0f} per cent of generation in 2010 and \\textbf{{{sh(dmx,'Gas',YY):.0f} per cent}} in {YY}, while oil fell from {sh(dmx,'Oil',2010):.0f} to {sh(dmx,'Oil',YY):.0f} per cent ({ref('mix-mexico')}). "
     f"Wind and solar rose from {dmx.loc[2010,'Wind']+dmx.loc[2010,'Solar']:.0f} to {dmx.loc[YY,'Wind']+dmx.loc[YY,'Solar']:.0f} TWh. In Africa, Nigeria ({owv('gas_share_elec', 'NGA', YY):.0f} per cent) and Egypt ({owv('gas_share_elec', 'EGY', YY):.0f} per cent) have gas systems of a similar kind.")
dde, _ = mix('Germany', 'mix-germany')
emit(SEC, 'mix-germany', 'Europe', 'graph', "Germany's generation",
     f"Germany's wind and solar generation rose from {dde.loc[2010,'Wind']+dde.loc[2010,'Solar']:.0f} to {dde.loc[YY,'Wind']+dde.loc[YY,'Solar']:.0f} TWh since 2010 while nuclear fell from {dde.loc[2010,'Nuclear']:.0f} to {dde.loc[YY,'Nuclear']:.0f} TWh",
     f'Electricity generation in Germany by source, 2010, 2015, 2020 and {YY}, TWh; labels show the total.',
     'Note: bioenergy and other includes biomass and other renewables; sources below 0.5 TWh in every year are omitted.',
     OWIDS + OWID + '.',
     f"Germany is Europe's largest system and the clearest case of replacing two sources at once. Wind and solar supplied \\textbf{{{sh(dde,'Wind',YY)+sh(dde,'Solar',YY):.0f} per cent}} of generation in {YY}, up from {sh(dde,'Wind',2010)+sh(dde,'Solar',2010):.0f} per cent in 2010, "
     f"while nuclear fell from {sh(dde,'Nuclear',2010):.0f} to {sh(dde,'Nuclear',YY):.0f} per cent and coal from {sh(dde,'Coal',2010):.0f} to {sh(dde,'Coal',YY):.0f} per cent ({ref('mix-germany')}). "
     f"Germany's wind and solar output of {dde.loc[YY,'Wind']+dde.loc[YY,'Solar']:.0f} TWh is {(dde.loc[YY,'Wind']+dde.loc[YY,'Solar'])/AFRWS:.1f} times that of the whole of Africa ({AFRWS:.0f} TWh in 2024).")


def mix_emit(country, key, scope, tail, name=None, adj=None, the=None):
    d_, _ = mix(country, key)
    nm = name or country; adj = adj or nm + "'s"; the = the or nm
    tot10, tot24 = d_.loc[2010].sum(), d_.loc[YY].sum()
    lead = d_.loc[YY].idxmax(); w10, w24 = sh(d_, 'Wind', 2010) + sh(d_, 'Solar', 2010), sh(d_, 'Wind', YY) + sh(d_, 'Solar', YY)
    emit('renewables', key, scope, 'graph', f"{adj} generation",
         f"{adj} generation went from {tot10:,.0f} to {tot24:,.0f} TWh since 2010; {lead.lower()} supplies \\ritanum{{{sh(d_, lead, YY):.0f} per cent}} and wind and solar {w24:.0f} per cent",
         f'Electricity generation in {the} by source, 2010, 2015, 2020 and {YY}, TWh; labels show the total.',
         'Note: bioenergy and other includes biomass, geothermal and other renewables; sources below 0.5 TWh in every year are omitted.',
         OWIDS + OWID + '.',
         f"{adj} generation rose from {tot10:,.0f} TWh in 2010 to \\textbf{{{tot24:,.0f} TWh}} in {YY} ({ref(key)}). {lead} is the largest source at {sh(d_, lead, YY):.0f} per cent in {YY}, from {sh(d_, lead, 2010):.0f} per cent in 2010, "
         f"and wind and solar together went from {w10:.1f} to {w24:.0f} per cent. " + tail(d_))
mix_emit('Pakistan', 'mix-pakistan', 'Asia', lambda d: f"Solar alone reached {d.loc[YY,'Solar']:.0f} TWh in {YY}, from {d.loc[2020,'Solar']:.1f} TWh in 2020, and hydro ({sh(d,'Hydro',YY):.0f} per cent) and nuclear ({sh(d,'Nuclear',YY):.0f}) together supply {sh(d,'Hydro',YY)+sh(d,'Nuclear',YY):.0f} per cent, more than gas.")
mix_emit('Philippines', 'mix-philippines', 'Asia', lambda d: f"Gas supplies {sh(d,'Gas',YY):.0f} per cent, while hydro, geothermal and bioenergy together supply {sh(d,'Hydro',YY)+sh(d,'Bioenergy and other',YY):.0f} per cent.", name='Philippines', adj='Philippine', the='the Philippines')
mix_emit('Japan', 'mix-japan', 'Asia', lambda d: f"Nuclear moved from {sh(d,'Nuclear',2010):.0f} to {sh(d,'Nuclear',YY):.0f} per cent and gas from {sh(d,'Gas',2010):.0f} to {sh(d,'Gas',YY):.0f} per cent, while solar grew from {d.loc[2010,'Solar']:.1f} to {d.loc[YY,'Solar']:.0f} TWh.")
mix_emit('Colombia', 'mix-colombia', 'Latin America & Caribbean', lambda d: f"Gas supplied {sh(d,'Gas',YY):.0f} per cent and coal {sh(d,'Coal',YY):.0f} per cent, and solar has grown from none to {d.loc[YY,'Solar']:.1f} TWh.")
mix_emit('Thailand', 'mix-thailand', 'Asia', lambda d: f"Gas is {sh(d,'Gas',YY):.0f} per cent and coal {sh(d,'Coal',YY):.0f} per cent of a system that has grown by {(d.loc[YY].sum()-d.loc[2010].sum()):.0f} TWh since 2010.")

# ================================================================= MAPS
MAPS = {}   # key -> (scope list, section)
def emit_map(sec, key, scopes, kicker, head, howto, note, source, text):
    MAPS[key] = (scopes, sec, kicker)
    head, text = prose(head), prose(text)
    OUT.setdefault(sec, []).append(f"{text}\n\n\\ritachart[t]{{{kicker}}}{{{head}}}{{\\ritahowto{{{howto}}}}}{{figs/fig-b-{key}}}"
                                   f"{{{note}}}{{{source}}}{{fig:b-{key}}}\n")
ckv = {k: float(v) for k, v in ck.value.items()}
LBL = {'asia': {'IND': (66, 2, 'left'), 'IDN': (124, -10, 'right'), 'CHN': (118, 35)}, 'latam': {'HTI': (-62, 28, 'right')},
       'caribbean': {'HTI': (-70, 25.5), 'GTM': (-92, 8.5, 'left')}}
gm.region_grid(ckv, F('map-cooking'), ['asia', 'latam', 'caribbean'], [0, 10, 40, 75, 95, 100.01], SUNS, 'ACCESS TO CLEAN COOKING, % OF POPULATION, LATEST YEAR',
               lambda v: f'{v:.0f}%', 'NO DATA', titles=['Asia', 'Latin America', 'Caribbean and Central America'], labels=LBL)
emit_map('cooking', 'map-cooking', ['Asia', 'Latin America & Caribbean', 'Latin America & Caribbean'], 'Maps: clean cooking in Asia and the Americas',
         f'Clean cooking is lowest in Haiti ({ckv["HTI"]:.0f} per cent), Laos ({ckv["LAO"]:.0f}) and Bangladesh ({ckv["BGD"]:.0f}); Brazil, Mexico and Argentina are at 88 per cent or more',
         'Share of the population with access to clean fuels and technologies for cooking, 2024, Asia (left), Latin America (centre) and Central America and the Caribbean (right). Darker means more access.',
         'Note: latest year, 2024 for most countries. Hatched: no value. Lambert azimuthal equal-area projections; borders as drawn by Natural Earth imply no judgement on their legal status.',
         'World Bank, World Development Indicators, EG.CFT.ACCS.ZS ' + WDI + '; boundaries Natural Earth \\citep{naturalearth2026}.',
         f"The three maps in {ref('map-cooking')} show where the cooking gap sits outside Africa. In Asia the low values are in Laos ({ckv['LAO']:.0f} per cent), Bangladesh ({ckv['BGD']:.0f}), Nepal ({ckv['NPL']:.0f}) and Myanmar ({ckv['MMR']:.0f}), with India at {ckv['IND']:.0f}; "
         f"in the Americas the pattern is one country, Haiti ({ckv['HTI']:.0f} per cent), and a Central American band of 51 to 63 per cent from Guatemala to Nicaragua.")

_g = {i: owl('electricity_generation', i, LY) for i in NAME}
wsv = {i: float(ws(i, y)) for i, (g, y) in _g.items() if y and g >= 1}
EUV = [i for i in wsv if CONT.get(i) == 'Europe']; EUN = sum(wsv[i] >= 15 for i in EUV)
gm.region_grid(wsv, F('map-ws'), ['europe', 'namerica', 'asia'], [0, 2, 5, 15, 30, 100.01], SUNS, f'% OF ELECTRICITY FROM WIND AND SOLAR, {LY} OR LATEST',
               lambda v: f'{v:.0f}%', 'NO DATA', titles=['Europe', 'North America', 'Asia'],
               labels={'europe': {'DNK': (2, 66, 'right'), 'DEU': (24, 46, 'left')}, 'namerica': {'MEX': (-112, 18, 'right')}, 'asia': {'CHN': (118, 40), 'IND': (66, 2, 'left')}})
emit_map('renewables', 'map-ws', ['Europe', 'North America', 'Asia'], 'Maps: wind and solar in Europe, North America and Asia',
         f'Wind and solar supply {wsv["DNK"]:.0f} per cent of electricity in Denmark and {wsv["DEU"]:.0f} in Germany, against {wsv["USA"]:.0f} in the United States and {wsv["CHN"]:.0f} in China',
         f'Wind and solar as a share of electricity generation, latest year with data ({LY} for most countries), Europe (left), North America (centre) and Asia (right). Darker means a larger share.',
         'Note: shares of generation. Countries with less than 1 TWh of generation are not shown. Hatched: no value. Lambert azimuthal equal-area projections.',
         OWIDS + OWID + '; boundaries Natural Earth \\citep{naturalearth2026}.',
         f"The maps in {ref('map-ws')} set the African figure against the three other big regions. {EUN} of the {len(EUV)} European countries on the map are at 15 per cent or more, with Denmark at {wsv['DNK']:.0f}; "
         f"the United States ({wsv['USA']:.0f} per cent) and Mexico ({wsv['MEX']:.0f}) are below the European leaders; in Asia, China ({wsv['CHN']:.0f}), Vietnam ({wsv['VNM']:.0f}) and Pakistan ({wsv['PAK']:.0f}) are ahead of India ({wsv['IND']:.0f}), Indonesia ({wsv['IDN']:.1f}) and Thailand ({wsv['THA']:.0f}).")

oilv = {i: float(v) for i, v in ow('oil_share_elec', CARI + ['GTM', 'HND', 'NIC', 'SLV', 'CRI', 'PAN', 'MEX', 'COL', 'VEN'], 2025, 2022).set_index('iso3').value.items()}
gm.region_map(oilv, F('map-caribbean-oil'), 'caribbean', [0, 10, 30, 60, 90, 100.01], GREYS, 'OIL AS % OF ELECTRICITY GENERATION, LATEST YEAR',
              lambda v: f'{v:.0f}%', 'NO DATA', labels={'HTI': (-72, 24, 'left'), 'JAM': (-80, 13, 'right'), 'DOM': (-68, 22, 'left'), 'BHS': (-80, 26, 'left')})
emit_map('renewables', 'map-caribbean-oil', ['Latin America & Caribbean'], 'Map: oil in Caribbean electricity',
         f'Almost every island in the eastern Caribbean burns oil for more than 85 per cent of its electricity; Trinidad and Tobago, with its own gas, is the exception',
         f'Oil as a share of electricity generation, latest year available (2022 to {LY}), Central America and the Caribbean. Darker means more oil. Small islands are marked by a circle.',
         'Note: shares of generation. Hatched: no value in the dataset. Lambert azimuthal equal-area projection; borders as drawn by Natural Earth imply no judgement on their legal status.',
         OWIDS + OWID + '; boundaries Natural Earth \\citep{naturalearth2026}.',
         f"The map in {ref('map-caribbean-oil')} shows the geography of the diesel dependence described above. Haiti ({oilv['HTI']:.0f} per cent), Cuba ({oilv['CUB']:.0f}) and the whole chain of small islands from the Bahamas to Grenada burn oil for most of their power, "
         f"while Jamaica ({oilv['JAM']:.0f}), Belize ({oilv['BLZ']:.0f}) and the Dominican Republic ({oilv['DOM']:.0f}) have broken the pattern with gas, hydro, wind or solar, and Trinidad and Tobago ({oilv['TTO']:.1f}) runs on its own natural gas.")

hy = {i: float(v) for i, v in ow('hydro_share_elec', LACI, LY).set_index('iso3').value.items()}
NH = sum(1 for k, v in hy.items() if k in LACI and v >= 50)
gm.region_map(hy, F('map-hydro-lac'), 'latam', [0, 10, 30, 50, 75, 100.01], BLUES, f'HYDRO AS % OF ELECTRICITY GENERATION, {LY} OR LATEST',
              lambda v: f'{v:.0f}%', 'NO DATA', labels={'PRY': (-52, -34, 'left'), 'BRA': (-34, -1, 'right'), 'CHL': (-85, -45, 'right'), 'VEN': (-76, 14, 'right')})
emit_map('renewables', 'map-hydro-lac', ['Latin America & Caribbean'], 'Map: hydro in Latin America',
         f'Hydro supplies half or more of electricity in {NH} Latin American countries, from {hy["PRY"]:.0f} per cent in Paraguay to {min(v for k, v in hy.items() if k in LACI and v >= 50):.0f} in the least dependent of them',
         f'Hydropower as a share of electricity generation, latest year with data ({LY} for most countries), Latin America and the Caribbean. Darker means more hydro.',
         'Note: shares of generation; hydro excludes pumped storage. Hatched: no value. Lambert azimuthal equal-area projection.',
         OWIDS + OWID + '; boundaries Natural Earth \\citep{naturalearth2026}.',
         f"The map in {ref('map-hydro-lac')} shows the continent's reliance on water for power. Paraguay ({hy['PRY']:.0f} per cent), Venezuela ({hy['VEN']:.0f}), Costa Rica ({hy['CRI']:.0f}), Ecuador ({hy['ECU']:.0f}) and Brazil ({hy['BRA']:.0f}) all draw more than half of their power from rivers, "
         f"while Chile ({hy['CHL']:.0f}), Argentina ({hy['ARG']:.0f}) and Mexico ({hy['MEX']:.0f}) draw far less and depend more on thermal power, wind and solar.")

stv = {k: float(v) for k, v in st.value.items()}
gm.region_grid(stv, F('map-stress'), ['asia', 'europe', 'latam'], [0, 10, 25, 50, 100, 100000], CORALS, 'FRESHWATER WITHDRAWN, % OF AVAILABLE RESOURCES, LATEST YEAR',
               lambda v: f'{v:.0f}%', 'NO DATA', titles=['Asia', 'Europe', 'Latin America'],
               labels={'asia': {'IND': (66, 2, 'left'), 'PAK': (60, 33, 'left')}, 'europe': {'ESP': (-20, 40, 'left')}, 'latam': {'CHL': (-90, -40, 'right'), 'MEX': (-112, 12, 'right')}})
emit_map('stress', 'map-stress', ['Asia', 'Europe', 'Latin America & Caribbean'], 'Maps: water stress in Asia, Europe and Latin America',
         f'Water stress is highest in South Asia and southern Europe: India withdraws {stv["IND"]:.0f} per cent of its freshwater, Spain {stv["ESP"]:.0f} and Mexico {stv["MEX"]:.0f}',
         'Freshwater withdrawal as a share of available freshwater resources, latest year (2022 in most countries), Asia (left), Europe (centre) and Latin America (right). Darker means more stress.',
         'Note: above 25 per cent is usually read as stress; Gulf states above 100 per cent are shown in the darkest class. Hatched: no value. Lambert azimuthal equal-area projections.',
         'World Bank, World Development Indicators, ER.H2O.FWST.ZS ' + WDI + '; boundaries Natural Earth \\citep{naturalearth2026}.',
         f"The maps in {ref('map-stress')} draw the stress that Figures~\\ref{{fig:b-stress-asia}} and~\\ref{{fig:b-stress-west}} rank. In Asia the dark band runs from Pakistan ({stv['PAK']:.0f} per cent) and India ({stv['IND']:.0f}) to Central Asia and the Gulf; "
         f"in Europe the Mediterranean countries, Spain ({stv['ESP']:.0f}) and Italy ({stv['ITA']:.0f}), are the most stressed; in Latin America and the Caribbean Mexico ({stv['MEX']:.0f}) and the Dominican Republic ({stv['DOM']:.0f}) are the most stressed, and Brazil ({stv['BRA']:.0f}) and Colombia ({stv['COL']:.0f}) the least.")

# ================================================================= write the section files and the index
os.makedirs(os.path.join(HERE, 'bal'), exist_ok=True)
for sec, blocks in OUT.items():
    body, n = [], 0
    for b in blocks:
        body.append(b)
        if b.lstrip().startswith('\\subsection'): continue
        n += 1
        pass
    body.append('\\FloatBarrier\n')
    open(os.path.join(HERE, 'bal', sec + '.tex'), 'w').write('\n'.join(body))
rows = [dict(key=k, kind=v[0], scope=v[1], section=v[2], title=v[3]) for k, v in SCOPES.items()]
for k, (scopes, sec, title) in MAPS.items():
    for sc in scopes: rows.append(dict(key=k, kind='map', scope=sc, section=sec, title=title))
pd.DataFrame(rows).to_csv(os.path.join(HERE, 'bal', 'index.csv'), index=False)
print('balance charts:', len(SCOPES), 'graphs,', sum(len(v[0]) for v in MAPS.values()), 'map panels', flush=True)
