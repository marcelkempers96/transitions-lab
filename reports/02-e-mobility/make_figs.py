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
owid = rc.owid_energy(); ow = owid[(owid.year == 2024) & owid.iso_code.notna() & ~owid.iso_code.astype(str).str.startswith('OWID')]
GREENS = ['#E6EEE9', '#BCD3C5', '#86B09A', '#4E8A6C', '#1D6B55']
CORALS = ['#F4E1D7', '#E8B9A2', '#D58A6A', '#B4552F', '#7A3218']
acc, _ = wbl('EG.ELC.ACCS.ZS', 2024)
ren = dict(zip(ow.iso_code, ow.renewables_share_elec))
wm.world_pair(dict(values=acc, bins=[0, 25, 50, 75, 90, 100], colours=['#7A3218', '#B4552F', '#D58A6A', '#E3AE94', '#E9CFC1'], title='% OF POPULATION, 2024', fmt=lambda b: f'{b:g}',
                   heading='Access to electricity'),
              dict(values=ren, bins=[0, 10, 25, 50, 75, 100], colours=GREENS, title='% OF ELECTRICITY GENERATED, 2024', fmt=lambda b: f'{b:g}',
                   heading='Renewable share of electricity'), F('fig-world-access-renew'), highlight=('KEN', 'IND', 'CHN'))
ci = dict(zip(ow.iso_code, ow.carbon_intensity_elec))
pce = dict(zip(ow.iso_code, ow.per_capita_electricity))
wm.world_pair(dict(values=ci, bins=[0, 100, 250, 400, 600, 1000], colours=GREENS[::-1], title='GRAMS OF CO2 PER KWH, 2024', fmt=lambda b: f'{b:g}',
                   heading='Carbon intensity of electricity'),
              dict(values=pce, bins=[0, 250, 1000, 3000, 7000, 60000], colours=['#E4E9F0', '#B7C6D6', '#86A0BA', '#4A6C8C', '#2B435C'],
                   title='KWH PER PERSON, 2024', fmt=lambda b: f'{b/1000:g}k' if b >= 1000 else f'{b:g}', heading='Electricity use per person'),
              F('fig-world-carbon-use'), highlight=('KEN', 'IND', 'CHN'))
urb, _ = wbl('SP.URB.TOTL.IN.ZS'); ug, _ = wbl('SP.URB.GROW')
wm.world_pair(dict(values=urb, bins=[0, 25, 40, 60, 80, 100], colours=['#F1E6CC', '#E7CF97', '#D9A441', '#B07E22', '#7A5512'],
                   title='% OF POPULATION, LATEST YEAR', fmt=lambda b: f'{b:g}', heading='Urban share of the population'),
              dict(values=ug, bins=[-5, 0, 1, 2, 3.5, 7], colours=['#E4E2DC'] + CORALS[1:], title='% A YEAR, LATEST YEAR',
                   fmt=lambda b: f'{b:g}', heading='Urban population growth'),
              F('fig-world-urban'), highlight=('KEN', 'IND', 'CHN'))
print('world done')
