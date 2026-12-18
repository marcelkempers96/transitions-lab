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
