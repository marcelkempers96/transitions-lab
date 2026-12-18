"""Strata dashboard — real map rendering.

Uses actual Natural Earth 10m vector layers (rivers, lakes, coastlines,
sub-national boundaries, populated places, urban areas, geography regions)
clipped to the Iberian Pyrite Belt viewport. Real geographic data —
Guadiana, Guadalquivir, Odiel, Tinto, Sado rivers flow where they actually
flow; Sevilla, Huelva, Faro, Lisboa, Beja sit at their real coordinates;
province outlines and urban-area polygons come from Natural Earth 10m.
"""
import os, sys
import geopandas as gpd
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle
from shapely.geometry import box

sys.path.insert(0, os.path.dirname(__file__))
from tlab_style import PAPER, INK, MUTE, RULE, SAND, PRG  # noqa

PLEX_DIR = "/usr/share/fonts/truetype/ibm-plex"
for p in [
    f"{PLEX_DIR}/IBMPlexSans-Regular.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Bold.ttf",
    f"{PLEX_DIR}/IBMPlexSans-Italic.ttf",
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
    "font.size": 9,
    "savefig.facecolor": PAPER,
    "figure.facecolor": PAPER,
    "axes.facecolor": PAPER,
})

ACCENT = PRG["industry"]  # cobalt
PANEL = "#EEE9DA"
PANEL_DARK = "#D8D3C3"
GEO = "/home/user/transitions-lab/assets/geodata"

SITES = [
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


def _mono(ax, x, y, text, size=7, color=MUTE, ha="left", va="baseline", weight="normal"):
    ax.text(x, y, text, fontfamily="IBM Plex Mono", fontsize=size,
            color=color, ha=ha, va=va, fontweight=weight, transform=ax.transAxes)


def _sans(ax, x, y, text, size=9, color=INK, ha="left", va="baseline", weight="normal"):
    ax.text(x, y, text, fontfamily="IBM Plex Sans", fontsize=size,
            color=color, ha=ha, va=va, fontweight=weight, transform=ax.transAxes)


def draw_left_panel(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color(RULE); ax.spines[s].set_linewidth(0.6)
    ax.set_facecolor(PANEL)

    _mono(ax, 0.06, 0.965, "SITES SHOWN", size=7)
    _mono(ax, 0.06, 0.935, "10 / 10", size=14, color=INK, weight="bold")
    _mono(ax, 0.55, 0.965, "TOTAL AREA", size=7)
    _mono(ax, 0.55, 0.935, "1,500 ha", size=14, color=INK, weight="bold")
    _mono(ax, 0.06, 0.885, "VOLUME PROXY", size=7)
    _mono(ax, 0.06, 0.855, "241.9 Mm\u00b3", size=14, color=INK, weight="bold")
    _mono(ax, 0.55, 0.885, "WITH FLAGS", size=7)
    _mono(ax, 0.55, 0.855, "10", size=14, color=INK, weight="bold")

    ax.axhline(0.830, color=RULE, linewidth=0.5)

    search = FancyBboxPatch((0.05, 0.775), 0.90, 0.030,
                            boxstyle="round,pad=0.01,rounding_size=0.02",
                            linewidth=0.5, edgecolor=RULE, facecolor="#FFFFFF")
    ax.add_patch(search)
    _sans(ax, 0.08, 0.785, "Q  Search sites, municipality, country",
          size=7.5, color=MUTE)

    _mono(ax, 0.05, 0.750, "COUNTRY", size=6.5)
    y = 0.730
    for i, (c, on) in enumerate([("PT", True), ("ES", True), ("DE", False), ("SE", False)]):
        dot_color = ACCENT if on else PANEL_DARK
        ax.plot([0.07 + i*0.095], [y + 0.004], marker="s", markersize=5,
                color=dot_color, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095 + i*0.095, y, c, size=7, color=INK if on else MUTE)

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

    y -= 0.010
    _mono(ax, 0.05, y, "ROLE", size=6.5); y -= 0.020
    for lbl, col in [("Pilot", "#1F3A60"), ("Transfer", "#255E6B")]:
        ax.plot([0.070], [y + 0.004], marker="s", markersize=5,
                color=col, markeredgecolor=MUTE, markeredgewidth=0.4,
                transform=ax.transAxes)
        _sans(ax, 0.095, y, lbl, size=7, color=INK); y -= 0.022

    y -= 0.008
    ax.axhline(y, color=RULE, linewidth=0.5)
    y -= 0.016
    _mono(ax, 0.05, y, "SITES (10)", size=6.5)
    y -= 0.022
    row_h = 0.044
    for id_, name, country, lat, lon, area, vol, stage, flags, sel in SITES[:5]:
        if sel:
            ax.add_patch(Rectangle((0.03, y - row_h + 0.010), 0.94, row_h,
                                   facecolor="#FFFFFF", edgecolor=ACCENT,
                                   linewidth=0.8, transform=ax.transAxes))
        _sans(ax, 0.055, y, name, size=7.8, color=INK,
              weight="bold" if sel else "normal")
        _mono(ax, 0.055, y - 0.015,
              f"{id_}  \u00b7  {country}  \u00b7  {stage.replace('_', ' ')}",
              size=6.0, color=MUTE)
        _mono(ax, 0.955, y, f"{area} ha", size=7.2, color=INK, ha="right")
        _mono(ax, 0.955, y - 0.015, f"{len(flags)} FLAGS",
              size=5.8, color="#B4552F" if flags else MUTE, ha="right")
        y -= row_h


def draw_map_real(ax):
    """Real Natural Earth 10m layers clipped to Iberian Pyrite Belt bbox."""
    xlim = (-10.5, -5.0)
    ylim = (36.4, 39.3)

    # Base ocean
    ax.set_facecolor("#C8D9E5")

    # Clip bbox
    clip = box(xlim[0] - 0.5, ylim[0] - 0.5, xlim[1] + 0.5, ylim[1] + 0.5)

    # Land from country layer
    countries = gpd.read_file(f"{GEO}/ne_50m_countries.geojson")
    iberia = countries[countries["ADM0_A3"].isin(["ESP", "PRT", "MAR", "DZA"])].copy()
    iberia = gpd.clip(iberia, clip)
    iberia.plot(ax=ax, color="#EADFC6", edgecolor="none", zorder=2)

    # Sub-national province outlines (crisp borders inland)
    try:
        provs = gpd.read_file(f"{GEO}/ne_10m_admin_1_states_provinces.geojson")
        provs = provs[provs["admin"].isin(["Spain", "Portugal"])].copy()
        provs = gpd.clip(provs, clip)
        provs.boundary.plot(ax=ax, color="#C3B99B", linewidth=0.5, zorder=3)
    except Exception as e:
        print("provs skip:", e)

    # Geography regions (Sierra Morena, Alentejo etc)
    try:
        geo_poly = gpd.read_file(f"{GEO}/ne_10m_geography_regions_polys.geojson")
        geo_poly = gpd.clip(geo_poly, clip)
        geo_poly.plot(ax=ax, color="#D9CDA9", edgecolor="none", alpha=0.35, zorder=2.5)
    except Exception as e:
        print("geo_poly skip:", e)

    # Urban areas
    try:
        urban = gpd.read_file(f"{GEO}/ne_10m_urban_areas.geojson")
        urban = gpd.clip(urban, clip)
        urban.plot(ax=ax, color="#C5BEA4", edgecolor="none", alpha=0.7, zorder=3.5)
    except Exception as e:
        print("urban skip:", e)

    # Country borders (sharp)
    iberia.boundary.plot(ax=ax, color="#5A5544", linewidth=1.1, zorder=4)

    # Rivers from Natural Earth 10m
    try:
        rivers = gpd.read_file(f"{GEO}/ne_10m_rivers_lake_centerlines.geojson")
        rivers = gpd.clip(rivers, clip)
        # Filter to visible rivers (any with name or rank)
        rivers.plot(ax=ax, color="#2E6B9E", linewidth=1.1, zorder=5)
    except Exception as e:
        print("rivers skip:", e)

    # Lakes
    try:
        lakes = gpd.read_file(f"{GEO}/ne_10m_lakes.geojson")
        lakes = gpd.clip(lakes, clip)
        lakes.plot(ax=ax, color="#A9CCE0", edgecolor="#2E6B9E", linewidth=0.5, zorder=5.5)
    except Exception as e:
        print("lakes skip:", e)

    # Coastline detail
    try:
        coast = gpd.read_file(f"{GEO}/ne_10m_coastline.geojson")
        coast = gpd.clip(coast, clip)
        coast.plot(ax=ax, color="#2E6B9E", linewidth=0.7, zorder=4.5)
    except Exception as e:
        print("coast skip:", e)

    # River labels — label major rivers from the name field
    try:
        rivers_named = rivers[rivers["name"].notna()] if "name" in rivers.columns else gpd.GeoDataFrame()
        major = {"Guadiana", "Guadalquivir", "Odiel", "Tinto", "Sado",
                 "Guadalete", "Rio Tinto"}
        for _, r in rivers_named.iterrows():
            if r.get("name") in major and r.geometry is not None:
                pt = r.geometry.representative_point()
                if xlim[0] <= pt.x <= xlim[1] and ylim[0] <= pt.y <= ylim[1]:
                    ax.text(pt.x + 0.03, pt.y + 0.03, r["name"],
                            fontsize=6.8, color="#1F4A72", fontstyle="italic",
                            zorder=7)
    except Exception:
        pass

    # Populated places — label major cities
    try:
        places = gpd.read_file(f"{GEO}/ne_10m_populated_places.geojson")
        places = gpd.clip(places, clip)
        city_names = {"Sevilla", "Seville", "Huelva", "Faro", "Lisbon", "Lisboa",
                      "Beja", "Évora", "Evora", "Setúbal", "Setubal", "Cádiz",
                      "Cadiz", "Jerez de la Frontera", "Portimão", "Portimao"}
        for _, p in places.iterrows():
            nm = p.get("NAME") or p.get("name")
            if nm in city_names:
                ax.plot(p.geometry.x, p.geometry.y, marker="s",
                        markersize=4, color="#1E1E1E",
                        markeredgecolor="white", markeredgewidth=0.6, zorder=8)
                ax.text(p.geometry.x + 0.05, p.geometry.y - 0.08, nm,
                        fontsize=7, color="#1E1E1E", fontweight="bold", zorder=9)
    except Exception as e:
        print("places skip:", e)

    # Pyrite Belt corridor (schematic shading in coral)
    from shapely.geometry import LineString
    belt = gpd.GeoSeries([
        LineString([(-8.6, 37.9), (-8.0, 37.8), (-7.4, 37.6), (-6.8, 37.6),
                    (-6.2, 37.5), (-5.8, 37.4)]).buffer(0.20)
    ])
    belt.plot(ax=ax, color="#B4552F", edgecolor="none", alpha=0.18, zorder=3.7)
    ax.text(-7.5, 37.9, "Iberian Pyrite Belt",
            fontsize=7.5, color="#7A361A", fontweight="bold",
            fontstyle="italic", zorder=8)

    # Site markers
    for id_, name, country, lat, lon, area, vol, stage, flags, sel in SITES:
        colour = STAGE_COLOURS[stage]
        if sel:
            ax.add_patch(Circle((lon, lat), 0.12, facecolor="none",
                                edgecolor=ACCENT, linewidth=1.8, zorder=9))
            ax.add_patch(Circle((lon, lat), 0.18, facecolor="none",
                                edgecolor=ACCENT, linewidth=0.8, alpha=0.5, zorder=9))
        ax.plot(lon, lat, marker="o", markersize=10 if sel else 7,
                color=colour, markeredgecolor="white", markeredgewidth=1.0,
                zorder=10)
        if flags and not sel:
            ax.plot(lon + 0.055, lat + 0.055, marker="o", markersize=3.5,
                    color="#C04444", markeredgecolor="white", markeredgewidth=0.6,
                    zorder=11)

    sel = next(s for s in SITES if s[-1])
    _id, name, _cc, lat, lon, area, vol, stage, flags, _ = sel
    ax.annotate(f"{name}\n{_id}  \u00b7  {area} ha",
                xy=(lon, lat), xytext=(lon - 1.1, lat - 0.60),
                fontsize=7.5, color=INK,
                bbox=dict(boxstyle="round,pad=0.35",
                          facecolor="#FFFFFF", edgecolor=ACCENT, linewidth=0.9),
                arrowprops=dict(arrowstyle="-", color=ACCENT, linewidth=0.9),
                zorder=12)

    ax.set_xlim(xlim); ax.set_ylim(ylim)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color("#8F8878"); ax.spines[s].set_linewidth(0.6)

    # Top-right tabs
    tab_y = 0.975
    tabs = [("SATELLITE", False), ("STREET", False), ("TERRAIN", True)]
    tx = 0.995
    for lbl, on in reversed(tabs):
        w = 0.085
        box_p = FancyBboxPatch((tx - w, tab_y - 0.028), w, 0.030,
                               boxstyle="round,pad=0.005,rounding_size=0.01",
                               facecolor=ACCENT if on else "#FFFFFF",
                               edgecolor="#8F8878", linewidth=0.5,
                               transform=ax.transAxes, zorder=20)
        ax.add_patch(box_p)
        ax.text(tx - w / 2, tab_y - 0.013, lbl, fontfamily="IBM Plex Mono",
                fontsize=6.5, color="white" if on else MUTE, ha="center",
                va="center", transform=ax.transAxes, zorder=21)
        tx -= (w + 0.005)

    for i, sym in enumerate(["+", "\u2212"]):
        y0 = 0.945 - i * 0.045
        ax.add_patch(FancyBboxPatch((0.012, y0), 0.034, 0.038,
                                    boxstyle="round,pad=0.003,rounding_size=0.01",
                                    facecolor="#FFFFFF", edgecolor="#8F8878",
                                    linewidth=0.5, transform=ax.transAxes, zorder=20))
        ax.text(0.029, y0 + 0.019, sym, fontsize=12, color=INK,
                ha="center", va="center", transform=ax.transAxes, zorder=21)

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

    # Legend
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

    # Attribution
    ax.text(0.5, 0.012,
            "Base layers: Natural Earth 10m (rivers, lakes, coastlines, provinces, urban, places). Projection: WGS84.",
            fontfamily="IBM Plex Mono", fontsize=5.5, color=MUTE,
            ha="center", va="bottom", transform=ax.transAxes, zorder=21)


def draw_right_panel(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_color(RULE); ax.spines[s].set_linewidth(0.6)
    ax.set_facecolor(PANEL)

    _mono(ax, 0.05, 0.965,
          "PT-SDO  \u00b7  COPPER  \u00b7  COBALT  \u00b7  ANTIMONY  \u00b7  BISMUTH  \u00b7  ARSENIC",
          size=6.5, color=MUTE)
    _mono(ax, 0.95, 0.965, "X", size=10, color=MUTE, ha="right")

    ax.text(0.05, 0.930, "São Domingos mine",
            fontfamily="IBM Plex Sans", fontsize=15, color=INK,
            weight="bold", transform=ax.transAxes)
    _sans(ax, 0.05, 0.905, "Mértola, PT  \u2014  Iberian Pyrite Belt",
          size=9, color=MUTE)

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

    _mono(ax, 0.05, 0.795, "KEY FACTS", size=7, color=MUTE)
    ax.axhline(0.787, color=RULE, linewidth=0.4)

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

    y = base_y - rows * cell_h - 0.015
    _mono(ax, 0.05, y, "NOW FROM SPACE (LIVE)", size=7, color=MUTE); y -= 0.012
    ax.axhline(y, color=RULE, linewidth=0.4); y -= 0.013
    import textwrap
    body = ("Pull the latest Sentinel-2 scene over this site. Your browser "
            "reads the most recent clear Sentinel-2 Level-2A acquisition via "
            "the free Earth Search STAC, downloads only the six bands + Scene "
            "Classification Layer window around this site as Cloud-Optimised "
            "GeoTIFFs, and runs the Strata classifier on every 10 m pixel: "
            "vegetation, bare ground, bare with iron oxide signal, water, red "
            "or orange water.")
    lines = textwrap.wrap(body, width=70)
    y_text = y
    for line in lines:
        ax.text(0.05, y_text, line, fontsize=6.3, color=INK,
                va="top", transform=ax.transAxes)
        y_text -= 0.016

    y = y_text - 0.010
    ax.add_patch(FancyBboxPatch((0.05, y - 0.045), 0.90, 0.045,
                                boxstyle="round,pad=0.004,rounding_size=0.012",
                                facecolor=ACCENT, edgecolor="none",
                                transform=ax.transAxes))
    ax.text(0.5, y - 0.023, "LOAD LATEST SENTINEL-2 SCENE  \u2192",
            fontfamily="IBM Plex Mono", fontsize=7.5, color="white",
            ha="center", va="center", transform=ax.transAxes)

    y -= 0.066
    _sans(ax, 0.05, y,
          "No account, no server. 8-20 seconds on a home connection.",
          size=6.5, color=MUTE); y -= 0.015
    _sans(ax, 0.05, y,
          "See Pipeline for what runs where and Method for every equation.",
          size=6.5, color=MUTE)

    y -= 0.035
    _mono(ax, 0.05, y, "TEN YEARS OF CHANGE", size=7, color=MUTE); y -= 0.012
    ax.axhline(y, color=RULE, linewidth=0.4); y -= 0.018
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
    draw_map_real(ax_map)
    draw_right_panel(ax_right)

    out = "/home/user/transitions-lab/rita-style/tex/figs/in-fig-strata-dashboard.png"
    fig.savefig(out, dpi=220, facecolor=PAPER, bbox_inches=None)
    plt.close(fig)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
