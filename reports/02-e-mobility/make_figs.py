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
REUSED = ['fig-mkt-energy-cost', 'fig-mkt-outages', 'fig-spiro-map', 'fig-kenya-registrations', 'fig-salience',
          'fig-rider-economics', 'fig-map-access', 'fig-map-renewables', 'fig-mkt-outlook', 'fig-mkt-share']
if os.path.isdir(RITA):
    for n in REUSED:
        for ext in ('pdf', 'png', 'csv'):
            p = os.path.join(RITA, f'{n}.{ext}')
            if os.path.exists(p): shutil.copy(p, F(f'{n}.{ext}'))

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
