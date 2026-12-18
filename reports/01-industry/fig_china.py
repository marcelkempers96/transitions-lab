"""Figure 35: Chinese carmakers' market shares, and the plants that follow the sales.

Shares: PwC Autofacts March 2026 (Europe), PwC ASEAN-6 snapshot (H1 2026), Gasgoo/ANFAVEA (Brazil, June 2026).
Plants: nameplate capacities and status as given in Transitions Lab, China ships the factory (2026), and its sources.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'shared'))
import pandas as pd
import matplotlib.pyplot as plt
import ritachart as rc

COB, COB_T, GREY, INK, MUTE, LINE, CORAL = '#1F3A60', '#9FB0C8', '#D9D6CE', '#111110', '#6B6963', '#DCDAD4', '#C2502A'


def china_share(out):
    sh = pd.DataFrame({'market': ['Brazil', 'ASEAN-6', 'Europe'],
                       'period': ['June 2026, Chinese brands', 'first half 2026, Chinese makers', 'March 2026, Chinese brands'],
                       'share_pct': [23.3, 15.7, 4.0]})
    pl = pd.DataFrame({'plant': ['Camaçari, Brazil (BYD)', 'Szeged, Hungary (BYD)', 'Barcelona, Spain (Ebro-Chery)', 'Rayong, Thailand (BYD)'],
                       'now_k': [150, 200, 200, 150], 'later_k': [300, 200, 200, 150],
                       'status': ['former Ford site; running since July 2025',
                                  'trial production since January 2026',
                                  'former Nissan plant, converted',
                                  'running at about 30% of capacity'],
                       'used_k': [None, None, None, 45]})
    fig = plt.figure(figsize=(rc.W, 4.6))
    # panel A: shares
    fig.text(0.02, 0.965, 'A  SHARE OF PASSENGER-CAR SALES TAKEN BY CHINESE CARMAKERS, %', fontsize=7, family=rc.MONO, fontweight='bold')
    ax = fig.add_axes([0.20, 0.62, 0.72, 0.30])
    ys = [2, 1, 0]
    for y, (_, r) in zip(ys, sh.iterrows()):
        ax.barh(y, 100, 0.56, color='#F1EFEA')
        ax.barh(y, r.share_pct, 0.56, color=COB)
        ax.text(r.share_pct + 1.2, y + 0.02, f'{r.share_pct:g}%', va='center', fontsize=10, fontweight='bold', color=COB)
        ax.text(r.share_pct + 1.2 + (11.5 if r.share_pct >= 10 else 7), y + 0.02, r.period, va='center', fontsize=6.8, color=MUTE)
    ax.set_yticks(ys); ax.set_yticklabels(sh.market, fontsize=9, fontweight='bold')
    ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(['0', '25', '50', '75', '100%'], fontsize=6.8)
    ax.spines['left'].set_visible(False)
    # panel B: plants
    fig.text(0.02, 0.50, 'B  THE PLANTS THAT FOLLOW THE SALES: NAMEPLATE CAPACITY, THOUSAND CARS A YEAR', fontsize=7, family=rc.MONO, fontweight='bold')
    bx = fig.add_axes([0.40, 0.10, 0.50, 0.34])
    ys = [3, 2, 1, 0]
    for y, (_, r) in zip(ys, pl.iterrows()):
        if r.later_k > r.now_k:
            bx.barh(y, r.later_k, 0.56, color='white', edgecolor=COB, hatch='////', linewidth=0.8)
        bx.barh(y, r.now_k, 0.56, color=COB_T)
        if pd.notna(r.used_k):
            bx.barh(y, r.used_k, 0.56, color=COB)
        lab = f'{r.now_k:.0f}' + (f' → {r.later_k:.0f}' if r.later_k > r.now_k else '')
        bx.text(max(r.now_k, r.later_k) + 6, y, lab, va='center', fontsize=8, fontweight='bold', color=INK)
    bx.set_yticks([])
    import matplotlib.transforms as mt
    tr = mt.blended_transform_factory(bx.transAxes, bx.transData)
    bx.set_xlim(0, 360); bx.set_xticks([0, 100, 200, 300]); bx.tick_params(axis='x', labelsize=6.8)
    bx.spines['left'].set_visible(False)
    for y, (_, r) in zip(ys, pl.iterrows()):
        bx.text(-0.02, y + 0.13, r.plant, ha='right', va='center', fontsize=7.8, fontweight='bold', transform=tr)
        bx.text(-0.02, y - 0.2, r.status, ha='right', va='center', fontsize=6.3, color=MUTE, transform=tr)
    # legend for panel B
    from matplotlib.patches import Rectangle
    L = [(COB_T, None, 'nameplate capacity'), ('white', '////', 'planned expansion'), (COB, None, 'actually used (Rayong)')]
    x = 0.40
    for c, h, t in L:
        fig.patches.append(Rectangle((x, 0.025), 0.016, 0.022, transform=fig.transFigure, facecolor=c, hatch=h, edgecolor=COB, lw=0.6))
        fig.text(x + 0.022, 0.036, t.upper(), fontsize=6.2, family=rc.MONO, va='center')
        x += 0.19
    data = pd.concat([sh.assign(panel='A'), pl.assign(panel='B')], ignore_index=True)
    rc.save(fig, data, out)


if __name__ == '__main__':
    china_share(os.path.join(HERE, 'figs', 'fig-chinese-share'))
