"""Charts and maps for Transitions Lab 2026 Report No. 06, Finance Transitions.
Uses the shared RITA-style chart modules (../shared/ritachart.py, ritamap.py, worldmap.py).
Data: World Bank WDI (api.worldbank.org, source 2) and the Global Findex Database 2025 (api.worldbank.org, source 28)
for every chart not marked UNVERIFIED. UNVERIFIED values come from the Lab's research compilation (17 Dec 2026) or
from Lab Study No. 02 and need a primary source; see VERIFY.md. Charts copied from RITA White Paper 04 are taken from
the RITA repository (set RITA=path/to/RITA). Run: python3 make_figs.py"""
import os, sys, socket, shutil, json, time, urllib.request
import pandas as pd
socket.setdefaulttimeout(60)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc, ritamap as rm, worldmap as wm
_wb_get = rc._get
def _patient_get(url, name):  # the World Bank API returned 502s for long spells in December 2026; wait it out
    for i in range(12):
        try: return _wb_get(url, name)
        except Exception as e: print('wb retry', name, e, flush=True); time.sleep(30)
    return _wb_get(url, name)
rc._get = _patient_get
F = lambda n: os.path.join(HERE, 'figs', n)
os.makedirs(os.path.join(HERE, 'figs'), exist_ok=True)
CACHE = os.path.join(HERE, 'cache'); os.makedirs(CACHE, exist_ok=True)
TEAL, TEAL_T, GREY, INK = '#255E6B', '#A8C4CA', '#B9B6AE', '#111110'
SUN, CORAL, PLUM = '#C99531', '#B4552F', '#4A1F58'
TEALS = ['#E2EEF0', '#AFCDD3', '#76A6B0', '#3D7884', '#1B4650']
SUNS = ['#F6EDD9', '#EBD3A0', '#D9B162', '#C99531', '#8C6517']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
PLUMS = ['#EEE6F0', '#D2BFD8', '#A986B3', '#76498A', '#4A1F58']
HL = ('KEN', 'NGA', 'NLD')
ALL = [rm.feat_iso(f['properties']) for f in rm.ne()['features']]
AGG = {'WLD': 'World', 'SSF': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAS': 'East Asia & Pacific',
       'LCN': 'Latin America', 'NAC': 'North America', 'ECS': 'Europe & Central Asia', 'MEA': 'Middle East & N. Africa'}
AGG_COL = {'World': INK, 'Sub-Saharan Africa': TEAL, 'South Asia': CORAL, 'East Asia & Pacific': '#3E5BA9',
           'Latin America': '#4A8C98', 'North America': PLUM, 'Europe & Central Asia': '#8A877F', 'Middle East & N. Africa': SUN,
           'High income': PLUM, 'Europe & Central Asia (dev.)': '#8A877F'}
pct = lambda b: (f'{round(b):g}' if abs(b - round(b)) < 0.05 else f'{b:g}')

def latest(ind, codes=None):
    d = rc.wb(ind, codes or ALL, mrnev=1); return dict(zip(d.iso3, d.value)), d
def series(ind, start, end, codes=AGG):
    d = rc.wb(ind, list(codes), start=start, end=end); d['name'] = d.iso3.map(codes); return d

# ---------- Global Findex Database (World Bank API, source 28) ----------
def fdx(ind, tries=12):
    """All economies, 2011-2025. Returns DataFrame iso3, country, year, value. Cached in ./cache."""
    fn = os.path.join(CACHE, f'fdx_{ind}.json')
    if not (os.path.exists(fn) and os.path.getsize(fn) > 100):
        url = f'https://api.worldbank.org/v2/country/all/indicator/{ind}?source=28&format=json&per_page=20000&date=2011:2025'
        for k in range(tries):
            try:
                raw = urllib.request.urlopen(url, timeout=90).read(); json.loads(raw); open(fn, 'wb').write(raw); break
            except Exception as e:
                print('retry', ind, e, flush=True); time.sleep(20)
    js = json.load(open(fn))
    rows = [{'iso3': r['country']['id'], 'country': rc.SHORT.get(r['country']['value'], r['country']['value']),
             'year': int(r['date']), 'value': r['value']} for r in (js[1] or []) if r['value'] is not None]
    return pd.DataFrame(rows)
def fdx_latest(ind, since=2021):
    d = fdx(ind); d = d[d.year >= since].sort_values('year').groupby('iso3').tail(1)
    return dict(zip(d.iso3, d.value)), d
FREG = {'WLD': 'World', 'SSA': 'Sub-Saharan Africa', 'SAS': 'South Asia', 'EAP': 'East Asia & Pacific',
        'LAC': 'Latin America', 'MNA': 'Middle East & N. Africa', 'ECA': 'Europe & Central Asia (dev.)', 'HIC': 'High income'}

# ============================ world maps, two per page ============================
acc, accd = fdx_latest('account.t.d'); mm, mmd = fdx_latest('mobileaccount.t.d')
wm.world_pair(dict(values=acc, bins=[0, 25, 50, 75, 90, 100.01], colours=TEALS, title='% OF ADULTS (15+), 2024 OR LATEST', fmt=pct,
                   heading='Account at a financial institution or with a mobile-money provider'),
              dict(values=mm, bins=[0, 5, 15, 30, 50, 100.01], colours=TEALS, title='% OF ADULTS (15+), 2024 OR LATEST', fmt=pct,
                   heading='Mobile money account'), F('fig-world-account'), highlight=HL)

fe, _ = fdx_latest('account.t.d.1'); ma, _ = fdx_latest('account.t.d.2')
gap = {k: ma[k] - fe[k] for k in set(fe) & set(ma)}
p40, _ = fdx_latest('account.t.d.7'); r60, _ = fdx_latest('account.t.d.8')
igap = {k: r60[k] - p40[k] for k in set(p40) & set(r60)}
wm.world_pair(dict(values=gap, bins=[-30, 0, 4, 8, 12, 40], colours=['#E6E4DE'] + CORALS[1:], title='PERCENTAGE POINTS, MEN MINUS WOMEN, 2024 OR LATEST',
                   fmt=lambda b: '' if b in (-30, 40) else f'{b:g}', heading='Gender gap in account ownership'),
              dict(values=igap, bins=[-30, 5, 10, 15, 20, 60], colours=['#E6E4DE'] + CORALS[1:], title='PERCENTAGE POINTS, RICHEST 60% MINUS POOREST 40%, 2024 OR LATEST',
                   fmt=lambda b: '' if b in (-30, 60) else f'{b:g}', heading='Income gap in account ownership'), F('fig-world-gaps'), highlight=HL)

bf, bfd = fdx_latest('fin22a'); bff, bffd = fdx_latest('fin22b')
wm.world_pair(dict(values=bf, bins=[0, 5, 10, 20, 40, 100.01], colours=TEALS, title='% OF ADULTS WHO BORROWED IN THE PAST YEAR, 2024 OR LATEST', fmt=pct,
                   heading='Borrowed from a bank or similar financial institution'),
              dict(values=bff, bins=[0, 10, 20, 30, 45, 100.01], colours=SUNS, title='% OF ADULTS WHO BORROWED IN THE PAST YEAR, 2024 OR LATEST', fmt=pct,
                   heading='Borrowed from family or friends'), F('fig-world-borrow'), highlight=HL)

pc, pcd = latest('FS.AST.PRVT.GD.ZS'); lr, lrd = latest('FR.INR.LEND')
wm.world_pair(dict(values=pc, bins=[0, 15, 30, 60, 100, 1000], colours=TEALS, title='% OF GDP, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Domestic credit to the private sector'),
              dict(values=lr, bins=[0, 5, 10, 15, 20, 1000], colours=CORALS, title='% A YEAR, NOMINAL, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Lending interest rate'), F('fig-world-credit'), highlight=HL)

sp, spd = latest('FR.INR.LNDP'); npl, npld = latest('FB.AST.NPER.ZS')
wm.world_pair(dict(values=sp, bins=[-50, 3, 6, 10, 15, 1000], colours=CORALS, title='LENDING RATE MINUS DEPOSIT RATE, PERCENTAGE POINTS, LATEST YEAR',
                   fmt=lambda b: '' if b in (-50, 1000) else f'{b:g}', heading='Interest rate spread'),
              dict(values=npl, bins=[0, 3, 6, 10, 20, 1000], colours=CORALS, title='% OF GROSS LOANS, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Bank non-performing loans'), F('fig-world-spread'), highlight=HL)

rem, remd = latest('BX.TRF.PWKR.DT.GD.ZS'); rcost, rcostd = latest('SI.RMT.COST.IB.ZS')
wm.world_pair(dict(values=rem, bins=[0, 1, 3, 6, 12, 1000], colours=PLUMS, title='% OF GDP, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Personal remittances received'),
              dict(values=rcost, bins=[0, 3, 5, 7, 10, 100], colours=CORALS, title='% OF A US$200 TRANSFER, AVERAGE COST OF SENDING TO THE COUNTRY, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 100 else '', heading='Cost of receiving a remittance'), F('fig-world-remit'), highlight=HL)

br, brd = latest('FB.CBK.BRCH.P5'); atm, atmd = latest('FB.ATM.TOTL.P5')
wm.world_pair(dict(values=br, bins=[0, 2, 5, 10, 20, 1000], colours=TEALS, title='PER 100,000 ADULTS, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 1000 else '', heading='Commercial bank branches'),
              dict(values=atm, bins=[0, 5, 15, 40, 80, 10000], colours=TEALS, title='PER 100,000 ADULTS, LATEST YEAR',
                   fmt=lambda b: f'{b:g}' if b < 10000 else '', heading='Automated teller machines'), F('fig-world-branches'), highlight=HL)
print('world maps done', flush=True)

# ============================ Africa maps ============================
def afr(values, out, bins, colours, title, fmt, focus=('KEN', 'NGA', 'ZAF'), labels=None):
    rm.africa_map({k: v for k, v in values.items() if k in rc.AFRICA}, F(out), bins=bins, colours=colours, legend_title=title,
                  value_fmt=fmt, note_missing='NO DATA', focus=focus, labels=labels or {})
LBL = {'KEN': (48, -2), 'NGA': (-8, 6), 'ZAF': (34, -33)}
afr(acc, 'fig-map-account', [0, 25, 40, 55, 70, 100.01], TEALS, 'ACCOUNT OWNERSHIP, % OF ADULTS, 2024 OR LATEST', lambda v: f'{v:.0f}%', labels=LBL)
afr(mm, 'fig-map-mobile', [0, 10, 20, 35, 50, 100.01], TEALS, 'MOBILE MONEY ACCOUNT, % OF ADULTS, 2024 OR LATEST', lambda v: f'{v:.0f}%', labels=LBL)
afr(gap, 'fig-map-gender', [-30, 0, 5, 10, 15, 40], ['#E6E4DE'] + CORALS[1:], 'GENDER GAP IN ACCOUNT OWNERSHIP, PERCENTAGE POINTS, 2024 OR LATEST',
    lambda v: f'{v:.0f} pp', labels=LBL)
afr(lr, 'fig-map-lending', [0, 8, 12, 16, 20, 1000], CORALS, 'LENDING INTEREST RATE, % A YEAR, LATEST YEAR', lambda v: f'{v:.1f}%', labels=LBL)
fb, fbd = latest('IC.FRM.BNKS.ZS')
afr(fb, 'fig-map-firms-bank', [0, 5, 10, 20, 30, 100.01], TEALS, 'FIRMS USING BANKS TO FINANCE INVESTMENT, % OF FIRMS, LATEST SURVEY',
    lambda v: f'{v:.0f}%', labels=LBL)
print('africa maps done', flush=True)

# ============================ Findex series and rankings ============================
def fdx_regions(ind, out, ylabel, hl=('Sub-Saharan Africa', 'South Asia', 'World', 'High income', 'East Asia & Pacific')):
    d = fdx(ind); d = d[d.iso3.isin(FREG) & (d.year != 2022)].copy(); d['name'] = d.iso3.map(FREG)
    rc.lines(d, 'year', 'value', 'name', F(out), highlight=hl, colours=AGG_COL, ylabel=ylabel, unit='%')
    return d
ar = fdx_regions('account.t.d', 'fig-account-regions', '% of adults with an account')
mr = fdx_regions('mobileaccount.t.d', 'fig-mobile-regions', '% of adults with a mobile money account',
                 hl=('Sub-Saharan Africa', 'South Asia', 'World', 'Latin America', 'East Asia & Pacific'))

# African countries: financial-institution account vs mobile money account (2024)
fi, fid = fdx_latest('fiaccount.t.d')
d = pd.DataFrame({'iso3': [k for k in acc if k in rc.AFRICA]})
d['country'] = d.iso3.map(dict(zip(accd.iso3, accd.country))); d['fi'] = d.iso3.map(fi); d['mm'] = d.iso3.map(mm); d['acc'] = d.iso3.map(acc)
d = d.dropna(subset=['fi', 'mm'])
rc.dumbbell(d, 'fi', 'mm', F('fig-fi-vs-mobile'), a_name='bank or similar institution', b_name='mobile money', a_col=GREY, b_col=TEAL,
            unit='%', highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'ETH'), xlabel='% of adults with each type of account, 2024 or latest')

# account ownership over time in six African countries
six = {'KEN': 'Kenya', 'NGA': 'Nigeria', 'ZAF': 'South Africa', 'ETH': 'Ethiopia', 'GHA': 'Ghana', 'SEN': 'Senegal', 'COD': 'DR Congo'}
a6 = fdx('account.t.d'); a6 = a6[a6.iso3.isin(six) & (a6.year != 2022)].copy(); a6['name'] = a6.iso3.map(six)
rc.lines(a6, 'year', 'value', 'name', F('fig-account-six'), highlight=tuple(six.values()),
         colours={'Kenya': TEAL, 'Nigeria': CORAL, 'South Africa': SUN, 'Ethiopia': PLUM, 'Ghana': '#3E5BA9', 'Senegal': '#4A8C98', 'DR Congo': '#8A877F'},
         ylabel='% of adults with an account', unit='%')

# gender gap by African country
g = pd.DataFrame({'iso3': [k for k in gap if k in rc.AFRICA]}); g['country'] = g.iso3.map(dict(zip(accd.iso3, accd.country))); g['gap'] = g.iso3.map(gap)
rc.hbar(g, 'gap', F('fig-gender-africa'), single=CORAL, highlight=('KEN', 'NGA', 'ETH', 'GHA', 'RWA', 'UGA', 'TZA', 'SEN', 'MOZ', 'COD'),
        unit=' pp', fmt='{:.0f}', height_per=0.15)

# gaps in sub-Saharan Africa by group, 2024 (dumbbell of the two halves of each split)
grp = [('Women / men', 'account.t.d.1', 'account.t.d.2'), ('Poorest 40% / richest 60%', 'account.t.d.7', 'account.t.d.8'),
       ('Rural / urban', 'account.t.d.9', 'account.t.d.10'), ('Primary or less / secondary or more', 'account.t.d.5', 'account.t.d.6'),
       ('Aged 15-24 / 25 and over', 'account.t.d.3', 'account.t.d.4'), ('Out of / in the labour force', 'account.t.d.11', 'account.t.d.12')]
rows = []
for lab, i1, i2 in grp:
    a_ = fdx(i1); b_ = fdx(i2)
    va = a_[(a_.iso3 == 'SSA') & (a_.year == 2024)].value; vb = b_[(b_.iso3 == 'SSA') & (b_.year == 2024)].value
    if len(va) and len(vb): rows.append({'group': lab, 'iso3': lab, 'lo': float(va.iloc[0]), 'hi': float(vb.iloc[0])})
gg = pd.DataFrame(rows)
rc.dumbbell(gg, 'lo', 'hi', F('fig-gaps-ssa'), label='group', a_name='first group', b_name='second group', a_col=CORAL, b_col=TEAL,
            unit='%', xlabel='% of adults with an account, sub-Saharan Africa, 2024', sort_by='hi')

# sources of borrowing, regions
src = {'fin22a': 'Bank or similar', 'fin22a_1': 'Mobile money provider', 'fin22b': 'Family or friends'}
bb = []
for k, lab in src.items():
    x = fdx(k)
    for reg in ('SSA', 'SAS', 'EAP', 'LAC', 'WLD'):
        s = x[(x.iso3 == reg)].sort_values('year')
        if len(s): bb.append({'reg': FREG[reg], 'src': lab, 'v': s.value.iloc[-1], 'yr': int(s.year.iloc[-1])})
bb = pd.DataFrame(bb).pivot_table(index='reg', columns='src', values='v').reset_index()
bb['reg'] = pd.Categorical(bb.reg, ['Sub-Saharan Africa', 'South Asia', 'East Asia & Pacific', 'Latin America', 'World']); bb = bb.sort_values('reg')
bb['reg'] = bb.reg.astype(str).str.replace(' & ', ' &\n').str.replace('Sub-Saharan Africa', 'Sub-Saharan\nAfrica')
rc.columns(bb, 'reg', list(src.values()), F('fig-borrow-sources'), names=list(src.values()), colours=[TEAL, TEAL_T, SUN], unit='%',
           ylabel='% of adults who borrowed in the past year')

# borrowed formally, African countries
bfa = bfd[bfd.iso3.isin(rc.AFRICA)].copy()
rc.hbar(bfa, 'value', F('fig-borrow-africa'), single=TEAL, highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'ETH', 'RWA'), unit='%', height_per=0.15)

# an account is not credit: account ownership vs formal borrowing, all economies
sc = accd[['iso3', 'country', 'value']].rename(columns={'value': 'acc'}).merge(bfd[['iso3', 'value']].rename(columns={'value': 'bf'}), on='iso3')
sc = sc[sc.iso3.isin(ALL)]
rc.scatter(sc, 'acc', 'bf', F('fig-account-vs-borrow'), highlight=('KEN', 'NGA', 'ZAF', 'GHA', 'UGA', 'ETH', 'IND', 'CHN', 'BRA', 'NLD', 'USA'),
           xlabel='% of adults with an account, 2024 or latest', ylabel='% who borrowed from a bank or similar')

# saved formally vs account, SSA over time
sv = fdx('fin17a.17a1.d'); sv = sv[sv.iso3.isin(FREG) & (sv.year != 2022)].copy(); sv['name'] = sv.iso3.map(FREG)
rc.lines(sv, 'year', 'value', 'name', F('fig-saved-regions'), highlight=('Sub-Saharan Africa', 'South Asia', 'World', 'High income'),
         colours=AGG_COL, ylabel='% who saved formally in the past year', unit='%')
print('findex charts done', flush=True)

# ============================ credit, prices, access points, remittances (WDI) ============================
AFR_CMP = list(rc.AFRICA)
def afr_latest(ind):
    d = rc.wb(ind, AFR_CMP, mrnev=1); return d[d.year >= 2018]
sp_a = afr_latest('FR.INR.LNDP')
rc.hbar(sp_a, 'value', F('fig-spread-africa'), single=CORAL, highlight=('KEN', 'NGA', 'UGA', 'TZA', 'ZAF', 'RWA'), unit=' pp', fmt='{:.1f}', height_per=0.15)
rr_a = afr_latest('FR.INR.RINR')
rr_a = rr_a[rr_a.value.abs() < 40]
rc.hbar(rr_a.assign(value=rr_a.value), 'value', F('fig-real-africa'), single=TEAL, highlight=('KEN', 'NGA', 'UGA', 'TZA', 'ZAF', 'RWA'),
        unit='%', fmt='{:.1f}', height_per=0.15)
npl_a = afr_latest('FB.AST.NPER.ZS')
rc.hbar(npl_a, 'value', F('fig-npl-africa'), single=CORAL, highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'RWA'), unit='%', fmt='{:.1f}', height_per=0.15,
        ref=(5, 'FIVE PER CENT'))
# lending vs deposit rate, African countries
ld = afr_latest('FR.INR.LEND')[['iso3', 'country', 'value', 'year']].rename(columns={'value': 'lend'})
dp = rc.wb('FR.INR.DPST', AFR_CMP, mrnev=1)[['iso3', 'value', 'year']].rename(columns={'value': 'dep', 'year': 'ydep'})
ldp = ld.merge(dp, on='iso3'); ldp = ldp[(ldp.year == ldp.ydep) & (ldp.lend < 45)]
rc.dumbbell(ldp, 'dep', 'lend', F('fig-lend-deposit'), a_name='deposit rate', b_name='lending rate', a_col=GREY, b_col=CORAL, unit='%', fmt='{:.1f}',
            highlight=('KEN', 'NGA', 'UGA', 'TZA', 'ZAF', 'RWA'), xlabel='% a year, nominal, latest year')

# branches over time
bt = series('FB.CBK.BRCH.P5', 2000, 2025)
rc.lines(bt, 'year', 'value', 'name', F('fig-branches-regions'), highlight=('Sub-Saharan Africa', 'World', 'South Asia', 'Europe & Central Asia', 'Latin America'),
         colours=AGG_COL, ylabel='bank branches per 100,000 adults', unit='', fmt='{:.1f}')
# depositors and borrowers at commercial banks, African countries
dep = afr_latest('FB.CBK.DPTR.P3')[['iso3', 'country', 'value']].rename(columns={'value': 'dep'})
bor = afr_latest('FB.CBK.BRWR.P3')[['iso3', 'value']].rename(columns={'value': 'bor'})
db = dep.merge(bor, on='iso3').dropna()
db = db[db.dep < 3000]
rc.dumbbell(db, 'bor', 'dep', F('fig-depositors-borrowers'), a_name='borrowers', b_name='depositors', a_col=CORAL, b_col=TEAL, unit='',
            highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'RWA', 'TZA'), xlabel='per 1,000 adults, commercial banks, latest year since 2018')

# remittances
ra = remd[remd.iso3.isin(rc.AFRICA)].sort_values('value').tail(22)
rc.hbar(ra, 'value', F('fig-remit-africa'), single=PLUM, highlight=('KEN', 'NGA', 'GHA', 'SEN', 'EGY', 'ZWE', 'LSO', 'GMB'), unit='%', fmt='{:.1f}', height_per=0.2)
rca = rcostd[rcostd.iso3.isin(rc.AFRICA)]
rc.hbar(rca, 'value', F('fig-remit-cost'), single=CORAL, highlight=('KEN', 'NGA', 'GHA', 'SEN', 'EGY', 'ZAF', 'UGA'), unit='%', fmt='{:.1f}',
        height_per=0.16, ref=(3, 'SDG TARGET 3%'))
flows = {'BX.TRF.PWKR.CD.DT': 'Remittances received', 'BX.KLT.DINV.CD.WD': 'Foreign direct investment, net inflows', 'DT.ODA.ODAT.CD': 'Net official development assistance'}
fl = []
for k, lab in flows.items():
    x = rc.wb(k, ['SSF'], start=2000, end=2025); x['name'] = lab; x['bn'] = x.value / 1e9; fl.append(x)
fl = pd.concat(fl)
rc.lines(fl, 'year', 'bn', 'name', F('fig-flows-ssa'), highlight=tuple(flows.values()),
         colours={'Remittances received': PLUM, 'Foreign direct investment, net inflows': TEAL, 'Net official development assistance': SUN},
         ylabel='US$ billion, current, sub-Saharan Africa', unit='bn', fmt='{:.0f}')

# firms: bank finance for investment and bank loans, Africa
fbl, fbld = latest('IC.FRM.BNKL.ZS', AFR_CMP)
fbi = fbd[fbd.iso3.isin(rc.AFRICA)][['iso3', 'country', 'value']].rename(columns={'value': 'inv'})
fl2 = fbi.merge(fbld[['iso3', 'value']].rename(columns={'value': 'loan'}), on='iso3').dropna()
rc.dumbbell(fl2, 'inv', 'loan', F('fig-firms-loans'), a_name='use banks to finance investment', b_name='have a bank loan or credit line',
            a_col=GREY, b_col=TEAL, unit='%', highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'RWA', 'TZA', 'ETH'), xlabel='% of formal firms, latest survey')

# currency: local currency per US dollar, index 2015 = 100
fx = rc.wb('PA.NUS.FCRF', ['KEN', 'NGA', 'GHA', 'ZAF', 'EGY', 'ETH', 'ZMB'], start=2015, end=2025)
base = fx[fx.year == 2015].set_index('iso3').value
fx['idx'] = fx.apply(lambda r: r.value / base[r.iso3] * 100, axis=1)
fx['name'] = fx.country
rc.lines(fx, 'year', 'idx', 'name', F('fig-fx-index'), highlight=('Kenya', 'Nigeria', 'Ghana', 'Egypt', 'Ethiopia', 'South Africa', 'Zambia', 'Uganda'),
         colours={'Kenya': TEAL, 'Nigeria': CORAL, 'Ghana': '#3E5BA9', 'Egypt': SUN, 'Ethiopia': PLUM, 'South Africa': '#8A877F', 'Zambia': '#4A8C98', 'Uganda': '#7FA33B'},
         ylabel='local currency per US dollar, 2015 = 100', unit='', fmt='{:.0f}')
# inflation vs lending rate, Africa
inf = rc.wb('FP.CPI.TOTL.ZG', AFR_CMP, start=2018, end=2025)[['iso3', 'value', 'year']].rename(columns={'value': 'inf'})
il = ld.merge(inf, on=['iso3', 'year']); il = il[(il.inf < 40) & (il.lend < 45)]
rc.scatter(il, 'inf', 'lend', F('fig-inflation-lending'), highlight=('KEN', 'NGA', 'GHA', 'UGA', 'ZAF', 'RWA', 'TZA', 'MDG', 'MWI'),
           xlabel='consumer price inflation, % a year', ylabel='lending interest rate, % a year', fit=True)
print('wdi charts done', flush=True)

# ============================ Lab compilation and Study No. 02 values (UNVERIFIED) ============================
pg = pd.DataFrame({'y': ['2020', '2021', '2022', '2023', '2024', '2025', '2026\n(pipeline)'], 'v': [5.1, 7.6, 10.2, 13.1, 15.8, 18.4, 22.8]})
rc.columns(pg, 'y', ['v'], F('fig-payg-contracts'), colours=[TEAL], unit='m', fmt='{:.1f}', ylabel='active PAYG contracts, millions, end of year')
ar_ = pd.DataFrame({'year': [2021, 2022, 2023, 2024, 2025, 2026], 'v': [11.2, 12.6, 14.1, 16.3, 18.7, 19.8], 'name': ['30-day arrears'] * 6})
rc.lines(ar_, 'year', 'v', 'name', F('fig-payg-arrears'), highlight=('30-day arrears',), colours={'30-day arrears': CORAL},
         ylabel='% of PAYG contracts 30 days in arrears', unit='%', fmt='{:.1f}', ylim=(0, 24))
ac = pd.DataFrame({'country': ['Nigeria', 'Uganda', 'Ghana', 'Tanzania', 'Kenya', 'Rwanda'], 'iso3': ['NGA', 'UGA', 'GHA', 'TZA', 'KEN', 'RWA'],
                   'v': [24, 21, 21, 19, 18, 15]})
rc.hbar(ac, 'v', F('fig-arrears-country'), single=CORAL, highlight=('KEN', 'NGA'), unit='%', height_per=0.32)
cl = pd.DataFrame({'seg': ['Renewable IPPs', 'Green bond refinancing', 'Electric mobility', 'Climate-tech', 'SME climate loans', 'Cold chain',
                           'Household frontier'], 'v': [820, 480, 410, 310, 290, 240, 90]}); cl['iso3'] = cl.seg
rc.hbar(cl, 'v', F('fig-climate-segments'), label='seg', single=TEAL, highlight=('Household frontier', 'SME climate loans'), unit='m', fmt='${:,.0f}', height_per=0.3)
tk = pd.DataFrame({'p': ['Solar home system', 'Fridge, motorcycle, irrigation', 'Off-grid solar (Study 02)', 'E-motorcycle (Study 02)', 'Clean cookstove (Study 02)'],
                   'lo': [180, 680, 80, 1200, 40], 'hi': [420, 2400, 350, 2800, 180]}); tk['iso3'] = tk.p
rc.dumbbell(tk, 'lo', 'hi', F('fig-payg-tickets'), label='p', a_name='low end', b_name='high end', a_col=TEAL_T, b_col=TEAL, fmt='${:,.0f}',
            xlabel='US dollars per contract (ticket size)')
cc = pd.DataFrame({'s': ['Unsecured commercial debt', 'Securitised tranches'], 'lo': [14, 9], 'hi': [18, 12]}); cc['iso3'] = cc.s
rc.dumbbell(cc, 'lo', 'hi', F('fig-payg-cost'), label='s', a_name='low end', b_name='high end', a_col=TEAL_T, b_col=TEAL, unit='%',
            xlabel='cost of capital to PAYG lenders, % a year')
cg = pd.DataFrame({'y': ['2023', '2026', '2027\n(low)', '2027\n(high)'], 'v': [0.7, 2.4, 3.5, 4.2]})
rc.columns(cg, 'y', ['v'], F('fig-climate-lending'), colours=[TEAL], unit='bn', fmt='${:.1f}', ylabel='US$ billion disbursed a year')
pu = pd.DataFrame({'y': ['2022', '2026'], 'v': [1.1, 4.1]})
rc.columns(pu, 'y', ['v'], F('fig-productive-use'), colours=[TEAL], unit='bn', fmt='${:.1f}', ylabel='productive-use finance, US$ billion')
print('compilation charts done', flush=True)

# ============================ charts reused from RITA ============================
RITA = os.environ.get('RITA', '/home/user/RITA')
reuse = {'who-builds-africas-green-industry-private-sector-and-finance': ['fig-01-private-credit', 'fig-02-private-credit-trend', 'fig-03-lending-rate',
         'fig-04-credit-constrained', 'fig-05-investment-private-total', 'fig-06-savings-investment', 'fig-07-fdi', 'fig-09-credit-manufacturing',
         'fig-map-private-credit']}
pre = {'who-builds-africas-green-industry-private-sector-and-finance': 'rita-wp04-'}
for dd, figs in reuse.items():
    for f in figs:
        for ext in ('.pdf', '.png', '.csv'):
            srcf = os.path.join(RITA, 'papers', dd, 'figs', f + ext)
            if os.path.exists(srcf): shutil.copy(srcf, F(pre[dd] + f + ext))
print('rita charts copied', flush=True)


# ====================================================================================================
# Global balance additions (Dec 2026): maps and graphs for Asia, ASEAN, Latin America, the Caribbean, Europe and the US.
# Every chart writes its own LaTeX block (headline, how-to-read, note, source and an interpreting paragraph) into
# gen-<section>.tex, which the chapters \input. Numbers in the text are computed from the same data frames as the charts.
# ====================================================================================================
import regionmap as gm
import numpy as np
BAL = {}
CITE_W, CITE_F = r'\citep{worldbank2026wdi}', r'\citep{findex2025}'
ASIA_C, LAT_C, CAR_C, EUR_C, GLB_C = '#3E5BA9', '#4A8C98', CORAL, PLUM, SUN
LINEC = ['#3E5BA9', CORAL, SUN, PLUM, '#4A8C98', '#7FA33B', '#8A877F', TEAL]
NM = dict(zip(*[rc.wb('NY.GDP.PCAP.CD', ALL, mrnev=1)[c] for c in ('iso3', 'country')]))
NM.update({'XKX': 'Kosovo', 'KOR': 'South Korea', 'VEN': 'Venezuela', 'TUR': 'Türkiye', 'LAO': 'Laos', 'RUS': 'Russia', 'SVK': 'Slovakia', 'GBR': 'United Kingdom',
           'USA': 'United States', 'BHS': 'Bahamas', 'KGZ': 'Kyrgyzstan', 'HKG': 'Hong Kong', 'EGY': 'Egypt', 'IRN': 'Iran', 'DOM': 'Dominican Rep.', 'TTO': 'Trinidad & Tobago',
           'VCT': 'St Vincent', 'LCA': 'St Lucia', 'ATG': 'Antigua & Barbuda', 'KNA': 'St Kitts & Nevis', 'MKD': 'North Macedonia', 'BIH': 'Bosnia & Herz.', 'MDA': 'Moldova',
           'TLS': 'Timor-Leste', 'SGP': 'Singapore', 'PSE': 'West Bank & Gaza'})
nm = lambda i: NM.get(i, i)
def lat(ind, codes, since=2019):
    d = rc.wb(ind, ALL, mrnev=1); d = d[d.iso3.isin(codes) & (d.year >= since)].copy(); d['country'] = d.iso3.map(nm); return d
def flat(ind, codes, since=2021):
    v, d = fdx_latest(ind, since); d = d[d.iso3.isin(codes)].copy(); d['country'] = d.iso3.map(nm); return d
def gv(d, i): return float(d.loc[d.iso3 == i, 'value'].iloc[0])
def med(d): return float(d.value.median())
def top(d, k=1, asc=False): s = d.sort_values('value', ascending=asc).head(k); return [(r.country, r.value) for r in s.itertuples()]
def yrs(d): return f'{int(d.year.min())} to {int(d.year.max())}' if d.year.min() != d.year.max() else f'{int(d.year.max())}'
def tex(s): return s.replace('&', r'\&').replace('%', r'\%')
def emit(sec, key, kicker, headline, howto, note, source, para, compact=False, pos='t'):
    cmd = 'ritachartS' if compact else 'ritachart'
    blk = f'{para}\n\n\\{cmd}[{pos}]{{{kicker}}}{{{headline}}}{{\\ritahowto{{{howto}}}}}{{figs/fig-{key}}}{{{note}}}{{{source}}}{{fig:{key}}}\n'
    import re as _re; blk = _re.sub(r'(?<!\\)\$', r'\\$', blk)
    BAL.setdefault(sec, []).append(blk)
def sub(sec, title, intro=None):
    BAL.setdefault(sec, []).append(f'\\subsection{{{title}}}\n' + (f'\n{intro}\n' if intro else ''))
SRC_F = lambda code: f'World Bank, Global Findex Database 2025, {code} {CITE_F}.'
SRC_W = lambda code: f'World Bank, World Development Indicators, {code} {CITE_W}.'
def regmap(key, values, regions, titles, bins, colours, title, fmt, labels=None, focus=()):
    gm.region_grid(values, F(f'fig-map-{key}'), regions, bins, colours, title, fmt, 'NO DATA', titles=titles, labels=labels or {}, focus=focus)
P = lambda x, n=0: f'{x:.{n}f}'

def sset(D, codes, since=2019): x = D[D.iso3.isin(codes) & (D.year >= since)].copy(); x['country'] = x.iso3.map(nm); return x

Y = lambda d, i, y: float(d[(d.iso3 == i) & (d.year == y)].value.iloc[0])
def Ylast(d, i): s = d[d.iso3 == i].sort_values('year'); return int(s.year.iloc[-1]), float(s.value.iloc[-1])


# ---------------------------------------------------------------- maps
fdi, fdid = latest('BX.KLT.DINV.WD.GD.ZS')
R = lambda f, d: round(f, d)
# M1 account ownership: Asia, Latin America, Europe
regmap('account-asia-latam-europe', acc, ['asia', 'latam', 'europe'], ['ASIA', 'LATIN AMERICA AND THE CARIBBEAN', 'EUROPE'],
       [0, 25, 50, 75, 90, 100.01], TEALS, 'ACCOUNT OWNERSHIP, % OF ADULTS, 2024 OR LATEST', lambda v: f'{v:.0f}%',
       labels={'asia': {'IND': (64, -3, 'left')}, 'latam': {'MEX': (-116, 6, 'left'), 'BRA': (-62, -40, 'left')}}, focus=('IND', 'CHN', 'BRA', 'MEX'))
# M2 formal borrowing in ASEAN
regmap('borrow-asean', bf, ['asean'], ['SOUTHEAST ASIA'], [0, 8, 12, 16, 20, 100.01], TEALS, 'BORROWED FROM A BANK OR SIMILAR, % OF ADULTS, 2024 OR LATEST',
       lambda v: f'{v:.0f}%', labels={'asean': {'PHL': (128, 22, 'left'), 'IDN': (96, -9, 'left'), 'VNM': (110, 23, 'left')}}, focus=('PHL', 'IDN', 'VNM'))
# M3 gender gap: Asia and Latin America
regmap('gender-asia-latam', gap, ['asia', 'latam'], ['ASIA', 'LATIN AMERICA AND THE CARIBBEAN'], [-10, 0, 4, 8, 12, 30], ['#E6E4DE'] + CORALS[1:],
       'GENDER GAP IN ACCOUNT OWNERSHIP, PERCENTAGE POINTS (MEN MINUS WOMEN), 2024 OR LATEST', lambda v: '' if v in (-10, 30) else f'{int(round(v))} pp',
       labels={'asia': {'IND': (64, -3, 'left')}, 'latam': {'MEX': (-116, 6, 'left')}}, focus=('IND', 'MEX'))
# M4 remittances: Caribbean and Central America, Asia, Europe
regmap('remit-car-asia-europe', rem, ['caribbean', 'asia', 'europe'], ['CENTRAL AMERICA AND CARIBBEAN', 'ASIA', 'EUROPE'], [0, 1, 3, 6, 12, 30], PLUMS,
       'PERSONAL REMITTANCES RECEIVED, % OF GDP, LATEST YEAR', lambda v: f'{v:.0f}%',
       labels={'caribbean': {'HTI': (-77, 26, 'left'), 'HND': (-93, 7, 'left')}, 'asia': {'NPL': (84, 41, 'left')}}, focus=('HTI', 'HND', 'JAM', 'SLV'))
# M5 private credit: Asia, Latin America
regmap('credit-asia-latam', pc, ['asia', 'latam'], ['ASIA', 'LATIN AMERICA AND THE CARIBBEAN'], [0, 15, 30, 60, 100, 250], TEALS, 'PRIVATE CREDIT, % OF GDP, LATEST YEAR',
       lambda v: f'{v:.0f}%', labels={'asia': {'CHN': (110, -8, 'left'), 'IND': (64, -3, 'left')}, 'latam': {'BRA': (-62, -40, 'left')}}, focus=('CHN', 'IND', 'BRA'))
# M6 FDI: ASEAN and Latin America
regmap('fdi-asean-latam', fdi, ['asean', 'latam'], ['SOUTHEAST ASIA', 'LATIN AMERICA AND THE CARIBBEAN'], [0, 1, 2, 4, 8, 20], CORALS,
       'FOREIGN DIRECT INVESTMENT, NET INFLOWS, % OF GDP, LATEST YEAR', lambda v: f'{v:.1f}%', labels={'asean': {'VNM': (110, 23, 'left')}, 'latam': {'BRA': (-62, -40, 'left')}}, focus=('VNM', 'BRA'))
G0 = lambda v: '0' if abs(v) < 0.5 else P(v)

# ---- map texts (numbers from the same dicts that drew the maps)
ASEAN = ['BRN','KHM','IDN','LAO','MYS','MMR','PHL','SGP','THA','VNM']
ASIA = ASEAN + ['CHN','IND','JPN','KOR','BGD','PAK','LKA','NPL','MNG','BTN','AFG','MDV','TLS','PRK']
LATAM = ['ARG','BOL','BRA','CHL','COL','CRI','CUB','DOM','ECU','SLV','GTM','HTI','HND','JAM','MEX','NIC','PAN','PRY','PER','TTO','URY','VEN','BLZ','GUY','SUR','BHS','BRB']
def sel(dct, codes): return {k: v for k, v in dct.items() if k in codes}
def v_(dct, i): return float(dct[i])
a_as, a_la = sel(acc, ASIA), sel(acc, LATAM)
EURC = ['ALB','AUT','BEL','BGR','BIH','BLR','CHE','CYP','CZE','DEU','DNK','ESP','EST','FIN','FRA','GBR','GRC','HRV','HUN','IRL','ISL','ITA','LTU','LUX','LVA','MDA','MKD','MLT','MNE','NLD','NOR','POL','PRT','ROU','RUS','SRB','SVK','SVN','SWE','UKR','XKX','TUR']
a_eu = sel(acc, EURC)
mn = lambda dct: min(dct, key=dct.get); mx = lambda dct: max(dct, key=dct.get)
sub('accounts', 'Account ownership in Asia, Latin America and Europe',
    'The Africa maps above are one part of a global picture. The same Global Findex indicators show where adults outside Africa still lack an account, where women lag, and where credit and remittances matter most.')
emit('accounts', 'map-account-asia-latam-europe', 'Map: Asia, Latin America and Europe',
     f'Account ownership is near-universal in most of Europe and East Asia, but {nm(mn(a_as))} ({P(a_as[mn(a_as)])} per cent), {nm(mn(a_la))} ({P(a_la[mn(a_la)])}) and {nm(mn(a_eu))} ({P(a_eu[mn(a_eu)])}) are the lowest in their regions',
     'Share of adults (15+) with an account at a financial institution or a mobile money provider, 2024 or latest, in three regions.',
     'Note: grey countries have no 2021-or-later Global Findex value. India, China, Brazil and Mexico are outlined.', SRC_F('account.t.d'),
     f'Outside Africa the account gap is concentrated in a few large economies. In Asia, {nm(mn(a_as))} has {P(a_as[mn(a_as)])} per cent of adults with an account, against {P(acc["IND"])} in India, {P(acc["CHN"])} in China and {P(acc["IDN"])} in Indonesia. Brazil ({P(acc["BRA"])} per cent) and Mexico ({P(acc["MEX"])}) are far above the Latin American low of {P(a_la[mn(a_la)])} in {nm(mn(a_la))}, and in Europe the lowest value is {P(a_eu[mn(a_eu)])} in {nm(mn(a_eu))} (Figure~\\ref{{fig:map-account-asia-latam-europe}}). The account gap is therefore not a problem of one continent: the lowest-ownership economy in each of the three regions is a different country \\citep{{findex2025}}.', pos='p')
sub('borrow', 'Borrowing and credit in Asia and Latin America')
b_as = sel(bf, ASEAN)
emit('borrow', 'map-borrow-asean', 'Map: Southeast Asia',
     f'Formal borrowing in Southeast Asia runs from {P(b_as[mn(b_as)])} per cent of adults in {nm(mn(b_as))} to {P(b_as[mx(b_as)])} per cent in {nm(mx(b_as))}',
     'Share of adults (15+) who borrowed from a bank or similar institution in the past year, 2024 or latest, ASEAN members with data.',
     'Note: grey countries have no 2021-or-later value. The Philippines, Indonesia and Vietnam are outlined.', SRC_F('fin22a'),
     f'In the three largest ASEAN economies, {P(bf["PHL"])} per cent of adults in the Philippines, {P(bf["IDN"])} in Indonesia and {P(bf["VNM"])} in Vietnam borrowed formally in the past year (Figure~\\ref{{fig:map-borrow-asean}}). Singapore, at {P(b_as["SGP"])} per cent, is the outlier; excluding it, the range is {P(b_as[mn(b_as)])} to {P(sorted(b_as.values())[-2])} per cent \\citep{{findex2025}}.')
a_g = sel(gap, ASIA + LATAM)
sub('leftout', 'The gender gap in Asia and Latin America')
emit('leftout', 'map-gender-asia-latam', 'Map: Asia and Latin America',
     f'The gender gap in account ownership is widest in {nm(mx(a_g))} ({P(a_g[mx(a_g)])} points) and {nm(sorted(a_g, key=a_g.get)[-2])} ({P(sorted(a_g.values())[-2])})',
     'Account ownership among men minus women, percentage points, 2024 or latest, Asia and Latin America.',
     'Note: negative or zero values mean women are as likely as men to have an account. India and Mexico are outlined.', SRC_F('account.t.d.1 and account.t.d.2'),
     f'India\'s gap is {G0(gap["IND"])} points and that in Mexico is {G0(gap["MEX"])} (Figure~\\ref{{fig:map-gender-asia-latam}}). The median gap across the {len(a_g)} Asian and Latin American economies with data is {P(float(np.median(list(a_g.values()))),1)} points. The gap is a feature of several non-African economies too (Figure~\\ref{{fig:mapgender}}) \\citep{{findex2025}}.')
r_c = sel(rem, LATAM + ASIA + EURC)
rtop = sorted(r_c, key=r_c.get, reverse=True)
emit('remit', 'map-remit-car-asia-europe', 'Map: Central America, Asia and Europe',
     f'Remittances equal {P(r_c[rtop[0]])} per cent of GDP in {nm(rtop[0])}, {P(r_c[rtop[1]])} in {nm(rtop[1])} and {P(r_c[rtop[2]])} in {nm(rtop[2])}',
     'Personal remittances received, per cent of GDP, latest year, in Central America and the Caribbean, Asia and Europe.',
     'Note: Haiti, Honduras, Jamaica and El Salvador are outlined. Grey countries have no data.', SRC_W('BX.TRF.PWKR.DT.GD.ZS'),
     f'Remittance dependence is not an African feature. Haiti ({P(rem["HTI"])} per cent of GDP), Honduras ({P(rem["HND"])}), Jamaica ({P(rem["JAM"])}) and El Salvador ({P(rem["SLV"])}) receive far more relative to the economy than India ({P(rem["IND"])}), and Nepal receives {P(rem["NPL"])} (Figure~\\ref{{fig:map-remit-car-asia-europe}}) \\citep{{worldbank2026wdi}}.', pos='p')
emit('depth', 'map-credit-asia-latam', 'Map: Asia and Latin America',
     f'Private credit is {P(pc["CHN"])} per cent of GDP in China and {P(pc["IND"])} in India, against {P(pc["BRA"])} in Brazil and {P(pc["MEX"])} in Mexico',
     'Domestic credit to the private sector by banks, per cent of GDP, latest year, Asia and Latin America.',
     'Note: China, India and Brazil are outlined. Grey countries have no data.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'The depth of credit varies widely across the two regions (Figure~\\ref{{fig:map-credit-asia-latam}}). China has {P(pc["CHN"])} per cent of GDP in private credit, India {P(pc["IND"])}, Brazil {P(pc["BRA"])} and Mexico {P(pc["MEX"])}, against {P(pc["VNM"])} in Vietnam and {P(pc["THA"])} in Thailand \\citep{{worldbank2026wdi}}.')
emit('remit', 'map-fdi-asean-latam', 'Map: Southeast Asia and Latin America',
     f'Vietnam draws {P(fdi["VNM"],1)} per cent of GDP in foreign direct investment, Brazil {P(fdi["BRA"],1)} per cent',
     'Foreign direct investment, net inflows, per cent of GDP, latest year, ASEAN and Latin America.',
     'Note: Vietnam and Brazil are outlined. Grey countries have no data.', SRC_W('BX.KLT.DINV.WD.GD.ZS'),
     f'FDI is one channel of long-term foreign capital. Vietnam receives {P(fdi["VNM"],1)} per cent of GDP, Indonesia {P(fdi["IDN"],1)}, the Philippines {P(fdi["PHL"],1)} and Brazil {P(fdi["BRA"],1)} (Figure~\\ref{{fig:map-fdi-asean-latam}}). Sector breakdowns, including climate-related projects, are not available in the open data used here \\citep{{worldbank2026wdi}}.')

print('maps done', flush=True)


# ---------------------------------------------------------------- accounts
def fser(ind, codes, lab=None, drop22=True):
    d = fdx(ind); d = d[d.iso3.isin(codes)].copy()
    if drop22: d = d[d.year != 2022]
    d['name'] = d.iso3.map(lab or nm); return d
def at(d, iso, yr): 
    s = d[(d.iso3 == iso) & (d.year == yr)].value; return float(s.iloc[0]) if len(s) else None
def first(d, iso): s = d[d.iso3 == iso].sort_values('year'); return int(s.year.iloc[0]), float(s.value.iloc[0])
P = lambda x, n=0: f'{x:.{n}f}'
SSA24 = at(fdx('account.t.d'), 'SSA', 2024)
accA = fdx('account.t.d')

# A1 ASEAN over time
asean_c = ['PHL', 'IDN', 'VNM', 'THA', 'MYS', 'KHM']
d = fser('account.t.d', asean_c + ['SSA'], {**NM, 'SSA': 'Sub-Saharan Africa'}, drop22=False)
rc.lines(d, 'year', 'value', 'name', F('fig-account-asean'), highlight=tuple(d.name.unique()),
         colours={'Philippines': CORAL, 'Indonesia': '#3E5BA9', 'Vietnam': SUN, 'Thailand': PLUM, 'Malaysia': '#7FA33B', 'Cambodia': '#8A877F', 'Sub-Saharan Africa': TEAL},
         ylabel='% of adults with an account', unit='%')
emit('accounts', 'account-asean', 'Accounts in Southeast Asia',
     f'Vietnam tripled account ownership to \\ritanum{{{P(at(d,"VNM",2024))} per cent}} of adults; the Philippines and Indonesia, at {P(at(d,"PHL",2024))} and {P(at(d,"IDN",2024))} per cent, are still below sub-Saharan Africa',
     'Share of adults (15+) with an account at a financial institution or with a mobile money provider, Global Findex survey years 2011 to 2024, six ASEAN economies and sub-Saharan Africa for comparison.',
     'Note: survey years are 2011, 2014, 2017, 2021 and 2024; Vietnam was surveyed in 2022 instead of 2021, and Cambodia has no 2011 value. Lines connect survey years and say nothing about the years between.',
     SRC_F('account.t.d'),
     f'Southeast Asia is often read as one success story, but its account story is two. Thailand and Malaysia, at {P(at(d,"THA",2024))} and {P(at(d,"MYS",2024))} per cent of adults in 2024, were already at {P(at(d,"THA",2011))} and {P(at(d,"MYS",2011))} per cent in 2011 and have since closed the gap. Vietnam went from {P(at(d,"VNM",2011))} per cent to {P(at(d,"VNM",2024))} in thirteen years, the fastest climb among the larger ASEAN economies. Indonesia, the Philippines and Cambodia ({P(at(d,"IDN",2024))}, {P(at(d,"PHL",2024))} and {P(at(d,"KHM",2024))} per cent) are all below sub-Saharan Africa ({P(SSA24)} per cent) and the Philippines has not moved since 2021 (Figure~\\ref{{fig:account-asean}}). Africa is therefore not the only place where an account is still not universal, and the Asian laggards cannot be explained by mobile money alone \\citep{{findex2025}}.', compact=True)

# A2 Latin America over time
lat_c = ['BRA', 'MEX', 'COL', 'PER', 'ARG', 'CHL']
d = fser('account.t.d', lat_c, drop22=False)
rc.lines(d, 'year', 'value', 'name', F('fig-account-latam'), highlight=tuple(d.name.unique()),
         colours={'Brazil': '#7FA33B', 'Mexico': CORAL, 'Colombia': SUN, 'Peru': PLUM, 'Argentina': '#4A8C98', 'Chile': '#3E5BA9'}, ylabel='% of adults with an account', unit='%')
mx = {y: at(d, 'MEX', y) for y in (2011, 2017, 2022, 2024)}
emit('accounts', 'account-latam', 'Accounts in Latin America',
     f'Brazil, Chile and Argentina now exceed \\ritanum{{80 per cent}} of adults; Mexico and Colombia, the region\'s other large economies, are at {P(at(d,"MEX",2024))} and {P(at(d,"COL",2024))} per cent',
     'Share of adults (15+) with an account, Global Findex survey years 2011 to 2024, six Latin American economies.',
     'Note: Mexico was surveyed in 2022 in place of 2021. Lines connect survey years and say nothing about the years between.', SRC_F('account.t.d'),
     f'Latin America looks well banked in the regional average, but the average hides a split between the Southern Cone and Brazil on one side and the large Andean and Mexican economies on the other. Brazil went from {P(at(d,"BRA",2011))} to {P(at(d,"BRA",2024))} per cent of adults between 2011 and 2024, a period that includes the central bank\'s launch of the instant-payment system Pix in 2020 \\citep{{bcb2020pix}}; Argentina from {P(at(d,"ARG",2011))} to {P(at(d,"ARG",2024))}. Mexico, with {P(mx[2011])} per cent in 2011 and {P(mx[2024])} in 2024, has the lowest ownership of the six, and Colombia\'s ratio fell from {P(at(d,"COL",2021))} per cent in 2021 to {P(at(d,"COL",2024))} (Figure~\\ref{{fig:account-latam}}). Ownership of a payment account is the rail; whether it becomes credit is a separate question, and Brazil is the only one of the six in which more than 40 per cent of adults borrowed from a bank or similar institution in the past year (Figure~\\ref{{fig:borrow-latam}}) \\citep{{findex2025}}.', compact=True)

# A3 South Asia and China
sa_c = ['IND', 'CHN', 'BGD', 'PAK', 'NPL', 'LKA']
d = fser('account.t.d', sa_c)
rc.lines(d, 'year', 'value', 'name', F('fig-account-southasia'), highlight=tuple(d.name.unique()),
         colours={'India': CORAL, 'China': '#3E5BA9', 'Bangladesh': '#7FA33B', 'Pakistan': PLUM, 'Nepal': SUN, 'Sri Lanka': '#8A877F'}, ylabel='% of adults with an account', unit='%')
emit('accounts', 'account-southasia', 'Accounts in India, China and South Asia',
     f'India went from \\ritanum{{{P(at(d,"IND",2011))} to {P(at(d,"IND",2024))} per cent}} of adults in thirteen years, closing on China; Pakistan is at {P(at(d,"PAK",2024))} and Bangladesh slipped to {P(at(d,"BGD",2024))}',
     'Share of adults (15+) with an account at a financial institution or with a mobile money provider, Global Findex survey years 2011 to 2024, China, India and four South Asian economies.',
     'Note: survey years are 2011, 2014, 2017, 2021 and 2024. Lines connect survey years and say nothing about the years between.', SRC_F('account.t.d'),
     f'India and China are now level, both at {P(at(d,"IND",2024))} per cent of adults, but they got there differently: China was already at {P(at(d,"CHN",2011))} per cent in 2011, while India more than doubled from {P(at(d,"IND",2011))} per cent, with most of the rise before 2017. Their neighbours did not follow. Bangladesh peaked at {P(at(d,"BGD",2021))} per cent in 2021 and fell to {P(at(d,"BGD",2024))} in 2024, and Pakistan, at {P(at(d,"PAK",2024))} per cent, has the lowest ownership in Asia (Figure~\\ref{{fig:account-southasia}}). Sub-Saharan Africa, at {P(SSA24)} per cent, is therefore ahead of Bangladesh and Pakistan on this measure, a reminder that account ownership follows policy and payment rails more closely than it follows income \\citep{{findex2025}}.', compact=True)

# A4 Latin America and the Caribbean ranking
lac_c = ['BRA', 'VEN', 'CHL', 'ARG', 'TTO', 'URY', 'CRI', 'BLZ', 'DOM', 'ECU', 'PAN', 'PRY', 'PER', 'COL', 'BOL', 'MEX', 'SLV', 'HND', 'GTM', 'NIC', 'JAM']
d = flat('account.t.d', lac_c, 2021); d['year'] = d.year.astype(int)
rc.hbar(d, 'value', F('fig-account-lac'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'HND', 'SLV', 'JAM', 'GTM'), unit='%', xmax=100, height_per=0.17)
emit('accounts', 'account-lac', 'Accounts in Latin America and the Caribbean',
     f'Fewer than half of adults in Nicaragua, Guatemala, Honduras and El Salvador have an account, against {P(gv(d,"BRA"))} per cent in Brazil',
     'Share of adults (15+) with an account at a financial institution or with a mobile money provider, 2024 (Jamaica 2021), 21 economies in Latin America and the Caribbean.',
     'Note: Haiti and most Caribbean island states are not covered by the 2024 survey. Jamaica is the 2021 value, the latest available.', SRC_F('account.t.d'),
     f'The ranking runs from {P(gv(d,"NIC"))} per cent of adults in Nicaragua to {P(gv(d,"BRA"))} in Brazil, a spread of {P(gv(d,"BRA")-gv(d,"NIC"))} points. The four Central American economies with the weakest ownership (Nicaragua, Guatemala, Honduras and El Salvador, {P(gv(d,"NIC"))}, {P(gv(d,"GTM"))}, {P(gv(d,"HND"))} and {P(gv(d,"SLV"))} per cent) are also among the region\'s most remittance-dependent economies (Chapter~\\ref{{sec:remit}}), so for many households the first financial transaction is likely to be receiving a transfer rather than making a deposit. Jamaica, at {P(gv(d,"JAM"))} per cent in 2021, and Trinidad and Tobago ({P(gv(d,"TTO"))}) show the Caribbean can reach three in four adults (Figure~\\ref{{fig:account-lac}}) \\citep{{findex2025}}.')

assert gv(d, 'VEN') > 80 and min(gv(d, c) for c in ('NIC', 'GTM', 'HND', 'SLV')) > 0 and max(gv(d, c) for c in ('NIC', 'GTM', 'HND', 'SLV')) < 50
_bf = flat('fin22a', ['BRA', 'MEX', 'COL', 'PER', 'ARG', 'CHL'], 2021); assert (_bf.value > 40).sum() == 1

# A5 account ownership against income, all economies
gdp = rc.wb('NY.GDP.PCAP.PP.CD', ALL, mrnev=1); gdp = gdp[gdp.year >= 2022][['iso3', 'value']].rename(columns={'value': 'gdp'})
sc = accd[['iso3', 'country', 'value']].rename(columns={'value': 'acc'}).merge(gdp, on='iso3'); sc = sc[sc.iso3.isin(ALL)]
_x = np.log10(sc.gdp); _b = np.polyfit(_x, sc.acc, 1); sc['points_above_fit'] = sc.acc - (_b[0] * _x + _b[1])
rc.scatter(sc, 'gdp', 'acc', F('fig-account-income'), highlight=('KEN', 'NGA', 'IND', 'CHN', 'IDN', 'PHL', 'VNM', 'BRA', 'MEX', 'COL', 'PAK', 'NIC', 'USA', 'DEU', 'THA'),
           xlabel='GDP per capita, PPP, current international dollars, latest year (logarithmic scale)', ylabel='% of adults with an account, 2024 or latest', logx=True, fit=True)
r = np.corrcoef(np.log10(sc.gdp), sc.acc)[0, 1]
lowinc = sc[(sc.gdp < sc.gdp.median()) & (sc.acc > 80)].sort_values('acc', ascending=False)
emit('accounts', 'account-income', 'Accounts and income',
     f'Income explains only part of account ownership across {len(sc)} economies: India and Kenya sit far above the line and Nicaragua, Pakistan and Mexico far below it',
     'Each dot is an economy: GDP per capita at purchasing-power parity (horizontal, logarithmic) against the share of adults with an account (vertical). Colours mark regions; the dashed line is the log-linear fit across all economies shown.',
     'Note: GDP per capita is the latest year since 2022. Economies not in a named region are drawn in grey. Fit is a simple regression on the logarithm of income and is descriptive only.',
     f'World Bank, Global Findex Database 2025, account.t.d {CITE_F}; World Bank, World Development Indicators, NY.GDP.PCAP.PP.CD {CITE_W}.',
     f'Across {len(sc)} economies, the correlation between the logarithm of income per head and account ownership is {r:.2f}, so income explains about {100*r*r:.0f} per cent of the variation. The rest is policy. India\'s ownership ({P(gv(sc.rename(columns={"acc":"value"}),"IND"))} per cent) is about 28 points above what its income predicts; Kenya\'s ({P(gv(sc.rename(columns={"acc":"value"}),"KEN"))}) is 37 points above it. On the other side, Pakistan, Nicaragua and Mexico, at {P(gv(sc.rename(columns={"acc":"value"}),"PAK"))}, {P(gv(sc.rename(columns={"acc":"value"}),"NIC"))} and {P(gv(sc.rename(columns={"acc":"value"}),"MEX"))} per cent, fall 21 to 34 points below the line (Figure~\\ref{{fig:account-income}}). Policy and rails, not income alone, decide who is banked \\citep{{findex2025,worldbank2026wdi}}.')

# ---------------------------------------------------------------- mobile money
mmv, mmd2 = fdx_latest('mobileaccount.t.d', 2021); fiv, fid2 = fdx_latest('fiaccount.t.d', 2021)
asia_m = ['IND', 'IDN', 'PHL', 'VNM', 'THA', 'MYS', 'BGD', 'PAK', 'KHM', 'NPL', 'LKA', 'MNG', 'KOR', 'SGP']
lat_m = ['BRA', 'MEX', 'COL', 'PER', 'ARG', 'PAN', 'ECU', 'BOL', 'GTM', 'SLV', 'HND', 'DOM', 'PRY', 'VEN']
d = pd.DataFrame({'iso3': asia_m + lat_m}); d['country'] = d.iso3.map(nm); d['fi'] = d.iso3.map(fiv); d['mm'] = d.iso3.map(mmv); d = d.dropna(subset=['fi', 'mm']).copy()
d = d[d.iso3 != 'LKA']
rc.dumbbell(d, 'fi', 'mm', F('fig-fi-vs-mobile-asia-latam'), a_name='bank or similar institution', b_name='mobile money', a_col=GREY, b_col=LAT_C, unit='%',
            highlight=('IND', 'IDN', 'PHL', 'VNM', 'BRA', 'MEX', 'COL', 'BGD', 'PAK'), xlabel='% of adults with each type of account, 2024 or latest', sort_by='mm')
D = d.rename(columns={'mm': 'value'}).set_index('iso3', drop=False)
D2 = d.set_index('iso3')
nmm = int((d.mm > d.fi).sum())
emit('mobile', 'fi-vs-mobile-asia-latam', 'Mobile money beyond Africa',
     f'Outside Africa, mobile money has overtaken bank accounts in only {nmm} of {len(d)} Asian and Latin American economies; Brazil, at {P(D2.mm["BRA"])} per cent of adults, is the highest outside Korea and Mongolia',
     'Share of adults (15+) with a bank or similar account and with a mobile money account, 2024 or latest, 27 economies in Asia and Latin America with a mobile money value.',
     'Note: the mobile money question is asked only where the service is offered, so some economies are missing. The two shares overlap: many adults hold both.', SRC_F('fiaccount.t.d and mobileaccount.t.d'),
     f'Outside Africa, mobile money sits on top of the banks. In {len(d)-nmm} of the {len(d)} Asian and Latin American economies in the chart more adults hold a bank or similar account than a mobile money account; the only exception is {D2[D2.mm>D2.fi].country.iloc[0]} ({P(D2.mm["PAK"])} per cent against {P(D2.fi["PAK"])}). Brazil ({P(D2.mm["BRA"])} per cent), Malaysia ({P(D2.mm["MYS"])}), Thailand ({P(D2.mm["THA"])}) and Mongolia ({P(D2.mm["MNG"])}) all have more than two in five adults on mobile money, but sit on top of near-universal bank access. Where banks reach fewer adults the two are closer: Bangladesh has {P(D2.mm["BGD"])} per cent on mobile money against {P(D2.fi["BGD"])} at a bank, Cambodia {P(D2.mm["KHM"])} against {P(D2.fi["KHM"])}, the Philippines {P(D2.mm["PHL"])} against {P(D2.fi["PHL"])} (Figure~\\ref{{fig:fi-vs-mobile-asia-latam}}). Kenya\'s 87 per cent is an outlier in the world, not the leading edge of a general pattern \\citep{{findex2025}}.')


# ---------------------------------------------------------------- who is left out
ASIA_G = ['PAK', 'BGD', 'IND', 'IDN', 'PHL', 'VNM', 'THA', 'MYS', 'KHM', 'LAO', 'NPL', 'LKA', 'CHN', 'MNG', 'KOR', 'JPN', 'SGP']
d = pd.DataFrame({'iso3': ASIA_G}); d['country'] = d.iso3.map(nm); d['value'] = d.iso3.map(gap); d = d.dropna(); d['value'] = d.value.round(0) + 0.0
rc.hbar(d, 'value', F('fig-gender-asia'), single=ASIA_C, highlight=('PAK', 'BGD', 'IND', 'IDN', 'PHL', 'VNM', 'CHN'), unit=' pp', fmt='{:.0f}', height_per=0.17)
G = d.set_index('iso3').value
emit('leftout', 'gender-asia', 'The gender gap in Asia',
     f'Pakistan\'s gender gap, \\ritanum{{{P(G.PAK)} points}}, is the widest in Asia and almost four times the African median of 8; India has closed its gap',
     'Share of men with an account minus share of women with an account, percentage points, 2024, 17 Asian economies. Negative values mean that more women than men have an account.',
     'Note: gaps below one point in either direction are within the sampling error of the survey.', SRC_F('account.t.d.1 and account.t.d.2'),
     f'The gender gap is not only an African problem. In Asia it runs from {P(G.PAK)} points in Pakistan and {P(G.BGD)} in Bangladesh to {P(G.IND)} in India and {P(G.CHN)} in China, and in the Philippines women are ahead of men by {P(-G.PHL)} points. {int((G>8).sum())} of the {len(G)} economies have gaps above the African median of 8 points (Figure~\\ref{{fig:gender-asia}}). Pakistan and Bangladesh both have large mobile money sectors (Figure~\\ref{{fig:fi-vs-mobile-asia-latam}}) and still the widest gaps in the region, which suggests that the gap reflects who controls household money and what documents a woman can show more than which rail is available \\citep{{findex2025}}.', compact=True)

# L2 Latin America
d = pd.DataFrame({'iso3': ['BRA', 'MEX', 'COL', 'ARG', 'CHL', 'PER', 'ECU', 'BOL', 'PRY', 'URY', 'CRI', 'PAN', 'GTM', 'SLV', 'HND', 'NIC', 'DOM', 'TTO', 'BLZ', 'VEN']})
d['country'] = d.iso3.map(nm); d['value'] = d.iso3.map(gap); d = d.dropna(); d['value'] = d.value.round(0) + 0.0
rc.hbar(d, 'value', F('fig-gender-latam'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'GTM', 'HND', 'SLV', 'DOM', 'NIC'), unit=' pp', fmt='{:.0f}', height_per=0.17)
G = d.set_index('iso3').value
emit('leftout', 'gender-latam', 'The gender gap in Latin America',
     f'El Salvador\'s gender gap, \\ritanum{{{P(G.SLV)} points}}, and Honduras\'s, {P(G.HND)}, are the widest in the region; in Argentina women are ahead of men',
     'Share of men with an account minus share of women with an account, percentage points, 2024, 20 Latin American and Caribbean economies. Negative values mean that more women than men have an account.',
     'Note: gaps below one point in either direction are within the sampling error of the survey.', SRC_F('account.t.d.1 and account.t.d.2'),
     f'Latin America\'s gender picture is split. In the Southern Cone and Venezuela the gap is small or reversed, with women {P(-G.ARG)} points ahead in Argentina. In Central America and the Andes it is large: El Salvador ({P(G.SLV)} points), Honduras ({P(G.HND)}), Colombia ({P(G.COL)}), Panama ({P(G.PAN)}), Guatemala ({P(G.GTM)}) and Mexico ({P(G.MEX)}) are all above the African median of 8 points (Figure~\\ref{{fig:gender-latam}}). The two widest gaps, in El Salvador and Honduras, are in two of the three economies in the region where remittances exceed a quarter of GDP (Chapter~\\ref{{sec:remit}}), so the households that depend most on money from abroad are also those in which women are least likely to hold an account \\citep{{findex2025}}.', compact=True)

# L3 income gap, selected economies on four continents
p40d = fdx_latest('account.t.d.7', 2021)[0]; r60d = fdx_latest('account.t.d.8', 2021)[0]
sel = ['IND', 'CHN', 'IDN', 'PHL', 'VNM', 'BGD', 'PAK', 'BRA', 'MEX', 'COL', 'PER', 'GTM', 'HND', 'TUR', 'ROU', 'POL', 'KEN', 'NGA', 'ETH', 'ZAF']
d = pd.DataFrame({'iso3': sel}); d['country'] = d.iso3.map(nm); d['poor'] = d.iso3.map(p40d); d['rich'] = d.iso3.map(r60d); d = d.dropna(); d['gap'] = d.rich - d.poor
rc.dumbbell(d, 'poor', 'rich', F('fig-income-gap-global'), a_name='poorest 40% of households', b_name='richest 60% of households', a_col=CORAL, b_col=TEAL, unit='%',
            highlight=('IND', 'IDN', 'PHL', 'BRA', 'MEX', 'COL', 'KEN', 'NGA'), xlabel='% of adults with an account, 2024 or latest', sort_by='rich')
Dg = d.set_index('iso3')
emit('leftout', 'income-gap-global', 'The income gap on four continents',
     f'Vietnam\'s income gap in account ownership, \\ritanum{{{P(Dg.gap.VNM)} points}}, is the widest of 20 economies; India\'s, {P(Dg.gap.IND)}, is the narrowest and Kenya\'s is {P(Dg.gap.KEN)}',
     'Share of adults with an account among the poorest 40 per cent and the richest 60 per cent of households within each economy, 2024 or latest, 20 economies in Asia, Latin America, Europe and Africa. Labelled value: richest 60 per cent.',
     'Note: the survey splits households by within-economy income; the poorest 40 per cent in a rich economy are better off than in a poor one. Gaps are the difference between the two dots.', SRC_F('account.t.d.7 and account.t.d.8'),
     f'Among the 20 economies, {int((d.gap>20).sum())} have a gap of more than 20 points between the richest 60 and the poorest 40 per cent of households: Vietnam ({P(Dg.gap.VNM)}), Nigeria ({P(Dg.gap.NGA)}), Romania ({P(Dg.gap.ROU)}), the Philippines ({P(Dg.gap.PHL)}), Peru ({P(Dg.gap.PER)}), Colombia ({P(Dg.gap.COL)}), Pakistan ({P(Dg.gap.PAK)}) and Mexico ({P(Dg.gap.MEX)}). India ({P(Dg.gap.IND)} points), Türkiye, Poland, Kenya and Ethiopia (about {P(Dg.gap.KEN)}) are the narrowest. In Kenya, {P(Dg.poor.KEN)} per cent of the poorest 40 per cent of households have an account, more than in Poland ({P(Dg.poor.POL)}), Brazil ({P(Dg.poor.BRA)}) or Türkiye ({P(Dg.poor.TUR)}); in Pakistan it is {P(Dg.poor.PAK)} (Figure~\\ref{{fig:income-gap-global}}) \\citep{{findex2025}}.', compact=False)


# ---------------------------------------------------------------- borrowing and saving
def bankfam(codes, since=2021):
    d = pd.DataFrame({'iso3': codes}); d['country'] = d.iso3.map(nm)
    d['bank'] = d.iso3.map(fdx_latest('fin22a', since)[0]); d['family'] = d.iso3.map(fdx_latest('fin22b', since)[0]); return d.dropna().copy()
d = bankfam(['PHL', 'IDN', 'VNM', 'THA', 'MYS', 'KHM', 'LAO', 'MMR', 'SGP'])
rc.dumbbell(d, 'family', 'bank', F('fig-borrow-asean'), a_name='family or friends', b_name='bank or similar institution', a_col=GREY, b_col=ASIA_C, unit='%',
            highlight=('PHL', 'IDN', 'VNM'), xlabel='% of adults who borrowed in the past year, 2024 (Myanmar and Singapore 2021)', sort_by='bank')
B = d.set_index('iso3')
emit('borrow', 'borrow-asean', 'Borrowing in Southeast Asia',
     f'Filipinos borrow from family or friends ({P(B.family.PHL)} per cent of adults) about five times as often as from a bank ({P(B.bank.PHL)} per cent); only Singapore borrows more from banks than from family',
     'Share of adults (15+) who borrowed in the past year from a bank or similar institution (labelled) and from family or friends, 2024 (2021 for Myanmar and Singapore), nine ASEAN economies.',
     'Note: Myanmar and Singapore are 2021 values, the latest available. The two sources overlap: an adult can borrow from both.', SRC_F('fin22a and fin22b'),
     f'ASEAN\'s formal credit looks like Africa\'s. In the Philippines ({P(B.bank.PHL)} per cent of adults), Vietnam ({P(B.bank.VNM)}) and Laos ({P(B.bank.LAO)}), fewer than one adult in ten borrowed from a bank or similar institution in the past year, close to sub-Saharan Africa\'s 6.8 per cent, and in each of them more adults borrowed from family or friends ({P(B.family.PHL)}, {P(B.family.VNM)} and {P(B.family.LAO)} per cent). Only Singapore ({P(B.bank.SGP)} against {P(B.family.SGP)}) borrows more from banks than from family and friends; Thailand ({P(B.bank.THA)} against {P(B.family.THA)}) and Indonesia ({P(B.bank.IDN)} against {P(B.family.IDN)}) are still on the informal side (Figure~\\ref{{fig:borrow-asean}}). The Philippines\' {P(B.family.PHL)} per cent matches the 46 per cent of adults in sub-Saharan Africa who borrowed from family or friends \\citep{{findex2025}}.', compact=True)
assert (B.family > B.bank).sum() == 8 and B.bank.SGP > B.family.SGP

# B2 Latin America and the Caribbean: formal borrowing
d = bankfam(['BRA', 'URY', 'ARG', 'DOM', 'CHL', 'BLZ', 'BOL', 'PRY', 'PER', 'ECU', 'MEX', 'PAN', 'CRI', 'VEN', 'COL', 'JAM', 'SLV', 'HND', 'GTM', 'NIC'])
rc.hbar(d.rename(columns={'bank': 'value'}), 'value', F('fig-borrow-latam'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'JAM', 'SLV', 'HND', 'GTM', 'DOM'), unit='%', fmt='{:.0f}', xmax=60, height_per=0.17)
B = d.set_index('iso3')
emit('borrow', 'borrow-latam', 'Borrowing in Latin America and the Caribbean',
     f'Brazil (\\ritanum{{{P(B.bank.BRA)} per cent}}) and Uruguay ({P(B.bank.URY)}) are the only Latin American economies where more than two in five adults borrowed from a bank; Nicaragua, Guatemala and Honduras are below ten',
     'Share of adults (15+) who borrowed from a bank or similar financial institution in the past year, 2024 (Chile, Uruguay and Jamaica 2021), 20 economies in Latin America and the Caribbean.',
     'Note: Chile, Uruguay and Jamaica are 2021 values, the latest available. Haiti is not covered.', SRC_F('fin22a'),
     f'Formal credit in Latin America is as uneven as accounts. Brazil ({P(B.bank.BRA)} per cent of adults) and Uruguay ({P(B.bank.URY)}, 2021) are far ahead; Argentina ({P(B.bank.ARG)}) and the Dominican Republic ({P(B.bank.DOM)}) follow. Mexico ({P(B.bank.MEX)}) and Colombia ({P(B.bank.COL)}) are only about twice the African median of 6.6 per cent, and Nicaragua, Guatemala, Honduras and El Salvador, at {P(B.bank.NIC)} to {P(B.bank.SLV)} per cent, are close to it (Figure~\\ref{{fig:borrow-latam}}). In every one of the 20 economies, more adults borrowed from family or friends (13 per cent or more) than the African median borrows from a bank, so informal credit is a global default rather than an African exception \\citep{{findex2025}}.', compact=False)
assert B.family.min() > 12.9 and B.bank.gt(40).sum() == 2

# B3 South and East Asia dumbbell
d = bankfam(['CHN', 'IND', 'PAK', 'BGD', 'NPL', 'LKA', 'MNG', 'KOR', 'JPN'])
rc.dumbbell(d, 'family', 'bank', F('fig-borrow-asia'), a_name='family or friends', b_name='bank or similar institution', a_col=GREY, b_col=ASIA_C, unit='%',
            highlight=('IND', 'CHN', 'PAK', 'BGD'), xlabel='% of adults who borrowed in the past year, 2024 (Japan and Korea 2021)', sort_by='bank')
B = d.set_index('iso3')
emit('borrow', 'borrow-asia', 'Borrowing in India, China and East Asia',
     f'Pakistan\'s adults borrow from family or friends ({P(B.family.PAK)} per cent) almost ten times as often as from a bank; in China, Mongolia, Japan and Korea banks lead by a wide margin',
     'Share of adults (15+) who borrowed in the past year from a bank or similar institution (labelled) and from family or friends, 2024 (2021 for Japan and Korea), nine Asian economies outside ASEAN.',
     'Note: Japan and Korea are 2021 values, the latest available. The two sources overlap.', SRC_F('fin22a and fin22b'),
     f'Asia\'s two giants differ sharply in credit. In China {P(B.bank.CHN)} per cent of adults borrowed from a bank or similar institution in the past year, against {P(B.family.CHN)} from family or friends; in India the shares are {P(B.bank.IND)} and {P(B.family.IND)}. Pakistan ({P(B.bank.PAK)} against {P(B.family.PAK)}) and Nepal ({P(B.bank.NPL)} against {P(B.family.NPL)}) have the informal-credit pattern that Chapter~\\ref{{sec:borrow}} shows for Africa. Bangladesh ({P(B.bank.BGD)} per cent from banks) and Sri Lanka ({P(B.bank.LKA)}) are in between, while in Korea and Japan banks lent to {P(B.bank.KOR)} and {P(B.bank.JPN)} per cent of adults (Figure~\\ref{{fig:borrow-asia}}). \\citep{{findex2025}}.', compact=True)

# B4 bank versus family: four continents
d = bankfam(['USA', 'DEU', 'GBR', 'FRA', 'ITA', 'POL', 'ROU', 'TUR', 'UKR', 'BRA', 'MEX', 'COL', 'CHN', 'IND', 'IDN', 'PHL', 'KEN', 'NGA', 'ZAF', 'GHA'])
rc.dumbbell(d, 'family', 'bank', F('fig-borrow-global'), a_name='family or friends', b_name='bank or similar institution', a_col=GREY, b_col=SUN, unit='%',
            highlight=('USA', 'BRA', 'CHN', 'IND', 'PHL', 'KEN', 'NGA', 'MEX'), xlabel='% of adults who borrowed in the past year, 2024 (2021 for most high-income economies)', sort_by='bank')
B = d.set_index('iso3')
emit('borrow', 'borrow-global', 'Who lends: bank or family',
     f'Banks lend to {P(B.bank.USA)} per cent of adults in the United States, {P(B.bank.GBR)} in Britain and {P(B.bank.CHN)} in China; family and friends are the larger source in Nigeria, Kenya, Indonesia, the Philippines, India and Mexico',
     'Share of adults (15+) who borrowed in the past year from a bank or similar institution (labelled) and from family or friends, 20 economies on four continents, 2024 or latest.',
     'Note: the survey year is 2021 for the United States, Germany, Britain, France and Italy and 2024 elsewhere. The two sources overlap.', SRC_F('fin22a and fin22b'),
     f'Putting four continents on one chart shows that the African pattern is the low end of a global gradient, not a separate world. In the United States {P(B.bank.USA)} per cent of adults borrowed from a bank or similar institution, in Germany {P(B.bank.DEU)}, in Britain {P(B.bank.GBR)}, in China {P(B.bank.CHN)} and in Brazil {P(B.bank.BRA)}. In Mexico ({P(B.bank.MEX)}), Indonesia ({P(B.bank.IDN)}), India ({P(B.bank.IND)}), Colombia ({P(B.bank.COL)}) and the Philippines ({P(B.bank.PHL)}) it is in the range of South Africa ({P(B.bank.ZAF)}) and Ghana ({P(B.bank.GHA)}), and Kenya and Nigeria are at {P(B.bank.KEN)} and {P(B.bank.NGA)} per cent. Family and friends matter everywhere, from {P(B.family.ITA)} per cent of adults in Italy and {P(B.family.GBR)} in Britain to {P(B.family.NGA)} in Nigeria (Figure~\\ref{{fig:borrow-global}}). Nigeria, with {P(B.bank.NGA)} per cent from banks, is the extreme of the gradient, not a different category \\citep{{findex2025}}.', compact=False)


# ---------------------------------------------------------------- credit depth
PCT = rc.wb('FS.AST.PRVT.GD.ZS', ALL + ['SSF'], start=2000, end=2025); PCT['name'] = PCT.iso3.map({**NM, 'SSF': 'Sub-Saharan Africa'})
def pser(codes, ylab='private credit, % of GDP'): return PCT[PCT.iso3.isin(codes)].copy()
# D1 ASEAN
d = pser(['THA', 'MYS', 'VNM', 'IDN', 'PHL', 'KHM'])
rc.lines(d, 'year', 'value', 'name', F('fig-credit-asean'), highlight=tuple(d.name.unique()),
         colours={'Thailand': PLUM, 'Malaysia': '#7FA33B', 'Vietnam': SUN, 'Indonesia': '#3E5BA9', 'Philippines': CORAL, 'Cambodia': '#8A877F'},
         ylabel='domestic credit to the private sector, % of GDP', unit='%')
emit('depth', 'credit-asean', 'Credit depth in Southeast Asia',
     f'Cambodia\'s private credit rose from {P(Y(d,"KHM",2005))} per cent of GDP in 2005 to \\ritanum{{{P(Ylast(d,"KHM")[1])} per cent}}; Indonesia\'s is still only {P(Ylast(d,"IDN")[1])} per cent',
     'Domestic credit to the private sector, per cent of GDP, 2000 to latest year, six ASEAN economies.',
     'Note: lines end in the latest year available (Vietnam 2022, others 2024 or 2025); Indonesia and Thailand start in 2010.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'Southeast Asia has two kinds of credit system. Thailand ({P(Ylast(d,"THA")[1])} per cent of GDP), Malaysia ({P(Ylast(d,"MYS")[1])}) and Vietnam ({P(Ylast(d,"VNM")[1])} in {Ylast(d,"VNM")[0]}) have credit as large as the economy or larger, and Cambodia built {P(Ylast(d,"KHM")[1])} per cent from {P(Y(d,"KHM",2005))} in twenty years. Indonesia ({P(Ylast(d,"IDN")[1])} per cent, up from {P(Y(d,"IDN",2010))} in 2010) and the Philippines ({P(Ylast(d,"PHL")[1])}) have credit that is deep by African standards, where the median economy is at 17 per cent, but shallow beside their neighbours (Figure~\\ref{{fig:credit-asean}}). The depth of Southeast Asian credit is a choice about banks, property and state lenders, not a regional constant \\citep{{worldbank2026wdi}}.', compact=True)

# D2 Latin America and the Caribbean ranking
lac_cr = ['CHL', 'HND', 'PAN', 'BRA', 'SLV', 'ECU', 'PRY', 'BOL', 'CRI', 'COL', 'PER', 'JAM', 'GTM', 'MEX', 'DOM', 'NIC', 'URY', 'ARG', 'HTI', 'TTO', 'BRB', 'BLZ', 'GUY']
d = lat('FS.AST.PRVT.GD.ZS', lac_cr)
rc.hbar(d, 'value', F('fig-credit-lac'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'HND', 'SLV', 'JAM', 'HTI', 'CHL'), unit='%', fmt='{:.0f}', height_per=0.17)
C = d.set_index('iso3').value
emit('depth', 'credit-lac', 'Credit depth in Latin America and the Caribbean',
     f'Honduras and El Salvador lend {P(C.HND)} and {P(C.SLV)} per cent of GDP to the private sector while fewer than half of their adults have an account; Haiti lends {P(C.HTI)} per cent',
     'Domestic credit to the private sector, per cent of GDP, latest year (2024 or 2025), 23 economies in Latin America and the Caribbean.',
     'Note: Honduras and Nicaragua are 2024 values. Credit is measured in the banking system and includes loans to firms and property, not only to households.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'Credit depth and inclusion are not the same thing. Chile ({P(C.CHL)} per cent of GDP), Honduras ({P(C.HND)}), Brazil ({P(C.BRA)}), Panama ({P(C.PAN)}) and El Salvador ({P(C.SLV)}) are the deepest in the region, yet in Honduras and El Salvador fewer than half of adults hold an account (Figure~\\ref{{fig:account-lac}}), which suggests that bank credit reaches a narrow group of firms and households. At the other end Haiti ({P(C.HTI)} per cent), Argentina ({P(C.ARG)}), Uruguay ({P(C.URY)}) and Mexico ({P(C.MEX)}) lend little: less than half of the private credit, relative to GDP, of Honduras. Jamaica ({P(C.JAM)}) and Trinidad and Tobago ({P(C.TTO)}) are in the middle (Figure~\\ref{{fig:credit-lac}}) \\citep{{worldbank2026wdi}}.', compact=False)

# D3 India, China and peers over time
d = pser(['CHN', 'IND', 'BGD', 'PAK', 'KOR', 'LKA'])
rc.lines(d, 'year', 'value', 'name', F('fig-credit-asia'), highlight=tuple(d.name.unique()),
         colours={'China': '#3E5BA9', 'India': CORAL, 'Bangladesh': '#7FA33B', 'Pakistan': PLUM, 'South Korea': SUN, 'Sri Lanka': '#8A877F'},
         ylabel='domestic credit to the private sector, % of GDP', unit='%')
emit('depth', 'credit-asia', 'Credit depth in India, China and South Asia',
     f'China\'s private credit rose from {P(Y(d,"CHN",2000))} to \\ritanum{{{P(Ylast(d,"CHN")[1])} per cent}} of GDP; India\'s is {P(Ylast(d,"IND")[1])} and Pakistan\'s has fallen to {P(Ylast(d,"PAK")[1])}',
     'Domestic credit to the private sector, per cent of GDP, 2000 to latest year, China, India, Bangladesh, Pakistan, South Korea and Sri Lanka.',
     'Note: lines end in the latest year available (Sri Lanka 2019, China and South Korea 2024, India, Bangladesh and Pakistan 2025).', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'China\'s private credit was already {P(Y(d,"CHN",2000))} per cent of GDP in 2000 and is now {P(Ylast(d,"CHN")[1])}, and South Korea\'s rose from {P(Y(d,"KOR",2000))} to {P(Ylast(d,"KOR")[1])}; both industrialised with deep, state-directed banking systems. India\'s ratio rose from {P(Y(d,"IND",2000))} per cent in 2000 to {P(Y(d,"IND",2015))} in 2015 and has since fallen back to {P(Ylast(d,"IND")[1])}, and Bangladesh\'s fell from {P(Y(d,"BGD",2015))} per cent in 2015 to {P(Ylast(d,"BGD")[1])}. Pakistan, at {P(Ylast(d,"PAK")[1])} per cent, lends less to the private sector than the median African economy (17 per cent) (Figure~\\ref{{fig:credit-asia}}). Deep credit is the experience of East Asia, not of South Asia \\citep{{worldbank2026wdi}}.', compact=True)

# D4 Europe and the United States
eu_c = ['USA', 'CHE', 'DNK', 'NOR', 'SWE', 'GBR', 'FRA', 'NLD', 'AUT', 'PRT', 'DEU', 'ESP', 'ITA', 'GRC', 'TUR', 'ALB', 'POL', 'HUN', 'ROU', 'UKR']
d = lat('FS.AST.PRVT.GD.ZS', eu_c)
rc.hbar(d, 'value', F('fig-credit-europe'), single=EUR_C, highlight=('USA', 'DEU', 'FRA', 'GBR', 'POL', 'ROU', 'UKR'), unit='%', fmt='{:.0f}', height_per=0.17)
C = d.set_index('iso3').value
emit('depth', 'credit-europe', 'Credit depth in Europe and the United States',
     f'Private credit is {P(C.USA)} per cent of GDP in the United States and {P(C.CHE)} in Switzerland, but only {P(C.ROU)} in Romania and {P(C.UKR)} in Ukraine: Europe has its own shallow-credit belt',
     'Domestic credit to the private sector, per cent of GDP, latest year (2023 to 2025), 20 economies in Europe and the United States.',
     'Note: Germany is a 2023 value; Poland, Hungary, Denmark and Britain are 2024.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'Even inside Europe credit depth varies by more than a factor of ten. The United States ({P(C.USA)} per cent of GDP), Switzerland ({P(C.CHE)}), Denmark ({P(C.DNK)}) Sweden ({P(C.SWE)}), Norway ({P(C.NOR)}), Britain ({P(C.GBR)}) and France ({P(C.FRA)}) have private credit as large as the economy or larger. Germany ({P(C.DEU)}), Italy ({P(C.ITA)}) and Greece ({P(C.GRC)}) are lower, and the central and eastern European economies lower again: Poland {P(C.POL)}, Romania {P(C.ROU)} and Ukraine {P(C.UKR)} per cent (Figure~\\ref{{fig:credit-europe}}). Romania and Ukraine are shallower than Kenya (29 per cent), so low credit is not unique to Africa, and in Europe it coexists with near-universal bank accounts \\citep{{worldbank2026wdi,findex2025}}.', compact=False)

# D5 Central America and the Caribbean
car_c = ['HND', 'PAN', 'SLV', 'BRB', 'TTO', 'CRI', 'JAM', 'BLZ', 'GTM', 'NIC', 'DOM', 'BHS', 'HTI', 'LCA', 'ATG', 'VCT', 'KNA', 'GRD', 'DMA']
d = lat('FS.AST.PRVT.GD.ZS', car_c)
rc.hbar(d, 'value', F('fig-credit-caribbean'), single=CAR_C, highlight=('HND', 'SLV', 'JAM', 'HTI', 'DOM', 'GTM', 'NIC'), unit='%', fmt='{:.0f}', height_per=0.2)
C = d.set_index('iso3').value
emit('depth', 'credit-caribbean', 'Credit in Central America and the Caribbean',
     f'Haiti\'s private credit, \\ritanum{{{P(C.HTI)} per cent}} of GDP, is the lowest of {len(d)} Central American and Caribbean economies; Honduras\'s, {P(C.HND)} per cent, is the highest',
     'Domestic credit to the private sector, per cent of GDP, latest year (2024 or 2025), Central American and Caribbean economies with a value.',
     'Note: Honduras and Nicaragua are 2024 values.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'The islands and the isthmus show as wide a spread of credit systems as Africa does. Honduras ({P(C.HND)} per cent of GDP), Panama ({P(C.PAN)}), St Kitts and Nevis ({P(C.KNA)}), El Salvador ({P(C.SLV)}) and Barbados ({P(C.BRB)}) have private credit above half of GDP, Jamaica is at {P(C.JAM)} and Guatemala at {P(C.GTM)}, and Haiti ({P(C.HTI)}) has almost none (Figure~\\ref{{fig:credit-caribbean}}). In Haiti and Jamaica the largest financial inflow from outside is the remittance, not a loan from a bank at home (Chapter~\\ref{{sec:remit}}) \\citep{{worldbank2026wdi}}.', compact=False)


# ---------------------------------------------------------------- price of credit
LEND = rc.wb('FR.INR.LEND', ALL, mrnev=1); LEND = LEND[LEND.year >= 2015]
def lend_set(codes, since=2019):
    d = LEND[LEND.iso3.isin(codes) & (LEND.year >= since)].copy(); d['country'] = d.iso3.map(nm); return d
# P1 Latin America lending rates
d = lend_set(['ARG', 'BRA', 'HND', 'COL', 'HTI', 'JAM', 'MEX', 'PER', 'CHL', 'DOM', 'GTM', 'NIC', 'PRY', 'BOL', 'ECU', 'URY', 'CRI', 'PAN', 'SLV', 'TTO', 'BHS', 'BRB', 'BLZ', 'GUY', 'VEN'], 2019)
rc.hbar(d, 'value', F('fig-lending-latam'), single=LAT_C, highlight=('ARG', 'BRA', 'MEX', 'COL', 'HTI', 'JAM', 'HND', 'DOM'), unit='%', fmt='{:.1f}', height_per=0.17)
L = d.set_index('iso3').value
afr_l = LEND[LEND.iso3.isin(rc.AFRICA) & (LEND.year >= 2019)]
emit('price', 'lending-latam', 'Lending rates in Latin America and the Caribbean',
     f'Argentina and Brazil lend at \\ritanum{{{P(L.ARG)} and {P(L.BRA)} per cent}} a year, about three times the African median of 14.3; Mexico lends at {P(L.MEX)} per cent and the Bahamas at {P(L.BHS)}',
     'Bank lending interest rate, per cent a year, nominal, latest year since 2019, 25 economies in Latin America and the Caribbean with a value.',
     'Note: nominal rates; the year differs by economy (2021 to 2025). Chile, Ecuador, El Salvador and Venezuela report no lending rate since 2019.', SRC_W('FR.INR.LEND'),
     f'The price of credit in Latin America is set by monetary history. Argentina ({P(L.ARG)} per cent) and Brazil ({P(L.BRA)}) are the only two economies above 20 per cent, and they are above every African economy bar two, Madagascar and Zimbabwe (Figure~\\ref{{fig:lending-latam}}). At the other end the Bahamas ({P(L.BHS)}), Costa Rica ({P(L.CRI)}) and Panama ({P(L.PAN)}) lend at about the cost of money in an advanced economy. Mexico ({P(L.MEX)}), Uruguay ({P(L.URY)}) and Bolivia ({P(L.BOL)}) lend at about 10 per cent or less, while Honduras ({P(L.HND)}), the Dominican Republic ({P(L.DOM)}), Haiti ({P(L.HTI)}) and Colombia ({P(L.COL)}) are around or above the African median of 14.3 per cent. That a lending rate can be {P(L.BHS)} per cent in the Bahamas and {P(L.ARG)} per cent in Argentina is a reminder that the price of credit in Africa, too, is a property of the currency and the central bank before it is a property of the borrower (Chapter~\\ref{{sec:hurdle}}) \\citep{{worldbank2026wdi}}.', compact=False)

# P2 ASEAN lending rates and spreads: dumbbell deposit vs lending
DEPO = rc.wb('FR.INR.DPST', ALL, mrnev=1)
def lend_dep(codes, since=2019):
    a = LEND[LEND.iso3.isin(codes) & (LEND.year >= since)][['iso3', 'country', 'value', 'year']].rename(columns={'value': 'lend'})
    b = DEPO[DEPO.iso3.isin(codes)][['iso3', 'value', 'year']].rename(columns={'value': 'dep', 'year': 'ydep'})
    x = a.merge(b, on='iso3'); x = x[(x.year - x.ydep).abs() <= 1].copy(); x['country'] = x.iso3.map(nm); x['spread'] = x.lend - x.dep; return x
d = lend_dep(['IDN', 'PHL', 'VNM', 'THA', 'MYS', 'KHM', 'LAO', 'MMR', 'SGP', 'BRN', 'IND', 'CHN', 'BGD', 'PAK', 'LKA', 'NPL', 'MNG', 'KOR', 'JPN'], 2018)
rc.dumbbell(d, 'dep', 'lend', F('fig-lend-deposit-asia'), a_name='deposit rate', b_name='lending rate', a_col=GREY, b_col=ASIA_C, unit='%', fmt='{:.1f}',
            highlight=('IDN', 'PHL', 'VNM', 'IND', 'CHN', 'PAK'), xlabel='% a year, nominal, latest year since 2018')
X = d.set_index('iso3')
emit('price', 'lend-deposit-asia', 'What Asian banks charge and pay',
     f'Spreads between lending and deposit rates are {P(X.spread.CHN)} points in China, {P(X.spread.IDN)} in Indonesia and {P(X.spread.PHL)} in the Philippines, less than half the African median of 7.2; only Mongolia and Myanmar exceed it',
     'Bank lending rate (labelled) and deposit rate, per cent a year, nominal, 14 Asian economies, latest year since 2018 with both rates in the same or adjacent years.',
     'Note: years differ by economy (2019 to 2025). Bangladesh\'s deposit rate is above its lending rate in the latest data. India and the Asian economies with no value for both rates are not shown.', SRC_W('FR.INR.LEND and FR.INR.DPST'),
     f'Asian banks keep a much thinner margin than African ones. In {int((d.spread<7.2).sum())} of the {len(d)} economies the lending rate exceeds the deposit rate by less than the African median of 7.2 points, and in China ({P(X.spread.CHN)} points), South Korea ({P(X.spread.KOR)}), Malaysia ({P(X.spread.MYS)}) and Indonesia ({P(X.spread.IDN)}) by less than half of it. The wide spreads are Mongolia ({P(X.spread.MNG)}) and Myanmar ({P(X.spread.MMR)}), both in the African range, and Vietnam ({P(X.spread.VNM)}) and Thailand ({P(X.spread.THA)}) sit in between (Figure~\\ref{{fig:lend-deposit-asia}}). The point for Africa is that a spread of about 3 points is observed in large developing-country banking systems and is not an unattainable standard \\citep{{worldbank2026wdi}}.', compact=False)


# P3 spreads Latin America
d = lat('FR.INR.LNDP', ['URY', 'CRI', 'BHS', 'COL', 'DOM', 'TTO', 'HND', 'MEX', 'BOL', 'BLZ', 'JAM', 'NIC', 'GUY', 'GTM', 'PER', 'BRB', 'HTI', 'PRY', 'ARG', 'BRA'], 2019)
rc.hbar(d, 'value', F('fig-spread-latam'), single=LAT_C, highlight=('BRA', 'ARG', 'MEX', 'COL', 'HTI', 'JAM', 'HND'), unit=' pp', fmt='{:.1f}', height_per=0.17)
S = d.set_index('iso3').value
emit('price', 'spread-latam', 'Interest spreads in Latin America and the Caribbean',
     f'Brazil\'s banks charge \\ritanum{{{P(S.BRA,1)} points}} more on loans than they pay on deposits, four times the African median of 7.2; elsewhere in the region the spread is {P(S.URY,1)} to {P(S.ARG,1)} points',
     'Lending interest rate minus deposit interest rate, percentage points, latest year since 2019, 20 economies in Latin America and the Caribbean.',
     'Note: years differ by economy (2021 to 2025). The World Bank definition uses the average rates banks report on new loans and deposits.', SRC_W('FR.INR.LNDP'),
     f'Brazil is the outlier of the world map of spreads. Its {P(S.BRA,1)} points are more than four times the African median of 7.2 points and the widest in the sample. The other 19 economies range from {P(S.URY,1)} points in Uruguay and {P(S.CRI,1)} in Costa Rica to {P(S.HTI,1)} in Haiti and {P(S.ARG,1)} in Argentina; the middle of the group, Mexico ({P(S.MEX,1)}), Colombia ({P(S.COL,1)}), Jamaica ({P(S.JAM,1)}) and Honduras ({P(S.HND,1)}), is just below the African median (Figure~\\ref{{fig:spread-latam}}). Wide spreads are not an African peculiarity, and the thinnest spreads in the region, in Uruguay and Costa Rica, are as thin as those in Asia (Figure~\\ref{{fig:lend-deposit-asia}}) \\citep{{worldbank2026wdi}}.', compact=False)
assert S.drop('BRA').max() < 12 and S.BRA > 28

# P4 non-performing loans, Europe and the United States
d = lat('FB.AST.NPER.ZS', ['UKR', 'MDA', 'ALB', 'ROU', 'GRC', 'AUT', 'HRV', 'HUN', 'ESP', 'ITA', 'PRT', 'FRA', 'DEU', 'POL', 'DNK', 'NLD', 'USA', 'GBR', 'CHE', 'NOR', 'SWE'], 2022)
rc.hbar(d, 'value', F('fig-npl-europe'), single=EUR_C, highlight=('UKR', 'GRC', 'ITA', 'DEU', 'USA', 'ROU'), unit='%', fmt='{:.1f}', height_per=0.17, ref=(5, 'FIVE PER CENT'))
N = d.set_index('iso3').value
emit('price', 'npl-europe', 'Bad loans in Europe and the United States',
     f'Non-performing loans are below {P(N.drop("UKR").max()+0.5)} per cent of the book in every European economy shown except Ukraine, at \\ritanum{{{P(N.UKR,1)} per cent}}',
     'Bank non-performing loans, per cent of gross loans, latest year (2024 or 2025), 21 economies in Europe and the United States. Dashed line: five per cent.',
     'Note: Values are as reported to the World Bank and are not harmonised across economies.', SRC_W('FB.AST.NPER.ZS'),
     f'A banking system in good order has non-performing loans of a few per cent. The United States ({P(N.USA,1)} per cent of gross loans), Britain ({P(N.GBR,1)}), Germany ({P(N.DEU,1)}) and the Nordic economies ({P(N.NOR,1)} to {P(N.DNK,1)}) are close to one or two; Italy ({P(N.ITA,1)}), Spain ({P(N.ESP,1)}) and Greece ({P(N.GRC,1)}), where bad loans were a crisis a decade ago, are below or near three. Ukraine, at {P(N.UKR,1)} per cent in wartime, is the exception (Figure~\\ref{{fig:npl-europe}}). Ghana\'s {P(18.9,1)} per cent, quoted in Chapter~\\ref{{sec:price}}, is higher even than Ukraine\'s, and Kenya\'s {P(13.6,1)} per cent is as high \\citep{{worldbank2026wdi}}.', compact=False)

# P5 real lending rates, four continents
real_c = ['BRA', 'KEN', 'HND', 'COL', 'PER', 'ZAF', 'VNM', 'JAM', 'PHL', 'IDN', 'THA', 'MYS', 'IND', 'CHN', 'ARG', 'UKR', 'MEX', 'NGA', 'BGD', 'KOR', 'ROU', 'USA', 'PAK', 'EGY']
d = lat('FR.INR.RINR', real_c, 2019)
rc.hbar(d, 'value', F('fig-real-global'), single=GLB_C, highlight=('BRA', 'KEN', 'COL', 'MEX', 'IDN', 'IND', 'CHN', 'VNM', 'PHL'), unit='%', fmt='{:.1f}', height_per=0.17)
Rr = d.set_index('iso3').value
emit('price', 'real-global', 'Real lending rates on four continents',
     f'Kenya\'s real lending rate, \\ritanum{{{P(Rr.KEN)} per cent}}, is the second highest of 24 economies after Brazil\'s {P(Rr.BRA,1)}; China and Indonesia pay {P(Rr.CHN)} and {P(Rr.IDN)}, and Egypt, Pakistan and the United States are negative',
     'Real interest rate, per cent a year (lending rate adjusted for inflation by the GDP deflator), latest year since 2019, 24 economies in Asia, Latin America, Europe, North America and Africa.',
     'Note: years differ by economy (2019 to 2025; the United States and Pakistan 2021). Real rates depend on the deflator used and are volatile in high-inflation years.', SRC_W('FR.INR.RINR'),
     f'Measured after inflation, the price of credit in Africa is high but not unique. Kenya\'s real lending rate ({P(Rr.KEN)} per cent) is second only to Brazil\'s ({P(Rr.BRA,1)}) among the 24 economies. Honduras ({P(Rr.HND,1)}), Colombia ({P(Rr.COL,1)}), Peru ({P(Rr.PER,1)}), South Africa ({P(Rr.ZAF,1)}) and Vietnam ({P(Rr.VNM,1)}) cluster just above 7 per cent, China, Indonesia and Thailand are at {P(Rr.CHN)} to {P(Rr.THA)}, and Nigeria ({P(Rr.NGA,1)}) and Mexico ({P(Rr.MEX,1)}) at 4. Egypt ({P(Rr.EGY,1)}), Pakistan ({P(Rr.PAK,1)}) and the United States ({P(Rr.USA,1)}, 2021) are negative because inflation outran the nominal rate (Figure~\\ref{{fig:real-global}}). Real rates in Africa\'s large economies, South Africa and Nigeria, are inside the range of Latin America and Asia; Kenya\'s is the outlier \\citep{{worldbank2026wdi}}.', compact=False)

# P6 inflation versus lending rate, all economies with both in the same year
INF = rc.wb('FP.CPI.TOTL.ZG', ALL, start=2019, end=2025)[['iso3', 'year', 'value']].rename(columns={'value': 'inf'})
LA = rc.wb('FR.INR.LEND', ALL, start=2019, end=2025)[['iso3', 'country', 'year', 'value']].rename(columns={'value': 'lend'})
il = LA.merge(INF, on=['iso3', 'year']).sort_values('year').groupby('iso3').tail(1)
il = il[(il.inf < 50) & (il.lend < 50) & (il.year >= 2023)].copy(); il['country'] = il.iso3.map(nm)
rc.scatter(il, 'inf', 'lend', F('fig-inflation-lending-world'), highlight=('BRA', 'ARG', 'MEX', 'COL', 'IND', 'IDN', 'PHL', 'VNM', 'TUR', 'UKR', 'USA', 'KEN', 'NGA', 'ZAF', 'HND', 'POL'),
           xlabel='consumer price inflation, % a year', ylabel='lending interest rate, % a year', fit=True)
rr = np.corrcoef(il.inf, il.lend)[0, 1]; Il = il.set_index('iso3')
_b = np.polyfit(il.inf, il.lend, 1)
emit('price', 'inflation-lending-world', 'Inflation and the price of credit, worldwide',
     f'Across {len(il)} economies on five continents lending rates rise with inflation, but Brazil, Honduras and Kenya pay far more than inflation explains',
     'Each dot is an economy: consumer price inflation (horizontal) against the bank lending rate (vertical), latest year from 2023 to 2025 with both. Colours mark regions; the dashed line is a linear fit.',
     'Note: economies with inflation or a lending rate above 50 per cent are left out to keep the scale readable. The fit is descriptive, not causal.', SRC_W('FP.CPI.TOTL.ZG and FR.INR.LEND'),
     f'The African finding that lending rates follow inflation (Chapter~\\ref{{sec:hurdle}}) holds across the {len(il)} economies with data: the correlation is {rr:.2f}, and each extra point of inflation goes with about {_b[0]:.1f} points on the lending rate. The residuals are the interesting part. Brazil lends at {P(Il.lend.BRA)} per cent with inflation of {P(Il.inf.BRA)}, Honduras at {P(Il.lend.HND)} with {P(Il.inf.HND)}, and Kenya at {P(Il.lend.KEN)} with {P(Il.inf.KEN)}, all far above the line, while Thailand ({P(Il.lend.THA)} per cent), China ({P(Il.lend.CHN)}) and Indonesia ({P(Il.lend.IDN)}) lend at low rates with inflation near zero and Nigeria ({P(Il.lend.NGA)} per cent with inflation of {P(Il.inf.NGA)}) lends at less than the line predicts (Figure~\\ref{{fig:inflation-lending-world}}). Inflation explains part of the price of credit; the rest has to come from risk, the structure of the banking system and policy \\citep{{worldbank2026wdi}}.', compact=False)


# ---------------------------------------------------------------- access points
BRN = rc.wb('FB.CBK.BRCH.P5', ALL, mrnev=1); ATM = rc.wb('FB.ATM.TOTL.P5', ALL, mrnev=1)
# C1 branches in Asia
d = sset(BRN, ['IND', 'CHN', 'IDN', 'PHL', 'VNM', 'THA', 'MYS', 'KHM', 'LAO', 'MMR', 'SGP', 'BGD', 'PAK', 'LKA', 'NPL', 'MNG', 'KOR', 'JPN'])
rc.hbar(d, 'value', F('fig-branches-asia'), single=ASIA_C, highlight=('IND', 'CHN', 'IDN', 'PHL', 'VNM', 'PAK', 'SGP'), unit='', fmt='{:.1f}', height_per=0.17)
Bq = d.set_index('iso3').value
emit('access', 'branches-asia', 'Bank branches in Asia',
     f'Vietnam has \\ritanum{{{P(Bq.VNM,1)} bank branches}} per 100,000 adults, fewer than sub-Saharan Africa\'s 4, and {P(acc["VNM"])} per cent of its adults have an account; Pakistan has {P(Bq.PAK,1)} and {P(acc["PAK"])} per cent',
     'Commercial bank branches per 100,000 adults, 2024 (Myanmar 2020), 18 Asian economies.',
     'Note: Myanmar is a 2020 value, the latest available. Account ownership is from the Global Findex survey of 2024.', f'World Bank, World Development Indicators, FB.CBK.BRCH.P5 {CITE_W}; Global Findex Database 2025 {CITE_F}.',
     f'Branch density runs from {P(Bq.LAO,1)} per 100,000 adults in Laos and {P(Bq.VNM,1)} in Vietnam to {P(Bq.JPN,1)} in Japan and {P(Bq.MNG)} in Mongolia. China ({P(Bq.CHN,1)}), Bangladesh ({P(Bq.BGD,1)}), Indonesia ({P(Bq.IDN,1)}) and India ({P(Bq.IND,1)}) lie between {P(Bq.CHN)} and {P(Bq.IND)}, above the 4 of sub-Saharan Africa (Figure~\\ref{{fig:branches-asia}}). Branches are neither necessary nor sufficient for an account: Vietnam ({P(Bq.VNM,1)} branches) and Singapore ({P(Bq.SGP,1)}) have few and are at {P(acc["VNM"])} and {P(acc["SGP"])} per cent of adults with an account, while Pakistan ({P(Bq.PAK,1)} branches) has more than three times Vietnam\'s density and only {P(acc["PAK"])} per cent \\citep{{worldbank2026wdi,findex2025}}.', compact=False)
assert Bq.VNM < 4 and acc['VNM'] > 70 and Bq.PAK > 3 * Bq.VNM

# C2 cash machines in Latin America and the Caribbean
d = sset(ATM, ['URY', 'PER', 'BHS', 'BRA', 'ARG', 'PAN', 'MEX', 'CRI', 'ECU', 'SLV', 'CHL', 'BLZ', 'TTO', 'BOL', 'DOM', 'COL', 'JAM', 'BRB', 'GTM', 'PRY', 'HND', 'NIC', 'GUY', 'HTI'], 2018)
rc.hbar(d, 'value', F('fig-atm-latam'), single=LAT_C, highlight=('URY', 'PER', 'BRA', 'MEX', 'COL', 'HTI', 'HND', 'JAM'), unit='', fmt='{:.0f}', height_per=0.17)
Aq = d.set_index('iso3').value
emit('access', 'atm-latam', 'Cash machines in Latin America and the Caribbean',
     f'Every Latin American and Caribbean economy with data except Haiti has more than 20 cash machines per 100,000 adults; Peru has {P(Aq.PER)} and Uruguay {P(Aq.URY)}',
     'Automated teller machines per 100,000 adults, latest year (2024; Haiti 2019, Costa Rica and the Dominican Republic 2023), 24 economies in Latin America and the Caribbean.',
     'Note: Haiti is a 2019 value, the latest available.', SRC_W('FB.ATM.TOTL.P5'),
     f'The world maps in Chapter~\\ref{{sec:access}} show most of sub-Saharan Africa below 15 cash machines per 100,000 adults. In Latin America and the Caribbean the only economy that low is Haiti ({P(Aq.HTI,1)}, 2019). Guyana ({P(Aq.GUY)}), Nicaragua ({P(Aq.NIC)}), Honduras ({P(Aq.HND)}) and Paraguay ({P(Aq.PRY)}) are the next lowest, and Mexico ({P(Aq.MEX)}), Brazil ({P(Aq.BRA)}), Peru ({P(Aq.PER)}) and Uruguay ({P(Aq.URY)}) the highest (Figure~\\ref{{fig:atm-latam}}). Peru\'s {P(Aq.PER)} machines, in an economy where {P(acc["PER"])} per cent of adults have an account, show that machine density follows card payments and retail banking more than account ownership \\citep{{worldbank2026wdi,findex2025}}.', compact=False)
assert Aq.drop('HTI').min() > 20

# C3 branches in Europe and the United States
d = sset(BRN, ['CHE', 'ESP', 'ITA', 'FRA', 'PRT', 'USA', 'POL', 'ROU', 'BEL', 'DNK', 'HUN', 'UKR', 'GRC', 'TUR', 'IRL', 'AUT', 'SWE', 'DEU', 'NLD'], 2019)
rc.hbar(d, 'value', F('fig-branches-europe'), single=EUR_C, highlight=('NLD', 'DEU', 'USA', 'FRA', 'ROU', 'POL'), unit='', fmt='{:.1f}', height_per=0.17)
Eq = d.set_index('iso3').value
emit('access', 'branches-europe', 'Bank branches in Europe and the United States',
     f'The Netherlands has {P(Eq.NLD,1)} bank branches per 100,000 adults, as many as sub-Saharan Africa, and {P(acc["NLD"])} per cent of its adults have an account; Switzerland has eight times as many',
     'Commercial bank branches per 100,000 adults, latest year (2022 to 2024), 19 economies in Europe and the United States.',
     'Note: Germany is a 2023 value. Account ownership is from the Global Findex survey (2021 or 2024).', f'World Bank, World Development Indicators, FB.CBK.BRCH.P5 {CITE_W}; Global Findex Database 2025 {CITE_F}.',
     f'Rich economies also differ widely. Switzerland ({P(Eq.CHE,1)} branches per 100,000 adults), Spain ({P(Eq.ESP,1)}), Italy ({P(Eq.ITA,1)}) and France ({P(Eq.FRA,1)}) keep a dense network, the United States has {P(Eq.USA,1)}, and the Netherlands ({P(Eq.NLD,1)}) and Germany ({P(Eq.DEU,1)}) have as few as, or little more than, the 4 of sub-Saharan Africa (Figure~\\ref{{fig:branches-europe}}). The Netherlands serves almost all adults, {P(acc["NLD"])} per cent of whom hold an account, from very few counters, because payments there are electronic. For Africa the lesson is that the binding constraint is what an account can be used for, not the number of branches \\citep{{worldbank2026wdi,findex2025}}.', compact=False)
assert Eq.NLD < 4.5 and Eq.CHE / Eq.NLD > 7.5


# ---------------------------------------------------------------- remittances, FDI and aid
REMS = rc.wb('BX.TRF.PWKR.DT.GD.ZS', ALL, mrnev=1)
REMT = rc.wb('BX.TRF.PWKR.DT.GD.ZS', ALL, start=2000, end=2025)
# R1 Central America and the Caribbean, per cent of GDP
d = sset(REMS, ['HND', 'SLV', 'NIC', 'GTM', 'HTI', 'JAM', 'DOM', 'DMA', 'VCT', 'BLZ', 'MEX', 'GRD', 'KNA', 'LCA', 'CRI', 'TTO', 'PAN', 'BHS'], 2019)
rc.hbar(d, 'value', F('fig-remit-car'), single=CAR_C, highlight=('HND', 'SLV', 'HTI', 'JAM', 'GTM', 'NIC'), unit='%', fmt='{:.1f}', height_per=0.17)
Rq = d.set_index('iso3').value
emit('remit', 'remit-car', 'Remittance dependence in Central America and the Caribbean',
     f'Remittances are \\ritanum{{{P(Rq.HND)} per cent}} of GDP in Honduras, {P(Rq.SLV)} in El Salvador, {P(Rq.NIC)} in Nicaragua, {P(Rq.GTM)} in Guatemala, {P(Rq.HTI)} in Haiti and {P(Rq.JAM)} in Jamaica',
     'Personal remittances received, per cent of GDP, latest year (2025; Haiti and Nicaragua 2024), 18 Central American and Caribbean economies.',
     'Note: Haiti and Nicaragua are 2024 values. Remittances are recorded flows through formal channels and understate informal transfers.', SRC_W('BX.TRF.PWKR.DT.GD.ZS'),
     f'Honduras ({P(Rq.HND,1)} per cent of GDP), El Salvador ({P(Rq.SLV,1)}) and Nicaragua ({P(Rq.NIC,1)}) are the fourth, fifth and sixth most remittance-dependent economies in the world, behind only Tajikistan, Tonga and Nepal; Guatemala ({P(Rq.GTM,1)}), Haiti ({P(Rq.HTI,1)}) and Jamaica ({P(Rq.JAM,1)}) follow. Honduras exceeds every African economy, including the Gambia and Lesotho at above a fifth of GDP (Figure~\\ref{{fig:remit-car}}). Mexico, the region\'s largest recipient in dollars, depends far less ({P(Rq.MEX,1)} per cent), and Costa Rica ({P(Rq.CRI,1)}) and Panama ({P(Rq.PAN,1)}) barely at all. For the six the remittance is part of the macroeconomy: a major source of foreign exchange and of household income, and the reason that the cost of sending money (Figure~\\ref{{fig:remit-cost-world}}) is a development variable \\citep{{worldbank2026wdi}}.', compact=False)
_r = REMS[REMS.year >= 2022].sort_values('value', ascending=False).iso3.tolist()
assert _r[:6] == ['TJK', 'TON', 'NPL', 'HND', 'SLV', 'NIC'] and REMS[REMS.iso3.isin(rc.AFRICA) & (REMS.year >= 2022)].value.max() < Rq.HND

# R2 trend in six economies
d = REMT[REMT.iso3.isin(['HND', 'SLV', 'NIC', 'GTM', 'HTI', 'JAM'])].copy(); d['name'] = d.iso3.map(nm)
rc.lines(d, 'year', 'value', 'name', F('fig-remit-car-trend'), highlight=tuple(d.name.unique()),
         colours={'Honduras': CORAL, 'El Salvador': SUN, 'Nicaragua': PLUM, 'Guatemala': '#7FA33B', 'Haiti': '#3E5BA9', 'Jamaica': '#4A8C98'}, ylabel='personal remittances received, % of GDP', unit='%')
emit('remit', 'remit-car-trend', 'Remittances over a quarter century',
     f'Remittances rose from {P(Y(d,"HND",2000))} to \\ritanum{{{P(Y(d,"HND",2025))} per cent}} of GDP in Honduras and from {P(Y(d,"NIC",2000))} to {P(Y(d,"NIC",2024))} per cent in Nicaragua between 2000 and 2025; Jamaica\'s is {P(Y(d,"JAM",2025))} per cent after a peak of {P(Y(d,"JAM",2021))} in 2021',
     'Personal remittances received, per cent of GDP, 2000 to 2025, six Central American and Caribbean economies.',
     'Note: lines end in 2025 except Haiti and Nicaragua (2024).', SRC_W('BX.TRF.PWKR.DT.GD.ZS'),
     f'The dependence is recent in most of the six. Honduras went from {P(Y(d,"HND",2000))} per cent of GDP in 2000 to {P(Y(d,"HND",2020))} in 2020 and {P(Y(d,"HND",2025))} in 2025; Guatemala from {P(Y(d,"GTM",2000))} to {P(Y(d,"GTM",2020))} and {P(Y(d,"GTM",2025))}; Nicaragua from {P(Y(d,"NIC",2000))} to {P(Y(d,"NIC",2020))} and {P(Y(d,"NIC",2024))} in 2024. El Salvador, at {P(Y(d,"SLV",2000))} per cent already in 2000, rose to {P(Y(d,"SLV",2025))}. Jamaica was at {P(Y(d,"JAM",2010))} to {P(Y(d,"JAM",2019))} per cent through the 2010s, peaked at {P(Y(d,"JAM",2021))} in 2021 and is back at {P(Y(d,"JAM",2025))}, and Haiti rose from {P(Y(d,"HTI",2010))} per cent in 2010 to {P(Y(d,"HTI",2020))} in 2020 before falling to {P(Y(d,"HTI",2024))} in 2024 (Figure~\\ref{{fig:remit-car-trend}}). The size of the flow is largely decided abroad, in labour markets the receiving government does not control, which is why this chapter treats the cost of sending, not the volume, as the policy lever \\citep{{worldbank2026wdi}}.', compact=True)

# R3 Asia, per cent of GDP
d = sset(REMS, ['NPL', 'PAK', 'PHL', 'LKA', 'BGD', 'KHM', 'IND', 'LAO', 'MNG', 'THA', 'MYS', 'IDN', 'VNM', 'KOR', 'CHN', 'JPN'], 2019)
rc.hbar(d, 'value', F('fig-remit-asia'), single=ASIA_C, highlight=('NPL', 'PAK', 'PHL', 'BGD', 'IND', 'CHN', 'IDN'), unit='%', fmt='{:.1f}', height_per=0.2)
Ra = d.set_index('iso3').value
emit('remit', 'remit-asia', 'Remittance dependence in Asia',
     f'Remittances are {P(Ra.NPL)} per cent of GDP in Nepal, about {P(Ra.PAK)} in Pakistan and {P(Ra.PHL)} in the Philippines, but {P(Ra.IND,1)} in India and {P(Ra.CHN,1)} in China',
     f'Personal remittances received, per cent of GDP, 2025, {len(d)} Asian economies.',
     'Note: all values are for 2025. Vietnam and Myanmar are not shown because they have no value since 2019.', SRC_W('BX.TRF.PWKR.DT.GD.ZS'),
     f'Asia has the world\'s largest recipient in dollars, India, and some of its most dependent economies, and they are not the same countries. Nepal ({P(Ra.NPL,1)} per cent of GDP) is among the three most dependent economies in the world. Pakistan ({P(Ra.PAK,1)}), the Philippines ({P(Ra.PHL,1)}), Sri Lanka ({P(Ra.LKA,1)}), Bangladesh ({P(Ra.BGD,1)}) and Cambodia ({P(Ra.KHM,1)}) follow, at levels close to Egypt\'s 11 per cent. India ({P(Ra.IND,1)}) and China ({P(Ra.CHN,1)}) receive the most in dollars but depend on remittances for little of GDP; Indonesia ({P(Ra.IDN,1)}), Korea ({P(Ra.KOR,1)}) and Japan ({P(Ra.JPN,1)}) hardly at all (Figure~\\ref{{fig:remit-asia}}). The Philippines, with {P(Ra.PHL,1)} per cent of GDP, is the Asian case closest to the Central American one, and Chapter~\\ref{{sec:remit}} returns to what the transfer costs there \\citep{{worldbank2026wdi}}.', compact=False)

# R4 largest recipients in US dollars
RD = rc.wb('BX.TRF.PWKR.CD.DT', ALL, mrnev=1); RD = RD[RD.year >= 2023].copy(); RD['bn'] = RD.value / 1e9; RD['country'] = RD.iso3.map(nm)
d = RD.sort_values('bn', ascending=False).head(20).copy()
rc.hbar(d, 'bn', F('fig-remit-top-recipients'), single=GLB_C, highlight=('IND', 'MEX', 'PHL', 'EGY', 'PAK', 'BGD', 'CHN', 'GTM', 'NGA', 'COL', 'HND'), unit='bn', fmt='${:.0f}', height_per=0.2)
Rb = d.set_index('iso3').bn
nafr = int(d.iso3.isin(rc.AFRICA).sum())
emit('remit', 'remit-top-recipients', 'The largest recipients of remittances',
     f'India received \\ritanum{{\\${P(Rb.IND)} billion}} in 2025, more than twice Mexico; Egypt, Nigeria and Morocco are the only African economies among the 20 largest recipients',
     'Personal remittances received, US$ billion, 2025, the 20 largest recipient economies.',
     'Note: remittances are the formal flows recorded in the balance of payments; informal transfers are not captured.', SRC_W('BX.TRF.PWKR.CD.DT'),
     f'In dollars the map of remittances looks very different from the map of dependence. India (${P(Rb.IND)} billion) is the largest recipient in the world, followed by Mexico (${P(Rb.MEX)} billion), France (${P(Rb.FRA)}), the Philippines (${P(Rb.PHL)}), Egypt (${P(Rb.EGY)}), Pakistan (${P(Rb.PAK)}) and Bangladesh (${P(Rb.BGD)}). Only {nafr} of the 20 are African: Egypt, Nigeria (${P(Rb.NGA)} billion) and Morocco (${P(Rb.MAR)}). Guatemala (${P(Rb.GTM)} billion), Colombia (${P(Rb.COL)}), the Dominican Republic (${P(Rb.DOM)}) and Honduras (${P(Rb.HND)}) make the list because their diasporas are large relative to their populations (Figure~\\ref{{fig:remit-top-recipients}}). India alone receives about three times what sub-Saharan Africa as a whole receives (\\$48 billion in 2025, Chapter~\\ref{{sec:remit}}) \\citep{{worldbank2026wdi}}.', compact=False)

# R5 cost of receiving a remittance, Asia, Latin America, Europe
RC = rc.wb('SI.RMT.COST.IB.ZS', ALL, mrnev=1)
d = sset(RC, ['PAK', 'POL', 'SLV', 'NPL', 'ROU', 'LKA', 'GTM', 'PHL', 'MEX', 'HND', 'TUR', 'DOM', 'IDN', 'COL', 'IND', 'HTI', 'JAM', 'BRA', 'VNM', 'UKR', 'BGD', 'CHN', 'MDA', 'ALB'], 2021)
rc.hbar(d, 'value', F('fig-remit-cost-world'), single=GLB_C, highlight=('IND', 'PHL', 'MEX', 'SLV', 'HTI', 'JAM', 'GTM', 'HND', 'PAK'), unit='%', fmt='{:.1f}', height_per=0.17, ref=(3, 'SDG TARGET 3%'))
Rk = d.set_index('iso3').value
emit('remit', 'remit-cost-world', 'The cost of sending money to Asia, Latin America and Europe',
     f'Sending \\$200 costs {P(Rk.PHL,1)} per cent to the Philippines and Mexico and {P(Rk.CHN,1)} to China and Bangladesh; only Pakistan, at {P(Rk.PAK,1)}, is below the three per cent target',
     'Average cost of sending a US$200 remittance to the country, per cent of the amount sent, 2025, 24 receiving economies in Asia, Latin America and Europe. Dashed line: the SDG target of three per cent.',
     'Note: the indicator is the average cost across the sending corridors to the country, as reported by the World Bank\'s Remittance Prices Worldwide. The SDG target is 3 per cent by 2030.', SRC_W('SI.RMT.COST.IB.ZS'),
     f'Remittances are cheaper outside Africa but still above target. The median of the 24 receiving economies in the chart is {d.value.median():.1f} per cent of a \\$200 transfer, against 7.6 per cent for the median African country (Chapter~\\ref{{sec:remit}}). Only Pakistan ({P(Rk.PAK,1)}) is below the three per cent target; Poland ({P(Rk.POL,1)}), El Salvador ({P(Rk.SLV,1)}) and Nepal ({P(Rk.NPL,1)}) are close. The Central American and Caribbean economies that depend most on remittances pay between {P(Rk.GTM,1)} (Guatemala) and {P(Rk.JAM,1)} per cent (Jamaica), with Honduras at {P(Rk.HND,1)}, the Dominican Republic at {P(Rk.DOM,1)} and Haiti at {P(Rk.HTI,1)}. The dearest corridors in the chart are Albania ({P(Rk.ALB,1)}), Moldova ({P(Rk.MDA,1)}), China and Bangladesh ({P(Rk.CHN,1)}) (Figure~\\ref{{fig:remit-cost-world}}). Kenya\'s 11.6 per cent is about two and a half times the price of sending to the Philippines \\citep{{worldbank2026wdi}}.', compact=False)
assert (d.value <= 3).sum() == 1

# R6 Europe, per cent of GDP
d = sset(REMS, ['GEO', 'BIH', 'MKD', 'MNE', 'MDA', 'ALB', 'HRV', 'SRB', 'ARM', 'UKR', 'ROU', 'BGR', 'FRA', 'POL', 'PRT', 'ITA', 'DEU', 'ESP', 'GBR'], 2022)
rc.hbar(d, 'value', F('fig-remit-europe'), single=EUR_C, highlight=('GEO', 'BIH', 'MDA', 'ALB', 'UKR', 'FRA', 'DEU'), unit='%', fmt='{:.1f}', height_per=0.17)
Re = d.set_index('iso3').value
emit('remit', 'remit-europe', 'Remittance dependence in Europe',
     f'Georgia, Bosnia, North Macedonia, Montenegro and Moldova receive {P(Re.MDA)} to {P(Re.GEO)} per cent of GDP in remittances, close to Egypt\'s 11; Western Europe receives less than {P(Re.FRA+0.7)} per cent',
     'Personal remittances received, per cent of GDP, 2025, 19 European economies.',
     'Note: Georgia and Armenia are included as part of the Europe and Central Asia region. All values are 2025.', SRC_W('BX.TRF.PWKR.DT.GD.ZS'),
     f'Europe has its own remittance belt in the east and southeast. Georgia ({P(Re.GEO,1)} per cent of GDP), Bosnia and Herzegovina ({P(Re.BIH,1)}), North Macedonia ({P(Re.MKD,1)}), Montenegro ({P(Re.MNE,1)}), Moldova ({P(Re.MDA,1)}) and Albania ({P(Re.ALB,1)}) receive 8 to 11 per cent, about as much as Egypt, and Croatia ({P(Re.HRV,1)}), Serbia ({P(Re.SRB,1)}) and Armenia ({P(Re.ARM,1)}) are above Ukraine ({P(Re.UKR,1)}). Romania ({P(Re.ROU,1)}) and Bulgaria ({P(Re.BGR,1)}) are far lower, and Western Europe\'s largest economies receive less than {P(Re.FRA+0.7)} per cent of GDP (Figure~\\ref{{fig:remit-europe}}). The Western Balkans, Moldova and the Caucasus send workers to the same rich European economies that receive the remittances of other regions; their dependence, and the cost of the corridors that serve them, mirrors the Central American case \\citep{{worldbank2026wdi}}.', compact=False)

# R7 and R8 flows: remittances, FDI and aid, US$ billion
def flows_chart(agg, key, lab, kicker, area):
    fl = []
    for ind, name in (('BX.TRF.PWKR.CD.DT', 'Remittances received'), ('BX.KLT.DINV.CD.WD', 'Foreign direct investment, net inflows'), ('DT.ODA.ODAT.CD', 'Net official development assistance')):
        x = rc.wb(ind, [agg], start=2000, end=2025); x['name'] = name; x['bn'] = x.value / 1e9; fl.append(x)
    fl = pd.concat(fl)
    rc.lines(fl, 'year', 'bn', 'name', F(f'fig-{key}'), highlight=tuple(fl.name.unique()),
             colours={'Remittances received': PLUM, 'Foreign direct investment, net inflows': TEAL, 'Net official development assistance': SUN}, ylabel=f'US$ billion, current, {lab}', unit='bn', fmt='{:.0f}')
    return fl
FLq = lambda fl, n, y: float(fl[(fl.name == n) & (fl.year == y)].bn.iloc[0])
fl = flows_chart('LCN', 'flows-lac', 'Latin America and the Caribbean', '', '')
R_, F_, O_ = 'Remittances received', 'Foreign direct investment, net inflows', 'Net official development assistance'
emit('remit', 'flows-lac', 'Flows to Latin America and the Caribbean',
     f'Remittances to Latin America and the Caribbean reached \\ritanum{{\\${P(FLq(fl,R_,2025))} billion}} in 2025, {P(FLq(fl,R_,2025)/FLq(fl,R_,2010),1)} times the 2010 level, against \\${P(FLq(fl,O_,2023),1)} billion of aid',
     'Remittances received, net foreign direct investment inflows and net official development assistance, US$ billion, current prices, 2000 to 2025, Latin America and the Caribbean.',
     'Note: aid data end in 2023. FDI is net inflows (liabilities); it can be negative in a year of large repatriation.', f'World Bank, World Development Indicators, BX.TRF.PWKR.CD.DT, BX.KLT.DINV.CD.WD and DT.ODA.ODAT.CD {CITE_W}.',
     f'In Latin America and the Caribbean remittances are a large and steadily rising flow: \\${P(FLq(fl,R_,2010))} billion in 2010, \\${P(FLq(fl,R_,2020))} billion in 2020 and \\${P(FLq(fl,R_,2025))} billion in 2025. Foreign direct investment is larger, at \\${P(FLq(fl,F_,2025))} billion in 2025, but is more volatile and was \\${P(FLq(fl,F_,2020))} billion in 2020; aid is small, at \\${P(FLq(fl,O_,2023),1)} billion in 2023 (Figure~\\ref{{fig:flows-lac}}). Sub-Saharan Africa has the same three flows in smaller amounts (Figure~\\ref{{fig:flows}}); the difference is that in Latin America remittances are about {P(FLq(fl,R_,2025)/FLq(fl,F_,2025)*100)} per cent of FDI, while in sub-Saharan Africa they exceed it \\citep{{worldbank2026wdi}}.', compact=True)

fl = flows_chart('SAS', 'flows-southasia', 'South Asia', '', '')
emit('remit', 'flows-southasia', 'Flows to South Asia',
     f'Remittances to South Asia, \\ritanum{{\\${P(FLq(fl,R_,2025))} billion}} in 2025, are {P(FLq(fl,R_,2025)/FLq(fl,F_,2025),1)} times foreign direct investment and {P(FLq(fl,R_,2025)/FLq(fl,O_,2023),0)} times aid',
     'Remittances received, net foreign direct investment inflows and net official development assistance, US$ billion, current prices, 2000 to 2025, South Asia.',
     'Note: aid data end in 2023. South Asia comprises Afghanistan, Bangladesh, Bhutan, India, the Maldives, Nepal, Pakistan and Sri Lanka.', f'World Bank, World Development Indicators, BX.TRF.PWKR.CD.DT, BX.KLT.DINV.CD.WD and DT.ODA.ODAT.CD {CITE_W}.',
     f'South Asia is the region in which remittances matter most in absolute terms. They rose from \\${P(FLq(fl,R_,2000))} billion in 2000 to \\${P(FLq(fl,R_,2010))} billion in 2010 and \\${P(FLq(fl,R_,2025))} billion in 2025, against foreign direct investment of \\${P(FLq(fl,F_,2025))} billion and aid of \\${P(FLq(fl,O_,2023),1)} billion in 2023 (Figure~\\ref{{fig:flows-southasia}}). Remittances to sub-Saharan Africa (\\$48 billion in 2025) are less than a quarter of the South Asian flow. The pattern that Chapter~\\ref{{sec:remit}} describes for Africa, a transfer larger than investment and aid, is also the condition of South Asia, at a much larger scale \\citep{{worldbank2026wdi}}.', compact=True)

# R9 FDI per cent of GDP, ASEAN (Singapore, Timor-Leste shown); R10 FDI US$ ASEAN lines
FDIP = rc.wb('BX.KLT.DINV.WD.GD.ZS', ALL, mrnev=1)
d = sset(FDIP, ['SGP', 'TLS', 'KHM', 'LAO', 'MYS', 'VNM', 'THA', 'PHL', 'IDN', 'MMR', 'BRN'], 2022)
rc.hbar(d, 'value', F('fig-fdi-asean'), single=ASIA_C, highlight=('PHL', 'IDN', 'VNM', 'SGP', 'MYS'), unit='%', fmt='{:.1f}', height_per=0.3)
Fq = d.set_index('iso3').value
emit('remit', 'fdi-asean', 'Foreign direct investment in ASEAN',
     f'Net foreign direct investment is {P(Fq.VNM,1)} per cent of GDP in Vietnam and {P(Fq.MYS,1)} in Malaysia but only {P(Fq.PHL,1)} in the Philippines and {P(Fq.IDN,1)} in Indonesia',
     'Foreign direct investment, net inflows, per cent of GDP, 2025, eleven ASEAN economies.',
     'Note: Singapore and Timor-Leste are small, open or special cases; all values are 2025.', SRC_W('BX.KLT.DINV.WD.GD.ZS'),
     f'Foreign investment is concentrated in a few ASEAN economies. Vietnam ({P(Fq.VNM,1)} per cent of GDP) and Malaysia ({P(Fq.MYS,1)}) draw {P(Fq.VNM/Fq.IDN,1)} and {P(Fq.MYS/Fq.IDN,1)} times the share of GDP that Indonesia attracts ({P(Fq.IDN,1)}), and the Philippines ({P(Fq.PHL,1)}) is no higher. Cambodia ({P(Fq.KHM,1)}), Laos ({P(Fq.LAO,1)}) and Timor-Leste ({P(Fq.TLS,1)}) have among the highest ratios, and Singapore ({P(Fq.SGP,1)}) is in a class of its own (Figure~\\ref{{fig:fdi-asean}}). Indonesia and the Philippines draw less foreign direct investment relative to GDP than Vietnam, Malaysia, Cambodia or Laos, which suggests that their energy and transport investment leans more on domestic banks and public money (Figure~\\ref{{fig:credit-asean}}) \\citep{{worldbank2026wdi}}.', compact=True)

# R10 FDI in US dollars, five ASEAN economies, India and China
FDIC = rc.wb('BX.KLT.DINV.CD.WD', ALL, start=2005, end=2025)
d = FDIC[FDIC.iso3.isin(['VNM', 'IDN', 'THA', 'MYS', 'PHL'])].copy(); d['name'] = d.iso3.map(nm); d['bn'] = d.value / 1e9
rc.lines(d, 'year', 'bn', 'name', F('fig-fdi-asean-usd'), highlight=tuple(d.name.unique()),
         colours={'Vietnam': SUN, 'Indonesia': '#3E5BA9', 'Thailand': PLUM, 'Malaysia': '#7FA33B', 'Philippines': CORAL}, ylabel='FDI, net inflows, US$ billion', unit='bn', fmt='{:.0f}')
Yd = lambda i, y: float(d[(d.iso3 == i) & (d.year == y)].bn.iloc[0])
emit('remit', 'fdi-asean-usd', 'Foreign direct investment in dollars',
     f'Vietnam\'s FDI inflows rose from \\${P(Yd("VNM",2005))} billion in 2005 to \\ritanum{{\\${P(Yd("VNM",2025))} billion}} in 2025, level with Indonesia\'s \\${P(Yd("IDN",2025))} billion and Malaysia\'s \\${P(Yd("MYS",2025))} billion; the Philippines received \\${P(Yd("PHL",2025))} billion',
     'Foreign direct investment, net inflows, US$ billion, current prices, 2005 to 2025, five ASEAN economies.',
     'Note: Singapore, whose inflows are several times larger, is not shown. Net inflows can be negative in years of large repatriation, as in Thailand in 2020.', SRC_W('BX.KLT.DINV.CD.WD'),
     f'In dollars the ASEAN picture has changed in a decade. Vietnam\'s inflows grew elevenfold between 2005 and 2025, from \\${P(Yd("VNM",2005))} billion to \\${P(Yd("VNM",2025))} billion, and Malaysia\'s from \\${P(Yd("MYS",2005))} billion to \\${P(Yd("MYS",2025))} billion, while Indonesia\'s have been about \\${P(Yd("IDN",2015))} to \\${P(Yd("IDN",2022))} billion since 2015. Thailand\'s are volatile (\\${P(Yd("THA",2020))} billion in 2020, \\${P(Yd("THA",2025))} billion in 2025) and the Philippines\' are the smallest of the five at \\${P(Yd("PHL",2025))} billion (Figure~\\ref{{fig:fdi-asean-usd}}). For comparison, all of sub-Saharan Africa received \\$46 billion in 2025 (Chapter~\\ref{{sec:remit}}), about as much as Vietnam and Indonesia together \\citep{{worldbank2026wdi}}.', compact=True)
assert 10 < Yd("VNM",2025) / Yd("VNM",2005) < 12

# R11 FDI per cent of GDP, Latin America and the Caribbean
d = sset(FDIP, ['BHS', 'NIC', 'CRI', 'CHL', 'DOM', 'BRB', 'BRA', 'PER', 'HND', 'COL', 'MEX', 'PRY', 'SLV', 'GTM', 'PAN', 'JAM', 'ECU', 'BOL', 'ARG', 'URY', 'HTI', 'BLZ', 'TTO'], 2022)
rc.hbar(d, 'value', F('fig-fdi-latam'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'HND', 'SLV', 'JAM', 'HTI', 'DOM'), unit='%', fmt='{:.1f}', height_per=0.17)
Fl = d.set_index('iso3').value
emit('remit', 'fdi-latam', 'Foreign direct investment in Latin America and the Caribbean',
     f'Brazil attracts {P(Fl.BRA,1)} per cent of GDP in net direct investment and Mexico {P(Fl.MEX,1)}; Haiti, Belize and Uruguay attract close to nothing, and Trinidad and Tobago lost {P(-Fl.TTO,1)} per cent',
     'Foreign direct investment, net inflows, per cent of GDP, 2025, 23 economies in Latin America and the Caribbean.',
     'Note: Guyana (33.5 per cent) and Suriname (43.2 per cent) are not shown because oil and mining investment puts them far off the scale. Negative values mean disinvestment.', SRC_W('BX.KLT.DINV.WD.GD.ZS'),
     f'Net direct investment of 2 to 4 per cent of GDP is typical of the larger Latin American economies: Brazil ({P(Fl.BRA,1)} per cent), Chile ({P(Fl.CHL,1)}), the Dominican Republic ({P(Fl.DOM,1)}), Peru ({P(Fl.PER,1)}), Colombia ({P(Fl.COL,1)}) and Mexico ({P(Fl.MEX,1)}). The Bahamas ({P(Fl.BHS,1)}), Nicaragua ({P(Fl.NIC,1)}) and Costa Rica ({P(Fl.CRI,1)}) receive the most relative to their size, while Haiti ({P(Fl.HTI,1)}), Belize ({P(Fl.BLZ,1)}), Uruguay ({P(Fl.URY,1)}) and Argentina ({P(Fl.ARG,1)}) receive almost none (Figure~\\ref{{fig:fdi-latam}}). In Honduras, El Salvador, Nicaragua and Haiti remittances are several times larger than direct investment relative to GDP (Figure~\\ref{{fig:remit-car}}), so households, not investors, are the main source of foreign money \\citep{{worldbank2026wdi}}.', compact=False)

# R12 FDI India and China, US dollars
d = FDIC[FDIC.iso3.isin(['CHN', 'IND'])].merge(pd.DataFrame({'iso3': ['CHN', 'IND']}), on='iso3'); d['name'] = d.iso3.map(nm); d['bn'] = d.value / 1e9
FDIC2 = rc.wb('BX.KLT.DINV.CD.WD', ['CHN', 'IND', 'BRA', 'MEX', 'IDN', 'VNM'], start=2005, end=2025); FDIC2['name'] = FDIC2.iso3.map(nm); FDIC2['bn'] = FDIC2.value / 1e9
d = FDIC2[FDIC2.iso3.isin(['CHN', 'IND', 'BRA', 'MEX'])].copy()
rc.lines(d, 'year', 'bn', 'name', F('fig-fdi-giants'), highlight=tuple(d.name.unique()),
         colours={'China': '#3E5BA9', 'India': CORAL, 'Brazil': '#7FA33B', 'Mexico': PLUM}, ylabel='FDI, net inflows, US$ billion', unit='bn', fmt='{:.0f}')
Yg = lambda i, y: float(d[(d.iso3 == i) & (d.year == y)].bn.iloc[0])
emit('remit', 'fdi-giants', 'Foreign direct investment in China, India, Brazil and Mexico',
     f'China\'s net FDI inflows fell from \\${P(Yg("CHN",2020))} billion in 2020 to \\ritanum{{\\${P(Yg("CHN",2025))} billion}} in 2025, below Brazil\'s \\${P(Yg("BRA",2025))} billion',
     'Foreign direct investment, net inflows, US$ billion, current prices, 2005 to 2025, China, India, Brazil and Mexico.',
     'Note: net inflows of liabilities in the balance of payments; they can differ from announced projects and include reinvested earnings.', SRC_W('BX.KLT.DINV.CD.WD'),
     f'The four largest emerging-market destinations have diverged. China\'s net inflows were \\${P(Yg("CHN",2010))} billion in 2010, \\${P(Yg("CHN",2020))} billion in 2020 and \\${P(Yg("CHN",2025))} billion in 2025. Brazil\'s rose to \\${P(Yg("BRA",2025))} billion in 2025, more than China\'s, and Mexico\'s grew steadily from \\${P(Yg("MEX",2005))} billion in 2005 to \\${P(Yg("MEX",2025))} billion. India\'s peaked at \\${P(Yg("IND",2020))} billion in 2020 and was \\${P(Yg("IND",2025))} billion in 2025 (Figure~\\ref{{fig:fdi-giants}}). Sub-Saharan Africa\'s \\$46 billion in 2025 is about the size of India\'s or Mexico\'s alone \\citep{{worldbank2026wdi}}.', compact=True)
assert Yg("BRA",2025) > Yg("CHN",2025) and Yg("CHN",2020) > 240

# R13 largest senders of remittances
OB = rc.wb('BM.TRF.PWKR.CD.DT', ALL, mrnev=1); OB = OB[OB.year >= 2023].copy(); OB['bn'] = OB.value / 1e9; OB['country'] = OB.iso3.map(nm)
d = OB.sort_values('bn', ascending=False).head(15).copy()
rc.hbar(d, 'bn', F('fig-remit-senders'), single=GLB_C, highlight=('USA', 'ARE', 'SAU', 'KWT', 'DEU', 'FRA'), unit='bn', fmt='${:.0f}', height_per=0.2)
Sb = d.set_index('iso3').bn
gulf = Sb.ARE + Sb.SAU + Sb.KWT
emit('remit', 'remit-senders', 'Where remittances come from',
     f'The United States sent \\ritanum{{\\${P(Sb.USA)} billion}} in remittances in 2025; the United Arab Emirates, Saudi Arabia and Kuwait together sent \\${P(gulf)} billion',
     'Personal remittances paid, US$ billion, 2025, the 15 largest sending economies.',
     'Note: remittances paid are the formal outflows recorded in the balance of payments; informal transfers are not captured.', SRC_W('BM.TRF.PWKR.CD.DT'),
     f'The recipient side of remittances is only half the picture. The largest sender is the United States (\\${P(Sb.USA)} billion), followed by the United Arab Emirates (\\${P(Sb.ARE)} billion) and Saudi Arabia (\\${P(Sb.SAU)} billion); with Kuwait (\\${P(Sb.KWT)} billion) the three Gulf economies send more (\\${P(gulf)} billion) than the United States. Switzerland (\\${P(Sb.CHE)} billion), Germany (\\${P(Sb.DEU)}), France (\\${P(Sb.FRA)}), the Netherlands (\\${P(Sb.NLD)}) and Luxembourg (\\${P(Sb.LUX)}) make up the European senders, and Korea, China and Malaysia are in the list as well (Figure~\\ref{{fig:remit-senders}}). Transfers to economies such as Honduras and Nepal are paid from labour markets of this kind, which is why the corridor price (Figure~\\ref{{fig:remit-cost-world}}) is a policy matter for sending as well as receiving countries \\citep{{worldbank2026wdi}}.', compact=False)
assert gulf > Sb.USA

# R14 remittances in US dollars, the largest Asian and Latin American recipients
RDT = rc.wb('BX.TRF.PWKR.CD.DT', ALL, start=2000, end=2025)
d = RDT[RDT.iso3.isin(['IND', 'MEX', 'PHL', 'PAK', 'BGD', 'GTM'])].copy(); d['name'] = d.iso3.map(nm); d['bn'] = d.value / 1e9
rc.lines(d, 'year', 'bn', 'name', F('fig-remit-usd-six'), highlight=tuple(d.name.unique()),
         colours={'India': CORAL, 'Mexico': PLUM, 'Philippines': SUN, 'Pakistan': '#7FA33B', 'Bangladesh': '#3E5BA9', 'Guatemala': '#4A8C98'}, ylabel='personal remittances received, US$ billion', unit='bn', fmt='{:.0f}')
Yr = lambda i, y: float(d[(d.iso3 == i) & (d.year == y)].bn.iloc[0])
emit('remit', 'remit-usd-six', 'Remittances to six large recipients',
     f'India\'s remittances grew from \\${P(Yr("IND",2000))} billion in 2000 to \\ritanum{{\\${P(Yr("IND",2025))} billion}} in 2025; Mexico\'s from \\${P(Yr("MEX",2000))} to \\${P(Yr("MEX",2025))} billion and Guatemala\'s from \\${P(Yr("GTM",2000),1)} to \\${P(Yr("GTM",2025))} billion',
     'Personal remittances received, US$ billion, current prices, 2000 to 2025, India, Mexico, the Philippines, Pakistan, Bangladesh and Guatemala.',
     'Note: current dollars, not adjusted for inflation.', SRC_W('BX.TRF.PWKR.CD.DT'),
     f'Over a quarter century the remittance has become one of the largest financial flows to developing economies. India\'s inflow rose from \\${P(Yr("IND",2000))} billion to \\${P(Yr("IND",2025))} billion, Mexico\'s from \\${P(Yr("MEX",2000))} to \\${P(Yr("MEX",2025))} billion, the Philippines\' from \\${P(Yr("PHL",2000))} to \\${P(Yr("PHL",2025))} billion, Pakistan\'s from \\${P(Yr("PAK",2000),1)} to \\${P(Yr("PAK",2025))} billion and Bangladesh\'s from \\${P(Yr("BGD",2000),1)} to \\${P(Yr("BGD",2025))} billion. Guatemala\'s inflow grew {Yr("GTM",2025)/Yr("GTM",2000):.0f}-fold, the fastest of the six, and Mexico\'s fell from \\${P(Yr("MEX",2024))} billion in 2024 to \\${P(Yr("MEX",2025))} billion in 2025 (Figure~\\ref{{fig:remit-usd-six}}) \\citep{{worldbank2026wdi}}.', compact=True)
assert max((Yr(i, 2025) / Yr(i, 2000), i) for i in ('IND', 'MEX', 'PHL', 'PAK', 'BGD', 'GTM'))[1] == 'GTM'

# R15 remittances as a multiple of FDI, Central America and the Caribbean (US dollars)
rem_u = rc.wb('BX.TRF.PWKR.CD.DT', ALL, mrnev=1); fdi_u = rc.wb('BX.KLT.DINV.CD.WD', ALL, mrnev=1)
cc = ['HND', 'SLV', 'NIC', 'GTM', 'JAM', 'DOM', 'MEX', 'COL', 'CRI', 'PAN']
m = rem_u[rem_u.iso3.isin(cc) & (rem_u.year >= 2024)][['iso3', 'country', 'year', 'value']].rename(columns={'value': 'remit'}).merge(
    fdi_u[fdi_u.iso3.isin(cc) & (fdi_u.year >= 2024)][['iso3', 'value']].rename(columns={'value': 'fdi'}), on='iso3')
m['remit_bn'] = m.remit / 1e9; m['fdi_bn'] = m.fdi / 1e9; m['value'] = m.remit / m.fdi; m['country'] = m.iso3.map(nm)
rc.hbar(m, 'value', F('fig-remit-vs-fdi'), single=CAR_C, highlight=('HND', 'SLV', 'NIC', 'GTM', 'JAM'), unit='x', fmt='{:.1f}', height_per=0.3)
M = m.set_index('iso3').value
emit('remit', 'remit-vs-fdi', 'Remittances against investment in the isthmus',
     f'Remittances are {P(M.GTM)} times foreign direct investment in Guatemala, {P(M.SLV)} in El Salvador and Jamaica and {P(M.HND)} in Honduras; only Costa Rica and Panama receive more investment than remittances',
     'Personal remittances received divided by net foreign direct investment inflows, both in current US dollars, 2025 (Nicaragua 2024), ten Central American, Caribbean and Mexican and Colombian economies, ratio.',
     'Note: ratios above one mean that remittances are larger than direct investment. Haiti is not shown because its recorded direct investment is close to zero.', f'World Bank, World Development Indicators, BX.TRF.PWKR.CD.DT and BX.KLT.DINV.CD.WD {CITE_W}.',
     f'Measured in dollars rather than as a share of GDP, the contrast between money from emigrants and money from investors is stark. Guatemala received \\${P(m.set_index("iso3").remit_bn.GTM,1)} billion in remittances in 2025 and \\${P(m.set_index("iso3").fdi_bn.GTM,1)} billion of net direct investment, a ratio of {P(M.GTM)} to one; the ratios are {P(M.SLV)} in El Salvador, {P(M.JAM)} in Jamaica and {P(M.HND)} in Honduras, and {P(M.NIC,1)} in Nicaragua and {P(M.DOM,1)} in the Dominican Republic. Mexico ({P(M.MEX,1)}) and Colombia ({P(M.COL,1)}) are close to balance, and Costa Rica ({P(M.CRI,1)}) and Panama ({P(M.PAN,1)}) are investment economies (Figure~\\ref{{fig:remit-vs-fdi}}). In sub-Saharan Africa the same ratio is about one, since remittances (\\$48 billion) and direct investment (\\$46 billion) are close in 2025 (Chapter~\\ref{{sec:remit}}) \\citep{{worldbank2026wdi}}.', compact=True)


# ---------------------------------------------------------------- firms
BNKS = rc.wb('IC.FRM.BNKS.ZS', ALL, mrnev=1); BNKL = rc.wb('IC.FRM.BNKL.ZS', ALL, mrnev=1)
CF = rc.wb('IC.FRM.CRDC.FL.ZS', ALL, mrnev=1); CP = rc.wb('IC.FRM.CRDC.PT.ZS', ALL, mrnev=1)
cons = CF[['iso3', 'year', 'value']].rename(columns={'value': 'full'}).merge(CP[['iso3', 'value']].rename(columns={'value': 'part'}), on='iso3'); cons['value'] = cons.full + cons.part
def cset(codes, since=2016): x = cons[cons.iso3.isin(codes) & (cons.year >= since)].copy(); x['country'] = x.iso3.map(nm); return x
# F1 four continents: banks and loans
codes = ['IND', 'IDN', 'PHL', 'VNM', 'THA', 'MYS', 'KHM', 'BGD', 'PAK', 'CHN', 'BRA', 'MEX', 'COL', 'CHL', 'PER', 'GTM', 'HND', 'POL', 'ROU', 'UKR', 'TUR', 'KEN', 'NGA', 'ZAF']
d = BNKS[BNKS.iso3.isin(codes) & (BNKS.year >= 2016)][['iso3', 'year', 'value']].rename(columns={'value': 'inv'}).merge(
    BNKL[BNKL.iso3.isin(codes) & (BNKL.year >= 2016)][['iso3', 'value']].rename(columns={'value': 'loan'}), on='iso3'); d['country'] = d.iso3.map(nm)
rc.dumbbell(d, 'inv', 'loan', F('fig-firms-loans-world'), a_name='use banks to finance investment', b_name='have a bank loan or credit line', a_col=GREY, b_col=SUN, unit='%',
            highlight=('IND', 'IDN', 'PHL', 'VNM', 'BRA', 'MEX', 'KEN', 'NGA'), xlabel='% of formal firms, latest Enterprise Survey since 2016', sort_by='loan')
Fd = d.set_index('iso3')
emit('firms', 'firms-loans-world', 'Firms and bank credit on four continents',
     f'A bank loan or credit line reaches {P(Fd.loan.CHL)} per cent of formal firms in Chile and {P(Fd.loan.PER)} in Peru, but only {P(Fd.loan.PAK)} in Pakistan, {P(Fd.loan.IND)} in India and {P(Fd.loan.IDN)} in Indonesia',
     'Share of formal firms that use banks to finance investment (grey) and that have a bank loan or line of credit (labelled), latest Enterprise Survey since 2016, 24 economies in Asia, Latin America, Europe and Africa.',
     'Note: survey years range from 2016 to 2025 and are not strictly comparable. A firm can hold a credit line for working capital without financing investment through a bank.', f'World Bank Enterprise Surveys, IC.FRM.BNKS.ZS and IC.FRM.BNKL.ZS, published in the World Development Indicators {CITE_W}.',
     f'Firm finance is as unequal outside Africa as inside it. The share of formal firms with a bank loan or credit line is {P(Fd.loan.CHL)} per cent in Chile and {P(Fd.loan.PER)} in Peru, {P(Fd.loan.GTM)} in Guatemala and {P(Fd.loan.BRA)} in Brazil, but {P(Fd.loan.IND)} in India, {P(Fd.loan.IDN)} in Indonesia, {P(Fd.loan.PHL)} in the Philippines and {P(Fd.loan.PAK)} in Pakistan. Kenya ({P(Fd.loan.KEN)} per cent) is above India, the Philippines and Indonesia, and Nigeria ({P(Fd.loan.NGA)}) is level with them (Figure~\\ref{{fig:firms-loans-world}}). In India more firms say they use banks to finance investment ({P(Fd.inv.IND)} per cent) than have a loan or credit line ({P(Fd.loan.IND)}), which shows that the two questions capture different things. The African median of 19 per cent of firms with a bank loan (Chapter~\\ref{{sec:firms}}) is close to Indonesia\'s and the Philippines\' 20 per cent: Africa is the low end of a global range, not a separate world \\citep{{wbes2026,worldbank2026wdi}}.', compact=False)

# F2 credit-constrained firms, Latin America and the Caribbean
d = cset(['GTM', 'URY', 'CRI', 'PER', 'CHL', 'BRB', 'BLZ', 'BRA', 'NIC', 'SLV', 'PAN', 'TTO', 'PRY', 'COL', 'ECU', 'DOM', 'JAM', 'ARG', 'MEX', 'SUR', 'BOL', 'HND'], 2016)
d = d.sort_values('value')
rc.hbar(d, 'value', F('fig-constrained-latam'), single=LAT_C, highlight=('BRA', 'MEX', 'COL', 'HND', 'JAM', 'SLV', 'GTM', 'DOM'), unit='%', fmt='{:.0f}', height_per=0.17)
Cq = d.set_index('iso3')
emit('firms', 'constrained-latam', 'Credit-constrained firms in Latin America and the Caribbean',
     f'In Honduras, Bolivia and Mexico {P(Cq.value.HND)}, {P(Cq.value.BOL)} and {P(Cq.value.MEX)} per cent of formal firms are credit constrained, against {P(Cq.value.GTM)} per cent in Guatemala; the median is {P(d.value.median())}',
     'Share of formal firms that are credit constrained (fully plus partially), latest Enterprise Survey since 2016, 22 economies in Latin America and the Caribbean.',
     'Note: a firm is fully constrained if it needed a loan and was rejected or discouraged from applying, and partially constrained if it obtained some external finance but was rejected or discouraged for more. Survey years range from 2016 to 2025.', f'World Bank Enterprise Surveys, IC.FRM.CRDC.FL.ZS and IC.FRM.CRDC.PT.ZS, published in the World Development Indicators {CITE_W}.',
     f'The share of formal firms that are credit constrained, fully or partially, has a median of {P(d.value.median())} per cent in these 22 economies, well below the 50 per cent of African firms in Chapter~\\ref{{sec:firms}}. The range is wide: Guatemala ({P(Cq.value.GTM)} per cent), Uruguay ({P(Cq.value.URY)}), Costa Rica ({P(Cq.value.CRI)}) and Peru ({P(Cq.value.PER)}) are low, Brazil ({P(Cq.value.BRA)}) is in the lower half, and Mexico ({P(Cq.value.MEX)}), Bolivia ({P(Cq.value.BOL)}) and Honduras ({P(Cq.value.HND)}, 2016) are the highest (Figure~\\ref{{fig:constrained-latam}}). Mexico\'s constraint is almost all partial ({P(Cq.part.MEX)} of {P(Cq.value.MEX)} points): firms get some finance but not enough, which fits a country with a bank loan share of firms above half \\citep{{wbes2026,worldbank2026wdi}}.', compact=False)

# F3 credit-constrained firms, South and Southeast Asia, and China
d = cset(['CZE'] * 0 + ['CHN', 'KHM', 'MYS', 'IND', 'THA', 'PHL', 'VNM', 'IDN', 'LAO', 'BGD', 'MMR', 'NPL', 'MNG', 'PAK', 'LKA'], 2016).sort_values('value')
rc.hbar(d, 'value', F('fig-constrained-asia'), single=ASIA_C, highlight=('IND', 'IDN', 'PHL', 'VNM', 'THA', 'CHN', 'PAK'), unit='%', fmt='{:.0f}', height_per=0.2)
Ca = d.set_index('iso3')
emit('firms', 'constrained-asia', 'Credit-constrained firms in Asia',
     f'Credit constraints affect {P(Ca.value.CHN)} per cent of formal firms in China and {P(Ca.value.IND)} in India but {P(Ca.value.PAK)} in Pakistan and {P(Ca.value.LKA)} in Sri Lanka, above the African 50 per cent; the Philippines, Vietnam and Indonesia are at {P(Ca.value.PHL)} to {P(Ca.value.IDN)}',
     'Share of formal firms that are credit constrained (fully plus partially), latest Enterprise Survey since 2016, 15 economies in South, Southeast and East Asia.',
     'Note: a firm is fully constrained if it needed a loan and was rejected or discouraged from applying, and partially constrained if it obtained some external finance but was rejected or discouraged for more. Survey years range from 2016 to 2025.', f'World Bank Enterprise Surveys, IC.FRM.CRDC.FL.ZS and IC.FRM.CRDC.PT.ZS, published in the World Development Indicators {CITE_W}.',
     f'Chapter~\\ref{{sec:firms}} sets half of African firms against 14 to 30 per cent in seven Asian comparators. The wider Asian picture is more mixed. China ({P(Ca.value.CHN)} per cent), Cambodia ({P(Ca.value.KHM)}), Malaysia ({P(Ca.value.MYS)}) and India ({P(Ca.value.IND)}) are below a fifth, Thailand ({P(Ca.value.THA)}), the Philippines ({P(Ca.value.PHL)}), Vietnam ({P(Ca.value.VNM)}) and Indonesia ({P(Ca.value.IDN)}) between a fifth and a third, and Mongolia ({P(Ca.value.MNG)}), Pakistan ({P(Ca.value.PAK)}) and Sri Lanka ({P(Ca.value.LKA)}) are above 40 (Figure~\\ref{{fig:constrained-asia}}). Pakistan, where {P(Ca.full.PAK)} per cent of firms are fully constrained, and Sri Lanka are above the African figure of 50 per cent, so the world\'s most credit-constrained formal firms are not all in Africa \\citep{{wbes2026,worldbank2026wdi}}.', compact=False)


# ---------------------------------------------------------------- currencies and prices (hurdle)
FXD = rc.wb('PA.NUS.FCRF', ALL, start=2015, end=2025)
def fx_chart(codes, key, cols, hl=None):
    x = FXD[FXD.iso3.isin(codes)].copy(); base = x[x.year == 2015].set_index('iso3').value
    x['idx'] = x.apply(lambda r: r.value / base[r.iso3] * 100, axis=1); x['name'] = x.iso3.map(nm); x['value_lost_pct'] = (1 - 100 / x.idx) * 100
    rc.lines(x, 'year', 'idx', 'name', F(f'fig-{key}'), highlight=tuple(x.name.unique()), colours=cols, ylabel='local currency per US dollar, 2015 = 100', unit='', fmt='{:.0f}')
    return x
# H1 ASEAN and Asia
x = fx_chart(['IDN', 'PHL', 'VNM', 'THA', 'MYS', 'IND', 'CHN'], 'fx-index-asia', {'Indonesia': '#3E5BA9', 'Philippines': CORAL, 'Vietnam': SUN, 'Thailand': PLUM, 'Malaysia': '#7FA33B', 'India': '#4A8C98', 'China': '#8A877F'})
Xi = lambda x, i, y: float(x[(x.iso3 == i) & (x.year == y)].idx.iloc[0])
Xl = lambda x, i, y: float(x[(x.iso3 == i) & (x.year == y)].value_lost_pct.iloc[0])
emit('hurdle', 'fx-index-asia', 'Asian currencies against the dollar',
     f'Since 2015 the rupee has lost {P(Xl(x,"IND",2025))} per cent of its value against the dollar, the Philippine peso {P(Xl(x,"PHL",2025))} and the rupiah {P(Xl(x,"IDN",2025))}; the baht is about where it was',
     'Local currency units per US dollar, annual average, indexed to 2015 = 100, seven Asian economies, 2015 to 2025. A rising line is a weakening currency.',
     'Note: annual average official exchange rates. Vietnam has no 2025 value. Value lost is one minus 100 divided by the index.', SRC_W('PA.NUS.FCRF'),
     f'Currency risk, which this chapter argues keeps the cost of capital high in Africa, has been smaller in Asia. Over ten years India\'s rupee has lost {P(Xl(x,"IND",2025))} per cent of its dollar value (index {P(Xi(x,"IND",2025))}), the Philippine peso {P(Xl(x,"PHL",2025))} per cent ({P(Xi(x,"PHL",2025))}), the Indonesian rupiah {P(Xl(x,"IDN",2025))} per cent ({P(Xi(x,"IDN",2025))}) and the yuan {P(Xl(x,"CHN",2025))} per cent ({P(Xi(x,"CHN",2025))}), while the Thai baht ({P(Xi(x,"THA",2025))}) and the Malaysian ringgit ({P(Xi(x,"MYS",2025))}) are close to their 2015 levels (Figure~\\ref{{fig:fx-index-asia}}). These are the worst Asian outcomes, and they are a fifth to a quarter of the value of the currency; the naira has lost almost nine-tenths of its value against the dollar over the same period. A borrower who matches a local-currency loan to local-currency revenue bears much less currency risk in the large Asian economies than in the most volatile African ones \\citep{{worldbank2026wdi}}.', compact=True)
assert Xl(x, "IND", 2025) < 30

# H2 Latin America
x = fx_chart(['BRA', 'MEX', 'COL', 'CHL', 'PER', 'ARG', 'JAM', 'HND'], 'fx-index-latam', {'Brazil': '#7FA33B', 'Mexico': PLUM, 'Colombia': SUN, 'Chile': '#3E5BA9', 'Peru': '#4A8C98', 'Jamaica': CORAL, 'Honduras': TEAL}) if False else None
_xf = FXD[FXD.iso3.isin(['BRA', 'MEX', 'COL', 'CHL', 'PER', 'ARG', 'JAM', 'HND'])].copy(); _b = _xf[_xf.year == 2015].set_index('iso3').value
_xf['idx'] = _xf.apply(lambda r: r.value / _b[r.iso3] * 100, axis=1); _xf['name'] = _xf.iso3.map(nm); _xf['value_lost_pct'] = (1 - 100 / _xf.idx) * 100
x = _xf[_xf.iso3 != 'ARG']
rc.lines(x, 'year', 'idx', 'name', F('fig-fx-index-latam'), highlight=tuple(x.name.unique()),
         colours={'Brazil': '#7FA33B', 'Mexico': PLUM, 'Colombia': SUN, 'Chile': '#3E5BA9', 'Peru': '#4A8C98', 'Jamaica': CORAL, 'Honduras': TEAL}, ylabel='local currency per US dollar, 2015 = 100', unit='', fmt='{:.0f}')
_xf.to_csv(F('fig-fx-index-latam.csv'), index=False)
emit('hurdle', 'fx-index-latam', 'Latin American currencies against the dollar',
     f'Since 2015 the Brazilian real has lost {P(Xl(_xf,"BRA",2025))} per cent of its dollar value and the Colombian peso {P(Xl(_xf,"COL",2025))}; the Argentine peso has lost {P(Xl(_xf,"ARG",2025),1)} per cent',
     'Local currency units per US dollar, annual average, indexed to 2015 = 100, seven Latin American and Caribbean economies, 2015 to 2025. A rising line is a weakening currency. Argentina is off the scale and not drawn.',
     f'Note: annual average official exchange rates. Argentina\'s index reaches {P(Xi(_xf,"ARG",2025))} in 2025 and is in the data file. Value lost is one minus 100 divided by the index.', SRC_W('PA.NUS.FCRF'),
     f'Latin America\'s currencies have been more volatile than Asia\'s but, Argentina apart, far less than the worst African ones. The Brazilian real ({P(Xi(_xf,"BRA",2025))}), the Chilean peso ({P(Xi(_xf,"CHL",2025))}) and the Colombian peso ({P(Xi(_xf,"COL",2025))}) have each lost between {P(Xl(_xf,"CHL",2025))} and {P(Xl(_xf,"BRA",2025))} per cent of their dollar value since 2015, the Jamaican dollar {P(Xl(_xf,"JAM",2025))} per cent ({P(Xi(_xf,"JAM",2025))}), and the Mexican peso ({P(Xi(_xf,"MEX",2025))}), Honduran lempira ({P(Xi(_xf,"HND",2025))}) and Peruvian sol ({P(Xi(_xf,"PER",2025))}) between {P(Xl(_xf,"PER",2025))} and {P(Xl(_xf,"MEX",2025))} per cent (Figure~\\ref{{fig:fx-index-latam}}). Argentina is the extreme: its peso has lost {P(Xl(_xf,"ARG",2025),1)} per cent, and it has the highest lending rate in the region, {P(46)} per cent a year (Figure~\\ref{{fig:lending-latam}}). A currency that loses a third to two-fifths of its value in a decade, as Brazil\'s, Chile\'s and Colombia\'s have, can still support a functioning local-currency credit market, which Chapter~\\ref{{sec:hurdle}} treats as the route to cheaper capital \\citep{{worldbank2026wdi}}.', compact=True)


# ---------------------------------------------------------------- additional charts
# G1 mobile money accounts over time, Asia and Latin America
d = fser('mobileaccount.t.d', ['BRA', 'PER', 'THA', 'PHL', 'IDN', 'IND', 'BGD'], drop22=False)
rc.lines(d, 'year', 'value', 'name', F('fig-mobile-asia-latam-time'), highlight=tuple(d.name.unique()),
         colours={'Brazil': '#7FA33B', 'Peru': '#4A8C98', 'Thailand': PLUM, 'Philippines': CORAL, 'Indonesia': '#3E5BA9', 'India': SUN, 'Bangladesh': '#8A877F'}, ylabel='% of adults with a mobile money account', unit='%')
emit('mobile', 'mobile-asia-latam-time', 'Mobile money in Asia and Latin America over time',
     f'Brazil\'s mobile money ownership rose from {P(at(d,"BRA",2014),1)} per cent of adults in 2014 to \\ritanum{{{P(at(d,"BRA",2024))} per cent}} in 2024; Thailand and Bangladesh peaked in 2021 and have fallen back',
     'Share of adults (15+) with a mobile money account, Global Findex survey years 2014 to 2024, seven economies in Asia and Latin America.',
     'Note: survey years are 2014, 2017, 2021 and 2024 (Vietnam would be 2022 and is not shown). Lines connect survey years and say nothing about the years between.', SRC_F('mobileaccount.t.d'),
     f'Mobile money outside Africa is a story of the last seven years. Brazil went from {P(at(d,"BRA",2014),1)} per cent of adults in 2014 to {P(at(d,"BRA",2021))} in 2021 and {P(at(d,"BRA",2024))} in 2024; Peru from {P(at(d,"PER",2014),1)} per cent to {P(at(d,"PER",2024))}; the Philippines, Indonesia and India reached {P(at(d,"PHL",2024))}, {P(at(d,"IDN",2024))} and {P(at(d,"IND",2024))} per cent (Figure~\\ref{{fig:mobile-asia-latam-time}}). The paths are not all upward. Thailand\'s share fell from {P(at(d,"THA",2021))} per cent in 2021 to {P(at(d,"THA",2024))} and Bangladesh\'s from {P(at(d,"BGD",2021))} to {P(at(d,"BGD",2024))}, a reminder that mobile money is a product that adults adopt and abandon, and that survey shares measure the stock of users, not the volume of payments \\citep{{findex2025}}.', compact=True)
assert at(d, 'THA', 2021) > at(d, 'THA', 2024) and at(d, 'BGD', 2021) > at(d, 'BGD', 2024)

# L4 gender gap over time
g1 = fdx('account.t.d.1'); g2 = fdx('account.t.d.2'); gg = g1.merge(g2, on=['iso3', 'year'], suffixes=('_w', '_m')); gg['value'] = gg.value_m - gg.value_w
d = gg[gg.iso3.isin(['IND', 'PAK', 'BGD', 'BRA', 'MEX', 'SLV'])][['iso3', 'year', 'value']].copy(); d['name'] = d.iso3.map(nm); d = d[d.year.isin([2011, 2014, 2017, 2021, 2022, 2024])]
rc.lines(d, 'year', 'value', 'name', F('fig-gender-gap-time'), highlight=tuple(d.name.unique()),
         colours={'India': SUN, 'Pakistan': PLUM, 'Bangladesh': '#3E5BA9', 'Brazil': '#7FA33B', 'Mexico': '#4A8C98', 'El Salvador': CORAL}, ylabel='gender gap in account ownership, percentage points', unit=' pp')
emit('leftout', 'gender-gap-time', 'The gender gap over time',
     f'India closed its gender gap from {P(at(d,"IND",2011))} points in 2011 to zero; Pakistan\'s widened from {P(at(d,"PAK",2011))} to {P(at(d,"PAK",2024))} and El Salvador\'s from {P(at(d,"SLV",2011))} to {P(at(d,"SLV",2024))}',
     'Share of men with an account minus share of women with an account, percentage points, Global Findex survey years 2011 to 2024, six economies in Asia and Latin America.',
     'Note: Mexico was surveyed in 2022 in place of 2021. Lines connect survey years and say nothing about the years between.', SRC_F('account.t.d.1 and account.t.d.2'),
     f'A gender gap is not a fixed feature of a country. India\'s fell from {P(at(d,"IND",2011))} points in 2011 to {P(at(d,"IND",2017))} in 2017 and {P(at(d,"IND",2024))} in 2024. Pakistan\'s doubled, from {P(at(d,"PAK",2011))} to {P(at(d,"PAK",2024))} points, Bangladesh\'s went from {P(at(d,"BGD",2011))} to {P(at(d,"BGD",2024))} with a peak of {P(at(d,"BGD",2017))} in 2017, and El Salvador\'s rose from {P(at(d,"SLV",2011))} to {P(at(d,"SLV",2024))} (Figure~\\ref{{fig:gender-gap-time}}). Brazil ({P(at(d,"BRA",2011))} to {P(at(d,"BRA",2024))}) and Mexico ({P(at(d,"MEX",2011))} to {P(at(d,"MEX",2024))}) barely moved. In sub-Saharan Africa the gap is 12 points and has not narrowed since 2021 (Chapter~\\ref{{sec:leftout}}); the Asian and Latin American cases show that gaps can close, but also that growth in ownership can widen them \\citep{{findex2025}}.', compact=True)
assert at(d, 'IND', 2024) < 1 and at(d, 'PAK', 2024) > 2 * at(d, 'PAK', 2011) - 1

# B5 formal saving on four continents
sv, svd = fdx_latest('fin17a.17a1.d', 2021)
codes = ['KHM', 'BGD', 'GTM', 'PAK', 'SLV', 'MEX', 'HND', 'PHL', 'ROU', 'COL', 'IND', 'IDN', 'TUR', 'PER', 'CHL', 'BRA', 'VNM', 'POL', 'NGA', 'THA', 'KEN', 'FRA', 'KOR', 'GBR', 'USA', 'CHN']
d = svd[svd.iso3.isin(codes)].copy(); d['country'] = d.iso3.map(nm)
rc.hbar(d, 'value', F('fig-saving-world'), single=GLB_C, highlight=('IND', 'IDN', 'PHL', 'VNM', 'BRA', 'MEX', 'KEN', 'NGA', 'USA', 'CHN'), unit='%', fmt='{:.0f}', height_per=0.17)
Sv = d.set_index('iso3').value
emit('borrow', 'saving-world', 'Saving formally on four continents',
     f'No more than {P(Sv.PAK)} per cent of adults saved at a financial institution in Cambodia, Bangladesh, Guatemala or Pakistan, against {P(Sv.CHN)} per cent in China and {P(Sv.USA)} in the United States; Kenya\'s share is {P(Sv.KEN)} per cent',
     'Share of adults (15+) who saved at a financial institution or with a mobile money provider in the past year, 2024 (2021 for the United States, Britain, France and Korea), 26 economies in Asia, Latin America, Europe, North America and Africa.',
     'Note: the survey year is 2021 for the United States, Britain, France and Korea and 2024 elsewhere.', SRC_F('fin17a.17a1.d'),
     f'Formal saving varies from {P(Sv.KHM)} per cent of adults in Cambodia to {P(Sv.CHN)} in China and {P(Sv.USA)} in the United States. Kenya ({P(Sv.KEN)} per cent) and Nigeria ({P(Sv.NGA)}) save formally more than Indonesia ({P(Sv.IDN)}), India ({P(Sv.IND)}), the Philippines ({P(Sv.PHL)}), Mexico ({P(Sv.MEX)}) and Colombia ({P(Sv.COL)}), which is consistent with the role of mobile money in Africa. Brazil ({P(Sv.BRA)}), Vietnam ({P(Sv.VNM)}) and Poland ({P(Sv.POL)}) are in the middle, and Thailand ({P(Sv.THA)}) matches France. Romania ({P(Sv.ROU)}) and Türkiye ({P(Sv.TUR)}) save far less than the rich West, at {P(Sv.FRA)} per cent in France and {P(Sv.GBR)} in Britain (Figure~\\ref{{fig:saving-world}}). In the Philippines, Mexico and Colombia, where account ownership is 50 to 57 per cent, about one adult in four or fewer saved formally \\citep{{findex2025}}.', compact=False)

# P7 lending rates in Europe and the United States
d = lend_set(['UKR', 'RUS', 'ISL', 'MDA', 'ROU', 'HUN', 'ALB', 'NOR', 'CZE', 'BGR', 'USA', 'CHE'], 2019)
rc.hbar(d, 'value', F('fig-lending-europe'), single=EUR_C, highlight=('UKR', 'RUS', 'ROU', 'USA', 'CHE'), unit='%', fmt='{:.1f}', height_per=0.3)
Le = d.set_index('iso3').value; Le_y = d.set_index('iso3').year
emit('price', 'lending-europe', 'Lending rates in Europe and the United States',
     f'Lending rates in Europe run from {P(Le.CHE,1)} per cent a year in Switzerland to {P(Le.RUS)} in Russia and {P(Le.UKR)} in Ukraine; central and eastern Europe lends at {P(Le.ALB)} to {P(Le.MDA)} per cent',
     'Bank lending interest rate, per cent a year, nominal, latest year since 2019, twelve economies in Europe and the United States that report a rate.',
     'Note: the euro area and several other economies do not report a lending rate to the World Bank. The United States is a 2021 value, Russia and Albania 2024, the others 2025.', SRC_W('FR.INR.LEND'),
     f'Most of the rich world does not report an average lending rate, and those that do are cheap: Switzerland {P(Le.CHE,1)} per cent, the United States {P(Le.USA,1)} (2021), Bulgaria {P(Le.BGR,1)}, the Czech Republic {P(Le.CZE,1)} and Norway {P(Le.NOR,1)}. Albania, Hungary, Romania and Moldova lend at {P(Le.ALB,1)} to {P(Le.MDA,1)} per cent and Iceland at {P(Le.ISL,1)}. Russia ({P(Le.RUS,1)}) and Ukraine ({P(Le.UKR,1)}) lend at more than the African median of 14.3 per cent, in both cases during a war (Figure~\\ref{{fig:lending-europe}}). Europe\'s range from {P(Le.CHE,1)} to {P(Le.UKR)} per cent follows the stability of currency and prices more than income, which is the argument of Chapter~\\ref{{sec:hurdle}} \\citep{{worldbank2026wdi}}.', compact=True)

# P8 non-performing loans, Asia and Latin America
d = lat('FB.AST.NPER.ZS', ['IND', 'IDN', 'PHL', 'VNM', 'THA', 'MYS', 'KHM', 'CHN', 'BGD', 'PAK', 'LKA', 'KOR', 'JPN', 'BRA', 'MEX', 'COL', 'ARG', 'CHL', 'PER', 'ECU', 'HND', 'SLV', 'GTM', 'DOM'], 2022)
rc.hbar(d, 'value', F('fig-npl-asia-latam'), single=GLB_C, highlight=('BGD', 'LKA', 'IND', 'IDN', 'PHL', 'VNM', 'BRA', 'MEX', 'COL'), unit='%', fmt='{:.1f}', height_per=0.17, ref=(5, 'FIVE PER CENT'))
Nq = d.set_index('iso3').value
emit('price', 'npl-asia-latam', 'Bad loans in Asia and Latin America',
     f'Bangladesh\'s banks report non-performing loans of \\ritanum{{{P(Nq.BGD,1)} per cent}} of the book and Sri Lanka\'s {P(Nq.LKA,1)} per cent; the other {len(d)-2} Asian and Latin American economies are below {P(Nq.drop(["BGD","LKA"]).max()+0.5)} per cent',
     f'Bank non-performing loans, per cent of gross loans, latest year (2022 to 2025), {len(d)} economies in Asia and Latin America. Dashed line: five per cent.',
     'Note: values are as reported to the World Bank and are not harmonised across economies; some are 2023 or 2024.', SRC_W('FB.AST.NPER.ZS'),
     f'Bad loans are a problem in a few Asian banking systems and almost none in Latin America. Bangladesh ({P(Nq.BGD,1)} per cent) and Sri Lanka ({P(Nq.LKA,1)}) are in the range of Ghana (18.9 per cent) and Kenya (13.6), the African cases in Chapter~\\ref{{sec:price}}. Pakistan ({P(Nq.PAK,1)}), Argentina ({P(Nq.ARG,1)}) and Cambodia ({P(Nq.KHM,1)}) are between five and seven per cent, while China ({P(Nq.CHN,1)}), India ({P(Nq.IND,1)}), Indonesia ({P(Nq.IDN,1)}), Mexico ({P(Nq.MEX,1)}) and Brazil ({P(Nq.BRA,1)}) are in the normal range of one to four (Figure~\\ref{{fig:npl-asia-latam}}). Brazil\'s banks, which lend at 45 per cent, report only {P(Nq.BRA,1)} per cent bad loans, so high prices and bad loans do not go together everywhere \\citep{{worldbank2026wdi}}.', compact=False)
assert Nq.drop(['BGD', 'LKA']).max() < 7

# D6 private credit by world region over time
PR = rc.wb('FS.AST.PRVT.GD.ZS', ['WLD', 'EAS', 'SAS', 'LCN', 'ECS', 'NAC', 'MEA', 'SSF'], start=2000, end=2025)
RGN = {'WLD': 'World', 'EAS': 'East Asia & Pacific', 'SAS': 'South Asia', 'LCN': 'Latin America', 'ECS': 'Europe & Central Asia', 'NAC': 'North America', 'MEA': 'Middle East & N. Africa', 'SSF': 'Sub-Saharan Africa'}
PR = PR[PR.iso3.isin(['EAS', 'SAS', 'LCN', 'ECS', 'NAC', 'WLD'])].copy(); PR['name'] = PR.iso3.map(RGN)
rc.lines(PR, 'year', 'value', 'name', F('fig-credit-regions'), highlight=tuple(PR.name.unique()),
         colours={'World': INK, 'East Asia & Pacific': '#3E5BA9', 'South Asia': CORAL, 'Latin America': '#4A8C98', 'Europe & Central Asia': '#8A877F', 'North America': PLUM}, ylabel='domestic credit to the private sector, % of GDP', unit='%')
Pr = lambda i, y: float(PR[(PR.iso3 == i) & (PR.year == y)].value.iloc[0])
Prl = lambda i: PR[PR.iso3 == i].sort_values('year').iloc[-1]
emit('depth', 'credit-regions', 'Private credit by world region',
     f'East Asia and the Pacific lends {P(Prl("EAS").value)} per cent of GDP to the private sector and North America {P(Prl("NAC").value)}; Latin America, at {P(Prl("LCN").value)}, and South Asia, at {P(Prl("SAS").value)}, lend about a quarter as much',
     'Domestic credit to the private sector, per cent of GDP, 2000 to latest year, World Bank regional aggregates and the world.',
     'Note: regional aggregates are weighted by GDP, include high-income economies in each region, and end in the latest year of data (2024 or 2025). Sub-Saharan Africa is shown in Figure~\\ref{fig:ritatrend}.', SRC_W('FS.AST.PRVT.GD.ZS'),
     f'On the regional aggregates the world divides into three credit systems. East Asia and the Pacific ({P(Pr("EAS",2000))} per cent of GDP in 2000, {P(Prl("EAS").value)} in {int(Prl("EAS").year)}) and North America ({P(Pr("NAC",2000))} to {P(Prl("NAC").value)}) lend more than the whole economy, and the world as a whole is at {P(Prl("WLD").value)}. Europe and Central Asia, at {P(Prl("ECS").value)}, has fallen from {P(Pr("ECS",2010))} in 2010. Latin America ({P(Pr("LCN",2000))} in 2000, {P(Prl("LCN").value)} now) and South Asia ({P(Pr("SAS",2000))}, {P(Prl("SAS").value)}) have credit of about half of GDP or less (Figure~\\ref{{fig:credit-regions}}). Sub-Saharan Africa\'s 32 per cent (Figure~\\ref{{fig:ritatrend}}) is below both, but by 12 to 21 points; the gap to East Asia, more than 140 points, is the one that matters for Chapter~\\ref{{sec:depth}}\'s argument \\citep{{worldbank2026wdi}}.', compact=True)
assert Prl("EAS").value - 32 > 140 and 44 - 32 == 12


# C4 branches against cash machines, all economies
b = BRN[BRN.year >= 2019][['iso3', 'country', 'value']].rename(columns={'value': 'branches'}); a = ATM[ATM.year >= 2019][['iso3', 'value']].rename(columns={'value': 'atm'})
sc = b.merge(a, on='iso3'); sc = sc[sc.iso3.isin(ALL)].copy()
rc.scatter(sc, 'branches', 'atm', F('fig-branches-vs-atm'), highlight=('KEN', 'NGA', 'IND', 'CHN', 'THA', 'PHL', 'VNM', 'BRA', 'MEX', 'URY', 'MNG', 'JPN', 'NLD', 'FRA', 'DEU'),
           xlabel='commercial bank branches per 100,000 adults (logarithmic scale)', ylabel='cash machines per 100,000 adults', logx=True)
Sc = sc.set_index('iso3'); rbr = np.corrcoef(np.log10(sc.branches), np.log10(sc.atm))[0, 1]
emit('access', 'branches-vs-atm', 'Branches and cash machines compared',
     f'Branches and cash machines go together across {len(sc)} economies, but Thailand has {P(Sc.atm.THA)} machines for {P(Sc.branches.THA,1)} branches and Mongolia {P(Sc.atm.MNG)} for {P(Sc.branches.MNG)}',
     'Each dot is an economy: commercial bank branches per 100,000 adults (horizontal, logarithmic) against automated teller machines per 100,000 adults (vertical, linear), latest year since 2019. Colours mark regions.',
     'Note: latest year since 2019, mostly 2023 or 2024. Only the horizontal axis is logarithmic.', f'World Bank, World Development Indicators, FB.CBK.BRCH.P5 and FB.ATM.TOTL.P5 {CITE_W}.',
     f'Across {len(sc)} economies the correlation between the logarithms of branches and cash machines is {rbr:.2f}, so countries with few branches usually have few machines. The exceptions explain why. Thailand has {P(Sc.branches.THA,1)} branches and {P(Sc.atm.THA)} machines per 100,000 adults, Mexico {P(Sc.branches.MEX,1)} and {P(Sc.atm.MEX)}, Brazil {P(Sc.branches.BRA,1)} and {P(Sc.atm.BRA)}, and Uruguay {P(Sc.branches.URY,1)} and {P(Sc.atm.URY)}: they put cash at machines rather than counters. Mongolia ({P(Sc.branches.MNG)} branches, {P(Sc.atm.MNG)} machines) and the Netherlands ({P(Sc.branches.NLD,1)} and {P(Sc.atm.NLD)}) sit on the other side. Kenya ({P(Sc.branches.KEN,1)} branches, {P(Sc.atm.KEN,1)} machines) and Nigeria ({P(Sc.branches.NGA,1)}, {P(Sc.atm.NGA)}) are at the low end of both (Figure~\\ref{{fig:branches-vs-atm}}); they rely on agents instead \\citep{{worldbank2026wdi}}.', compact=False)

# R16 remittance cost against dependence
rem = REMS[REMS.year >= 2022][['iso3', 'value']].rename(columns={'value': 'rem'}); co = RC[RC.year >= 2022][['iso3', 'country', 'value']].rename(columns={'value': 'cost'})
s2 = rem.merge(co, on='iso3'); s2 = s2[s2.rem > 0.05].copy()
_b2 = np.polyfit(np.log10(s2.rem), s2.cost, 1); s2['points_above_fit'] = s2.cost - (_b2[0] * np.log10(s2.rem) + _b2[1])
rc.scatter(s2, 'rem', 'cost', F('fig-remit-cost-vs-dependence'), highlight=('HND', 'SLV', 'GTM', 'NPL', 'PAK', 'PHL', 'IND', 'MEX', 'CHN', 'KEN', 'GMB', 'LSO', 'NGA', 'JAM', 'MDA'),
           xlabel='personal remittances received, % of GDP (logarithmic scale)', ylabel='cost of sending US$200, % of the amount', logx=True, fit=True)
S2 = s2.set_index('iso3'); r2 = np.corrcoef(np.log10(s2.rem), s2.cost)[0, 1]
emit('remit', 'remit-cost-vs-dependence', 'Dependence and the cost of sending',
     f'Dependence does not buy cheaper transfers in Africa: the Gambia and Lesotho, with remittances above a fifth of GDP, pay {P(S2.cost.GMB)} and {P(S2.cost.LSO)} per cent to receive, while Nepal, El Salvador and Honduras pay {P(S2.cost.NPL,1)} to {P(S2.cost.HND,1)}',
     'Each dot is an economy: personal remittances received as a share of GDP (horizontal, logarithmic) against the average cost of sending US$200 to the country (vertical), latest year since 2022. Colours mark regions; the dashed line is the log-linear fit.',
     'Note: latest year since 2022 for both series; economies with remittances below 0.05 per cent of GDP are left out. The data file gives each economy\'s distance from the fitted line. The fit is descriptive, not causal.', f'World Bank, World Development Indicators, BX.TRF.PWKR.DT.GD.ZS and SI.RMT.COST.IB.ZS {CITE_W}.',
     f'Across {len(s2)} economies the cost of receiving a remittance falls only weakly as dependence rises (correlation {r2:.2f} between the logarithm of remittances to GDP and the cost). The large Central American and South Asian corridors are cheap: Honduras ({P(S2.rem.HND)} per cent of GDP, {P(S2.cost.HND,1)} per cent cost), El Salvador ({P(S2.rem.SLV)}, {P(S2.cost.SLV,1)}), Guatemala ({P(S2.rem.GTM)}, {P(S2.cost.GTM,1)}), Nepal ({P(S2.rem.NPL)}, {P(S2.cost.NPL,1)}) and Pakistan ({P(S2.rem.PAK)}, {P(S2.cost.PAK,1)}). The Gambia ({P(S2.rem.GMB)}, {P(S2.cost.GMB,1)}), Lesotho ({P(S2.rem.LSO)}, {P(S2.cost.LSO,1)}) and Kenya ({P(S2.rem.KEN)}, {P(S2.cost.KEN,1)}) lie {P(S2.points_above_fit.KEN)} to {P(S2.points_above_fit.GMB)} points above the line (Figure~\\ref{{fig:remit-cost-vs-dependence}}). A transfer is cheaper where the corridor is large and competitive, which suggests that the price is a property of the corridor, not of how much the receiving economy depends on the flow \\citep{{worldbank2026wdi}}.', compact=False)
assert S2.points_above_fit.KEN > 4 and S2.points_above_fit.GMB > 5

# F4 credit-constrained firms, Europe and Central Asia
d = cset(['CZE', 'GEO', 'ALB', 'BGR', 'HUN', 'POL', 'MDA', 'SRB', 'ROU', 'ARM', 'TUR', 'UKR'], 2016).sort_values('value')
rc.hbar(d, 'value', F('fig-constrained-europe'), single=EUR_C, highlight=('UKR', 'TUR', 'ROU', 'POL', 'CZE'), unit='%', fmt='{:.0f}', height_per=0.3)
Ce = d.set_index('iso3')
emit('firms', 'constrained-europe', 'Credit-constrained firms in Europe and the Caucasus',
     f'Credit constraints affect {P(Ce.value.CZE)} per cent of formal firms in Czechia and {P(Ce.value.POL)} in Poland but {P(Ce.value.ROU)} in Romania, {P(Ce.value.TUR)} in Türkiye and {P(Ce.value.UKR)} in Ukraine',
     'Share of formal firms that are credit constrained (fully plus partially), latest Enterprise Survey since 2016, twelve economies in Europe, Türkiye and the Caucasus.',
     'Note: a firm is fully constrained if it needed a loan and was rejected or discouraged from applying, and partially constrained if it obtained some external finance but was rejected or discouraged for more. Ukraine is a 2019 survey, before the full-scale invasion.', f'World Bank Enterprise Surveys, IC.FRM.CRDC.FL.ZS and IC.FRM.CRDC.PT.ZS, published in the World Development Indicators {CITE_W}.',
     f'Credit constraints are not confined to Africa and Asia. In Czechia ({P(Ce.value.CZE)} per cent), Georgia ({P(Ce.value.GEO)}), Albania ({P(Ce.value.ALB)}), Bulgaria ({P(Ce.value.BGR)}) and Hungary ({P(Ce.value.HUN)}) fewer than one formal firm in five is constrained, Poland ({P(Ce.value.POL)}) and Moldova ({P(Ce.value.MDA)}) are about a fifth, and Serbia ({P(Ce.value.SRB)}) a quarter. Romania ({P(Ce.value.ROU)}), Armenia ({P(Ce.value.ARM)}), Türkiye ({P(Ce.value.TUR)}) and Ukraine ({P(Ce.value.UKR)}, {int(Ce.year.UKR)}) are at 38 to 55 per cent, within reach of the African figure of 50 per cent in Chapter~\\ref{{sec:firms}} (Figure~\\ref{{fig:constrained-europe}}). \\citep{{wbes2026,worldbank2026wdi}}.', compact=True)

# H3 inflation over a decade
INF2 = rc.wb('FP.CPI.TOTL.ZG', ALL, start=2015, end=2025)
d = INF2[INF2.iso3.isin(['BRA', 'COL', 'MEX', 'TUR', 'IND', 'PHL', 'IDN'])].copy(); d['name'] = d.iso3.map(nm)
rc.lines(d, 'year', 'value', 'name', F('fig-inflation-world-time'), highlight=tuple(d.name.unique()),
         colours={'Brazil': '#7FA33B', 'Colombia': SUN, 'Mexico': PLUM, 'Türkiye': CORAL, 'India': '#4A8C98', 'Philippines': '#3E5BA9', 'Indonesia': '#8A877F'}, ylabel='consumer price inflation, % a year', unit='%')
Ii = lambda i, y: float(d[(d.iso3 == i) & (d.year == y)].value.iloc[0])
emit('hurdle', 'inflation-world-time', 'Inflation in emerging markets',
     f'Türkiye\'s inflation reached {P(Ii("TUR",2022))} per cent in 2022, while Indonesia\'s never exceeded {P(d[(d.iso3=="IDN")&(d.year>=2016)].value.max(),1)} per cent after 2015',
     'Consumer price inflation, per cent a year, 2015 to 2025, seven emerging economies in Asia, Latin America and Türkiye.',
     'Note: annual average consumer price inflation. Argentina, whose inflation exceeded 130 per cent in 2023 and 200 per cent in 2024, is off the scale and not shown.', SRC_W('FP.CPI.TOTL.ZG'),
     f'Inflation sets the floor of a lending rate (Figure~\\ref{{fig:inflation-lending-world}}), and the large emerging markets have had very different decades. Türkiye\'s ({P(Ii("TUR",2015),1)} per cent in 2015) reached {P(Ii("TUR",2022),1)} in 2022 and was still {P(Ii("TUR",2025),1)} in 2025. Brazil\'s peaked at {P(Ii("BRA",2022),1)} in 2022 and was {P(Ii("BRA",2025),1)} in 2025, Colombia\'s at {P(Ii("COL",2023),1)} in 2023 ({P(Ii("COL",2025),1)} in 2025) and Mexico\'s at {P(Ii("MEX",2022),1)} in 2022. India ({P(Ii("IND",2025),1)} in 2025), Indonesia ({P(Ii("IDN",2025),1)}) and the Philippines ({P(Ii("PHL",2025),1)}) ended the decade with inflation below the Latin American peaks (Figure~\\ref{{fig:inflation-world-time}}) \\citep{{worldbank2026wdi}}.', compact=True)


DEFAULT_SUB = {'mobile': 'Mobile money in Asia and Latin America', 'depth': 'Credit depth in Asia and Latin America',
               'price': 'Lending rates, spreads and bad loans worldwide', 'access': 'Branches, ATMs and borrowers worldwide',
               'remit': 'Remittances and foreign investment worldwide', 'firms': 'Firms and credit constraints worldwide',
               'hurdle': 'The cost of capital and currencies worldwide'}
for sec, blocks in BAL.items():
    if not blocks[0].lstrip().startswith('\\subsection'):
        blocks.insert(0, f'\\subsection{{{DEFAULT_SUB[sec]}}}\n')
    open(os.path.join(HERE, f'gen-{sec}.tex'), 'w').write('\n'.join(blocks))
print('balance blocks written:', {k: len(v) for k, v in BAL.items()}, flush=True)
