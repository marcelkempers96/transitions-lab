#!/usr/bin/env python3
"""Generate line-art chapter illustrations for the six 2026 Reports.

Style: single-colour strokes (currentColor), no fill, 2px stroke-width,
rounded joins. Each SVG is 280x160 px. The style is the same as the
Transitions Lab cover illustrations and matches the Roam Market Study
chapter-illustration template.

For each chapter in each paper we emit one SVG, then render it to PDF
via rsvg-convert (dark ink for cross-programme consistency).

Output: assets/papers/illustrations/chapters/{paper-slug}-{nn}.svg
        assets/papers/illustrations/chapters/{paper-slug}-{nn}.pdf
"""
from __future__ import annotations
import pathlib, subprocess, textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'papers' / 'illustrations' / 'chapters'
OUT.mkdir(parents=True, exist_ok=True)

INK = '#1F3A60'  # navy, like the Roam reference

W, H = 280, 160

SVG_OPEN = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
    'fill="none" stroke="currentColor" stroke-width="1.6" '
    'stroke-linecap="round" stroke-linejoin="round">\n'
)
SVG_CLOSE = '</svg>\n'


# ─── Primitives ─────────────────────────────────────────────────────────
def stars(coords):
    parts = ['  <g fill="currentColor" stroke="none">']
    for x, y in coords:
        parts.append(f'    <circle cx="{x}" cy="{y}" r="1.4"/>')
    parts.append('  </g>')
    return '\n'.join(parts)


def ground(y=130, x1=20, x2=W-20):
    return f'  <line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'


def person(x, y, scale=1.0):
    # Simple stick figure. Head radius 4, body 20, arms 12, legs 18.
    s = scale
    hr = 4*s
    hcy = y - 22*s
    body_top = hcy + hr
    body_bot = y - 10*s
    return textwrap.dedent(f'''\
      <g>
        <circle cx="{x}" cy="{hcy}" r="{hr}"/>
        <line x1="{x}" y1="{body_top}" x2="{x}" y2="{body_bot}"/>
        <line x1="{x - 9*s}" y1="{body_top + 6*s}" x2="{x + 9*s}" y2="{body_top + 6*s}"/>
        <line x1="{x}" y1="{body_bot}" x2="{x - 7*s}" y2="{y}"/>
        <line x1="{x}" y1="{body_bot}" x2="{x + 7*s}" y2="{y}"/>
      </g>''')


def motorcycle(x, y, size=22):
    # Centre at (x, y); wheels sit on y; body is above y.
    r = size/2
    return textwrap.dedent(f'''\
      <g>
        <circle cx="{x - size + 2}" cy="{y}" r="{r}"/>
        <circle cx="{x + size - 2}" cy="{y}" r="{r}"/>
        <line x1="{x - size + 2}" y1="{y - r}" x2="{x - 2}" y2="{y - size}"/>
        <line x1="{x - 2}" y1="{y - size}" x2="{x + size - 2}" y2="{y - size + 2}"/>
        <line x1="{x + size - 6}" y1="{y - size + 2}" x2="{x + size - 2}" y2="{y}"/>
        <line x1="{x - 2}" y1="{y - size}" x2="{x + 4}" y2="{y - size - 6}"/>
      </g>''')


def scooter(x, y, size=18):
    r = size/2
    return textwrap.dedent(f'''\
      <g>
        <circle cx="{x - size + 2}" cy="{y}" r="{r}"/>
        <circle cx="{x + size - 2}" cy="{y}" r="{r}"/>
        <path d="M {x - size + 2} {y - r} L {x} {y - size + 2} L {x + size - 2} {y - r}"/>
        <line x1="{x + size - 6}" y1="{y - size}" x2="{x + size + 2}" y2="{y - size - 6}"/>
      </g>''')


def house(x, y, w=36, h=28):
    # Bottom-left at (x, y+h). Peak roof.
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}"/>
        <path d="M {x} {y} L {x + w/2} {y - 10} L {x + w} {y}"/>
        <rect x="{x + w/2 - 4}" y="{y + h - 12}" width="8" height="12"/>
      </g>''')


def factory(x, y, w=72, h=40):
    # Rectangular factory with saw-tooth roof.
    tooth = w / 4
    teeth = []
    for i in range(4):
        px = x + i*tooth
        teeth.append(f'L {px + tooth/2} {y - 6} L {px + tooth} {y}')
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x} {y} {' '.join(teeth)}"/>
        <line x1="{x}" y1="{y}" x2="{x}" y2="{y + h}"/>
        <line x1="{x + w}" y1="{y}" x2="{x + w}" y2="{y + h}"/>
        <line x1="{x + w*0.3}" y1="{y + h}" x2="{x + w*0.3}" y2="{y + h*0.4}"/>
        <line x1="{x + w*0.3}" y1="{y + h*0.4}" x2="{x + w*0.5}" y2="{y + h*0.4}"/>
        <line x1="{x + w*0.5}" y1="{y + h*0.4}" x2="{x + w*0.5}" y2="{y + h}"/>
      </g>''')


def kiln(x, y, w=36, h=36):
    # Round-shoulder kiln with small chimney and open door.
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x} {y + h} L {x} {y + 8} Q {x} {y} {x + 8} {y} L {x + w - 8} {y} Q {x + w} {y} {x + w} {y + 8} L {x + w} {y + h}"/>
        <rect x="{x + w/2 - 6}" y="{y + h - 12}" width="12" height="12"/>
        <rect x="{x + w*0.65}" y="{y - 14}" width="6" height="14"/>
      </g>''')


def pump(x, y):
    # Hand-pump: vertical bar, spout, handle.
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y - 22}" width="10" height="22"/>
        <line x1="{x + 10}" y1="{y - 16}" x2="{x + 22}" y2="{y - 16}"/>
        <line x1="{x + 22}" y1="{y - 16}" x2="{x + 22}" y2="{y - 10}"/>
        <line x1="{x - 4}" y1="{y - 22}" x2="{x + 14}" y2="{y - 28}"/>
      </g>''')


def water_tank(x, y, w=40, h=24):
    return textwrap.dedent(f'''\
      <g>
        <ellipse cx="{x + w/2}" cy="{y}" rx="{w/2}" ry="5"/>
        <line x1="{x}" y1="{y}" x2="{x}" y2="{y + h}"/>
        <line x1="{x + w}" y1="{y}" x2="{x + w}" y2="{y + h}"/>
        <ellipse cx="{x + w/2}" cy="{y + h}" rx="{w/2}" ry="5"/>
      </g>''')


def kiosk(x, y, w=44, h=28):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}"/>
        <path d="M {x - 4} {y} L {x + w/2} {y - 10} L {x + w + 4} {y}"/>
        <rect x="{x + 8}" y="{y + 8}" width="14" height="10"/>
        <rect x="{x + w - 16}" y="{y + 8}" width="8" height="18"/>
      </g>''')


def tree(x, y, size=20):
    return textwrap.dedent(f'''\
      <g>
        <line x1="{x}" y1="{y}" x2="{x}" y2="{y - size*0.4}"/>
        <path d="M {x - size/2} {y - size*0.4} L {x} {y - size} L {x + size/2} {y - size*0.4} Z"/>
      </g>''')


def wind_turbine(x, y, h=60):
    return textwrap.dedent(f'''\
      <g>
        <line x1="{x}" y1="{y}" x2="{x}" y2="{y - h}"/>
        <circle cx="{x}" cy="{y - h}" r="2.4"/>
        <line x1="{x}" y1="{y - h}" x2="{x - 14}" y2="{y - h - 10}"/>
        <line x1="{x}" y1="{y - h}" x2="{x + 16}" y2="{y - h - 4}"/>
        <line x1="{x}" y1="{y - h}" x2="{x - 2}" y2="{y - h + 16}"/>
      </g>''')


def solar_panel(x, y, w=36, h=18):
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x} {y} L {x + w} {y - h} L {x + w + 10} {y - h} L {x + 10} {y} Z"/>
        <line x1="{x + 4}" y1="{y}" x2="{x + 14}" y2="{y - h}"/>
        <line x1="{x + 10}" y1="{y}" x2="{x + 20}" y2="{y - h}"/>
        <line x1="{x + 16}" y1="{y}" x2="{x + 26}" y2="{y - h}"/>
      </g>''')


def phone(x, y, w=18, h=32):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2"/>
        <line x1="{x + 3}" y1="{y + 5}" x2="{x + w - 3}" y2="{y + 5}"/>
        <line x1="{x + 3}" y1="{y + 5}" x2="{x + 3}" y2="{y + h - 6}"/>
        <line x1="{x + w - 3}" y1="{y + 5}" x2="{x + w - 3}" y2="{y + h - 6}"/>
        <circle cx="{x + w/2}" cy="{y + h - 3}" r="1.3"/>
      </g>''')


def document(x, y, w=22, h=28):
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x} {y} L {x + w - 6} {y} L {x + w} {y + 6} L {x + w} {y + h} L {x} {y + h} Z"/>
        <path d="M {x + w - 6} {y} L {x + w - 6} {y + 6} L {x + w} {y + 6}"/>
        <line x1="{x + 4}" y1="{y + 12}" x2="{x + w - 4}" y2="{y + 12}"/>
        <line x1="{x + 4}" y1="{y + 17}" x2="{x + w - 4}" y2="{y + 17}"/>
        <line x1="{x + 4}" y1="{y + 22}" x2="{x + w - 8}" y2="{y + 22}"/>
      </g>''')


def battery(x, y, w=20, h=10):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}"/>
        <rect x="{x + w}" y="{y + 2}" width="3" height="{h - 4}"/>
      </g>''')


def swap_station(x, y, w=40, h=46):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}"/>
        {battery(x + 4, y + 6, 14, 8)}
        {battery(x + 22, y + 6, 14, 8)}
        {battery(x + 4, y + 20, 14, 8)}
        {battery(x + 22, y + 20, 14, 8)}
        <rect x="{x + 8}" y="{y + 36}" width="{w - 16}" height="6"/>
      </g>''')


def arc_arrow(x1, y1, x2, y2, rise=10):
    mx = (x1 + x2) / 2
    my = min(y1, y2) - rise
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x1} {y1} Q {mx} {my} {x2} {y2}"/>
        <path d="M {x2 - 4} {y2 - 4} L {x2} {y2} L {x2 - 4} {y2 + 4}"/>
      </g>''')


def lock(x, y):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="20" height="16" rx="2"/>
        <path d="M {x + 4} {y} L {x + 4} {y - 5} Q {x + 4} {y - 11} {x + 10} {y - 11} Q {x + 16} {y - 11} {x + 16} {y - 5} L {x + 16} {y}"/>
      </g>''')


def clock(x, y, r=14):
    return textwrap.dedent(f'''\
      <g>
        <circle cx="{x}" cy="{y}" r="{r}"/>
        <line x1="{x}" y1="{y}" x2="{x}" y2="{y - r + 4}"/>
        <line x1="{x}" y1="{y}" x2="{x + r - 6}" y2="{y}"/>
      </g>''')


def speech(x, y, w=36, h=22):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/>
        <path d="M {x + 8} {y + h} L {x + 4} {y + h + 6} L {x + 14} {y + h}"/>
      </g>''')


def bars(x, y, heights=(10, 18, 14), w=6, gap=4):
    out = ['<g>']
    for i, hh in enumerate(heights):
        bx = x + i*(w + gap)
        out.append(f'<rect x="{bx}" y="{y - hh}" width="{w}" height="{hh}"/>')
    out.append('</g>')
    return '\n        '.join(out)


def car(x, y, w=44, h=16):
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x} {y + h} L {x + 4} {y + 4} L {x + w*0.35} {y} L {x + w*0.65} {y} L {x + w - 4} {y + 4} L {x + w} {y + h} Z"/>
        <circle cx="{x + 10}" cy="{y + h}" r="4"/>
        <circle cx="{x + w - 10}" cy="{y + h}" r="4"/>
      </g>''')


def truck(x, y, w=60):
    return textwrap.dedent(f'''\
      <g>
        <rect x="{x}" y="{y - 20}" width="{w*0.6}" height="20"/>
        <rect x="{x + w*0.6}" y="{y - 14}" width="{w*0.4}" height="14"/>
        <circle cx="{x + 10}" cy="{y}" r="4"/>
        <circle cx="{x + w - 10}" cy="{y}" r="4"/>
      </g>''')


def sun(x, y, r=8):
    rays = []
    import math
    for i in range(8):
        a = i * math.pi / 4
        rays.append(f'<line x1="{x + math.cos(a)*r*1.4:.1f}" y1="{y + math.sin(a)*r*1.4:.1f}" x2="{x + math.cos(a)*r*2:.1f}" y2="{y + math.sin(a)*r*2:.1f}"/>')
    return f'<g><circle cx="{x}" cy="{y}" r="{r}"/>' + ''.join(rays) + '</g>'


def grid_lines(x1, y, x2, h=8):
    # Horizontal grid wires with little pylons.
    return textwrap.dedent(f'''\
      <g>
        <line x1="{x1}" y1="{y - h}" x2="{x2}" y2="{y - h}"/>
        <line x1="{x1}" y1="{y - h/2}" x2="{x2}" y2="{y - h/2}"/>
        <line x1="{x1}" y1="{y - h - 10}" x2="{x1}" y2="{y}"/>
        <line x1="{x2}" y1="{y - h - 10}" x2="{x2}" y2="{y}"/>
      </g>''')


def circular_arrow(x, y, r=18):
    return textwrap.dedent(f'''\
      <g>
        <path d="M {x + r} {y} A {r} {r} 0 1 1 {x - r*0.1} {y - r*0.99}"/>
        <path d="M {x - r*0.1 - 4} {y - r*0.99 + 2} L {x - r*0.1} {y - r*0.99} L {x - r*0.1 + 2} {y - r*0.99 - 5}"/>
      </g>''')


def coins(x, y, n=3):
    out = ['<g>']
    for i in range(n):
        out.append(f'<circle cx="{x + i*8}" cy="{y}" r="6"/>')
    out.append('</g>')
    return '\n        '.join(out)


def chain(x, y, n=4):
    out = ['<g>']
    for i in range(n):
        out.append(f'<ellipse cx="{x + i*10}" cy="{y}" rx="6" ry="4"/>')
    out.append('</g>')
    return '\n        '.join(out)


# ─── Scene builder ──────────────────────────────────────────────────────
def scene(*parts):
    body = '\n'.join(p for p in parts if p)
    return SVG_OPEN + body + '\n' + SVG_CLOSE


# Default dot pattern for every illustration
DOT_FIELD = stars([(30, 25), (120, 15), (240, 20), (260, 95), (20, 80), (210, 135)])


# ─── Illustrations per paper ────────────────────────────────────────────

# INDUSTRY (13 chapters) ───────────────────────────────────────────────
INDUSTRY = [
    # 1. 2026 Recap: calendar + factory
    scene(DOT_FIELD, ground(130),
          factory(30, 90), clock(200, 80), arc_arrow(80, 60, 180, 60, rise=20)),
    # 2. Circular economy frame: arrow loop + factory + house
    scene(DOT_FIELD, ground(130),
          factory(30, 80), house(180, 100), circular_arrow(130, 90, r=28)),
    # 3. Moerdijk intro: distillation column + tank
    scene(DOT_FIELD, ground(130),
          water_tank(30, 100, 50, 30),
          kiln(120, 70, 36, 60), factory(180, 90)),
    # 4. Analytical framework: document + chart bars
    scene(DOT_FIELD, ground(130), document(60, 70),
          bars(140, 120, heights=(20, 32, 24, 36)),
          speech(190, 60, w=50, h=30)),
    # 5. Case and method: person interviewing person
    scene(DOT_FIELD, ground(130),
          person(70, 130), person(170, 130),
          speech(90, 55, w=44, h=24),
          speech(150, 85, w=44, h=24)),
    # 6. Protected niche: fence around kiln
    scene(DOT_FIELD, ground(130),
          kiln(100, 70, 60, 60),
          # fence
          "<g><line x1='60' y1='130' x2='60' y2='95'/><line x1='60' y1='110' x2='200' y2='110'/><line x1='200' y1='130' x2='200' y2='95'/><line x1='80' y1='130' x2='80' y2='100'/><line x1='100' y1='130' x2='100' y2='100'/><line x1='120' y1='130' x2='120' y2='100'/><line x1='140' y1='130' x2='140' y2='100'/><line x1='160' y1='130' x2='160' y2='100'/><line x1='180' y1='130' x2='180' y2='100'/></g>"),
    # 7. Social map: network of people
    scene(DOT_FIELD,
          person(60, 120, scale=0.8),
          person(140, 60, scale=0.8),
          person(220, 120, scale=0.8),
          "<g><line x1='70' y1='95' x2='140' y2='65'/><line x1='140' y1='65' x2='220' y2='95'/><line x1='70' y1='110' x2='220' y2='110'/></g>"),
    # 8. Value map: coins + factory
    scene(DOT_FIELD, ground(130),
          factory(140, 90), coins(50, 115, n=4)),
    # 9. Value conflicts: two people + speech bubbles facing
    scene(DOT_FIELD, ground(130),
          person(60, 130), person(190, 130),
          speech(80, 50, w=50, h=30),
          speech(150, 50, w=50, h=30)),
    # 10. Limits: dashed box + question
    scene(DOT_FIELD,
          "<g><rect x='80' y='40' width='120' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    # 11. Policy: document with gavel
    scene(DOT_FIELD, ground(130),
          document(60, 60, w=50, h=60),
          "<g><rect x='160' y='90' width='70' height='8'/><line x1='195' y1='90' x2='185' y2='50'/><line x1='175' y1='60' x2='205' y2='40'/></g>"),
    # 12. Further research: magnifying glass + document
    scene(DOT_FIELD, ground(130),
          document(50, 60, w=60, h=60),
          "<g><circle cx='180' cy='70' r='22'/><line x1='196' y1='86' x2='220' y2='110'/></g>"),
    # 13. 2027 outlook: horizon arrow + sun
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10),
          arc_arrow(40, 110, 180, 60, rise=30)),
]

# E-MOBILITY (10 chapters) ─────────────────────────────────────────────
EMOBILITY = [
    scene(DOT_FIELD, ground(130),
          motorcycle(60, 125), motorcycle(130, 125), motorcycle(210, 125),
          clock(240, 60, r=10)),
    scene(DOT_FIELD, ground(130),
          scooter(50, 125), motorcycle(120, 125),
          swap_station(180, 80, 40, 46), person(240, 130, scale=0.8)),
    scene(DOT_FIELD, ground(130),
          swap_station(50, 80, 40, 46), person(100, 130, scale=0.9),
          motorcycle(170, 125), house(220, 100, w=50, h=30)),
    scene(DOT_FIELD, ground(130),
          document(30, 60), document(60, 60), document(90, 60),
          arc_arrow(130, 90, 230, 90, rise=10)),
    scene(DOT_FIELD, ground(130),
          person(60, 130), person(150, 130), motorcycle(220, 125),
          speech(80, 60, w=50, h=24)),
    scene(DOT_FIELD, ground(130),
          bars(40, 125, heights=(20, 36, 50, 40, 26), w=10, gap=6),
          motorcycle(200, 125)),
    scene(DOT_FIELD,
          "<g><rect x='70' y='40' width='140' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    scene(DOT_FIELD, ground(130),
          document(50, 60, w=60, h=60),
          motorcycle(170, 125), house(220, 100, w=40, h=28)),
    scene(DOT_FIELD, ground(130),
          "<g><circle cx='120' cy='70' r='22'/><line x1='136' y1='86' x2='160' y2='110'/></g>",
          motorcycle(200, 125)),
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10),
          motorcycle(60, 125), motorcycle(130, 125),
          arc_arrow(30, 110, 200, 70, rise=30)),
]

# AGRICULTURE (13 chapters) ────────────────────────────────────────────
AGRICULTURE = [
    scene(DOT_FIELD, ground(130),
          tree(60, 130), tree(90, 130), tree(120, 130),
          sun(220, 50, r=10), clock(240, 110, r=10)),
    scene(DOT_FIELD, ground(130),
          tree(60, 130), kiln(140, 85, 36, 45), tree(220, 130)),
    scene(DOT_FIELD, ground(130),
          kiln(50, 85, 36, 45), kiln(140, 85, 44, 45), factory(200, 95, w=60, h=35)),
    scene(DOT_FIELD, ground(130),
          document(40, 55, w=60, h=70),
          bars(130, 125, heights=(18, 30, 24, 36), w=8, gap=6),
          speech(210, 50, w=50, h=24)),
    scene(DOT_FIELD, ground(130),
          kiln(40, 85, 32, 45), kiln(110, 85, 40, 45), factory(190, 95, w=60, h=35)),
    scene(DOT_FIELD, ground(130),
          kiln(50, 85, 30, 45), person(100, 130, scale=0.9),
          tree(160, 130), tree(200, 130), tree(240, 130)),
    scene(DOT_FIELD, ground(130),
          kiln(60, 70, 48, 60),
          person(150, 130, scale=0.9), document(200, 70)),
    scene(DOT_FIELD, ground(130),
          factory(30, 85, w=90, h=45),
          water_tank(150, 100, 50, 30),
          kiln(220, 85, 36, 45)),
    scene(DOT_FIELD, ground(130),
          kiln(30, 90, 30, 40), kiln(80, 90, 36, 40), factory(150, 95, w=90, h=35)),
    scene(DOT_FIELD,
          "<g><rect x='70' y='40' width='140' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    scene(DOT_FIELD, ground(130),
          document(60, 55, w=60, h=70),
          "<g><rect x='160' y='90' width='70' height='8'/><line x1='195' y1='90' x2='185' y2='50'/><line x1='175' y1='60' x2='205' y2='40'/></g>"),
    scene(DOT_FIELD, ground(130),
          document(40, 60, w=60, h=60),
          "<g><circle cx='180' cy='70' r='22'/><line x1='196' y1='86' x2='220' y2='110'/></g>"),
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10),
          tree(60, 130), tree(100, 130),
          arc_arrow(30, 110, 200, 70, rise=30)),
]

# ENERGY & WATER (10 chapters) ──────────────────────────────────────────
ENERGY = [
    scene(DOT_FIELD, ground(130),
          wind_turbine(60, 130, h=70),
          solar_panel(130, 125, w=50, h=22),
          house(220, 100, w=50, h=30),
          clock(250, 50, r=10)),
    scene(DOT_FIELD, ground(130),
          house(50, 100, w=50, h=30),
          pump(140, 130), kiosk(190, 102, w=50, h=28)),
    scene(DOT_FIELD, ground(130),
          kiosk(60, 100, w=60, h=30),
          person(150, 130, scale=0.9),
          phone(200, 85, w=18, h=32)),
    scene(DOT_FIELD, ground(130),
          document(50, 55, w=50, h=70),
          bars(140, 125, heights=(18, 28, 20, 34), w=8, gap=6),
          speech(220, 55, w=44, h=24)),
    scene(DOT_FIELD, ground(130),
          kiosk(60, 100, w=50, h=30), person(140, 130, scale=0.9),
          phone(190, 85, w=18, h=32), person(240, 130, scale=0.9)),
    scene(DOT_FIELD, ground(130),
          bars(40, 125, heights=(28, 38, 24, 46, 30), w=10, gap=6),
          phone(210, 85, w=18, h=32)),
    scene(DOT_FIELD,
          "<g><rect x='70' y='40' width='140' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    scene(DOT_FIELD, ground(130),
          document(50, 60, w=60, h=60),
          "<g><rect x='160' y='90' width='70' height='8'/><line x1='195' y1='90' x2='185' y2='50'/><line x1='175' y1='60' x2='205' y2='40'/></g>"),
    scene(DOT_FIELD, ground(130),
          "<g><circle cx='120' cy='70' r='22'/><line x1='136' y1='86' x2='160' y2='110'/></g>",
          pump(200, 130)),
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10),
          wind_turbine(70, 130, h=60), solar_panel(150, 125, w=40, h=18),
          arc_arrow(30, 110, 200, 70, rise=30)),
]

# AI (10 chapters) ──────────────────────────────────────────────────────
AI = [
    scene(DOT_FIELD, ground(130),
          "<g><rect x='40' y='80' width='60' height='50'/><rect x='50' y='90' width='40' height='8'/><rect x='50' y='104' width='40' height='8'/><rect x='50' y='118' width='40' height='8'/></g>",
          phone(140, 85, w=18, h=32),
          clock(230, 60, r=10)),
    scene(DOT_FIELD, ground(130),
          "<g><rect x='40' y='80' width='60' height='50'/><rect x='50' y='90' width='40' height='8'/><rect x='50' y='104' width='40' height='8'/><rect x='50' y='118' width='40' height='8'/></g>",
          arc_arrow(110, 105, 190, 105, rise=25),
          factory(200, 95, w=60, h=35)),
    scene(DOT_FIELD, ground(130),
          person(50, 130, scale=0.9), person(100, 130, scale=0.9),
          person(150, 130, scale=0.9), person(200, 130, scale=0.9),
          speech(80, 55, w=50, h=24)),
    scene(DOT_FIELD, ground(130),
          document(40, 60, w=50, h=65),
          bars(120, 125, heights=(16, 28, 22, 34, 24), w=8, gap=4),
          "<g><rect x='210' y='80' width='50' height='50'/></g>"),
    scene(DOT_FIELD, ground(130),
          person(60, 130, scale=0.9), document(110, 70),
          person(170, 130, scale=0.9), speech(200, 55, w=50, h=24)),
    scene(DOT_FIELD, ground(130),
          bars(40, 125, heights=(20, 36, 50, 42, 28), w=10, gap=6),
          "<g><rect x='200' y='80' width='50' height='50'/></g>"),
    scene(DOT_FIELD,
          "<g><rect x='70' y='40' width='140' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    scene(DOT_FIELD, ground(130),
          document(50, 60, w=60, h=60),
          "<g><rect x='160' y='90' width='70' height='8'/><line x1='195' y1='90' x2='185' y2='50'/><line x1='175' y1='60' x2='205' y2='40'/></g>"),
    scene(DOT_FIELD, ground(130),
          "<g><circle cx='120' cy='70' r='22'/><line x1='136' y1='86' x2='160' y2='110'/></g>",
          "<g><rect x='190' y='85' width='60' height='45'/></g>"),
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10),
          "<g><rect x='40' y='80' width='60' height='50'/></g>",
          arc_arrow(110, 110, 200, 70, rise=25)),
]

# FINANCE (14 chapters) ─────────────────────────────────────────────────
FINANCE = [
    scene(DOT_FIELD, ground(130),
          coins(40, 115, n=4), phone(130, 85, w=18, h=32),
          clock(230, 60, r=10)),
    scene(DOT_FIELD, ground(130),
          coins(40, 115, n=4), lock(150, 95), document(200, 60)),
    scene(DOT_FIELD, ground(130),
          phone(50, 85, w=18, h=32), motorcycle(130, 125),
          solar_panel(200, 125, w=40, h=18)),
    scene(DOT_FIELD, ground(130),
          document(40, 60, w=50, h=65),
          bars(120, 125, heights=(18, 28, 20, 34), w=8, gap=6),
          speech(210, 55, w=50, h=24)),
    scene(DOT_FIELD, ground(130),
          solar_panel(40, 125, w=36, h=18), motorcycle(110, 125),
          pump(170, 130), kiln(220, 85, 30, 45)),
    scene(DOT_FIELD, ground(130),
          solar_panel(60, 125, w=50, h=24), house(160, 100, w=60, h=30),
          phone(240, 85, w=18, h=32)),
    scene(DOT_FIELD, ground(130),
          motorcycle(50, 125), motorcycle(120, 125), motorcycle(190, 125),
          phone(240, 85, w=18, h=32)),
    scene(DOT_FIELD, ground(130),
          pump(50, 130), kiosk(100, 100, w=50, h=30),
          phone(180, 85, w=18, h=32), person(240, 130, scale=0.9)),
    scene(DOT_FIELD, ground(130),
          kiln(60, 85, 36, 45), house(130, 100, w=50, h=30),
          person(220, 130, scale=0.9)),
    scene(DOT_FIELD, ground(130),
          solar_panel(30, 125, w=36, h=18), motorcycle(90, 125),
          pump(150, 130), kiln(200, 85, 30, 45)),
    scene(DOT_FIELD, ground(130),
          bars(40, 125, heights=(20, 28, 36, 44, 30, 22), w=8, gap=5),
          phone(220, 85, w=18, h=32)),
    scene(DOT_FIELD,
          "<g><rect x='70' y='40' width='140' height='80' stroke-dasharray='4 4'/></g>",
          "<g><text x='130' y='90' font-family='serif' font-size='40' stroke='none' fill='currentColor'>?</text></g>"),
    scene(DOT_FIELD, ground(130),
          document(50, 60, w=60, h=60),
          "<g><rect x='160' y='90' width='70' height='8'/><line x1='195' y1='90' x2='185' y2='50'/><line x1='175' y1='60' x2='205' y2='40'/></g>"),
    scene(DOT_FIELD, ground(130),
          sun(220, 60, r=10), coins(40, 115, n=3),
          phone(140, 85, w=18, h=32),
          arc_arrow(30, 108, 200, 70, rise=28)),
]


PAPERS = [
    ('paper-industry-02-values-in-the-niche', INDUSTRY),
    ('paper-e-mobility-01-anatomy-of-the-switch', EMOBILITY),
    ('paper-agriculture-03-biochar-at-three-scales', AGRICULTURE),
    ('paper-energy-04-water-at-the-household-meter', ENERGY),
    ('paper-ai-05-absorbing-not-deploying', AI),
    ('paper-study-02-asset-switch-economy', FINANCE),
]


def main():
    for slug, scenes in PAPERS:
        for i, svg in enumerate(scenes, start=1):
            svg_path = OUT / f'{slug}-{i:02d}.svg'
            svg_path.write_text(svg, encoding='utf-8')
            pdf_path = OUT / f'{slug}-{i:02d}.pdf'
            r = subprocess.run(
                ['rsvg-convert', '-f', 'pdf', '-w', '800',
                 '--stylesheet', '/dev/stdin',
                 str(svg_path), '-o', str(pdf_path)],
                input=f'svg {{ color: {INK}; }}', text=True, capture_output=True,
            )
            if r.returncode != 0:
                print(f'  FAILED {svg_path.name}: {r.stderr.strip()}')
            else:
                print(f'  wrote {pdf_path.name}')
    print(f'\nDone. Wrote {sum(len(s) for _,s in PAPERS)} illustrations.')


if __name__ == '__main__':
    main()
