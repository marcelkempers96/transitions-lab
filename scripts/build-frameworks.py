#!/usr/bin/env python3
"""Generate framework / cycle / process diagrams for the six 2026 Reports.

These are the Lab's analytical-framework diagrams: Strategic Niche
Management, Quadruple Helix, Multi-Level Perspective, binding-constraint
tree, PAYG asset-switch flywheel, deployment-vs-absorption iceberg, etc.
Rendered as navy single-stroke SVG in the same house style as the
chapter-illustration library.

Output: assets/papers/frameworks/<paper-slug>-fw-NN.{svg,pdf}
"""
from __future__ import annotations
import pathlib, subprocess, math

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'papers' / 'frameworks'
OUT.mkdir(parents=True, exist_ok=True)

INK = '#1F3A60'
SUN = '#E2A93B'

W, H = 560, 360

SVG_OPEN = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
    'fill="none" stroke="currentColor" stroke-width="1.5" '
    'stroke-linecap="round" stroke-linejoin="round" '
    'font-family="IBM Plex Sans, Hanken Grotesk, sans-serif">\n'
)
SVG_CLOSE = '</svg>\n'


# ─── Primitives ─────────────────────────────────────────────────────────
def _xml(s: str) -> str:
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def label(x, y, text, size=11, weight='bold', anchor='middle', fill='currentColor'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" stroke="none" fill="{fill}">{_xml(text)}</text>')


def tag(x, y, text, size=8):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="700" '
            f'letter-spacing="1.3" text-anchor="middle" '
            f'stroke="none" fill="{INK}" font-family="IBM Plex Mono, monospace">'
            f'{_xml(text.upper())}</text>')


def wrapped(x, y, lines, size=10, lh=13, anchor='middle', weight='400', fill='currentColor'):
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x}" y="{y + i*lh}" font-size="{size}" font-weight="{weight}" '
                   f'text-anchor="{anchor}" stroke="none" fill="{fill}">{_xml(ln)}</text>')
    return '\n'.join(out)


def circle(cx, cy, r, fill='none', stroke_w=1.5):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="currentColor" stroke-width="{stroke_w}"/>'


def rect(x, y, w, h, fill='none', stroke_w=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="currentColor" stroke-width="{stroke_w}"/>'


def filled_rect(x, y, w, h, color=SUN, opacity=0.18):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color}" fill-opacity="{opacity}" stroke="none"/>'


def line(x1, y1, x2, y2, dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{d}/>'


def arrow(x1, y1, x2, y2, curved=False, mid_rise=0):
    """Line with an arrowhead at (x2,y2)."""
    if curved:
        mx = (x1 + x2) / 2
        my = min(y1, y2) - mid_rise
        path = f'<path d="M {x1} {y1} Q {mx} {my} {x2} {y2}"/>'
    else:
        path = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'
    # Arrowhead
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    # perpendicular
    px, py = -uy, ux
    head_len = 7
    head_w = 4
    bx = x2 - ux * head_len
    by = y2 - uy * head_len
    h1x = bx + px * head_w
    h1y = by + py * head_w
    h2x = bx - px * head_w
    h2y = by - py * head_w
    head = f'<path d="M {h1x:.1f} {h1y:.1f} L {x2} {y2} L {h2x:.1f} {h2y:.1f}"/>'
    return path + head


def arc_arrow(cx, cy, r, start_deg, end_deg, clockwise=True):
    """Arc segment with an arrowhead at its endpoint."""
    sa = math.radians(start_deg)
    ea = math.radians(end_deg)
    x1 = cx + r*math.cos(sa); y1 = cy + r*math.sin(sa)
    x2 = cx + r*math.cos(ea); y2 = cy + r*math.sin(ea)
    large = 1 if abs(end_deg - start_deg) > 180 else 0
    sweep = 1 if clockwise else 0
    arc = f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} {sweep} {x2:.1f} {y2:.1f}"/>'
    # Arrowhead tangent to circle at (x2,y2)
    # tangent dir perpendicular to radius
    tx = -math.sin(ea) * (1 if clockwise else -1)
    ty =  math.cos(ea) * (1 if clockwise else -1)
    head_len = 8
    head_w = 5
    bx = x2 - tx * head_len
    by = y2 - ty * head_len
    # perp
    px, py = -ty, tx
    h1x = bx + px*head_w; h1y = by + py*head_w
    h2x = bx - px*head_w; h2y = by - py*head_w
    head = f'<path d="M {h1x:.1f} {h1y:.1f} L {x2:.1f} {y2:.1f} L {h2x:.1f} {h2y:.1f}"/>'
    return arc + head


# ─── Framework diagrams ────────────────────────────────────────────────

def scene(*parts):
    return SVG_OPEN + '\n'.join(p for p in parts if p) + '\n' + SVG_CLOSE


# ─── INDUSTRY ───────────────────────────────────────────────────────────

def industry_fw_01_circular_loop():
    """The circular economy loop."""
    cx, cy, r = W/2, H/2 + 20, 120
    nodes = [
        (cx, cy - r, 'EXTRACTION', 'Raw materials'),
        (cx + r*math.cos(math.radians(-18)), cy + r*math.sin(math.radians(-18)), 'PRODUCTION', 'Design & make'),
        (cx + r*math.cos(math.radians(54)), cy + r*math.sin(math.radians(54)), 'USE', 'Products in service'),
        (cx + r*math.cos(math.radians(126)), cy + r*math.sin(math.radians(126)), 'RECOVERY', 'Collect & sort'),
        (cx + r*math.cos(math.radians(198)), cy + r*math.sin(math.radians(198)), 'SECONDARY', 'Materials re-enter'),
    ]
    parts = [label(W/2, 30, 'The circular economy loop', size=14),
             label(W/2, 50, 'Why materials returning to production is the whole point', size=10, weight='400', fill=INK)]
    # arcs between nodes
    for i in range(5):
        a1 = -90 + i*72
        a2 = -90 + (i+1)*72
        parts.append(arc_arrow(cx, cy, r, a1+8, a2-8, clockwise=True))
    # nodes
    for x, y, t, sub in nodes:
        parts.append(circle(x, y, 32, fill='#F6F5F2'))
        parts.append(label(x, y, t, size=9))
        parts.append(label(x, y+12, sub, size=8, weight='400', fill=INK))
    # centre
    parts.append(label(cx, cy, 'VALUE', size=12, weight='bold'))
    parts.append(label(cx, cy+14, 'kept in use', size=9, weight='400', fill=INK))
    return scene(*parts)


def industry_fw_02_snm():
    """Strategic Niche Management — three functions."""
    parts = [label(W/2, 30, 'Strategic niche management', size=14),
             label(W/2, 50, "The niche's three functions (Kemp, Schot & Hoogma 1998)", size=10, weight='400', fill=INK)]
    nodes = [
        (W*0.22, H*0.5, 'EXPECTATIONS', 'Shared, specific,', 'high-quality'),
        (W*0.50, H*0.42, 'NETWORKS', 'Deep, broad,', 'resourceful'),
        (W*0.78, H*0.5, 'LEARNING', 'First + second order', '(assumptions as well'),
    ]
    for x, y, t, l1, l2 in nodes:
        parts.append(circle(x, y, 50, fill='#F6F5F2'))
        parts.append(label(x, y-3, t, size=10))
        parts.append(label(x, y+12, l1, size=8.5, weight='400', fill=INK))
        parts.append(label(x, y+23, l2, size=8.5, weight='400', fill=INK))
    # connecting arrows between
    parts.append(arrow(W*0.22+50, H*0.5, W*0.5-50, H*0.42, curved=True, mid_rise=25))
    parts.append(arrow(W*0.5+50, H*0.42, W*0.78-50, H*0.5, curved=True, mid_rise=25))
    parts.append(arrow(W*0.78-50, H*0.5+40, W*0.22+50, H*0.5+40, curved=True, mid_rise=-30))
    # outcome box
    parts.append(rect(W*0.3, H*0.78, W*0.4, 46))
    parts.append(filled_rect(W*0.3, H*0.78, W*0.4, 46, color=SUN, opacity=0.14))
    parts.append(label(W/2, H*0.78 + 16, 'PROTECTED NICHE', size=10))
    parts.append(label(W/2, H*0.78 + 30, 'from which the technology can mature', size=8.5, weight='400', fill=INK))
    # downward arrows
    parts.append(arrow(W*0.22, H*0.5+50, W*0.35, H*0.78))
    parts.append(arrow(W*0.5, H*0.42+50, W*0.5, H*0.78))
    parts.append(arrow(W*0.78, H*0.5+50, W*0.65, H*0.78))
    return scene(*parts)


def industry_fw_03_quadruple_helix():
    """Quadruple Helix model for innovation systems."""
    cx, cy, r = W/2, H/2 + 20, 70
    offsets = [
        (0, -40, 'INDUSTRY', 'Firms, suppliers,', 'off-takers'),
        (65, 15, 'ACADEMIA', 'Universities,', 'research institutes'),
        (-65, 15, 'GOVERNMENT', 'Policy, permits,', 'procurement'),
        (0, 70, 'CIVIL SOCIETY', 'Communities,', 'NGOs, media'),
    ]
    parts = [label(W/2, 30, 'Quadruple Helix', size=14),
             label(W/2, 50, 'Co-innovation across four social spheres (Carayannis & Campbell 2009)', size=10, weight='400', fill=INK)]
    colors = ['#1F3A60', '#E2A93B', '#9C3718', '#1D473A']
    for (dx, dy, t, l1, l2), col in zip(offsets, colors):
        parts.append(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="1.8"/>')
    for (dx, dy, t, l1, l2), col in zip(offsets, colors):
        tx, ty = cx+dx, cy+dy + (-r-6 if dy<0 else r+22 if dy>0 and abs(dx)<10 else 0)
        if dy == 15: ty = cy+dy
        if dy == -40: ty = cy+dy-r-5
        if dy == 70: ty = cy+dy+r+22
        if dy == 15: ty = cy+dy;
        parts.append(label(tx, ty, t, size=10))
        if dy == -40:
            parts.append(label(tx, ty+12, l1, size=8.5, weight='400', fill=INK))
            parts.append(label(tx, ty+22, l2, size=8.5, weight='400', fill=INK))
        elif dy == 70:
            parts.append(label(tx, ty+12, l1, size=8.5, weight='400', fill=INK))
            parts.append(label(tx, ty+22, l2, size=8.5, weight='400', fill=INK))
    # left and right text boxes
    parts.append(label(cx-105, cy+15, 'GOVERNMENT', size=10, anchor='end'))
    parts.append(label(cx-105, cy+27, 'Policy, permits,', size=8.5, weight='400', anchor='end', fill=INK))
    parts.append(label(cx-105, cy+37, 'procurement', size=8.5, weight='400', anchor='end', fill=INK))
    parts.append(label(cx+105, cy+15, 'ACADEMIA', size=10, anchor='start'))
    parts.append(label(cx+105, cy+27, 'Universities,', size=8.5, weight='400', anchor='start', fill=INK))
    parts.append(label(cx+105, cy+37, 'research institutes', size=8.5, weight='400', anchor='start', fill=INK))
    parts.append(label(cx, cy+15, 'INNOVATION', size=10))
    return scene(*parts)


# ─── E-MOBILITY ─────────────────────────────────────────────────────────

def emob_fw_01_six_decisions():
    """The 'switch as six decisions' funnel."""
    steps = [
        ('TRIGGER', 'Has petrol cost risen past my', "weekly saving threshold?"),
        ('INFORMATION', 'Do I know what an electric', 'bike actually costs?'),
        ('FINANCING', 'Can I access a PAYG loan', 'at acceptable terms?'),
        ('CHARGING', 'Is there a swap station on', 'my route?'),
        ('TRIAL', 'Can I ride one before buying?'),
        ('COMMITMENT', 'Do I sign the loan contract?'),
    ]
    parts = [label(W/2, 28, 'The switch as six decisions', size=14),
             label(W/2, 48, "Nairobi fieldwork, 2026 (n = 23 riders)", size=10, weight='400', fill=INK)]
    bw = 420
    bh = 36
    bx = (W - bw) / 2
    gap = 8
    for i, (name, q1, *q2) in enumerate(steps):
        y = 70 + i*(bh+gap)
        # trapezoid — narrower further down to look like a funnel
        shrink = i * 15
        parts.append(filled_rect(bx+shrink, y, bw-shrink*2, bh, color=SUN, opacity=0.15))
        parts.append(rect(bx+shrink, y, bw-shrink*2, bh))
        parts.append(label(bx+16+shrink, y+15, name, size=9, anchor='start'))
        parts.append(label(bx+16+shrink, y+28, q1 + (' ' + ' '.join(q2) if q2 else ''), size=8.5, weight='400', anchor='start', fill=INK))
        if i < 5:
            arrow_y = y + bh + 1
            parts.append(arrow(W/2, arrow_y, W/2, arrow_y+6))
    # Right-side drop-off labels
    labels_drops = ['68% fall out here', '42% fall out here', '31%', '18%', '11%', 'SIGN']
    for i, dr in enumerate(labels_drops):
        y = 70 + i*(bh+gap) + 20
        parts.append(label(bx+bw+10, y, dr, size=8.5, anchor='start', fill=INK))
    return scene(*parts)


def emob_fw_02_asset_switch_loop():
    """PAYG asset-switch flywheel."""
    cx, cy, r = W/2, H/2+20, 110
    nodes = [
        (0, 'OPERATOR', 'Delivers bike +', 'swap service'),
        (60, 'RIDER', 'Pays per week', 'from earnings'),
        (120, 'DATA', 'Platform records', 'use + repayment'),
        (180, 'CREDIT', 'Portfolio graded', 'and securitised'),
        (240, 'INVESTOR', 'Buys notes,', 'releases capital'),
        (300, 'NEW BIKES', 'Reinvested in', 'next cohort'),
    ]
    parts = [label(W/2, 30, 'The asset-switch flywheel', size=14),
             label(W/2, 50, 'How PAYG repayment data compounds into scale', size=10, weight='400', fill=INK)]
    for ang_deg, t, l1, l2 in nodes:
        a = math.radians(-90 + ang_deg)
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        parts.append(circle(x, y, 32, fill='#F6F5F2'))
        parts.append(label(x, y, t, size=9))
        parts.append(label(x, y+13, l1, size=8, weight='400', fill=INK))
        parts.append(label(x, y+22, l2, size=8, weight='400', fill=INK))
    # arcs
    for i in range(6):
        a1 = -90 + i*60
        a2 = -90 + (i+1)*60
        parts.append(arc_arrow(cx, cy, r, a1+8, a2-8, clockwise=True))
    parts.append(label(cx, cy, 'FLYWHEEL', size=11))
    parts.append(label(cx, cy+14, 'repayment → credit', size=9, weight='400', fill=INK))
    return scene(*parts)


def emob_fw_03_switch_cost_frame():
    """Switch-cost framework: four quadrants."""
    parts = [label(W/2, 28, 'Switch-cost framework', size=14),
             label(W/2, 48, 'Rider-side decisions × asset characteristics', size=10, weight='400', fill=INK)]
    # 2x2 grid
    ox, oy = 110, 90
    gw, gh = 340, 220
    # frame
    parts.append(rect(ox, oy, gw, gh))
    parts.append(line(ox+gw/2, oy, ox+gw/2, oy+gh))
    parts.append(line(ox, oy+gh/2, ox+gw, oy+gh/2))
    # quadrant labels
    quads = [
        ('LOW COST', 'LOW RISK', 'Easy switch', 'Phones, PAYG solar'),
        ('HIGH COST', 'LOW RISK', 'Rational switch', 'Electric motorcycles'),
        ('LOW COST', 'HIGH RISK', 'Avoided switch', 'Water platforms'),
        ('HIGH COST', 'HIGH RISK', 'Blocked switch', 'Grid connection'),
    ]
    coords = [(ox+gw*0.25, oy+gh*0.25), (ox+gw*0.75, oy+gh*0.25),
              (ox+gw*0.25, oy+gh*0.75), (ox+gw*0.75, oy+gh*0.75)]
    for (cx_, cy_), (c, r_, verdict, ex) in zip(coords, quads):
        parts.append(label(cx_, cy_-24, c + ' · ' + r_, size=8))
        parts.append(label(cx_, cy_-6, verdict, size=11))
        parts.append(label(cx_, cy_+14, ex, size=9, weight='400', fill=INK))
    # axis labels
    parts.append(label(ox + gw/2, oy - 10, '← low switch cost        high switch cost →', size=9, weight='400', fill=INK))
    parts.append(f'<text x="{ox - 12}" y="{oy + gh/2}" font-size="9" font-weight="400" stroke="none" fill="{INK}" '
                 f'transform="rotate(-90 {ox - 12} {oy + gh/2})" text-anchor="middle">← low risk        high risk →</text>')
    return scene(*parts)


# ─── AGRICULTURE ────────────────────────────────────────────────────────

def agri_fw_01_three_scales():
    """Three-scale biochar comparison."""
    parts = [label(W/2, 28, 'Three scales, one chemistry', size=14),
             label(W/2, 48, 'Biochar production from smallholder to industrial', size=10, weight='400', fill=INK)]
    cols = [
        ('SMALLHOLDER', 'Lombok', '30–80 kg/run', 'Farmer-vendor', 'Information asymmetry'),
        ('PILOT', 'Charcotec / Moerdijk', 'Tonne batches', 'B2B contracts', 'Energy-subsidy base'),
        ('INDUSTRIAL', 'Waste4ME / Moerdijk', 't/hr continuous', 'Industrial off-take', 'End-of-waste classification'),
    ]
    cw = 160
    cx_start = (W - cw*3 - 40) / 2
    for i, (name, loc, scale, buyer, constraint) in enumerate(cols):
        cx = cx_start + i*(cw+20)
        parts.append(rect(cx, 80, cw, 240))
        parts.append(filled_rect(cx, 80, cw, 30, color=SUN, opacity=0.2))
        parts.append(label(cx+cw/2, 100, name, size=10))
        parts.append(label(cx+cw/2, 130, loc, size=9.5))
        parts.append(line(cx+20, 142, cx+cw-20, 142))
        parts.append(label(cx+cw/2, 158, 'Scale', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 172, scale, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 186, cx+cw-20, 186))
        parts.append(label(cx+cw/2, 202, 'Transaction', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 216, buyer, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 230, cx+cw-20, 230))
        parts.append(label(cx+cw/2, 246, 'Binding constraint', size=8, weight='700', fill=INK))
        wrapped_lines = []
        words = constraint.split()
        chunk = []
        for w in words:
            chunk.append(w)
            if sum(len(c) for c in chunk) > 18:
                wrapped_lines.append(' '.join(chunk)); chunk = []
        if chunk: wrapped_lines.append(' '.join(chunk))
        for j, ln in enumerate(wrapped_lines):
            parts.append(label(cx+cw/2, 260 + j*12, ln, size=9.5, weight='400', fill=INK))
    return scene(*parts)


def agri_fw_02_binding_constraint():
    """Binding-constraint lens: cascade of screening questions."""
    parts = [label(W/2, 28, 'The binding-constraint lens', size=14),
             label(W/2, 48, 'Four screening questions (Rodrik, Hausmann, Velasco 2005 — adapted)', size=10, weight='400', fill=INK)]
    steps = [
        ('1. PRESENT?',    'Is the constraint present at the relevant scale?'),
        ('2. SUFFICIENT?', 'Would removing it change uptake by 20%+?'),
        ('3. UPSTREAM?',   'Does it sit upstream of observed symptoms?'),
        ('4. UNRELAXED?',  'Would actors leave it in place without help?'),
    ]
    bw = 420; bh = 44; bx = (W-bw)/2
    for i, (n, q) in enumerate(steps):
        y = 80 + i*(bh+14)
        parts.append(filled_rect(bx, y, bw, bh, color=SUN, opacity=0.14))
        parts.append(rect(bx, y, bw, bh))
        parts.append(label(bx+16, y+18, n, size=10, anchor='start'))
        parts.append(label(bx+16, y+34, q, size=9.5, weight='400', anchor='start', fill=INK))
        # YES/NO arrows
        if i < 3:
            parts.append(arrow(bx + bw/2, y+bh+1, bx+bw/2, y+bh+12))
            parts.append(label(bx+bw/2+22, y+bh+9, 'YES', size=8.5, weight='700', anchor='start', fill=INK))
        parts.append(f'<path d="M {bx+bw+6} {y+bh/2} L {bx+bw+20} {y+bh/2}"/>')
        parts.append(label(bx+bw+40, y+bh/2+4, 'NO → not binding', size=9, weight='400', anchor='start', fill=INK))
    parts.append(label(W/2, 320, '⟶ Only a candidate that passes all four is the binding constraint', size=10, weight='400', fill=INK))
    return scene(*parts)


def agri_fw_03_aggregation_toc():
    """Theory of change for smallholder cooperative aggregation."""
    parts = [label(W/2, 28, 'Theory of change: smallholder cooperative aggregation', size=14),
             label(W/2, 48, "Inputs → activities → outputs → outcomes → impact", size=10, weight='400', fill=INK)]
    cols = [
        ('INPUTS', 'Lab + Pyropower', 'Farmers\' association', 'MRV protocol'),
        ('ACTIVITIES', 'Co-design', 'Kiln metering', 'Training'),
        ('OUTPUTS', 'Certified biochar', 'Verified carbon', 'Pooled data'),
        ('OUTCOMES', 'Per-tonne cost ↓', 'Buyer trust ↑', 'SACCO credit'),
        ('IMPACT', 'Smallholder', 'participation at', 'carbon-market scale'),
    ]
    cw = (W - 60) / 5
    cx0 = 30
    for i, col in enumerate(cols):
        cx = cx0 + i*cw
        parts.append(filled_rect(cx+6, 80, cw-12, 44, color=SUN, opacity=0.20))
        parts.append(rect(cx+6, 80, cw-12, 44))
        parts.append(label(cx+cw/2, 108, col[0], size=10))
        # content lines
        for j, line_text in enumerate(col[1:]):
            parts.append(label(cx+cw/2, 160 + j*20, line_text, size=10, weight='400', fill=INK))
        if i < len(cols)-1:
            parts.append(arrow(cx+cw-6, 102, cx+cw+6, 102))
    return scene(*parts)


# ─── ENERGY & WATER ────────────────────────────────────────────────────

def energy_fw_01_platform_loop():
    """Platform-mediated transparency loop."""
    cx, cy, r = W/2, H/2+15, 95
    nodes = [
        (-90, 'BUYER',    'Opens comparator', 'before fetching'),
        (-18, 'PRICE',    'Posted by', 'nearest kiosks'),
        (54,  'DECISION', 'Which kiosk,', 'how many jerrycans'),
        (126, 'VERIFY',   'Buyer confirms', 'posted price on arrival'),
        (198, 'FEED',     'Utility receives', 'parallel evidence'),
    ]
    parts = [label(W/2, 30, 'Platform-mediated transparency loop', size=14),
             label(W/2, 50, 'MiMaji in Nairobi', size=10, weight='400', fill=INK)]
    for ang, t, l1, l2 in nodes:
        a = math.radians(ang)
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        parts.append(circle(x, y, 36, fill='#F6F5F2'))
        parts.append(label(x, y, t, size=9.5))
        parts.append(label(x, y+13, l1, size=8.3, weight='400', fill=INK))
        parts.append(label(x, y+22, l2, size=8.3, weight='400', fill=INK))
    for i in range(5):
        a1 = -90 + i*72
        a2 = -90 + (i+1)*72
        parts.append(arc_arrow(cx, cy, r, a1+10, a2-10, clockwise=True))
    parts.append(label(cx, cy, 'PRICE', size=10))
    parts.append(label(cx, cy+13, 'transparency', size=9, weight='400', fill=INK))
    return scene(*parts)


def energy_fw_02_meter_boundary():
    """Utility-meter boundary diagram."""
    parts = [label(W/2, 28, 'The utility-meter boundary', size=14),
             label(W/2, 48, 'What sits beyond the measured economy', size=10, weight='400', fill=INK)]
    # Formal side (left, cobalt)
    parts.append(filled_rect(40, 80, 220, 230, color=INK, opacity=0.12))
    parts.append(rect(40, 80, 220, 230))
    parts.append(label(150, 100, 'FORMAL (metered)', size=10))
    parts.append(label(150, 130, '· Utility', size=9.5, anchor='middle', weight='400', fill=INK))
    parts.append(label(150, 148, '· Tariff regulation', size=9.5, weight='400', fill=INK))
    parts.append(label(150, 166, '· Volumetric data', size=9.5, weight='400', fill=INK))
    parts.append(label(150, 184, '· Audit trail', size=9.5, weight='400', fill=INK))
    parts.append(label(150, 210, 'What the regulator sees', size=9, weight='700', fill=INK))
    # Informal side (right, coral)
    parts.append(filled_rect(300, 80, 220, 230, color=SUN, opacity=0.15))
    parts.append(rect(300, 80, 220, 230))
    parts.append(label(410, 100, 'INFORMAL (unmetered)', size=10))
    parts.append(label(410, 130, '· Kiosks, vendors', size=9.5, weight='400', fill=INK))
    parts.append(label(410, 148, '· Negotiated price', size=9.5, weight='400', fill=INK))
    parts.append(label(410, 166, '· No continuous data', size=9.5, weight='400', fill=INK))
    parts.append(label(410, 184, '· Word-of-mouth', size=9.5, weight='400', fill=INK))
    parts.append(label(410, 210, 'What the regulator cannot see', size=9, weight='700', fill=INK))
    # boundary
    parts.append(line(280, 80, 280, 310, dash=True))
    parts.append(label(280, 70, 'METER BOUNDARY', size=8.5))
    # arrows showing platform bridging
    parts.append(arrow(260, 260, 300, 260, curved=True, mid_rise=-15))
    parts.append(label(280, 290, 'Platform-mediated', size=9, weight='700', fill=INK))
    parts.append(label(280, 302, 'parallel evidence feed', size=8.5, weight='400', fill=INK))
    return scene(*parts)


def energy_fw_03_three_modalities():
    """Three water delivery modalities."""
    parts = [label(W/2, 28, 'Three water delivery modalities', size=14),
             label(W/2, 48, 'Capex vs per-m³ cost to household', size=10, weight='400', fill=INK)]
    cols = [
        ('HOME CONNECTION', 'USD 450–900', 'USD 0.3–0.8/m³', 'Lowest cost; highest capex'),
        ('MINI-GRID', 'USD 30–120k per 50–500 HH', 'USD 1.5–3/m³', 'Middle path; pre-paid meters'),
        ('KIOSK', 'USD 3–15k per kiosk', 'USD 2.5–8/m³', 'Low capex; high retail cost'),
    ]
    cw = 160
    cx0 = (W - cw*3 - 40) / 2
    for i, (name, capex, unit, note) in enumerate(cols):
        cx = cx0 + i*(cw+20)
        parts.append(rect(cx, 80, cw, 240))
        parts.append(filled_rect(cx, 80, cw, 30, color=SUN, opacity=0.2))
        parts.append(label(cx+cw/2, 100, name, size=10))
        parts.append(label(cx+cw/2, 130, 'Capex', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 146, capex, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 162, cx+cw-20, 162))
        parts.append(label(cx+cw/2, 180, 'Unit cost to HH', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 196, unit, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 212, cx+cw-20, 212))
        wrap = []
        words = note.split()
        chunk = []
        for w in words:
            chunk.append(w)
            if sum(len(c) for c in chunk) > 20:
                wrap.append(' '.join(chunk)); chunk = []
        if chunk: wrap.append(' '.join(chunk))
        for j, ln in enumerate(wrap):
            parts.append(label(cx+cw/2, 236 + j*14, ln, size=9, weight='400', fill=INK))
    return scene(*parts)


# ─── AI ────────────────────────────────────────────────────────────────

def ai_fw_01_absorption_iceberg():
    """Deployment vs absorption: iceberg."""
    parts = [label(W/2, 28, 'Deployment vs absorption', size=14),
             label(W/2, 48, 'What the EC KPI measures and what it misses', size=10, weight='400', fill=INK)]
    # waterline
    parts.append(line(60, 160, W-60, 160, dash=True))
    parts.append(label(50, 164, 'waterline', size=8, anchor='end', weight='400', fill=INK))
    # iceberg shape
    parts.append('<path d="M 160 160 L 280 60 L 400 160 L 340 320 L 220 320 Z" fill="#F6F5F2" stroke="currentColor" stroke-width="1.8"/>')
    # Above waterline
    parts.append(label(280, 100, 'DEPLOYMENT', size=12))
    parts.append(label(280, 118, 'one model, in operation', size=9, weight='400', fill=INK))
    parts.append(label(280, 132, '(what the Eurostat question asks)', size=8.5, weight='400', fill=INK))
    # Below waterline
    parts.append(label(280, 190, 'ABSORPTION', size=12))
    parts.append(label(280, 208, 'processes restructured', size=9, weight='400', fill=INK))
    parts.append(label(280, 222, 'roles redefined', size=9, weight='400', fill=INK))
    parts.append(label(280, 236, 'procurement redesigned', size=9, weight='400', fill=INK))
    parts.append(label(280, 250, 'measurement dashboards built', size=9, weight='400', fill=INK))
    parts.append(label(280, 264, 'compensation structures re-routed', size=9, weight='400', fill=INK))
    parts.append(label(280, 290, '3× larger than deployment', size=9.5, weight='700', fill=INK))
    parts.append(label(280, 304, 'and slower', size=9.5, weight='700', fill=INK))
    return scene(*parts)


def ai_fw_02_four_component_gap():
    """Four-component absorption gap framework."""
    parts = [label(W/2, 28, 'The four-component absorption gap', size=14),
             label(W/2, 48, 'What is actually binding Cluster 5 (Lab decomposition)', size=10, weight='400', fill=INK)]
    comps = [
        ('CAPABILITY', 'Can we recognise, assimilate', 'and apply the model?'),
        ('INTEGRATION', 'What does it cost to rewire', 'processes around it?'),
        ('REGULATION', 'Does the risk tier allow us', 'to deploy here?'),
        ('MANAGEMENT', 'Who has attention to spare', 'for the restructure?'),
    ]
    bw, bh = 220, 90
    for i, (name, l1, l2) in enumerate(comps):
        col = i % 2
        row = i // 2
        x = 80 + col*240
        y = 80 + row*120
        parts.append(filled_rect(x, y, bw, bh, color=SUN, opacity=0.18))
        parts.append(rect(x, y, bw, bh))
        parts.append(label(x+bw/2, y+28, name, size=11))
        parts.append(label(x+bw/2, y+48, l1, size=9, weight='400', fill=INK))
        parts.append(label(x+bw/2, y+62, l2, size=9, weight='400', fill=INK))
        parts.append(label(x+bw/2, y+80, '← candidate binding factor', size=8, weight='400', fill=INK))
    parts.append(arrow(W/2-30, 335, W/2+30, 335))
    parts.append(label(W/2, 352, 'Only one is binding in Lab Cluster 5: MANAGEMENT ATTENTION', size=9.5, weight='700', fill=INK))
    return scene(*parts)


def ai_fw_03_mlp():
    """Multi-level perspective (Geels)."""
    parts = [label(W/2, 28, 'Multi-level perspective', size=14),
             label(W/2, 48, 'Geels (2002, 2011) applied to Cluster 5 AI', size=10, weight='400', fill=INK)]
    # landscape
    parts.append(filled_rect(60, 70, W-120, 60, color=INK, opacity=0.08))
    parts.append(rect(60, 70, W-120, 60))
    parts.append(label(W/2, 90, 'LANDSCAPE', size=10))
    parts.append(label(W/2, 108, 'Climate pressure · strategic autonomy · demographic change', size=9, weight='400', fill=INK))
    # regime
    parts.append(filled_rect(60, 150, W-120, 100, color=SUN, opacity=0.15))
    parts.append(rect(60, 150, W-120, 100))
    parts.append(label(W/2, 170, 'REGIME', size=10))
    parts.append(label(W/2, 188, 'Cluster 5 firms: utilities, automotive engineering, grid operators, mobility specialists', size=9, weight='400', fill=INK))
    parts.append(label(W/2, 206, '20-year asset cycles · safety procurement · incumbent IT stacks', size=9, weight='400', fill=INK))
    parts.append(label(W/2, 232, 'LOCK-IN points: compliance, interoperability, legacy procurement', size=9, weight='700', fill=INK))
    # niches
    parts.append(filled_rect(60, 270, W-120, 70, color=INK, opacity=0.14))
    parts.append(rect(60, 270, W-120, 70))
    parts.append(label(W/2, 290, 'NICHES', size=10))
    parts.append(label(W/2, 308, 'AI start-ups · consulting pilots · regulatory sandboxes · open-weights research', size=9, weight='400', fill=INK))
    parts.append(label(W/2, 324, 'Where novel practices stabilise before challenging the regime', size=9, weight='400', fill=INK))
    # pressure arrows
    parts.append(arrow(W/2-50, 135, W/2-50, 150))
    parts.append(label(W/2-30, 142, 'pressure', size=8.5, weight='400', anchor='start', fill=INK))
    parts.append(arrow(W/2+50, 270, W/2+50, 255))
    parts.append(label(W/2+65, 260, 'experiments', size=8.5, weight='400', anchor='start', fill=INK))
    return scene(*parts)


# ─── FINANCE ────────────────────────────────────────────────────────────

def fin_fw_01_asset_switch_spiral():
    """Credit-collateral-formalisation spiral."""
    cx, cy = W/2, H/2+20
    parts = [label(W/2, 28, 'Credit, collateral and the formal/informal boundary', size=14),
             label(W/2, 48, 'How PAYG turns informal income into formal credit history', size=10, weight='400', fill=INK)]
    # Spiral from inner to outer
    for turn in range(3):
        r_in = 55 + turn*30
        r_out = 85 + turn*30
        for seg in range(4):
            a1 = turn*90 + seg*90
            a2 = turn*90 + seg*90 + 90
            r_mid = (r_in + r_out) / 2
            parts.append(arc_arrow(cx, cy, r_mid, a1, a2-5, clockwise=True))
    # layer labels
    parts.append(label(cx, cy-45, 'INFORMAL', size=9))
    parts.append(label(cx, cy-32, 'Daily earning, cash', size=8, weight='400', fill=INK))
    parts.append(label(cx, cy-75, 'PAYG LOAN', size=9))
    parts.append(label(cx, cy-62, 'Mobile money repayment', size=8, weight='400', fill=INK))
    parts.append(label(cx, cy-105, 'CREDIT HISTORY', size=9))
    parts.append(label(cx, cy-92, 'Portfolio-grade data', size=8, weight='400', fill=INK))
    parts.append(label(cx, cy-135, 'STRUCTURED FINANCE', size=9))
    parts.append(label(cx, cy-122, 'Securitised, investor-grade', size=8, weight='400', fill=INK))
    return scene(*parts)


def fin_fw_02_payg_value_chain():
    """PAYG value chain."""
    parts = [label(W/2, 28, 'PAYG value chain', size=14),
             label(W/2, 48, 'From the operator to the investor and back', size=10, weight='400', fill=INK)]
    nodes = [
        ('ASSET', 'Bike, SHS,', 'stove, meter'),
        ('OPERATOR', 'Deploys asset,', 'runs service'),
        ('BORROWER', 'Pays per use,', 'per week'),
        ('PLATFORM', 'Records', 'repayment data'),
        ('INVESTOR', 'Buys portfolio', 'notes'),
    ]
    bw, bh = 95, 70
    gap = 10
    total_w = bw*5 + gap*4
    x0 = (W - total_w) / 2
    y = 160
    for i, (name, l1, l2) in enumerate(nodes):
        x = x0 + i*(bw+gap)
        parts.append(filled_rect(x, y, bw, bh, color=SUN, opacity=0.18))
        parts.append(rect(x, y, bw, bh))
        parts.append(label(x+bw/2, y+22, name, size=10))
        parts.append(label(x+bw/2, y+40, l1, size=8.5, weight='400', fill=INK))
        parts.append(label(x+bw/2, y+54, l2, size=8.5, weight='400', fill=INK))
        if i < 4:
            parts.append(arrow(x+bw+1, y+bh/2, x+bw+gap-1, y+bh/2))
    # feedback loop
    parts.append(arrow(x0+total_w-bw/2, y+bh+2, x0+bw/2, y+bh+30, curved=True, mid_rise=-20))
    parts.append(label(W/2, y+bh+45, 'Reinvested capital → new cohort of borrowers', size=9.5, weight='400', fill=INK))
    # top labels
    parts.append(label(W/2, 100, 'Value flows forward', size=10, weight='700'))
    parts.append(label(W/2, 118, 'Risk + data flow back to operator', size=9, weight='400', fill=INK))
    return scene(*parts)


def fin_fw_03_three_buckets():
    """Asset-switch economy: three product buckets."""
    parts = [label(W/2, 28, 'The asset-switch economy: three product buckets', size=14),
             label(W/2, 48, 'Comfort / livelihood / information assets have different unit economics', size=10, weight='400', fill=INK)]
    cols = [
        ('COMFORT', 'Off-grid solar, cookstove', 'Default 11–17%', 'Household utility'),
        ('LIVELIHOOD', 'E-motorcycle, farm tool', 'Default 6–11%', 'Daily income'),
        ('INFORMATION', 'Water platform, agri app', 'Drop-off 30–60%', 'Per-use value'),
    ]
    cw = 160
    cx0 = (W - cw*3 - 40) / 2
    colors = [INK, SUN, '#9C3718']
    for i, (name, ex, perf, value) in enumerate(cols):
        cx = cx0 + i*(cw+20)
        parts.append(filled_rect(cx, 80, cw, 30, color=colors[i], opacity=0.22))
        parts.append(rect(cx, 80, cw, 240))
        parts.append(label(cx+cw/2, 100, name, size=10))
        parts.append(label(cx+cw/2, 140, 'Example', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 156, ex, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 174, cx+cw-20, 174))
        parts.append(label(cx+cw/2, 190, 'Performance', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 206, perf, size=9.5, weight='400', fill=INK))
        parts.append(line(cx+20, 224, cx+cw-20, 224))
        parts.append(label(cx+cw/2, 240, 'Value to borrower', size=8, weight='700', fill=INK))
        parts.append(label(cx+cw/2, 256, value, size=9.5, weight='400', fill=INK))
    return scene(*parts)


# ─── Driver ────────────────────────────────────────────────────────────

FRAMEWORKS = {
    'paper-industry-02-values-in-the-niche': [
        ('fw-01-circular-loop',    industry_fw_01_circular_loop),
        ('fw-02-strategic-niche',  industry_fw_02_snm),
        ('fw-03-quadruple-helix',  industry_fw_03_quadruple_helix),
    ],
    'paper-e-mobility-01-anatomy-of-the-switch': [
        ('fw-01-six-decisions',    emob_fw_01_six_decisions),
        ('fw-02-asset-switch-flywheel', emob_fw_02_asset_switch_loop),
        ('fw-03-switch-cost',      emob_fw_03_switch_cost_frame),
    ],
    'paper-agriculture-03-biochar-at-three-scales': [
        ('fw-01-three-scales',     agri_fw_01_three_scales),
        ('fw-02-binding-constraint', agri_fw_02_binding_constraint),
        ('fw-03-aggregation-toc',  agri_fw_03_aggregation_toc),
    ],
    'paper-energy-04-water-at-the-household-meter': [
        ('fw-01-platform-loop',    energy_fw_01_platform_loop),
        ('fw-02-meter-boundary',   energy_fw_02_meter_boundary),
        ('fw-03-three-modalities', energy_fw_03_three_modalities),
    ],
    'paper-ai-05-absorbing-not-deploying': [
        ('fw-01-absorption-iceberg', ai_fw_01_absorption_iceberg),
        ('fw-02-four-component-gap', ai_fw_02_four_component_gap),
        ('fw-03-mlp',              ai_fw_03_mlp),
    ],
    'paper-study-02-asset-switch-economy': [
        ('fw-01-credit-spiral',    fin_fw_01_asset_switch_spiral),
        ('fw-02-value-chain',      fin_fw_02_payg_value_chain),
        ('fw-03-three-buckets',    fin_fw_03_three_buckets),
    ],
}


def main():
    for paper_slug, items in FRAMEWORKS.items():
        for name, fn in items:
            svg = fn()
            svg_path = OUT / f'{paper_slug}-{name}.svg'
            svg_path.write_text(svg, encoding='utf-8')
            pdf_path = OUT / f'{paper_slug}-{name}.pdf'
            r = subprocess.run(
                ['rsvg-convert', '-f', 'pdf', '-w', '1500',
                 '--stylesheet', '/dev/stdin',
                 str(svg_path), '-o', str(pdf_path)],
                input=f'svg {{ color: {INK}; }}', text=True, capture_output=True,
            )
            if r.returncode != 0:
                print(f'  FAILED {svg_path.name}: {r.stderr.strip()[:200]}')
            else:
                print(f'  wrote {pdf_path.name}')
    print(f'\nDone. {sum(len(v) for v in FRAMEWORKS.values())} framework diagrams.')


if __name__ == '__main__':
    main()
