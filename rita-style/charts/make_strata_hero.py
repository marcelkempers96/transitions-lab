"""Strata landing-page hero mockup — matches transitionslab.org/strata.

Composition top-to-bottom:
- Orthographic globe (centred over Europe) with countries outlined in forest
  green, grid lines, and 8 coral mine-waste markers at real Iberian/French/
  Scandinavian/North African coordinates
- "DRAG THE GLOBE TO ROTATE" caption in mono small caps
- Strata logo mockup (three stacked bars + wordmark) and "BY TRANSITIONS LAB"
- Tagline body copy
- Black "Launch Strata" CTA, outlined "Companion paper" CTA
- "GET THE FLAGSHIP UPDATE WHEN IT LANDS." + email + SIGN UP
- Footnote strip
"""
import os, sys
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
import geopandas as gpd
from shapely.geometry import Point
from pyproj import Transformer

sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import PAPER, INK, MUTE, RULE, PRG  # noqa

PLEX_DIR = "/usr/share/fonts/truetype/ibm-plex"
for p in [
    f"{PLEX_DIR}/IBMPlexSans-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Bold.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Italic.ttf",
    f"{PLEX_DIR}/IBMPlexSerif-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexSerif-Bold.ttf",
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
    "savefig.facecolor": PAPER,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
})

# Strata brand
STRATA_INK = "#111110"
STRATA_PAPER = "#FAF8F2"
STRATA_SAND = "#EEE9DA"
STRATA_RULE = "#D8D3C3"
STRATA_MUTE = "#6E6A60"
STRATA_FOREST = "#1D473A"     # dark-green country outlines
STRATA_GLOBE = "#B8B2A4"      # muted globe fill
STRATA_MARKER = "#A6522B"     # coral/rust mine marker
STRATA_BLACK = "#111110"      # CTA button

# Site markers (real-ish mine-waste coordinates across EMEA)
SITES = [
    ("Iberian Pyrite Belt (PT-SDO)",  37.67, -7.50),
    ("Rio Tinto (ES)",                 37.69, -6.56),
    ("Avoca (IE)",                     52.84, -6.22),
    ("Wheal Jane (UK-CW)",             50.22, -5.17),
    ("Idrija (SI)",                    45.99, 14.03),
    ("Falun (SE)",                     60.60, 15.63),
    ("Aitik (SE)",                     67.07, 20.95),
    ("Ergani (TR)",                    38.27, 39.75),
    ("Khouribga (MA)",                 32.88, -6.90),
    ("Jachymov (CZ)",                  50.37, 12.92),
]


def draw_globe(ax, lon0=10, lat0=40):
    """Orthographic globe, European view, with countries + graticule + sites."""
    # Set up projection
    proj = Transformer.from_crs(
        "EPSG:4326",
        f"+proj=ortho +lat_0={lat0} +lon_0={lon0} +ellps=WGS84",
        always_xy=True,
    )

    # Globe disk background
    R = 6_371_000.0
    theta = np.linspace(0, 2 * np.pi, 360)
    ax.fill(R * np.cos(theta), R * np.sin(theta),
            color=STRATA_GLOBE, zorder=1)
    ax.plot(R * np.cos(theta), R * np.sin(theta),
            color=STRATA_FOREST, linewidth=0.6, zorder=6)

    # Countries from Natural Earth
    gdf = gpd.read_file("/home/user/transitions-lab/assets/geodata/ne_50m_countries.geojson")
    gdf = gdf[gdf["CONTINENT"].isin(
        ["Europe", "Africa", "Asia", "North America", "South America", "Oceania"])]

    # Reproject to orthographic. Shapely needs a transform that handles
    # geometries; reproject per-row.
    gdf_ortho = gdf.to_crs(f"+proj=ortho +lat_0={lat0} +lon_0={lon0} +ellps=WGS84")
    # Clip to disk: keep polygons whose centroid lies within R; also clip
    # polygons that cross the visible-hemisphere edge
    import shapely
    disk = shapely.geometry.Point(0, 0).buffer(R - 1000)
    gdf_ortho["geometry"] = gdf_ortho["geometry"].intersection(disk)
    gdf_ortho = gdf_ortho[~gdf_ortho.geometry.is_empty]

    gdf_ortho.boundary.plot(ax=ax, color=STRATA_FOREST, linewidth=0.7, zorder=4)

    # Graticule: parallels and meridians
    for lat in range(-80, 81, 20):
        lons = np.linspace(-180, 180, 361)
        lats = np.full_like(lons, lat)
        xs, ys = proj.transform(lons, lats)
        xs = np.array(xs); ys = np.array(ys)
        mask = np.isfinite(xs) & np.isfinite(ys)
        if mask.any():
            ax.plot(xs[mask], ys[mask], color=STRATA_FOREST, linewidth=0.3,
                    alpha=0.55, zorder=3)
    for lon in range(-180, 181, 20):
        lats_ = np.linspace(-85, 85, 171)
        lons_ = np.full_like(lats_, lon)
        xs, ys = proj.transform(lons_, lats_)
        xs = np.array(xs); ys = np.array(ys)
        mask = np.isfinite(xs) & np.isfinite(ys)
        if mask.any():
            ax.plot(xs[mask], ys[mask], color=STRATA_FOREST, linewidth=0.3,
                    alpha=0.55, zorder=3)

    # Site markers
    for name, lat, lon in SITES:
        x, y = proj.transform(lon, lat)
        if not np.isfinite(x):
            continue
        # Halo
        ax.plot(x, y, marker="o", markersize=16,
                color="white", markeredgecolor=STRATA_MARKER,
                markeredgewidth=1.2, zorder=10)
        ax.plot(x, y, marker="o", markersize=10, color=STRATA_MARKER,
                markeredgecolor="white", markeredgewidth=1.0, zorder=11)

    # Axes
    ax.set_xlim(-R * 1.05, R * 1.05)
    ax.set_ylim(-R * 1.05, R * 1.05)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_visible(False)
    ax.set_facecolor(STRATA_PAPER)


def draw_body(ax):
    """Everything below the globe."""
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_visible(False)
    ax.set_facecolor(STRATA_PAPER)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)

    # "DRAG THE GLOBE TO ROTATE"
    ax.text(0.50, 0.96, "DRAG THE GLOBE TO ROTATE",
            fontfamily="IBM Plex Mono", fontsize=11, color=STRATA_INK,
            ha="center", va="top", fontweight="bold")

    # Strata logo: three stacked horizontal bars (forest-green) + wordmark
    bar_x = 0.065
    bar_y_top = 0.880
    bar_w = 0.055
    bar_h = 0.014
    gap = 0.008
    for i in range(3):
        ax.add_patch(Rectangle((bar_x, bar_y_top - i * (bar_h + gap)),
                               bar_w, bar_h,
                               facecolor=STRATA_INK, edgecolor="none"))
    # Underline flourish beneath bars in forest green
    ax.add_patch(Rectangle((bar_x, bar_y_top - 3 * (bar_h + gap) - 0.004),
                           bar_w, 0.007,
                           facecolor=STRATA_FOREST, edgecolor="none"))

    # Wordmark "Strata" (bold serif-ish; use Plex Serif Bold if present else Sans Bold)
    ax.text(bar_x + bar_w + 0.025, bar_y_top - 0.015, "Strata",
            fontfamily="IBM Plex Serif", fontsize=46, color=STRATA_INK,
            fontweight="bold", va="top")
    # "BY TRANSITIONS LAB" below wordmark
    ax.text(bar_x + bar_w + 0.025, bar_y_top - 0.095,
            "BY TRANSITIONS LAB",
            fontfamily="IBM Plex Mono", fontsize=9.5,
            color=STRATA_MUTE, va="top", fontweight="bold")

    # Tagline body copy (serif for tagline weight)
    tagline_y = 0.700
    ax.text(0.065, tagline_y,
            "A satellite lifecycle card for every closed mine",
            fontfamily="IBM Plex Serif", fontsize=22, color=STRATA_INK,
            va="top")
    ax.text(0.065, tagline_y - 0.055,
            "waste site, built on open Copernicus data.",
            fontfamily="IBM Plex Serif", fontsize=22, color=STRATA_INK,
            va="top")
    ax.text(0.065, tagline_y - 0.110,
            "One method, every site, in every browser.",
            fontfamily="IBM Plex Serif", fontsize=22, color=STRATA_INK,
            va="top")

    # Launch Strata — black filled CTA
    cta_x, cta_w = 0.065, 0.870
    cta_y, cta_h = 0.430, 0.080
    ax.add_patch(FancyBboxPatch((cta_x, cta_y), cta_w, cta_h,
                                boxstyle="round,pad=0.002,rounding_size=0.015",
                                facecolor=STRATA_BLACK, edgecolor="none"))
    ax.text(cta_x + 0.030, cta_y + cta_h / 2, "Launch Strata",
            fontfamily="IBM Plex Sans", fontsize=22, color="white",
            fontweight="bold", va="center")
    ax.text(cta_x + 0.265, cta_y + cta_h / 2, "\u2192",
            fontsize=22, color="white", va="center")

    # Companion paper — outlined CTA (sand fill, bordered)
    cp_y = cta_y - cta_h - 0.025
    ax.add_patch(FancyBboxPatch((cta_x, cp_y), cta_w, cta_h,
                                boxstyle="round,pad=0.002,rounding_size=0.015",
                                facecolor=STRATA_SAND,
                                edgecolor=STRATA_RULE, linewidth=0.8))
    ax.text(cta_x + 0.030, cp_y + cta_h / 2, "Companion paper",
            fontfamily="IBM Plex Sans", fontsize=22, color=STRATA_INK,
            fontweight="bold", va="center")

    # Separator
    sep_y = cp_y - 0.040
    ax.plot([cta_x, cta_x + cta_w], [sep_y, sep_y],
            color=STRATA_RULE, linewidth=0.6)

    # "GET THE FLAGSHIP UPDATE WHEN IT LANDS."
    ax.text(cta_x, sep_y - 0.030, "GET THE FLAGSHIP UPDATE WHEN IT LANDS.",
            fontfamily="IBM Plex Mono", fontsize=10, color=STRATA_INK,
            fontweight="bold", va="top")

    # Email input + SIGN UP button
    inp_y = sep_y - 0.130
    inp_h = 0.070
    inp_w = 0.600
    ax.add_patch(FancyBboxPatch((cta_x, inp_y), inp_w, inp_h,
                                boxstyle="round,pad=0.002,rounding_size=0.008",
                                facecolor=STRATA_SAND,
                                edgecolor=STRATA_RULE, linewidth=0.8))
    ax.text(cta_x + 0.020, inp_y + inp_h / 2, "you@organisation.eu",
            fontfamily="IBM Plex Sans", fontsize=18, color=STRATA_MUTE,
            va="center")
    btn_x = cta_x + inp_w + 0.010
    btn_w = cta_w - inp_w - 0.010
    ax.add_patch(FancyBboxPatch((btn_x, inp_y), btn_w, inp_h,
                                boxstyle="round,pad=0.002,rounding_size=0.008",
                                facecolor=STRATA_BLACK, edgecolor="none"))
    ax.text(btn_x + btn_w / 2, inp_y + inp_h / 2, "SIGN UP",
            fontfamily="IBM Plex Mono", fontsize=14, color="white",
            fontweight="bold", ha="center", va="center")

    # Footnote strip at very bottom
    ax.text(0.5, 0.02,
            "Open Copernicus (Sentinel-1 SAR + Sentinel-2 optical) \u00b7 No account needed \u00b7 Runs in any modern browser",
            fontfamily="IBM Plex Mono", fontsize=8, color=STRATA_MUTE,
            ha="center", va="bottom")


def main():
    # Full page: top 46% globe, bottom 54% body. Portrait aspect like the
    # phone screenshot the user showed.
    fig = plt.figure(figsize=(8.5, 14.0))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.05, 1.35],
                          left=0.08, right=0.92, top=0.98, bottom=0.02,
                          hspace=0.02)
    ax_top = fig.add_subplot(gs[0, 0])
    ax_bot = fig.add_subplot(gs[1, 0])

    draw_globe(ax_top)
    draw_body(ax_bot)

    out = "/home/user/transitions-lab/rita-style/tex/figs/in-fig-strata-hero.png"
    fig.savefig(out, dpi=220, facecolor=STRATA_PAPER, bbox_inches=None)
    plt.close(fig)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
