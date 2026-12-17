"""Transitions Lab 2026 Report chart style — RITA-grade matplotlib.

- IBM Plex Sans body, Plex Mono kicker, Plex Sans Bold headline.
- Paper #FAF8F2 background, ink #111110 text, programme-accent fills.
- Horizontal bars with direct value labels, median dashed line.
- Note + Source lines embedded in the PNG at bottom.
- Choropleth maps with a mono-tone ramp per programme.
"""
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

# ── Fonts ─────────────────────────────────────────────────────────────
PLEX_DIR = "/usr/share/fonts/truetype/ibm-plex"
for p in [
    f"{PLEX_DIR}/IBMPlexSans-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Bold.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Italic.ttf",
    f"{PLEX_DIR}/IBMPlexMono-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexMono-Bold.ttf",
]:
    try:
        font_manager.fontManager.addfont(p)
    except Exception:
        pass

mpl.rcParams.update({
    "font.family": "IBM Plex Sans",
    "font.size": 10,
    "axes.labelcolor": "#111110",
    "axes.edgecolor": "#D8D3C3",
    "axes.titlecolor": "#111110",
    "xtick.color": "#6E6A60",
    "ytick.color": "#6E6A60",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.grid": False,
    "savefig.facecolor": "#FAF8F2",
    "figure.facecolor": "#FAF8F2",
    "axes.facecolor": "#FAF8F2",
    "axes.axisbelow": True,
})

INK = "#111110"
PAPER = "#FAF8F2"
MUTE = "#6E6A60"
RULE = "#D8D3C3"
SAND = "#F1EADA"

# Programme accent palette (matches tlab-paper.sty)
PRG = {
    "industry": "#1F3A60",
    "emobility": "#B4552F",
    "energy": "#1D473A",
    "agriculture": "#C99531",
    "ai": "#4A1F58",
    "finance": "#255E6B",
}

# African regional palette for cross-programme comparisons
REGION = {
    "East Africa": "#1D473A",
    "Southern Africa": "#4A1F58",
    "West Africa": "#B4552F",
    "North Africa": "#1F3A60",
    "Central Africa": "#255E6B",
}


def _footer(fig, note, source):
    """Embed Note + Source at the bottom of the figure in mono."""
    fig.text(0.04, 0.045, "NOTE", fontfamily="IBM Plex Mono",
             fontsize=7, color=MUTE, fontweight="bold")
    fig.text(0.10, 0.045, note, fontsize=8, color=INK)
    fig.text(0.04, 0.022, "SOURCE", fontfamily="IBM Plex Mono",
             fontsize=7, color=MUTE, fontweight="bold")
    fig.text(0.10, 0.022, source, fontsize=8, color=INK)


def hbar(names, values, accent, note, source, outfile,
         figsize=(8, 5.4), unit="", median=True, highlight=None):
    """Horizontal bar with direct labels, optional median, highlight set.

    `highlight` is a set/list of names drawn in accent colour; others pale.
    If None, every bar is accent.
    """
    import numpy as np
    order = sorted(range(len(names)), key=lambda i: values[i])
    names_s = [names[i] for i in order]
    values_s = [values[i] for i in order]
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.22, right=0.95, top=0.82, bottom=0.18)
    colors = []
    for n in names_s:
        if highlight is None or n in highlight:
            colors.append(accent)
        else:
            colors.append(f"{accent}55")  # alpha hint; mpl parses with hex
    bars = ax.barh(names_s, values_s, color=colors, edgecolor=PAPER,
                   linewidth=0.6, height=0.68)
    ax.set_xlim(0, max(values_s) * 1.18)
    for bar, v in zip(bars, values_s):
        ax.text(bar.get_width() + max(values_s) * 0.012,
                bar.get_y() + bar.get_height() / 2,
                f"{v:,.1f}{unit}" if isinstance(v, float) else f"{v:,}{unit}",
                va="center", ha="left", fontsize=9, color=INK)
    if median and len(values_s) > 2:
        med = np.median(values_s)
        ax.axvline(med, color=MUTE, linestyle=(0, (4, 3)), linewidth=0.9)
        ax.text(med, len(values_s) - 0.2, f"  MEDIAN  {med:,.1f}{unit}",
                fontfamily="IBM Plex Mono", fontsize=7, color=MUTE,
                va="bottom", ha="left")
    ax.set_xlabel("")
    ax.tick_params(axis="both", length=0, labelsize=9)
    ax.set_xticklabels([])
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220, bbox_inches=None)
    plt.close(fig)


def stackedbar(categories, segments, colors, labels, note, source, outfile,
               figsize=(8, 5.0), unit="", horizontal=True):
    """Stacked bar — segments is a list-of-lists aligned with labels."""
    import numpy as np
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.22, right=0.95, top=0.80, bottom=0.22)
    cum = np.zeros(len(categories))
    for seg, color, label in zip(segments, colors, labels):
        if horizontal:
            ax.barh(categories, seg, left=cum, color=color, edgecolor=PAPER,
                    linewidth=0.6, height=0.68, label=label)
            cum = cum + np.array(seg)
        else:
            ax.bar(categories, seg, bottom=cum, color=color, edgecolor=PAPER,
                   linewidth=0.6, width=0.68, label=label)
            cum = cum + np.array(seg)
    if horizontal:
        ax.set_xticklabels([])
    ax.tick_params(axis="both", length=0, labelsize=9)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.12),
              ncol=min(len(labels), 5), frameon=False, fontsize=8)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def lineplot(xs, series, colors, labels, note, source, outfile,
             figsize=(8, 5.0), unit="", annotate_last=True):
    """Line chart, each series same x. series = list of [y...] aligned to xs."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.08, right=0.93, top=0.82, bottom=0.18)
    for ys, c, lbl in zip(series, colors, labels):
        ax.plot(xs, ys, color=c, linewidth=2.2, label=lbl)
        ax.scatter(xs[-1:], ys[-1:], color=c, s=28, zorder=5)
        if annotate_last:
            ax.text(xs[-1], ys[-1], f"  {lbl}", color=c,
                    fontsize=9, va="center", ha="left")
    ax.tick_params(axis="both", length=0, labelsize=9)
    ax.spines["bottom"].set_color(RULE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xticks(xs)
    ax.margins(x=0.02)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def scatterplot(x, y, labels, colors, note, source, outfile,
                xlabel="", ylabel="", figsize=(8, 5.4), figtitle=""):
    """Scatter with labelled points."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.10, right=0.95, top=0.82, bottom=0.18)
    for xi, yi, lbl, c in zip(x, y, labels, colors):
        ax.scatter(xi, yi, color=c, s=64, edgecolor=PAPER, linewidth=0.8, zorder=5)
        ax.text(xi, yi, f"  {lbl}", va="center", ha="left",
                fontsize=8, color=INK)
    ax.set_xlabel(xlabel, color=MUTE, fontsize=9)
    ax.set_ylabel(ylabel, color=MUTE, fontsize=9)
    ax.tick_params(axis="both", length=0, labelsize=9)
    ax.spines["bottom"].set_color(RULE)
    ax.spines["left"].set_color(RULE)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def choropleth(countries_values, accent, note, source, outfile,
               figsize=(8, 5.0), bounds=None, cont="Africa"):
    """Africa/World choropleth from Natural Earth. countries_values: dict{iso_a3: v}."""
    import geopandas as gpd
    from matplotlib.colors import LinearSegmentedColormap
    gdf = gpd.read_file("/home/user/transitions-lab/assets/geodata/ne_50m_countries.geojson")
    if cont == "Africa":
        region = gdf[gdf["CONTINENT"] == "Africa"].copy()
    elif cont == "Europe":
        region = gdf[gdf["CONTINENT"] == "Europe"].copy()
    else:
        region = gdf.copy()
    region["val"] = region["ADM0_A3"].map(countries_values).fillna(0.0)
    cmap = LinearSegmentedColormap.from_list("accent", ["#F1EADA", accent], N=256)
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.14)
    region.plot(column="val", cmap=cmap, ax=ax, linewidth=0.4,
                edgecolor=PAPER,
                missing_kwds={"color": "#F1EADA"})
    ax.set_axis_off()
    if bounds:
        ax.set_xlim(*bounds[0]); ax.set_ylim(*bounds[1])
    sm = plt.cm.ScalarMappable(cmap=cmap)
    sm.set_clim(vmin=0, vmax=max(countries_values.values()) if countries_values else 1)
    cbar = fig.colorbar(sm, ax=ax, orientation="horizontal",
                        fraction=0.028, pad=0.02, shrink=0.5, aspect=24)
    cbar.outline.set_visible(False)
    cbar.ax.tick_params(length=0, labelsize=7, colors=MUTE)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def bubblemap(countries_values, accent, note, source, outfile,
              figsize=(8, 5.2), bounds=((-20, 55), (-37, 38)), cont="Africa",
              scale=0.25, label_top=6):
    """Proportional-symbol map: Africa background + one bubble per country at
    its centroid, radius scaled from value. Used for connectivity / volume maps.
    """
    import geopandas as gpd
    import numpy as np
    gdf = gpd.read_file("/home/user/transitions-lab/assets/geodata/ne_50m_countries.geojson")
    if cont == "Africa":
        region = gdf[gdf["CONTINENT"] == "Africa"].copy()
    else:
        region = gdf[gdf["CONTINENT"] == cont].copy()
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.14)
    region.plot(ax=ax, color="#F1EADA", edgecolor=PAPER, linewidth=0.5)
    ax.set_axis_off()
    if bounds:
        ax.set_xlim(*bounds[0]); ax.set_ylim(*bounds[1])
    # Compute centroids
    region["centroid"] = region.geometry.representative_point()
    rows = []
    for _, r in region.iterrows():
        iso = r["ADM0_A3"]
        if iso in countries_values:
            rows.append((r["centroid"].x, r["centroid"].y, countries_values[iso], r["ADMIN"]))
    if rows:
        xs, ys, vs, names = zip(*rows)
        vmax = max(vs)
        sizes = [max(16, 1600 * (v / vmax) ** 0.6) for v in vs]
        ax.scatter(xs, ys, s=sizes, c=accent, alpha=0.75,
                   edgecolor=PAPER, linewidth=0.8, zorder=5)
        # Label the top-N by value
        top = sorted(range(len(vs)), key=lambda i: -vs[i])[:label_top]
        for i in top:
            ax.text(xs[i], ys[i], f"  {names[i]}  {vs[i]:,}",
                    va="center", ha="left", fontsize=7.5,
                    color=INK, zorder=6)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def line_with_avg(xs, series, colors, labels, note, source, outfile,
                  avg_label="AVERAGE", figsize=(8, 5.0),
                  annotate_last=True, y_fmt=None):
    """Line chart with an average line drawn across each series separately —
    dashed muted horizontal line per series at its mean, labeled on the right.
    """
    import numpy as np
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.08, right=0.92, top=0.82, bottom=0.18)
    for ys, c, lbl in zip(series, colors, labels):
        ax.plot(xs, ys, color=c, linewidth=2.2, label=lbl)
        ax.scatter(xs[-1:], ys[-1:], color=c, s=28, zorder=5)
        if annotate_last:
            ax.text(xs[-1], ys[-1], f"  {lbl}", color=c,
                    fontsize=9, va="center", ha="left")
        avg = float(np.mean(ys))
        ax.axhline(avg, color=c, linestyle=(0, (4, 3)), linewidth=0.7, alpha=0.55)
        ax.text(xs[0], avg, f"  {avg_label} {avg:.1f}",
                fontfamily="IBM Plex Mono", fontsize=7, color=c,
                va="bottom", ha="left", alpha=0.85)
    ax.tick_params(axis="both", length=0, labelsize=9)
    ax.spines["bottom"].set_color(RULE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.set_xticks(xs)
    ax.margins(x=0.02)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def smallmultiples_line(subs_xs, subs_ys, titles, accent, note, source, outfile,
                        ncols=3, figsize=(8.5, 5.0)):
    """Small-multiples grid: one tiny line chart per country/segment."""
    import numpy as np
    n = len(titles)
    nrows = (n + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize,
                             sharex=True, sharey=False)
    fig.subplots_adjust(left=0.06, right=0.97, top=0.88, bottom=0.17,
                        hspace=0.70, wspace=0.35)
    axes = axes.flatten() if n > 1 else [axes]
    for i, (xs, ys, t) in enumerate(zip(subs_xs, subs_ys, titles)):
        ax = axes[i]
        ax.plot(xs, ys, color=accent, linewidth=1.6)
        ax.scatter([xs[-1]], [ys[-1]], color=accent, s=14, zorder=5)
        ax.set_title(t, fontsize=9, loc="left", color=INK, pad=4)
        ax.tick_params(axis="both", length=0, labelsize=7, colors=MUTE)
        ax.spines["bottom"].set_color(RULE)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.set_xticks([xs[0], xs[-1]])
        ax.text(xs[-1], ys[-1], f" {ys[-1]:,.1f}", color=accent,
                fontsize=7.5, va="center", ha="left")
    for j in range(n, nrows * ncols):
        axes[j].set_visible(False)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def groupedbar(labels, group_a, group_b, label_a, label_b,
               accent, accent_b, note, source, outfile,
               figsize=(8, 5.2), unit=""):
    """Side-by-side grouped bars (horizontal)."""
    import numpy as np
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.22, right=0.95, top=0.80, bottom=0.18)
    y = np.arange(len(labels))
    h = 0.36
    ax.barh(y + h / 2, group_a, h, color=accent, edgecolor=PAPER, label=label_a)
    ax.barh(y - h / 2, group_b, h, color=accent_b, edgecolor=PAPER, label=label_b)
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=9)
    ax.tick_params(axis="x", length=0, labelsize=8, colors=MUTE)
    ax.spines["bottom"].set_color(RULE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    for yy, v in zip(y + h / 2, group_a):
        ax.text(v, yy, f" {v:,}{unit}", va="center", ha="left",
                fontsize=8, color=accent)
    for yy, v in zip(y - h / 2, group_b):
        ax.text(v, yy, f" {v:,}{unit}", va="center", ha="left",
                fontsize=8, color=accent_b)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.10),
              ncol=2, frameon=False, fontsize=9)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def dumbbell(labels, start, end, accent_start, accent_end,
             note, source, outfile, figsize=(8, 5.2), unit="", label_fmt=None):
    """Dumbbell / change chart: two points per row with connector line."""
    import numpy as np
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.22, right=0.95, top=0.82, bottom=0.18)
    y = np.arange(len(labels))
    for i in range(len(labels)):
        ax.plot([start[i], end[i]], [y[i], y[i]], color="#A0A0A0",
                linewidth=1.5, zorder=3)
    ax.scatter(start, y, s=70, color=accent_start, edgecolor=PAPER,
               linewidth=0.8, zorder=5, label="start")
    ax.scatter(end, y, s=70, color=accent_end, edgecolor=PAPER,
               linewidth=0.8, zorder=5, label="end")
    ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=9)
    ax.tick_params(axis="x", length=0, labelsize=8, colors=MUTE)
    ax.spines["bottom"].set_color(RULE)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    for i in range(len(labels)):
        v = end[i]
        ax.text(v, y[i], f" {v:,}{unit}", va="center", ha="left",
                fontsize=8, color=accent_end)
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)


def flowdiagram(stages, flows, accent, note, source, outfile,
                figsize=(9, 3.6), title=""):
    """System-process diagram: horizontal boxes with labelled arrows between.
    `stages` = ["Stage 1", "Stage 2", ...]
    `flows` = ["metric a", "metric b", ...] (one per gap)
    """
    import numpy as np
    n = len(stages)
    fig, ax = plt.subplots(figsize=figsize)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.14)
    ax.set_axis_off()
    ax.set_xlim(0, 10); ax.set_ylim(0, 4)
    w = 9.2 / n
    for i, s in enumerate(stages):
        x0 = 0.4 + i * w
        rect = plt.Rectangle((x0, 1.4), w * 0.78, 1.4,
                             facecolor=accent, edgecolor=PAPER, linewidth=1.2)
        ax.add_patch(rect)
        # Word-wrap for long stage labels
        label = s if len(s) < 22 else s.replace(" & ", " &\n")
        ax.text(x0 + w * 0.39, 2.1, label, color="#FFFFFF",
                fontsize=9, fontweight="bold",
                ha="center", va="center")
        # arrow + flow metric
        if i < n - 1:
            x1 = x0 + w * 0.78
            x2 = x0 + w
            ax.annotate("", xy=(x2 + 0.05, 2.1), xytext=(x1 + 0.05, 2.1),
                        arrowprops=dict(arrowstyle="->", color=INK,
                                        lw=1.1, shrinkA=2, shrinkB=2))
            if i < len(flows):
                ax.text((x1 + x2) / 2 + 0.05, 2.5, flows[i],
                        fontfamily="IBM Plex Mono", fontsize=7,
                        color=INK, ha="center", va="bottom")
    if title:
        ax.text(5, 3.7, title, fontsize=11, color=INK,
                ha="center", va="top", fontweight="bold")
    _footer(fig, note, source)
    fig.savefig(outfile, dpi=220)
    plt.close(fig)

