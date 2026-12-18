"""Figure 38: the recycling ceiling for battery minerals, with what the ceiling assumes.

Ceiling values: Zeng et al. (2022) and Dunn et al. (2021), via Transitions Lab, Where transition minerals go (2026).
Conditions: the same insight ("idealised collection, near-complete recovery, and refining capacity in the
geographies where end-of-life batteries actually arrive. None of those conditions holds today").
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import ritachart as rc

TEAL, GREY, INK, MUTE, LINE, CORAL = '#4A8C98', '#D9D6CE', '#111110', '#6B6963', '#DCDAD4', '#C2502A'


def recycling_ceiling(out):
    d = pd.DataFrame({'mineral': ['Cobalt', 'Lithium', 'Nickel'], 'recycled_ceiling_pct': [60, 53, 53]})
    d['still_mined_pct'] = 100 - d.recycled_ceiling_pct
    fig = plt.figure(figsize=(rc.W, 3.9))
    ax = fig.add_axes([0.13, 0.50, 0.84, 0.40])
    ys = range(len(d))[::-1]
    for y, (_, r) in zip(ys, d.iterrows()):
        a, b = r.recycled_ceiling_pct, r.still_mined_pct
        ax.barh(y, a, 0.62, color=TEAL)
        ax.barh(y, b, 0.62, left=a, color=GREY, hatch='////', edgecolor='white', linewidth=0)
        ax.text(a / 2, y, f'{a}%', ha='center', va='center', color='white', fontsize=10, fontweight='bold')
        ax.text(a + b / 2, y, f'{b}%', ha='center', va='center', color=INK, fontsize=9)
    ax.set_yticks(list(ys)); ax.set_yticklabels(d.mineral, fontsize=9, fontweight='bold')
    ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(['0', '25', '50', '75', '100%'], fontsize=7)
    ax.spines['left'].set_visible(False)
    ax.axvline(50, color=INK, lw=0.6, ls=(0, (2, 2)))
    ax.text(50, 2.48, 'half of 2040 demand', ha='center', va='bottom', fontsize=6.6, color=MUTE, family=rc.MONO)
    fig.patches.append(Rectangle((0.13, 0.953), 0.016, 0.024, transform=fig.transFigure, color=TEAL))
    fig.text(0.155, 0.965, 'COULD COME FROM RETIRED BATTERIES (CEILING)', fontsize=6.6, family=rc.MONO, va='center')
    fig.patches.append(Rectangle((0.60, 0.953), 0.016, 0.024, transform=fig.transFigure, color='#B9B6AE'))
    fig.text(0.625, 0.965, 'STILL HAS TO BE MINED', fontsize=6.6, family=rc.MONO, va='center')
    fig.text(0.13, 0.43, 'SHARE OF 2040 DEMAND', fontsize=6.4, family=rc.MONO, color=MUTE)

    # the three conditions behind the ceiling
    fig.text(0.02, 0.355, 'WHAT THE CEILING ASSUMES', fontsize=7, family=rc.MONO, fontweight='bold', color=INK)
    conds = [('1  Collection', 'Almost every retired\nbattery is collected'),
             ('2  Recovery', 'Near-complete recovery\nof the metal inside'),
             ('3  Refining', 'Refining capacity where\nold batteries arrive')]
    for i, (t, s) in enumerate(conds):
        x0 = 0.02 + i * 0.327; w = 0.305
        fig.patches.append(FancyBboxPatch((x0, 0.075), w, 0.245, boxstyle='round,pad=0,rounding_size=0.012',
                                          transform=fig.transFigure, facecolor='white', edgecolor=LINE, lw=0.8))
        fig.text(x0 + 0.015, 0.285, t, fontsize=8, fontweight='bold', va='top')
        fig.text(x0 + 0.015, 0.215, s, fontsize=7, va='top', color=INK, linespacing=1.25)
        fig.text(x0 + 0.015, 0.098, 'TODAY: NOT MET', fontsize=6.4, family=rc.MONO, color=CORAL, fontweight='bold')
    fig.text(0.02, 0.025, 'Car batteries last 10 to 15 years, so the metal that retires in 2040 is in cars sold around 2025 to 2030.',
             fontsize=6.6, color=MUTE)
    rc.save(fig, d, out)


if __name__ == '__main__':
    recycling_ceiling(os.path.join(HERE, 'figs', 'fig-recycling-ceiling'))
