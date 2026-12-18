"""Who supplied the growth in world electricity: year-on-year change in generation by source, TWh.
Our World in Data energy dataset (Ember and Energy Institute), World, 2011 to 2025."""
import os, sys
import numpy as np, pandas as pd, matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import ritachart as rc
SRC = [('coal', 'Coal', '#111110'), ('gas', 'Gas', '#A89F8E'), ('oil', 'Oil', '#6E6658'), ('nuclear', 'Nuclear', '#C2502A'),
       ('hydro', 'Hydro', '#1F3A60'), ('bio', 'Bioenergy & other', '#2F6B57'), ('wind', 'Wind', '#7FB0D9'), ('solar', 'Solar', '#E2A93B')]

def data():
    d = pd.read_csv(os.path.join(HERE, '..', 'data', 'cache', 'owid-energy.csv'))
    w = d[d.country == 'World'].set_index('year')
    w['bio_electricity'] = w.biofuel_electricity + w.other_renewable_exc_biofuel_electricity
    t = pd.DataFrame({k: w[f'{k}_electricity'] for k, _, _ in SRC}); t['total'] = w.electricity_generation
    return t.diff().loc[2011:2025]

def growth(out):
    x = data(); yrs = x.index.values
    fig, ax = plt.subplots(figsize=(rc.W, 3.9)); fig.subplots_adjust(left=0.09, right=0.99, top=0.84, bottom=0.08)
    pos = np.zeros(len(x)); neg = np.zeros(len(x))
    for k, n, c in SRC:
        v = x[k].values; b = np.where(v >= 0, pos, neg)
        ax.bar(yrs, v, bottom=b, color=c, width=0.72, label=n, edgecolor='white', lw=0.3)
        pos += np.clip(v, 0, None); neg += np.clip(v, None, 0)
    ax.plot(yrs, x.total, 'o', color='white', mec=rc.INK, ms=4.2, zorder=5)
    ax.axhline(0, color=rc.INK, lw=0.7)
    for y in yrs:
        s = x.loc[y, 'solar'] / x.loc[y, 'total'] * 100
        if y >= 2022: ax.text(y, pos[yrs == y][0] + 40, f'solar\n{s:.0f}%', ha='center', fontsize=6.6, color='#8C6517', weight='bold', linespacing=0.95)
    ax.set_xticks(yrs); ax.set_xticklabels([str(y)[2:] if y not in (2011, 2025) else str(y) for y in yrs], fontsize=7.2)
    ax.set_ylabel('change from previous year, TWh', fontsize=7.5, color=rc.MUTE); ax.grid(axis='y', color=rc.LINE, lw=0.5); ax.set_axisbelow(True)
    ax.set_ylim(-700, 1800)
    h, l = ax.get_legend_handles_labels()
    h.append(plt.Line2D([0], [0], marker='o', ls='', mfc='white', mec=rc.INK, ms=4.5)); l.append('Net change, all sources')
    leg = fig.legend(h, [s.upper() for s in l], loc='upper left', bbox_to_anchor=(0.0, 1.0), ncol=5, prop={'family': rc.MONO, 'size': 6.3},
                     handletextpad=0.3, columnspacing=1.0, borderaxespad=0, handlelength=1.0)
    rc.save(fig, x.reset_index(), out)
    return x

if __name__ == '__main__':
    x = growth(os.path.join(HERE, 'figs', 'fig-elec-growth'))
    print((x.solar / x.total * 100).round(0).tail(5).to_dict(), x.loc[2025].round(0).to_dict())
