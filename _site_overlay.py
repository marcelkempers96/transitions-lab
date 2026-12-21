"""Post-build overlay applied by _build.py main().

The content-driven build regenerates index.html, every expertise-*.html
and impact-tracking-template.html from scratch on each deploy, so any
manual HTML edits in the working tree get wiped. This module reinstates
the edits we want to keep permanently, by string-substituting them into
the freshly built files right before they ship.

Three pieces:

1. Homepage: replace the old LATEST INSIGHTS photo-grid section with
   a programme-coloured scrollable rail of 12 cards and insert a
   "2026 Reports" dark CTA strip right before the Theory Maps section.

2. Expertise pages (six): append a programme-coloured download banner
   for the matching report, with a thumbnail, title, deck and CTA.

3. Impact-tracking template: upgrade to the fillable-worksheet layer
   (data-template="fillable", CSS + JS includes, data-template-main
   on the inner prose container).

Each function is idempotent, if the overlay is already applied, it's
a no-op. Safe to run multiple times.
"""
from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).parent


# ────────────────────────────────────────────────────────────── 1. HOME ──

REPORTS = [
    ("01", "industry",     "Industry · EU",            "The CRMA first list named 47 projects across lithium, cobalt, nickel, tungsten and rare earths. Twenty-three of them need a financing instrument that does not yet exist for their stage.",            "Strategic projects are not yet financeable.",         "NOV 24", "#1F3A60", "transitions-lab-2026-report-01-industry.png",     "Industry & Materials"),
    ("02", "e-mobility",   "E-Mobility · Africa",      "Kenya's electric boda boda story is told per kilometre. From the back of a Roam bike and at the hub, it reads very differently. A rider owing 530 shillings a day cannot spend four of them waiting for a battery to charge.", "Four hours at the hub, and a weekly gap on Friday.",  "NOV 18", "#B4552F", "transitions-lab-2026-report-02-e-mobility.png",   "E-Mobility & Transport Infrastructure"),
    ("03", "energy-water", "Energy · Asia",            "Coal overtook gas in Bangladeshi generation this year. When an importing nation removes a subsidy, what it removes is not a price; it is a buffer on a price it never controlled, and the buffer is now gone.",       "The fuel price was never theirs to set.",             "DEC 03", "#1D473A", "transitions-lab-2026-report-03-energy-water.png", "Energy & Water Systems"),
    ("04", "agriculture",  "Finance · Global",         "Kenya has capped what it will sell and withheld land carbon from trading. Indonesia has sent grants to 300 community groups instead. Two opposite instruments in one week, same measurement problem.",            "The right exists where it can be counted.",           "DEC 10", "#255E6B", "transitions-lab-2026-report-04-agriculture.png",  "Agriculture & Ecosystems"),
    ("05", "ai-digital",   "AI & Digital · Europe",    "AI use in the EU's ten strategic sectors rose from 7 to 18 per cent. In the economy those sectors were carved out of, it went from 8 to 20. The gap widened.",                                                   "Europe picked ten strategic sectors for AI; they are adopting it slowest.", "NOV 11", "#4A1F58", "transitions-lab-2026-report-05-ai-digital.png", "AI & Digital Systems"),
    ("06", "finance",      "Industry · NL",            "A shared thermal utility, a shared permitting envelope, a public coordinator and a university within reach. The Moerdijk Pyrolyse Proeftuin halves per-firm capex and shortens commissioning by 18 months.",     "Values in the niche.",                                "OCT 22", "#1F3A60", "transitions-lab-2026-report-06-finance.png",      "Financial Inclusion"),
]

# Six programmes with their accent colour + preview + title + deck.
REPORT_DECKS = {
    "industry":     ("#1F3A60", "Industry & Materials",                 "The 2026 picture across critical raw materials, circular industry and the workforce capability behind every plant."),
    "e-mobility":   ("#B4552F", "E-Mobility & Transport Infrastructure","The 2026 picture across two- and three-wheelers, cars, buses and freight, and the credit architecture behind every switch."),
    "energy-water": ("#1D473A", "Energy & Water Systems",               "The 2026 picture across mini-grids, renewables, water supply and the vendors who deliver what the grid cannot."),
    "agriculture":  ("#C99531", "Agriculture & Ecosystems",             "The 2026 picture across waste-to-value, on-farm technology adoption, coastal monitoring and the verification systems that make outcomes payable."),
    "ai-digital":   ("#4A1F58", "AI & Digital Systems",                 "The 2026 picture across data centres, automation, skills displacement and the infrastructure that makes AI possible."),
    "finance":      ("#255E6B", "Financial Inclusion",                  "The 2026 picture across asset finance, default risk and the question of who gets included and who still does not."),
}
REPORT_PAGE_COUNTS = {"industry": 38, "e-mobility": 38, "energy-water": 41,
                      "agriculture": 35, "ai-digital": 35, "finance": 35}

HOMEPAGE_CSS = """<link rel="stylesheet" href="/assets/report-flipbook.css?v=1">
<style>
  .report-download-banner{background:var(--prg,#111110);color:#fff;padding:32px 0;margin:28px 0;}
  .report-download-banner .wrap{max-width:1180px;margin:0 auto;padding:0 max(16px,env(safe-area-inset-left,0px));display:grid;grid-template-columns:120px minmax(0,1fr) auto;gap:24px;align-items:center;}
  @media (max-width:720px){.report-download-banner .wrap{grid-template-columns:1fr;text-align:left;}}
  .report-download-banner__thumb{background:rgba(0,0,0,0.3);padding:10px;}
  .report-download-banner__thumb img{display:block;width:100%;aspect-ratio:3/4;object-fit:contain;box-shadow:0 4px 12px rgba(0,0,0,0.35);}
  .report-download-banner__text .eyebrow{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:11px;letter-spacing:0.18em;text-transform:uppercase;color:rgba(255,255,255,0.75);font-weight:700;}
  .report-download-banner__text h3{font-family:"Newsreader","IBM Plex Serif",Georgia,serif;font-size:24px;line-height:1.15;margin:4px 0 6px;font-weight:600;}
  .report-download-banner__text p{font-family:"Hanken Grotesk","IBM Plex Sans",system-ui,sans-serif;font-size:14.5px;line-height:1.5;margin:0;color:rgba(255,255,255,0.8);}
  .report-download-banner .cta{display:inline-flex;align-items:center;gap:10px;background:#FAF8F2;color:#111110;font-family:"Hanken Grotesk","IBM Plex Sans",system-ui,sans-serif;font-weight:700;font-size:14.5px;padding:12px 22px;text-decoration:none;letter-spacing:0.02em;white-space:nowrap;}
  .report-download-banner .cta:hover{background:#C99531;}
</style>
"""


def _home_library_cards() -> str:
    """Six stripped-down report cards: just the cover + a 'Get the PDF' CTA.
    No badges, no kicker, no title, no deck, no page count."""
    numbered = [
        ("01","industry"),("02","e-mobility"),("03","energy-water"),
        ("04","agriculture"),("05","ai-digital"),("06","finance"),
    ]
    cards = []
    for no, slug in numbered:
        colour, title, _deck = REPORT_DECKS[slug]
        preview = f"transitions-lab-2026-report-{no}-{slug}.png"
        cards.append(f'''        <a class="library-card" href="/report-{slug}" aria-label="Open the {title} report" style="--prg:{colour};">
          <div class="library-card__frame">
            <img src="/assets/papers/previews/{preview}" alt="{title}, 2026 Report No. {no}" loading="lazy">
          </div>
          <span class="library-card__cta">Get the PDF &rarr;</span>
        </a>''')
    return "\n".join(cards)


def _home_library_section() -> str:
    """Stripped-down homepage library: just the 6 covers, scroll indicator."""
    cards = _home_library_cards()
    return f"""
<!-- 2026 REPORTS, library-style horizontal scroll (prominent, top of page) -->
<section class="reports-library" id="library-2026">
  <div class="wrap">
    <div class="reports-library__head">
      <div>
        <p class="eyebrow">2026 Reports</p>
        <h2>The Transitions Lab 2026 reports.</h2>
        <p class="intro">The year's scoreboard across six programmes.</p>
      </div>
      <a href="/reports" class="reports-library__cta">Open the library &rarr;</a>
    </div>
    <div class="reports-library__rail-wrap">
      <button type="button" class="reports-library__arrow reports-library__arrow--prev" aria-label="Scroll left">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="15 18 9 12 15 6"/></svg>
      </button>
      <div class="reports-library__rail" role="list" aria-label="2026 Reports library">
{cards}
      </div>
      <button type="button" class="reports-library__arrow reports-library__arrow--next" aria-label="Scroll right">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
      </button>
    </div>
    <p class="reports-library__hint">← scroll · swipe →</p>
  </div>
</section>
<script>
(function(){{
  var rail = document.querySelector('.reports-library__rail');
  if (!rail) return;
  var prev = document.querySelector('.reports-library__arrow--prev');
  var next = document.querySelector('.reports-library__arrow--next');
  function step(){{var c = rail.querySelector('.library-card'); return c ? (c.getBoundingClientRect().width + 22) : 300;}}
  if (prev) prev.addEventListener('click', function(){{rail.scrollBy({{left: -step(), behavior:'smooth'}});}});
  if (next) next.addEventListener('click', function(){{rail.scrollBy({{left:  step(), behavior:'smooth'}});}});
}})();
</script>
"""


def apply_home_overlay(html: str) -> str:
    """Insert the prominent Library section near the TOP of the homepage
    (right after FLASH BANNER / before WHAT WE DO). Also strip any older
    reports-cta-strip block that used to sit before Theory Maps.
    Idempotent.
    """
    # Strip old section if it got left behind from a previous overlay.
    html = re.sub(
        r'<!--\s*2026 REPORTS[^>]*-->\s*<section class="reports-cta-strip">.*?</section>\s*',
        '', html, flags=re.DOTALL,
    )

    if 'reports-library' in html:
        return html

    insertion = HOMEPAGE_CSS + _home_library_section() + "\n"
    # Preferred: right after the FLASH BANNER section ends, so visitors
    # hit it immediately after the hero. Falls back to older anchors.
    for anchor in (
        '<!-- WHAT WE DO - service cards on a background video (portrait on mobile, landscape on desktop) -->',
        '<!-- THEORY MAPS - four compact reference-page cards -->',
    ):
        if anchor in html:
            return html.replace(anchor, insertion + anchor, 1)
    return html


# ─────────────────────────────────────────────────────── 2. EXPERTISE ──

EXPERTISE_TO_REPORT = {
    "expertise-manufacturing.html": "industry",
    "expertise-e-mobility.html":    "e-mobility",
    "expertise-energy.html":        "energy-water",
    "expertise-agriculture.html":   "agriculture",
    "expertise-ai-digital.html":    "ai-digital",
    "expertise-finance.html":       "finance",
}


def apply_expertise_banner(html: str, filename: str) -> str:
    """Strip any previously-injected download banner from the bottom of
    expertise pages. The user asked to remove it, the homepage library
    section already promotes the reports prominently, and the small
    bottom banner felt like clutter.
    Idempotent: if the banner isn't present, returns html unchanged.
    """
    if 'report-download-banner' not in html:
        return html
    # Remove the entire banner section and its inline CSS block.
    html = re.sub(
        r'<link[^>]*report-flipbook\.css[^>]*>\s*',
        '', html,
    )
    html = re.sub(
        r'<style>[^<]*report-download-banner.*?</style>\s*',
        '', html, flags=re.DOTALL,
    )
    html = re.sub(
        r'<section class="report-download-banner".*?</section>\s*',
        '', html, flags=re.DOTALL,
    )
    return html


# ─────────────────────────────────────────────── 3. FILLABLE TEMPLATE ──

FILLABLE_TEMPLATES = {
    "impact-tracking-template.html": "impact-tracking-template",
}


def apply_fillable_template(html: str, filename: str) -> str:
    """Upgrade the page to the fillable-worksheet layer."""
    slug = FILLABLE_TEMPLATES.get(filename)
    if not slug:
        return html

    # <head>: include the CSS
    if "/assets/template-fillable.css" not in html:
        html = html.replace(
            '<link rel="stylesheet" href="/assets/theme.css',
            '<link rel="stylesheet" href="/assets/template-fillable.css?v=1">\n<link rel="stylesheet" href="/assets/theme.css',
            1,
        )
    # <body>: add the data attributes
    html = re.sub(
        r'<body([^>]*)data-page="' + re.escape(slug) + r'"([^>]*)>',
        lambda m: f'<body{m.group(1)}data-page="{slug}" data-template="fillable" data-template-source="{slug}"{m.group(2)}>',
        html, count=1,
    )
    # inner prose container: add data-template-main. Match the first
    # <div class="prose"> that sits inside .wrap-prose (same pattern the
    # content build emits).
    if "data-template-main" not in html:
        html = re.sub(
            r'(<div class="wrap-prose">\s*<div class="prose")(>)',
            r'\1 data-template-main\2',
            html, count=1,
        )
    # Before </body>: load the JS
    if "/assets/template-fillable.js" not in html:
        html = html.replace(
            '</body>',
            '<script src="/assets/template-fillable.js?v=1" defer></script>\n</body>',
            1,
        )
    return html


# ─────────────────────────────────────────────────────────── entrypoint ──

def apply_all():
    """Walk the repo root, apply overlays to each file we care about."""
    report = []
    idx = ROOT / "index.html"
    if idx.exists():
        before = idx.read_text(encoding="utf-8")
        after = apply_home_overlay(before)
        if after != before:
            idx.write_text(after, encoding="utf-8")
            report.append("index.html: +reports-cta-strip")

    for fname in EXPERTISE_TO_REPORT:
        p = ROOT / fname
        if not p.exists():
            continue
        before = p.read_text(encoding="utf-8")
        after = apply_expertise_banner(before, fname)
        if after != before:
            p.write_text(after, encoding="utf-8")
            report.append(f"{fname}: +download banner")

    for fname in FILLABLE_TEMPLATES:
        p = ROOT / fname
        if not p.exists():
            continue
        before = p.read_text(encoding="utf-8")
        after = apply_fillable_template(before, fname)
        if after != before:
            p.write_text(after, encoding="utf-8")
            report.append(f"{fname}: +fillable layer")

    return report


if __name__ == "__main__":
    for line in apply_all():
        print("[overlay]", line)
