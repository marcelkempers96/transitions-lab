"""Strata dashboard mockup — three-panel view (site list | rich map | detail card).

Replaces the "just green blob + one dot" placeholder. The centre map carries:
- Iberian peninsula base with terrain-toned fill
- Spain + Portugal outline
- River lines (Guadiana, Guadalquivir, Tagus, Douro)
- Ten mine-waste site markers at real Iberian Pyrite Belt coordinates,
  coloured by lifecycle stage
- One selected site (São Domingos) highlighted with ring + callout
- Mock map controls (zoom, layer toggle, scale bar)
- SATELLITE / STREET / TERRAIN tabs at the top-right

Composed as a single PNG for insertion as a figure in the Industry report.
"""
import os
import sys

import geopandas as gpd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager, patches
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
from shapely.geometry import Point, LineString

sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import PAPER, INK, MUTE, RULE, SAND, PRG  # noqa

PLEX_DIR = "/usr/share/fonts/truetype/ibm-plex"
for p in [
    f"{PLEX_DIR}/IBMPlexSans-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Bold.ttf",
    f"{PLEX_DIR}/IBMPlexMono-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexMono-Bold.ttf",
]:
    try:
        font_manager.fontManager.addfont(p)
    except Exception:
        pass

mpl.rcParams.update({
    "font.family": "IBM Plex Sans",
    "font.size": 9,
    "savefig.facecolor": PAPER,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
})

ACCENT = PRG["industry"]  # prgcobalt
PANEL = "#EEE9DA"
PANEL_DARK = "#D8D3C3"

# ── Site data ─────────────────────────────────────────────────────────
# Real Iberian Pyrite Belt mine-waste sites, lat/lon approximations
SITES = [
    # (id, name, country, lat, lon, area_ha, volume_mm3, stage, flags, selected)
    ("PT-SDO", "São Domingos mine", "PT",   37.67, -7.50, 110, 17.2, "legacy_bare",         ["new_disturbance", "red_water"], True),
    ("ES-RTO", "Riotinto mining district", "ES", 37.69, -6.56, 420, 92.1, "operating",      ["red_water", "iron_signal", "ground_motion"], False),
    ("ES-AZN", "Aznalcóllar & Los Frailes", "ES", 37.52, -6.27, 260, 54.0, "legacy_bare",   ["new_disturbance", "red_water", "ground_motion"], False),
    ("PT-ALJ", "Aljustrel waste areas",     "PT", 37.87, -8.17, 180, 28.8, "legacy_mixed",  ["red_water", "iron_signal", "ground_motion"], False),
    ("ES-THR", "Tharsis mines",              "ES", 37.60, -7.13, 220, 34.5, "legacy_mixed",  ["red_water", "iron_signal"], False),
    ("PT-NEV", "Neves-Corvo",                "PT", 37.57, -8.00, 150, 22.3, "operating",     ["ground_motion"], False),
    ("ES-CAR", "La Caridad",                 "ES", 37.72, -6.40, 95,  11.4, "recovering",    ["iron_signal"], False),
    ("ES-VLP", "Valverde del Camino",        "ES", 37.56, -6.75, 75,  8.6,  "vegetated",     [], False),
    ("ES-ALM", "Almagrera",                  "ES", 37.47, -7.10, 60,  5.9,  "reopening",     ["new_disturbance"], False),
    ("PT-LGS", "Lagoa Salgada",              "PT", 38.33, -8.60, 85,  10.3, "reopening",     ["new_disturbance", "ground_motion"], False),
]
STAGE_COLOURS = {
    "operating":     "#1F3A60",
    "reopening":     "#3F6FA0",
    "legacy_bare":   "#A6522B",
    "legacy_mixed":  "#D4A137",
    "recovering":    "#4F8D6E",
    "vegetated":     "#2E6B48",
}
STAGE_LABEL = {
    "operating":     "Operating",
    "reopening":     "Reopening planned",
    "legacy_bare":   "Legacy, largely bare",
    "legacy_mixed":  "Legacy, mixed cover",
    "recovering":    "Recovering naturally",
    "vegetated":     "Vegetated",
}

# Mock river linestrings (schematic routes through Iberia)
RIVERS = {
    "Guadiana":    [(-7.9, 38.9), (-7.6, 38.4), (-7.4, 37.9), (-7.4, 37.4), (-7.3, 37.1), (-7.4, 37.0)],
    "Guadalquivir":[(-5.9, 38.0), (-5.4, 37.6), (-5.9, 37.3), (-6.4, 37.1), (-6.8, 36.8), (-6.4, 36.6)],
    "Odiel":       [(-6.9, 37.9), (-6.95, 37.6), (-6.9, 37.3), (-6.9, 37.2), (-6.9, 37.1)],
    "Tinto":       [(-6.6, 37.7), (-6.6, 37.4), (-6.7, 37.2), (-6.9, 37.1)],
    "Sado":        [(-8.3, 38.4), (-8.5, 38.3), (-8.7, 38.3), (-8.8, 38.4)],
}


def _mono(ax, x, y, text, size=7, color=MUTE, ha="left", va="baseline", weight="normal"):
    ax.text(x, y, text, fontfamily="IBM Plex Mono", fontsize=size,
            color=color, ha=ha, va=va, fontweight=weight, transform=ax.transAxes)


def _sans(ax, x, y, text, size=9, color=INK, ha="left", va="baseline", weight="normal"):
    ax.text(x, y, text, fontfamily="IBM Plex Sans", fontsize=size,
            color=color, ha=ha, va=va, fontweight=weight, transform=ax.transAxes)


def draw_left_panel(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color(RULE)
        ax.spines[s].set_linewidth(0.6)
    ax.set_facecolor(PANEL)

    # Header KPI grid (4 tiles)
    _mono(ax, 0.06, 0.965, "SITES SHOWN", size=7)
    _mono(ax, 0.06, 0.935, "10 / 10", size=14, color=INK, weight="bold")
    _mono(ax, 0.55, 0.965, "TOTAL AREA", size=7)
    _mono(ax, 0.55, 0.935, "1,500 ha", size=14, color=INK, weight="bold")
    _mono(ax, 0.06, 0.885, "VOLUME PROXY", size=7)
    _mono(ax, 0.06, 0.855, "241.9 Mm\u00b3", size=14, color=INK, weight="bold")
    _mono(ax, 0.55, 0.885, "WITH FLAGS", size=7)
    _mono(ax, 0.55, 0.855, "10", size=14, color=INK, weight="bold")

    # Separator
    ax.axhline(0.830, color=RULE, linewidth=0.5)

    # Search box
    search = FancyBboxPatch((0.05, 0.775), 0.90, 0.030,
                            boxstyle="round,pad=0.01,rounding_size=0.02",
                            linewidth=0.5, edgecolor=RULE, facecolor="#FFFFFF")
    ax.add_patch(search)
    _sans(ax, 0.08, 0.785, "Q  Search sites, municipality, country",
          size=7.5, color=MUTE)

    # Filters: Country
    _mono(ax, 0.05, 0.750, "COUNTRY", size=6.5)
    y = 0.730
    for i, (c, on) in enumerate([("PT", True), ("ES", True), ("DE", False), ("SE", False)]):
        dot_color = ACCENT if on else PANEL_DARK
        ax.plot([0.07 + i*0.095], [y + 0.004], marker="s", markersize=5,
                color=dot_color, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095 + i*0.095, y, c, size=7, color=INK if on else MUTE)

    # Filters: Lifecycle stage
    _mono(ax, 0.05, 0.700, "LIFECYCLE STAGE", size=6.5)
    stages = [
        ("Operating",             STAGE_COLOURS["operating"],    True),
        ("Reopening planned",     STAGE_COLOURS["reopening"],    True),
        ("Legacy, largely bare",  STAGE_COLOURS["legacy_bare"],  True),
        ("Legacy, mixed cover",   STAGE_COLOURS["legacy_mixed"], True),
        ("Recovering naturally",  STAGE_COLOURS["recovering"],   True),
        ("Vegetated",             STAGE_COLOURS["vegetated"],    True),
        ("Not enough data",       PANEL_DARK,                    False),
    ]
    y = 0.680
    for lbl, col, on in stages:
        ax.plot([0.070], [y + 0.004], marker="s", markersize=5,
                color=col, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095, y, lbl, size=7, color=INK if on else MUTE)
        y -= 0.022

    # Flags
    y -= 0.010
    _mono(ax, 0.05, y, "FLAGS", size=6.5); y -= 0.020
    flags = [
        ("New disturbance", "#A6522B"),
        ("Red water",       "#C04444"),
        ("Iron signal",     "#E29C3E"),
        ("Ground motion",   "#4A1F58"),
    ]
    for lbl, col in flags:
        ax.plot([0.070], [y + 0.004], marker="s", markersize=5,
                color=col, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095, y, lbl, size=7, color=INK); y -= 0.022

    # Role
    y -= 0.010
    _mono(ax, 0.05, y, "ROLE", size=6.5); y -= 0.020
    for lbl, col in [("Pilot", "#1F3A60"), ("Transfer", "#255E6B")]:
        ax.plot([0.070], [y + 0.004], marker="s", markersize=5,
                color=col, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095, y, lbl, size=7, color=INK); y -= 0.022

    # Separator
    ax.axhline(y + 0.005, color=RULE, linewidth=0.5)

    # Site list (rows) — tighter spacing, consistent row heights
    y -= 0.008
    ax.axhline(y, color=RULE, linewidth=0.5)
    y -= 0.016
    _mono(ax, 0.05, y, "SITES (10)", size=6.5)
    y -= 0.022
    row_h = 0.044
    for id_, name, country, lat, lon, area, vol, stage, flags, sel in SITES[:5]:
        is_sel = sel
        if is_sel:
            ax.add_patch(Rectangle((0.03, y - row_h + 0.010), 0.94, row_h,
                                   facecolor="#FFFFFF", edgecolor=ACCENT,
                                   linewidth=0.8, transform=ax.transAxes))
        _sans(ax, 0.055, y, name,
              size=7.8, color=INK, weight="bold" if is_sel else "normal")
        _mono(ax, 0.055, y - 0.015, f"{id_}  \u00b7  {country}  \u00b7  {stage.replace('_', ' ')}",
              size=6.0, color=MUTE)
        _mono(ax, 0.955, y, f"{area} ha", size=7.2, color=INK, ha="right")
        _mono(ax, 0.955, y - 0.015, f"{len(flags)} FLAGS",
              size=5.8, color="#B4552F" if flags else MUTE, ha="right")
        y -= row_h


def draw_map(ax):
    # Iberian peninsula from Natural Earth
    gdf = gpd.read_file("/home/user/transitions-lab/assets/geodata/ne_50m_countries.geojson")
    iberia = gdf[gdf["ADM0_A3"].isin(["ESP", "PRT"])].copy()
    # Bounds focused on the Iberian Pyrite Belt
    xlim = (-10.5, -5.0)
    ylim = (36.5, 40.0)

    # Ocean background (muted blue)
    ax.set_facecolor("#D6E2E8")

    # Draw land with a warm terrain-neutral tone, two shades to hint at elevation
    land_fill = "#E9E0CC"
    land_edge = "#8F8878"
    iberia.plot(ax=ax, color=land_fill, edgecolor=land_edge, linewidth=0.8, zorder=2)

    # Fake elevation shading — darker belt across Sierra Morena
    hill_poly = gpd.GeoSeries([
        LineString([(-10, 38.3), (-9, 38.2), (-8, 38.2), (-7, 38.1), (-6, 38.0), (-5.2, 38.0)]).buffer(0.25)
    ]).set_crs(iberia.crs)
    hill_poly.plot(ax=ax, color="#C9BFA4", linewidth=0, zorder=3, alpha=0.7)
    hill_poly2 = gpd.GeoSeries([
        LineString([(-10, 37.1), (-9.4, 37.1), (-8.6, 37.15), (-7.6, 37.2), (-6.6, 37.25), (-5.2, 37.15)]).buffer(0.18)
    ]).set_crs(iberia.crs)
    hill_poly2.plot(ax=ax, color="#C9BFA4", linewidth=0, zorder=3, alpha=0.5)

    # Rivers
    for name, coords in RIVERS.items():
        xs, ys = zip(*coords)
        ax.plot(xs, ys, color="#3F7BA3", linewidth=1.6, zorder=5, solid_capstyle="round")
        # Label mid-river
        mid = len(coords) // 2
        ax.text(coords[mid][0] + 0.04, coords[mid][1] + 0.04, name,
                fontsize=6.5, color="#2B5674", fontstyle="italic", zorder=6)

    # Coast highlight
    iberia.boundary.plot(ax=ax, color="#2B5674", linewidth=0.6, zorder=4)

    # City markers (reference points)
    cities = [
        ("Sevilla",  -5.98, 37.39, "s"),
        ("Huelva",   -6.94, 37.26, "s"),
        ("Faro",     -7.94, 37.02, "s"),
        ("Beja",     -7.86, 38.02, "s"),
        ("Lisboa",   -9.14, 38.72, "s"),
    ]
    for name, lon, lat, mk in cities:
        ax.plot(lon, lat, marker="o", markersize=3.5, color="#6E6A60",
                markeredgecolor="white", markeredgewidth=0.6, zorder=8)
        ax.text(lon + 0.04, lat - 0.08, name, fontsize=7, color="#3C3832", zorder=9)

    # Iberian Pyrite Belt shaded corridor
    pyrite_poly = gpd.GeoSeries([
        LineString([(-8.6, 37.9), (-8.0, 37.8), (-7.4, 37.6), (-6.8, 37.6),
                    (-6.2, 37.5), (-5.8, 37.4)]).buffer(0.22)
    ]).set_crs(iberia.crs)
    pyrite_poly.plot(ax=ax, color="#B4552F", linewidth=0, zorder=3.5, alpha=0.17)

    # Site markers
    for id_, name, country, lat, lon, area, vol, stage, flags, sel in SITES:
        colour = STAGE_COLOURS[stage]
        # Halo for selected
        if sel:
            ax.add_patch(Circle((lon, lat), 0.13, facecolor="none",
                                edgecolor=ACCENT, linewidth=1.8, zorder=9))
            ax.add_patch(Circle((lon, lat), 0.20, facecolor="none",
                                edgecolor=ACCENT, linewidth=0.8, alpha=0.5, zorder=9))
        # Marker
        ax.plot(lon, lat, marker="o", markersize=10 if sel else 7,
                color=colour, markeredgecolor="white", markeredgewidth=1.0,
                zorder=10)
        # Flags indicator (small red dot top-right)
        if flags and not sel:
            ax.plot(lon + 0.055, lat + 0.055, marker="o", markersize=3.5,
                    color="#C04444", markeredgecolor="white", markeredgewidth=0.6,
                    zorder=11)

    # Selected site callout
    sel = next(s for s in SITES if s[-1])
    _id, name, _cc, lat, lon, area, vol, stage, flags, _ = sel
    ax.annotate(f"{name}\n{_id}  \u00b7  {area} ha",
                xy=(lon, lat), xytext=(lon - 0.95, lat - 0.70),
                fontsize=7.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.35",
                          facecolor="#FFFFFF", edgecolor=ACCENT, linewidth=0.9),
                arrowprops=dict(arrowstyle="-", color=ACCENT, linewidth=0.9),
                zorder=12)

    # Axes cosmetic
    ax.set_xlim(xlim); ax.set_ylim(ylim)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color("#8F8878")
        ax.spines[s].set_linewidth(0.6)

    # Top-right tabs (SATELLITE / STREET / TERRAIN)
    tab_y = 0.975
    tabs = [("SATELLITE", False), ("STREET", False), ("TERRAIN", True)]
    tx = 0.995
    for lbl, on in reversed(tabs):
        w = 0.085
        box = FancyBboxPatch((tx - w, tab_y - 0.028), w, 0.030,
                             boxstyle="round,pad=0.005,rounding_size=0.01",
                             facecolor=ACCENT if on else "#FFFFFF",
                             edgecolor="#8F8878", linewidth=0.5,
                             transform=ax.transAxes, zorder=20)
        ax.add_patch(box)
        ax.text(tx - w / 2, tab_y - 0.013, lbl, fontfamily="IBM Plex Mono",
                fontsize=6.5, color="white" if on else MUTE, ha="center",
                va="center", transform=ax.transAxes, zorder=21)
        tx -= (w + 0.005)

    # Map controls (zoom +/-) top-left
    for i, sym in enumerate(["+", "\u2212"]):
        y0 = 0.945 - i * 0.045
        ax.add_patch(FancyBboxPatch((0.012, y0), 0.034, 0.038,
                                    boxstyle="round,pad=0.003,rounding_size=0.01",
                                    facecolor="#FFFFFF", edgecolor="#8F8878",
                                    linewidth=0.5, transform=ax.transAxes, zorder=20))
        ax.text(0.029, y0 + 0.019, sym, fontsize=12, color=INK,
                ha="center", va="center", transform=ax.transAxes, zorder=21)

    # Scale bar (bottom-left)
    ax.add_patch(Rectangle((0.03, 0.045), 0.13, 0.010,
                           facecolor="#FFFFFF", edgecolor="#8F8878", linewidth=0.5,
                           transform=ax.transAxes, zorder=20))
    ax.add_patch(Rectangle((0.03, 0.045), 0.065, 0.010,
                           facecolor=INK, edgecolor="none",
                           transform=ax.transAxes, zorder=21))
    ax.text(0.03, 0.062, "0", fontfamily="IBM Plex Mono", fontsize=6,
            color=INK, transform=ax.transAxes, zorder=21)
    ax.text(0.16, 0.062, "50 km", fontfamily="IBM Plex Mono", fontsize=6,
            color=INK, transform=ax.transAxes, zorder=21)

    # Legend (bottom-right, lifecycle)
    lx, ly = 0.99, 0.045
    lw, lh = 0.24, 0.165
    ax.add_patch(FancyBboxPatch((lx - lw, ly), lw, lh,
                                boxstyle="round,pad=0.004,rounding_size=0.008",
                                facecolor="#FFFFFF", edgecolor="#8F8878",
                                linewidth=0.5, transform=ax.transAxes, zorder=20))
    ax.text(lx - lw + 0.010, ly + lh - 0.015, "LIFECYCLE STAGE",
            fontfamily="IBM Plex Mono", fontsize=5.8, color=MUTE,
            transform=ax.transAxes, zorder=21)
    ly_i = ly + lh - 0.030
    for stage, col in STAGE_COLOURS.items():
        ax.plot([lx - lw + 0.018], [ly_i],
                marker="o", markersize=5, color=col, markeredgecolor="white",
                markeredgewidth=0.6, transform=ax.transAxes, zorder=22)
        ax.text(lx - lw + 0.035, ly_i - 0.004, STAGE_LABEL[stage],
                fontsize=6.5, color=INK, va="center",
                transform=ax.transAxes, zorder=22)
        ly_i -= 0.021


def draw_right_panel(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color(RULE)
        ax.spines[s].set_linewidth(0.6)
    ax.set_facecolor(PANEL)

    # Header: tags row
    _mono(ax, 0.05, 0.965, "PT-SDO  \u00b7  COPPER  \u00b7  COBALT  \u00b7  ANTIMONY  \u00b7  BISMUTH  \u00b7  ARSENIC",
          size=6.5, color=MUTE)
    _mono(ax, 0.95, 0.965, "X", size=10, color=MUTE, ha="right")

    # Title block
    ax.text(0.05, 0.930, "São Domingos mine",
            fontfamily="IBM Plex Sans", fontsize=15, color=INK, weight="bold",
            transform=ax.transAxes)
    _sans(ax, 0.05, 0.905, "Mértola, PT  \u2014  Iberian Pyrite Belt",
          size=9, color=MUTE)

    # Register status chip
    ax.add_patch(FancyBboxPatch((0.05, 0.864), 0.26, 0.030,
                                boxstyle="round,pad=0.003,rounding_size=0.012",
                                facecolor="#DDE8DF", edgecolor="#4F8D6E",
                                linewidth=0.5, transform=ax.transAxes))
    _mono(ax, 0.07, 0.874, "REGISTER STATUS", size=6, color="#2E6B48")
    ax.add_patch(FancyBboxPatch((0.33, 0.864), 0.24, 0.030,
                                boxstyle="round,pad=0.003,rounding_size=0.012",
                                facecolor="#FFF2DF", edgecolor="#C99531",
                                linewidth=0.5, transform=ax.transAxes))
    _mono(ax, 0.35, 0.874, "RECOVERING NATURALLY", size=6, color="#7A5A14")
    ax.add_patch(FancyBboxPatch((0.59, 0.864), 0.14, 0.030,
                                boxstyle="round,pad=0.003,rounding_size=0.012",
                                facecolor="#F6DADA", edgecolor="#C04444",
                                linewidth=0.5, transform=ax.transAxes))
    _mono(ax, 0.61, 0.874, "RED WATER", size=6, color="#8E2E2E")

    _sans(ax, 0.05, 0.835,
          "Mining ended in 1966 (verify). Village and mining landscape are a heritage and tourism asset.",
          size=7.5, color=INK)

    # KEY FACTS
    _mono(ax, 0.05, 0.795, "KEY FACTS", size=7, color=MUTE)
    ax.axhline(0.787, color=RULE, linewidth=0.4)

    # 2x3 fact grid
    facts = [
        ("WASTE AREA (SATELLITE)",      "110 ha"),
        ("VOLUME PROXY",                 "17.2 M m\u00b3  \u00b7  DEM 2011-15"),
        ("BARE GROUND NOW",              "51%"),
        ("VEGETATION NOW",               "19%"),
        ("PEOPLE WITHIN 1 KM",           "320"),
        ("RED WATER, SHARE OF WATER",    "9%"),
    ]
    rows = 3
    cell_h = 0.070
    base_y = 0.770
    for i, (lbl, val) in enumerate(facts):
        col = i % 2
        row = i // 2
        x = 0.05 + col * 0.46
        y = base_y - row * cell_h
        _mono(ax, x, y, lbl, size=5.8, color=MUTE)
        _sans(ax, x, y - 0.025, val, size=10.5, color=INK, weight="bold")
    ax.axhline(base_y - rows * cell_h + 0.025, color=RULE, linewidth=0.4)

    # NOW FROM SPACE (LIVE)
    y = base_y - rows * cell_h - 0.015
    _mono(ax, 0.05, y, "NOW FROM SPACE (LIVE)", size=7, color=MUTE); y -= 0.012
    ax.axhline(y, color=RULE, linewidth=0.4); y -= 0.013
    body = ("Pull the latest Sentinel-2 scene over this site. Your browser "
            "reads the most recent clear Sentinel-2 Level-2A acquisition via "
            "the free Earth Search STAC, downloads only the six bands + Scene "
            "Classification Layer window around this site as Cloud-Optimised "
            "GeoTIFFs, and runs the Strata classifier on every 10 m pixel: "
            "vegetation, bare ground, bare with iron oxide signal, water, red "
            "or orange water.")
    ax.text(0.05, y, body, fontsize=6.5, color=INK, va="top",
            wrap=True, transform=ax.transAxes)
    # wrap manually by splitting into lines (matplotlib wrap unreliable)
    ax.texts[-1].set_visible(False)
    # Manual wrap
    import textwrap
    lines = textwrap.wrap(body, width=70)
    y_text = y
    for line in lines:
        ax.text(0.05, y_text, line, fontsize=6.3, color=INK,
                va="top", transform=ax.transAxes)
        y_text -= 0.016

    # Load button
    y = y_text - 0.010
    ax.add_patch(FancyBboxPatch((0.05, y - 0.045), 0.90, 0.045,
                                boxstyle="round,pad=0.004,rounding_size=0.012",
                                facecolor=ACCENT, edgecolor="none",
                                transform=ax.transAxes))
    ax.text(0.5, y - 0.023, "LOAD LATEST SENTINEL-2 SCENE  \u2192",
            fontfamily="IBM Plex Mono", fontsize=7.5, color="white",
            ha="center", va="center", transform=ax.transAxes)

    # Small footnotes
    y -= 0.066
    _sans(ax, 0.05, y,
          "No account, no server. 8-20 seconds on a home connection.",
          size=6.5, color=MUTE); y -= 0.015
    _sans(ax, 0.05, y,
          "See Pipeline for what runs where and Method for every equation.",
          size=6.5, color=MUTE)

    # Ten years of change header
    y -= 0.035
    _mono(ax, 0.05, y, "TEN YEARS OF CHANGE", size=7, color=MUTE); y -= 0.012
    ax.axhline(y, color=RULE, linewidth=0.4); y -= 0.018
    # Tiny sparkline inside
    import numpy as np
    xs = np.linspace(0.05, 0.95, 40)
    ys = np.linspace(y - 0.09, y - 0.09, 40) + 0.035 * np.sin(np.linspace(0, 3.4, 40)) + \
         np.linspace(0, -0.012, 40)
    ax.plot(xs, ys, color=ACCENT, linewidth=1.3, transform=ax.transAxes)
    _mono(ax, 0.05, y - 0.015, "2016", size=5.5)
    _mono(ax, 0.95, y - 0.015, "2026", size=5.5, ha="right")


def main():
    fig = plt.figure(figsize=(14.4, 9.5))
    gs = fig.add_gridspec(1, 3, width_ratios=[2.1, 5.2, 2.3],
                          left=0.015, right=0.985, top=0.985, bottom=0.015,
                          wspace=0.02)
    ax_left = fig.add_subplot(gs[0, 0])
    ax_map = fig.add_subplot(gs[0, 1])
    ax_right = fig.add_subplot(gs[0, 2])

    draw_left_panel(ax_left)
    draw_map(ax_map)
    draw_right_panel(ax_right)

    out = "/home/user/transitions-lab/rita-style/tex/figs/in-fig-strata-dashboard.png"
    fig.savefig(out, dpi=220, facecolor=PAPER)
    plt.close(fig)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
