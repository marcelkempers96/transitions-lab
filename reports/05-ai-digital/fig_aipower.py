"""AI strength: who builds the strongest open models, and where the compute sits.
Open-weights scores: Artificial Analysis Intelligence Index v5.0.2 as reported 18 Dec 2026 (Mistral 5 Flash and Nano are
previews, scored on release day; Nano's 35.7 is from Mistral's model card citing the Index). Parameter counts from developers'
model cards. Compute: Epoch AI, AI Chip Imports explorer (Oct 2026), H100-equivalents delivered 2022 to June 2026."""
import os, sys
import numpy as np, pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'shared'))
import ritachart as rc

CN, US, EU, OTH = '#B4552F', '#111110', '#3E5BA9', '#B9B6AE'
ORIGIN = {'China': CN, 'United States': US, 'Europe': EU}

MODELS = pd.DataFrame([
    ('Kimi K3.1 Pro', 'Moonshot AI', 'China', 2800, 104, 47.0),
    ('DeepSeek V4.1 Flash', 'DeepSeek', 'China', 552, 16, 41.0),
    ('Mistral 5 Flash', 'Mistral AI', 'Europe', 422, 24, 40.0),
    ('Ergo', 'Amazon', 'United States', 1100, 55, 38.0),
    ('Mistral 5 Nano', 'Mistral AI', 'Europe', 95, 7, 35.7),
    ('Hy4', 'Tencent', 'China', 770, 49, 35.0),
], columns=['model', 'developer', 'origin', 'params_bn', 'active_bn', 'score'])


def open_models(out):
    fig, ax = plt.subplots(figsize=(rc.W, 3.5))
    fig.subplots_adjust(left=0.09, right=0.97, top=0.86, bottom=0.15)
    for r in MODELS.itertuples():
        c = ORIGIN[r.origin]
        ax.scatter(r.params_bn, r.score, s=30 + r.active_bn * 4.2, color=c, alpha=0.9, zorder=3, edgecolor='white', lw=0.8)
        dx, ha = (1.18, 'left') if r.model not in ('Kimi K3.1 Pro', 'Mistral 5 Flash') else (0.84, 'right')
        ax.annotate(f'{r.model}\n{r.developer} · {r.score:g}', (r.params_bn * dx, r.score), va='center', ha=ha,
                    fontsize=7.2, color=c, linespacing=1.05)
    ax.set_xscale('log'); ax.set_xlim(55, 5000); ax.set_ylim(32, 50)
    ax.set_xticks([100, 300, 1000, 3000]); ax.set_xticklabels(['100bn', '300bn', '1tn', '3tn'])
    ax.set_xlabel('total parameters (log scale)', fontsize=7.5, color=rc.MUTE)
    ax.set_ylabel('Intelligence Index score', fontsize=7.5, color=rc.MUTE)
    ax.grid(axis='y', color=rc.LINE, lw=0.5); ax.set_axisbelow(True)
    ax.annotate('', xy=(95, 49), xytext=(1500, 49), arrowprops=dict(arrowstyle='->', color=rc.MUTE, lw=0.6))
    ax.text(380, 49.4, 'smaller and stronger is up and to the left', fontsize=6.6, color=rc.MUTE, ha='center', family=rc.MONO)
    h = [plt.Line2D([0], [0], marker='o', ls='', ms=6, color=c) for c in ORIGIN.values()]
    leg = fig.legend(h, [k.upper() for k in ORIGIN], loc='upper left', bbox_to_anchor=(0.0, 1.0), ncol=3,
                     prop={'family': rc.MONO, 'size': 6.6}, handletextpad=0.3, columnspacing=1.4, borderaxespad=0)
    fig.text(0.62, 0.975, 'DOT AREA: ACTIVE PARAMETERS PER TOKEN', family=rc.MONO, size=6.6, color='#45433F', va='top')
    rc.save(fig, MODELS, out)


COMPUTE = pd.DataFrame({'who': ['United States', 'China', 'European Union', 'Rest of world'], 'share': [72, 10, 5, 13]})
NEW = pd.DataFrame({'period': ['2022–24\n(each year)', '2025', 'Jan–Jun\n2026'], 'us_share': [60, 72, 78]})


def compute(out):
    fig, (a, b) = plt.subplots(1, 2, figsize=(rc.W, 2.6), gridspec_kw=dict(width_ratios=[1.35, 1]))
    fig.subplots_adjust(left=0.17, right=0.98, top=0.80, bottom=0.17, wspace=0.28)
    cols = [US, CN, EU, OTH]
    y = np.arange(len(COMPUTE))[::-1]
    a.barh(y, COMPUTE.share, color=cols, height=0.62)
    for yi, r in zip(y, COMPUTE.itertuples()):
        a.text(-2, yi, r.who, ha='right', va='center', fontsize=7.6, color=rc.INK)
        a.text(r.share + 1.5, yi, f'{r.share}%', va='center', fontsize=8, weight='bold' if r.share > 50 else 'normal')
    a.set_xlim(0, 88); a.set_ylim(-0.6, 3.6); a.axis('off')
    a.set_title('SHARE OF AI COMPUTE DELIVERED, 2022 TO JUNE 2026', family=rc.MONO, size=6.8, loc='left', color='#45433F')
    x = np.arange(len(NEW))
    b.bar(x, NEW.us_share, color=[rc.tint(US, 0.55), rc.tint(US, 0.3), US], width=0.62)
    for i, v in enumerate(NEW.us_share):
        b.text(i, v + 2, f'{"about " if i == 0 else ""}{v}%', ha='center', fontsize=7.6, weight='bold' if i == 2 else 'normal')
    b.set_xticks(x); b.set_xticklabels(NEW.period, fontsize=7)
    b.set_ylim(0, 100); b.set_yticks([]); b.spines['left'].set_visible(False)
    b.set_title('US SHARE OF NEW COMPUTE', family=rc.MONO, size=6.8, loc='left', color='#45433F')
    rc.save(fig, pd.concat([COMPUTE, NEW]), out)


if __name__ == '__main__':
    F = lambda n: os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs', n)
    open_models(F('fig-open-models')); compute(F('fig-ai-compute'))
