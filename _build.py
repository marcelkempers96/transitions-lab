#!/usr/bin/env python3
"""Build the Transitions Lab static site from content/*.md.

Reads each markdown file in ./content/, converts to HTML wrapped in the
shared theme, writes to <slug>.html at the repo root. Idempotent - safe
to re-run whenever content changes.

Special handling:
  - "§ / label" as the very first line -> page eyebrow.
  - The first italic-only paragraph after the H1 -> standfirst / lede.
  - "**§ X.X / label**" lines -> section eyebrows inside the prose.
  - Absolute URLs to www.transitionslab.org/*.html -> root-relative /*.
  - <!-- IMAGE marker: ... --> HTML comments preserved as documentation.

Non-goals: this is not a general markdown parser. It handles exactly the
subset used by these content files.
"""
from __future__ import annotations
import hashlib
import html as htmllib
import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_DIR = ROOT / "content"
SITE_URL = "https://transitionslab.org"

# Cache-bust asset URLs: a short hash of the file contents is appended
# as a query string. New content → new URL → browsers refetch instead of
# serving a stale copy (iOS Safari in particular caches JS aggressively).
def _asset_hash(rel_path: str) -> str:
    p = ROOT / rel_path.lstrip("/")
    if not p.exists():
        return "0"
    h = hashlib.md5(p.read_bytes()).hexdigest()
    return h[:8]

ASSET_JS_V = _asset_hash("assets/site.js")
ASSET_CSS_V = _asset_hash("assets/theme.css")
ASSET_STRATA_CSS_V  = _asset_hash("assets/strata/styles.css")
ASSET_STRATA_APP_V  = _asset_hash("assets/strata/app.js")
ASSET_STRATA_CORE_V = _asset_hash("assets/strata/core.js")
ASSET_STRATA_GEO_V  = _asset_hash("assets/strata-europe-geo.js")
ASSET_CONSENT_V = _asset_hash("assets/consent.js")
ASSET_READER_V = _asset_hash("assets/reader.js")

# Inline flash-of-unstyled-theme guard. Runs in the head BEFORE any
# paint: reads saved reader prefs from localStorage and stashes them on
# <html> as data-theme / data-font / data-size, and on window.__tlR so
# the toolbar's aria-pressed can be reflected as soon as it exists in
# the DOM (see reader.js). Kept tiny so it inlines cleanly.
#
# Reader prefs ONLY apply on case-* and insight-* pages. Every other
# page renders in the site's default theme regardless of what the
# reader picked last; the prefs are still remembered so the choice
# is restored the next time they open an article. That check runs
# here rather than in reader.js so the default theme paints without
# a flicker on non-article pages.
FLASH_INIT = (
    "<script>(function(){try{"
    "var d=document.documentElement,"
    "isArticle=/^\\/(case|insight)-/.test(location.pathname),"
    "g=function(k,f){try{return localStorage.getItem(k)||f;}catch(_){return f;}},"
    "t=g('tl_r_theme_v1','warm'),f=g('tl_r_font_v1','sans'),s=g('tl_r_size_v1','0');"
    "window.__tlR={theme:t,font:f,size:s,isArticle:isArticle};"
    "if(isArticle){"
    "d.setAttribute('data-theme',t);"
    "d.setAttribute('data-font',f);"
    "d.setAttribute('data-size',s);"
    "}"
    "}catch(_){}})();</script>"
)

# The reader toolbar rendered at the top of case-*/insight-* prose.
# Three groups on one line: font family (sans / serif), size (- / +),
# and background theme (light / warm / dark). Small, restrained; no
# chunky text. State persisted by reader.js in localStorage.
# Share row rendered under the standfirst on case-*/insight-* pages.
# LinkedIn + X + copy-link buttons; JS in site.js wires the URLs and
# the copy handler. Small, restrained visual weight.
ARTICLE_SHARE_HTML = (
    '<div class="article-share" role="group" aria-label="Share this article">'
    '  <span class="share-label">Share</span>'
    '  <a class="share-btn share-linkedin" href="#" target="_blank" rel="noopener" aria-label="Share on LinkedIn">'
    '    <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor"><path d="M19 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V5a2 2 0 0 0-2-2zM8.34 18.34H5.67V9.67h2.67v8.67zM7 8.34a1.55 1.55 0 1 1 0-3.1 1.55 1.55 0 0 1 0 3.1zm11.34 10H15.67V14c0-1-.02-2.29-1.4-2.29-1.4 0-1.61 1.09-1.61 2.22v4.4H10V9.67h2.56v1.18h.04a2.8 2.8 0 0 1 2.53-1.39c2.71 0 3.21 1.78 3.21 4.1v4.88z"/></svg>'
    '  </a>'
    '  <a class="share-btn share-twitter" href="#" target="_blank" rel="noopener" aria-label="Share on X">'
    '    <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="currentColor"><path d="M17.53 3H20.9l-7.36 8.4L22.2 21h-6.8l-5.32-6.96L4.04 21H.66l7.87-8.99L.4 3h6.98l4.81 6.36L17.53 3zm-1.18 16h1.87L7.74 4.9H5.73L16.35 19z"/></svg>'
    '  </a>'
    '  <button type="button" class="share-btn share-copy" aria-label="Copy link">'
    '    <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>'
    '    <span class="share-copied">Copied</span>'
    '  </button>'
    '</div>'
)

READER_TOOLBAR_HTML = (
    '<div class="reader-toolbar" role="toolbar" aria-label="Reading preferences">'
    '  <div class="rt-group" role="group" aria-label="Font family">'
    '    <button type="button" class="rt-btn rt-sans-btn" data-set-font="sans" aria-pressed="false">Aa</button>'
    '    <button type="button" class="rt-btn rt-serif-btn" data-set-font="serif" aria-pressed="false">Aa</button>'
    '  </div>'
    '  <div class="rt-group" role="group" aria-label="Text size">'
    '    <button type="button" class="rt-btn rt-size-btn" data-size-step="-1" aria-label="Smaller text">A<span class="rt-mini">&minus;</span></button>'
    '    <button type="button" class="rt-btn rt-size-btn" data-size-step="1" aria-label="Larger text">A<span class="rt-mini">+</span></button>'
    '  </div>'
    '  <div class="rt-group" role="group" aria-label="Background">'
    '    <button type="button" class="rt-btn rt-swatch" data-set-theme="light" aria-label="Light" aria-pressed="false"><span class="rt-dot rt-dot-light"></span></button>'
    '    <button type="button" class="rt-btn rt-swatch" data-set-theme="warm" aria-label="Warm" aria-pressed="false"><span class="rt-dot rt-dot-warm"></span></button>'
    '    <button type="button" class="rt-btn rt-swatch" data-set-theme="dark" aria-label="Dark" aria-pressed="false"><span class="rt-dot rt-dot-dark"></span></button>'
    '  </div>'
    '</div>'
)

# Post-processor: append ?v=<hash> to every /assets/img/... URL in the
# rendered HTML so a new image binary picks up a new URL, forcing
# browsers and Vercel's edge cache to refetch rather than serve the
# stale copy. Runs once per file at write time.
_IMG_URL_RE = re.compile(r'(/assets/(?:img|icons)/[^"\')\s?#]+)')

def _cache_bust_images(html: str) -> str:
    def _rewrite(m: re.Match) -> str:
        url = m.group(1)
        h = _asset_hash(url.lstrip("/"))
        return f"{url}?v={h}"
    return _IMG_URL_RE.sub(_rewrite, html)


# Post-processor: on programme pages and cases where reading-cards
# grids appear, look up each linked article's hero image and stamp
# it onto the <a> as an inline --rc-hero variable so the CSS can
# render it as a soft, ghosted background behind the card text.
_READING_GROUP_RE = re.compile(
    r'(<div class="reading-cards">)(.*?)(</div>\s*</div>)',
    re.S,
)
_READING_LINK_RE = re.compile(
    r'(<a\s+href="/(insight-[a-z0-9\-]+|case-[a-z0-9\-]+)")(\s*[^>]*>)'
)

def _add_reading_card_heroes(html: str) -> str:
    """Add --rc-hero inline style to each reading-card link that has
    a matching hero image on disk. No-op for links whose hero is
    missing; those still render on the pastel gradient alone."""

    def _process_group(m: re.Match) -> str:
        open_tag = m.group(1)
        inner = m.group(2)
        close_tag = m.group(3)

        def _process_link(am: re.Match) -> str:
            a_open = am.group(1)
            slug = am.group(2)
            tail = am.group(3)
            hero_rel = f"assets/img/{slug}-hero.jpg"
            if (ROOT / hero_rel).exists():
                return (
                    f'{a_open} style="--rc-hero:url(/{hero_rel})"'
                    f' data-has-hero="1"{tail}'
                )
            return am.group(0)

        return open_tag + _READING_LINK_RE.sub(_process_link, inner) + close_tag

    return _READING_GROUP_RE.sub(_process_group, html)

# Featured case per expertise page. Renders a bordered case-card at the
# top of the expertise page prose, linking to a specific case study.
# Kicker uses the same coloured-stripe treatment as home insight cards.
FEATURED_CASE: dict[str, dict[str, str]] = {
    # Featured Lab reading cards on programme pages temporarily
    # withheld while the pages carry programme content rather than
    # single-piece framings. Re-add per programme when a specific
    # piece is chosen.
}


# Per-page topic icon shown at the top of the page-hero. Extend this
# map when a new icon lands under /assets/icons/. The value is the icon
# path; alt="" is used because the H1 already names the topic.
TOPIC_ICONS: dict[str, str] = {
    "expertise-e-mobility":    "/assets/icons/icon-emobility.png",
    "expertise-energy":        "/assets/icons/icon-energy.png",
    "expertise-agriculture":   "/assets/icons/icon-agriculture.png",
    "expertise-manufacturing": "/assets/icons/icon-manufacturing.png",
    "expertise-ai-digital":    "/assets/icons/icon-ai-digital.png",
    "expertise-finance":       "/assets/icons/icon-finance.png",
    "entering-a-new-context":  "/assets/icons/icon-entering-context.png",
    "measuring-change":        "/assets/icons/icon-measuring-change.png",
    "reporting-to-funders":    "/assets/icons/icon-eu.png",
}

# Legacy compact 'Start a study' inline form. Retired: every page
# now closes with the standard ARTICLE_CTA_HTML panel instead, so no
# slug is opted into this any more. The HTML constant is kept below
# in case a bespoke page ever needs to embed it directly.
CONTACT_CTA_PAGES: set[str] = set()

# The lighter article-page CTA. No inline form - just three route cards
# and a Start-a-conversation button pointing at /contact. Sits at the foot
# of every case study and insight article via ARTICLE_CTA_HTML below.
ARTICLE_CTA_HTML = """<section class="light article-cta-band">
  <div class="wrap-prose">
    <div class="prose">
      <div class="contact-cta-programme">
        <h3>Connect with the Lab</h3>
        <p class="lede">If this reads close to a decision you are weighing, we would like to hear about it. A short note is enough to start.</p>
        <div class="contact-options">
          <a href="/entering-a-new-context"><strong>Entering a new context</strong><span>A first read of a market, technology or region.</span></a>
          <a href="/measuring-change"><strong>Measuring change</strong><span>Field measurement that connects action to outcome.</span></a>
          <a href="/reporting-to-funders"><strong>Reporting to funders</strong><span>Evidence packaged for the reader who will act on it.</span></a>
        </div>
        <div class="cta-actions">
          <a href="/contact" class="cta-primary">Start a conversation &rarr;</a>
          <a href="/case-studies" class="cta-secondary">See case studies</a>
          <a href="/articles" class="cta-secondary">Read the articles</a>
        </div>
      </div>
      <p class="lab-posture-note">The Lab is an independent research team, not an advocacy organisation. We do not campaign, endorse products, or accept commissions where a finding is expected in advance. Where a partner&#39;s own theory of change is what needs testing, that is a legitimate engagement, and the Lab tests it honestly.</p>
    </div>
  </div>
</section>"""

# Pages that do NOT get the standard 'Connect with the Lab' final
# panel. Everything not listed here (and every case-* / insight-*)
# gets it, including the italic-prose 'see also' strip above the
# panel. The home page has its own bespoke footer sections, the
# programme /expertise-* pages carry their own closing treatment,
# the legal pages carry their own publisher block, and /contact is
# itself the form the panel points at.
FINAL_CTA_EXCLUDE: set[str] = {
    "index",
    "404",
    "contact",
    "privacy",
    "terms",
    "cookies",
    "expertise",
    "expertise-agriculture",
    "expertise-ai-digital",
    "expertise-e-mobility",
    "expertise-energy",
    "expertise-finance",
    "expertise-manufacturing",
    # capability-statement embeds its own bespoke "Get in touch" CTA
    # panel plus posture note in the source; skip the site-wide CTA so
    # the page doesn't render two of each.
    "capability-statement",
}

def _wants_final_cta(slug: str) -> bool:
    return slug not in FINAL_CTA_EXCLUDE

# Retained legacy set (unused now, kept for compatibility).
FINAL_CTA_PAGES: set[str] = {
    "about",
    "articles",
    "brw",
    "case-studies",
    "capability-statement",
    "economics-of-transitions",
    "entering-a-new-context",
    "european-impact-tracking",
    "field-research",
    "how-it-works",
    "human-side-of-technology",
    "impact-measurement",
    "impact-tracking-template",
    "innovation-dynamics",
    "interview-guide",
    "market-expansion",
    "measuring-change",
    "monitoring-evaluation-dissemination",
    "qualitative-vs-quantitative",
    "readiness-levels",
    "reporting-to-funders",
    "research-development",
    "resources",
    "sdgs",
    "who-we-serve",
    "what-we-do",
    "for-funders",
    "for-consortia",
    "research",
    "paper-e-mobility-01-anatomy-of-the-switch",
    "paper-industry-02-values-in-the-niche",
    "paper-agriculture-03-biochar-at-three-scales",
    "paper-energy-04-water-at-the-household-meter",
    "paper-ai-05-absorbing-not-deploying",
    "paper-study-01-four-hours-at-the-hub",
    "paper-study-02-asset-switch-economy",
    "paper-study-03-mine-waste-from-above",
    "esf-social-innovation",
}

# Regex: trailing italic-prose 'see also' block, exactly the pattern we
# used at the foot of most content pages. Matches a final <p> whose only
# content is one big <em>...</em>, optionally preceded by a horizontal
# rule and blank space. Applied only on the pages listed above.
# Match a trailing italic-prose "see also" paragraph on any content page,
# whether the file ends with it directly (case studies, /about, /articles)
# or whether an article-nav div follows it (all insight pages). The
# positive lookahead keeps the article-nav block intact so that only the
# italic paragraph and its preceding <hr> are removed.
_TRAILING_ITALIC_RE = re.compile(
    r'(?:<hr[^>]*/?>\s*)?'
    r'<p[^>]*>\s*<em>[\s\S]{20,2000}?</em>\s*</p>\s*'
    r'(?=(?:<div[^>]*\bclass\s*=\s*"[^"]*\barticle-nav\b[^"]*"[\s\S]*?</div>\s*)?$)',
)

# The compact contact block. Same form as /contact but abbreviated fields.
# Submissions go to marcel@transitionslab.org via FormSubmit.
CONTACT_CTA_HTML = """<section class="section-paper contact-cta-block" style="border-top:2px solid var(--ink);">
  <div class="wrap" style="max-width:900px;">
    <p class="eyebrow">Start a study</p>
    <h2 style="font-size:clamp(28px,4vw,44px);letter-spacing:-.02em;line-height:1.1;margin:0 0 14px;">Tell us the decision. We will design the study.</h2>
    <p style="font-size:17px;line-height:1.55;margin:0 0 28px;max-width:56ch;">Send a short note about what you need to know and who it concerns. We will come back with an approach, a timeline, and an honest view of what evidence can and cannot settle.</p>
    <form class="contact-form" action="https://formsubmit.co/marcel@transitionslab.org" method="POST">
      <input type="hidden" name="_captcha" value="true">
      <input type="hidden" name="_subject" value="New enquiry from transitionslab.org">
      <input type="hidden" name="_next" value="/contact?sent=1">
      <input type="text" name="_honey" style="display:none">
      <div>
        <label for="cfx-name">Your name</label>
        <input id="cfx-name" name="name" type="text" required autocomplete="name">
      </div>
      <div>
        <label for="cfx-email">Email</label>
        <input id="cfx-email" name="email" type="email" required autocomplete="email">
      </div>
      <div class="full">
        <label for="cfx-decision">The decision you are facing</label>
        <textarea id="cfx-decision" name="decision" required placeholder="What do you need to know, and who does the answer need to come from?"></textarea>
      </div>
      <button type="submit" class="contact-submit">Send message &rarr;</button>
      <p class="form-note">Confidential from the first message. Or write to <a href="mailto:marcel@transitionslab.org">marcel@transitionslab.org</a> directly.</p>
    </form>
  </div>
</section>"""

# Per-page hero band colour. Adds `hero-<colour>` to <section class="page-hero">.
# Not every slug is listed - anything absent renders on the default paper hero.
HERO_COLOR: dict[str, str] = {
    # Contact (calm, inviting sky-blue)
    "contact": "sky",
    # About / audience-facing (warm coral)
    "about": "coral",
    "who-we-serve": "coral",
    "expertise": "coral",
    # Services (grounded forest)
    "what-we-do": "forest",
    "field-research": "forest",
    "impact-measurement": "forest",
    "monitoring-evaluation-dissemination": "forest",
    "how-it-works": "forest",
    "market-expansion": "forest",
    "research-development": "forest",
    "entering-a-new-context": "forest",
    "measuring-change": "coral",
    "reporting-to-funders": "cobalt",
    # Library - case studies and articles (warm butter)
    "case-studies": "butter",
    "case-roam": "butter",
    "case-pyropower": "butter",
    "case-reef-support": "butter",
    "case-mimaji": "butter",
    "case-motopedia": "butter",
    "case-statia": "butter",
    "case-context-entry": "butter",
    "articles": "butter",
    "insight-eu-us": "butter",
    "insight-eu-africa": "butter",
    "insight-transitions-outcomes": "butter",
    "insight-ai-absorptive-capacity": "butter",
    "insight-absorbing-the-gap": "butter",
    "insight-incumbents-second-life": "butter",
    "qualitative-vs-quantitative": "cobalt",
    "insight-the-reporting-loop": "butter",
    "insight-distance-work-reward": "butter",
    "insight-one-month-not-a-trend": "butter",
    "insight-anchor-tenant": "butter",
    "insight-benefits-nobody-looked-for": "butter",
    "insight-same-queue": "butter",
    "insight-what-the-bond-secures": "butter",
    "insight-hurdle-not-risk": "butter",
    "insight-capability-slow-part": "butter",
    "insight-who-holds-the-pen": "butter",
    "insight-paying-for-what-we-curtail": "butter",
    "insight-downstream-of-the-buyer": "butter",
    "insight-own-the-battery": "butter",
    "insight-nobody-buys-a-chiller": "butter",
    "insight-second-step": "butter",
    "insight-right-to-the-tree": "butter",
    "insight-behind-the-border": "butter",
    "insight-the-smelter-contract": "butter",
    "insight-cheaper-to-verify": "butter",
    "insight-customers-who-can-leave": "butter",
    "insight-warm-house-not-cheaper": "butter",
    "insight-enough-demonstrations": "butter",
    "insight-lock-in-both-ways": "butter",
    "insight-stacking-not-switching": "butter",
    "insight-ban-is-not-the-policy": "butter",
    "insight-fire-and-livelihood": "butter",
    "insight-recycled-is-a-promise": "butter",
    "insight-who-does-it-fail-for": "butter",
    "insight-municipality-is-the-instrument": "butter",
    "insight-symbiosis-not-a-site-plan": "butter",
    "insight-twenty-kilometres-off": "butter",
    "insight-wrong-money-for-a-warehouse": "butter",
    "insight-the-mandate-is-the-mine": "butter",
    "insight-trough-before-the-dividend": "butter",
    "insight-who-pays-decides": "butter",
    "insight-when-the-agent-pays": "butter",
    "insight-whose-field-becomes-a-wetland": "butter",
    "sdgs": "coral",
    "privacy": "sky",
    "terms": "sky",
    "cookies": "sky",
    "ethics": "forest",
    "researchers": "forest",
    "mineral-flows-research": "cobalt",
    "mineral-flows-guide": "cobalt",
    "mineral-flows-attribution": "cobalt",
    "strata":                 "forest",
    "strata-method":          "forest",
    "strata-paper":           "forest",
    "strata-guide":           "forest",
    "insight-closed-mine-waste":                "butter",
    "insight-doesnt-wait-for-you-to-rebuild":   "butter",
    "insight-right-where-it-can-be-counted":    "butter",
    "insight-warning-arrived-nobody-moved":     "butter",
    "insight-see-the-field-not-the-bargain":    "butter",
    "insight-more-than-it-can-plug-in":         "butter",
    "insight-sized-to-the-rules":               "butter",
    "insight-four-hours-at-the-hub":            "butter",
    "insight-hands-never-still":                "butter",
    "insight-hidden-energy-economy":            "butter",
    "insight-a-thousand-cars-one-risk": "butter",
    "insight-survey-first-act-of-the-mine": "butter",
    "insight-adoption-is-the-research": "butter",
    "insight-load-that-grows-when-hot": "butter",
    "insight-strategic-not-financeable": "butter",
    "insight-factory-and-the-town": "butter",
    "insight-evidence-arrives-too-early": "butter",
    "insight-when-is-a-mine-green": "butter",
    "insight-extent-of-the-market": "butter",
    "insight-who-buys-the-outcome": "butter",
    "insight-no-going-back": "butter",
    "insight-scheduled-not-summoned": "butter",
    "insight-first-customer": "butter",
    "insight-local-content-local-benefit": "butter",
    "insight-permit-is-not-the-project": "butter",
    "insight-china-ships-the-factory": "butter",
    "insight-the-charger-and-the-tax": "butter",
    "insight-fuel-price-not-theirs": "butter",
    "insight-twenty-million-to-move": "butter",
    "insight-why-a-policy-travels": "butter",
    "insight-ten-winners-slowest": "butter",
    "insight-salad-lying-about-its-age": "butter",
    "insight-nothing-to-fix": "butter",
    "insight-the-saving-is-agreed": "butter",
    "insight-values-in-the-niche": "forest",
    "for-funders": "cobalt",
    "for-consortia": "cobalt",
    "research": "cobalt",
    "paper-e-mobility-01-anatomy-of-the-switch": "cobalt",
    "paper-industry-02-values-in-the-niche": "forest",
    "paper-agriculture-03-biochar-at-three-scales": "butter",
    "paper-energy-04-water-at-the-household-meter": "coral",
    "paper-ai-05-absorbing-not-deploying": "plum",
    "paper-study-01-four-hours-at-the-hub": "sage",
    "paper-study-02-asset-switch-economy": "cobalt",
    "paper-study-03-mine-waste-from-above": "ink",
    "capability-statement": "cobalt",
    "esf-social-innovation": "butter",
    # Method / framework pages (deep cobalt)
    "brw": "cobalt",
    "readiness-levels": "cobalt",
    "resources": "cobalt",
    "economics-of-transitions": "cobalt",
    "innovation-dynamics": "cobalt",
    "human-side-of-technology": "cobalt",
    "interview-guide": "cobalt",
    "impact-tracking-template": "cobalt",
    # Research programmes (forest)
}

# ────────────────────────────────────────────────────────────────────────────
# Nav
# ────────────────────────────────────────────────────────────────────────────

ABOUT = [
    ("about", "About the Lab"),
    ("who-we-serve", "Who we serve"),
    ("for-funders", "For Funders"),
    ("for-consortia", "For Consortia"),
    ("how-it-works", "How It Works"),
]

# STRATA has its own top-level nav slot so the tool, its guide and
# its method are one click away from any page.
STRATA_NAV = [
    ("strata", "Overview"),
    ("strata-guide", "Guide"),
    ("strata-method", "Method &amp; data"),
    ("strata-paper", "Companion paper"),
    ("strata-demo", "Launch app →"),
]

SERVICES = [
    ("what-we-do", "Overview"),
    ("entering-a-new-context", "Entering a New Context"),
    ("measuring-change", "Measuring Change"),
    ("reporting-to-funders", "Reporting to Funders"),
]

EXPERTISE = [
    ("expertise", "All programmes"),
    ("expertise-manufacturing", "Industry & Materials"),
    ("expertise-e-mobility", "E-Mobility & Transport"),
    ("expertise-energy", "Energy & Water Systems"),
    ("expertise-agriculture", "Agriculture & Ecosystems"),
    ("expertise-ai-digital", "AI & Digital"),
    ("expertise-finance", "Financial Inclusion"),
]

LIBRARY = [
    ("articles", "Articles &amp; insights"),
    ("case-studies", "Case studies"),
    ("resources", "Resources"),
    ("brw", "The BRW framework"),
    ("readiness-levels", "TRL &amp; SRL"),
]

NAV = [
    {"slug": "__about", "label": "About", "dropdown": ABOUT},
    {"slug": "__services", "label": "Work with us", "dropdown": SERVICES},
    {"slug": "__expertise", "label": "Programmes", "dropdown": EXPERTISE},
    {"slug": "__library", "label": "Reading", "dropdown": LIBRARY},
    {"slug": "contact", "href": "/contact", "label": "Contact"},
]


def render_nav(current_slug: str) -> str:
    """Return the <nav> element.

    Dropdown groups render as native <details>/<summary> elements. The
    browser handles the toggle natively (no JS), which sidesteps every
    click/timing issue and works identically across desktop and mobile.
    """
    out = ['<nav id="menu">']
    for item in NAV:
        is_current = item["slug"] == current_slug
        in_dropdown = False
        if "dropdown" in item:
            in_dropdown = any(slug == current_slug for slug, _ in item["dropdown"])
        current_class = " current" if is_current or in_dropdown else ""

        if "dropdown" in item:
            out.append(f'  <details class="nav-group{current_class}">')
            out.append(f'    <summary class="nav-label">{item["label"]}</summary>')
            out.append(f'    <div class="nav-dropdown">')
            for slug, label in item["dropdown"]:
                child_current = ' class="current"' if slug == current_slug else ""
                # Small country/flag adornment for specific nav entries.
                label_html = label
                if slug == "european-impact-tracking":
                    label_html = (
                        f'<img src="/assets/img/eu-flag-small.jpg" alt="" '
                        f'class="nav-flag" aria-hidden="true">{label}'
                    )
                out.append(f'      <a href="/{slug}"{child_current}>{label_html}</a>')
            out.append(f'    </div>')
            out.append(f'  </details>')
        elif item.get("cta"):
            klass = "btn btn-ghost" + (" current" if is_current else "")
            out.append(f'  <a href="{item["href"]}" class="{klass}">{item["label"]}</a>')
        else:
            klass = f' class="current"' if is_current else ""
            out.append(f'  <a href="{item["href"]}"{klass}>{item["label"]}</a>')
    out.append("</nav>")
    return "\n".join(out)


# ────────────────────────────────────────────────────────────────────────────
# Per-page metadata: description, and any category label to show as eyebrow
# ────────────────────────────────────────────────────────────────────────────

# Article authorship. Default is Transitions Lab; add per-slug overrides
# here when a piece has a different author or a co-author group.
# The byline appears on the article page (under the date + reading-time
# row) and on the /articles listing card. Slugs that never render an
# `<p class="article-meta">` block (index, expertise pages, resources)
# never see a byline - the injector is a no-op there.
DEFAULT_AUTHOR = "Transitions Lab"
# Slugs where the article-meta paragraph exists but no byline should be
# rendered. Used for house-authored data pieces (research papers, data
# attributions, tool guides) where the Lab is the collective author.
NO_BYLINE_SLUGS: set[str] = {
    "insight-where-transition-minerals-go",
    "mineral-flows-research",
    "mineral-flows-guide",
    "mineral-flows-attribution",
    "insight-china-ships-the-factory",
    "insight-the-charger-and-the-tax",
    "insight-fuel-price-not-theirs",
    "insight-twenty-million-to-move",
    "insight-why-a-policy-travels",
    "insight-ten-winners-slowest",
    "insight-salad-lying-about-its-age",
    "insight-nothing-to-fix",
    "insight-closed-mine-waste",
    "insight-doesnt-wait-for-you-to-rebuild",
    "insight-right-where-it-can-be-counted",
    "insight-warning-arrived-nobody-moved",
    "insight-see-the-field-not-the-bargain",
    "insight-more-than-it-can-plug-in",
    "insight-sized-to-the-rules",
    "insight-four-hours-at-the-hub",
    "insight-hands-never-still",
    "insight-hidden-energy-economy",
    "insight-values-in-the-niche",
    "strata",
    "strata-method",
    "strata-paper",
    "strata-guide",
}
AUTHORS: dict[str, str] = {
    # Example override:
    # "insight-some-piece": "Ada Nwosu",
}

def author_for(slug: str) -> str:
    return AUTHORS.get(slug, DEFAULT_AUTHOR)


# Per-page SEO metadata, keyed by slug. Follows the Lab's SEO metadata guide:
# title tag format "Primary Keyword | Transitions Lab" (under 60 chars),
# meta description 140-155 chars, active voice, primary keyword natural.
# `title` here overrides the entire <title>. `description` overrides the
# default fallback (which is the standfirst).
META: dict[str, dict[str, str]] = {
    "index": {
        "title": "Transitions Lab | Technology Adoption & Transition Research",
        "description": "Transitions Lab is an independent research team. We build deep, honest understanding of socio-technical transitions in the places they actually happen, so human values and lived experience shape how technologies arrive.",
    },
    "about": {
        "title": "About | Technology Transition Research | Transitions Lab",
        "description": "An independent research team based in Delft, studying how technologies meet real people. We publish our own research and measure impact for others, honestly.",
    },
    "who-we-serve": {
        "title": "Who We Serve | Transitions Lab",
        "description": "Independent evidence for companies entering markets, funders needing portfolio proof, European consortia, NGOs, and research teams. Find the fit.",
    },
    "what-we-do": {
        "title": "Work with us | Field Research & Impact Measurement | Transitions Lab",
        "description": "Three questions clients bring to the Lab: entering a new context, measuring change, reporting to funders. Independent evidence you can act on, not a slide deck.",
    },
    "field-research": {
        "title": "Field Research in Emerging Markets | Transitions Lab",
        "description": "Rigorous primary research in the places it is hardest to do well: interviews, surveys, and fieldwork in emerging and developing-market contexts.",
    },
    "impact-measurement": {
        "title": "Impact Measurement | Applied Research | Transitions Lab",
        "description": "We measure what a technology or programme actually changes, for whom, and how, across reach, depth, and experience. Independent, rigorous, repeatable.",
    },
    "european-impact-tracking": {
        "title": "European Impact Tracking | Baseline to Endline | Transitions Lab",
        "description": "Independent before-and-after impact measurement for European projects, demonstrations, and socially innovative actions. Baseline, midline, endline, done right.",
    },
    "monitoring-evaluation-dissemination": {
        "title": "Monitoring, Evaluation & Dissemination | Transitions Lab",
        "description": "Independent monitoring, evaluation, and dissemination for any project, and for European projects with Grant Agreement obligations. Grounded in evaluation science.",
    },
    "market-expansion": {
        "title": "Market & Expansion Research | Transitions Lab",
        "description": "Independent field evidence for the decision to enter a new market. Who adopts, at what price, and which failure modes to name before capital is committed.",
    },
    "research-development": {
        "title": "Research & Development Support | Transitions Lab",
        "description": "Independent field evidence for R&D-stage decisions: what to build, whom to build it for, and whether the prototype meets its real environment. TRL and SRL, read together. For corporate R&D and European R&D consortia (Horizon Europe RIA/IA, EIC, EIT KICs, LIFE, ESF+).",
    },
    "entering-a-new-context": {
        "title": "Entering a New Context | Transitions Lab",
        "description": "Independent field evidence for the decision to enter a new market, launch a new product line, or extend a working model into a new geography.",
    },
    "measuring-change": {
        "title": "Measuring Change | Field Research & Impact Measurement | Transitions Lab",
        "description": "What a technology or programme actually changes, for whom, and through what pathway. Reach, depth, and experience, measured from the human side first.",
    },
    "reporting-to-funders": {
        "title": "Reporting to Funders | MED & European Impact Tracking | Transitions Lab",
        "description": "The measurement, evaluation, and dissemination that turns a project's evidence into a defensible account. Independent, set up at the start, closed with proof.",
    },
    "how-it-works": {
        "title": "How It Works | Scope, Design, Collect, Analyse, Deliver | Transitions Lab",
        "description": "From the decision you need to settle to evidence you can act on, in weeks. Five stages: scope, design, collect, analyse and benchmark, deliver.",
    },
    "esf-social-innovation": {
        "title": "ESF+ Social Innovation: Independent Measurement | Transitions Lab",
        "description": "Independent, field-based measurement for ESF+ social innovation and social experimentation projects. Evidence of what actually changed, built for transnational calls.",
    },
    "articles": {
        "title": "Articles | Transitions Lab",
        "description": "Independent analysis and opinion pieces from Transitions Lab. Evidence-first reading of the transitions and relationships we study.",
    },
    "contact": {
        "title": "Contact | Start a Research Conversation | Transitions Lab",
        "description": "Tell us the decision you are facing and we will tell you honestly whether research can help. Confidential from the first message. No cost to ask.",
    },
    "expertise": {
        "title": "Programmes | Six Transitions We Study | Transitions Lab",
        "description": "Six standing research programmes: green industrialisation, e-mobility, energy and water systems, agriculture and ecosystems, AI and digital, financial inclusion. Each runs in Europe and where our cases come from.",
    },
    "sdgs": {
        "title": "Research by Sustainable Development Goal | Transitions Lab",
        "description": "Which of the Lab's programmes contribute to which Sustainable Development Goals. Eleven goals claimed with programmes behind them; six declined openly, so the eleven hold up.",
    },
    "privacy": {
        "title": "Privacy | Transitions Lab",
        "description": "How Transitions Lab handles your data on this site. Short, because we handle very little of it. No advertising trackers, no sold data.",
    },
    "terms": {
        "title": "Terms of use | Transitions Lab",
        "description": "The short version of what you can expect from the Transitions Lab website and what we ask in return. Reading resource, not professional advice; Lab's own copyright.",
    },
    "cookies": {
        "title": "Cookie policy | Transitions Lab",
        "description": "Everything the Lab's website stores in your browser, what it's for, and how to change your mind. No cookies by default; optional privacy-respecting analytics.",
    },
    "ethics": {
        "title": "Research Ethics | Transitions Lab",
        "description": "The five international frameworks the Lab holds every engagement to - Belmont, Helsinki, IPA and J-PAL, EU GDPR and the ESRC framework - and what consent, data handling and independence look like in practice.",
    },
    "researchers": {
        "title": "Field Researcher Network | Transitions Lab",
        "description": "The wider network of trained field researchers, local analysts and country leads the Lab works through. Who they are, how they work, and what standards every engagement is held to.",
    },
    "mineral-flows-research": {
        "title": "Where Transition Minerals Go: The Evidence Base | Transitions Lab",
        "description": "Structured synthesis of 36 studies behind the Lab's Mineral Flows Map. Six methodological strands, eleven numbered facts, and the verification status of every citation.",
    },
    "mineral-flows-guide": {
        "title": "How to read the Mineral Flows Map | Transitions Lab",
        "description": "A sixty-second tour of the interactive Mineral Flows Map, the features it carries (Africa focus, stress test, policy layer), and the patterns it makes visible in the transition mineral chain.",
    },
    "mineral-flows-attribution": {
        "title": "Mineral Flows Map: data attribution | Transitions Lab",
        "description": "Every figure on the Mineral Flows Map, its primary public source, the year of the underlying data, the confidence marker, and when the Lab last refreshed it. Refresh cadence and a version-2 backlog included.",
    },
    "strata": {
        "title": "Strata: satellite baselines for Europe's critical raw materials sites | Transitions Lab",
        "description": "Strata records what happens on the ground at Europe's critical raw materials Strategic Projects, from a pre-construction satellite baseline through every year of operation, using open Copernicus data and one method for every site.",
    },
    "strata-method": {
        "title": "Strata method and data sources | Transitions Lab",
        "description": "Every equation, threshold and dataset behind Strata: Sentinel-2 pixel indices, pixel classes, recovery clock, lifecycle stage, flags, CRMA Article 27 export, plus every Copernicus / OSM / Natura 2000 source with its licence and attribution line.",
    },
    "strata-paper": {
        "title": "Strata companion paper: method, equations, use cases, partners | Transitions Lab",
        "description": "A reading-length companion to Strata: the problem it is built for, the equations that define each indicator, four use cases with named audiences, and the partners who stand behind the tool.",
    },
    "strata-guide": {
        "title": "Strata guide: every function, every use case | Transitions Lab",
        "description": "A walkthrough of every function in the Strata app (map, lifecycle site card, live Sentinel-2 scene, Compare, Communities, Pipeline, exports) and three use cases end to end: a geological survey, a municipality, a reprocessing firm.",
    },
    "insight-closed-mine-waste": {
        "title": "You cannot decide what to do with a closed mine site if nobody has looked at it since it closed | Transitions Lab",
        "description": "Mining and quarrying produced 22.7% of EU waste in 2022, most of it around sites nobody has surveyed in decades. Article 27 of the CRMA now requires a database. The three pathways (leave / rehabilitate / reprocess) need a current picture of the ground.",
    },
    "insight-doesnt-wait-for-you-to-rebuild": {
        "title": "The next storm doesn't wait for you to rebuild: measuring resilience across sequences | Transitions Lab",
        "description": "Adaptation is assessed one event at a time. New JRC work on the Philippines and Vietnam points at the variable that decides outcomes: whether recovery finishes before the next storm starts. Holling's distinction, recovery time against return interval.",
    },
    "insight-right-where-it-can-be-counted": {
        "title": "The right exists where it can be counted: carbon-market design in Kenya and Indonesia | Transitions Lab",
        "description": "Kenya has capped what it will sell and withheld land carbon from trading. Indonesia has sent grants to 300 community groups instead. Two opposite instruments in one week, and both are answers to the same measurement problem.",
    },
    "insight-warning-arrived-nobody-moved": {
        "title": "The warning arrived. Nobody moved. Why heat-health alerts miss | Transitions Lab",
        "description": "Seven in ten adults in England saw a heat-health alert this summer. Forty-one per cent took no action, and the commonest reason was not confusion but irrelevance. The Protective Action Decision Model, applied to measurement.",
    },
    "insight-see-the-field-not-the-bargain": {
        "title": "A satellite can see the field, not the bargain: who gains when farming becomes verifiable | Transitions Lab",
        "description": "Two financings this month make the same bet on smallholder agriculture, one by satellite and one by registry. Holmström's informativeness principle, and what it does and does not promise about who captures the gain.",
    },
    "insight-more-than-it-can-plug-in": {
        "title": "The world built more solar than it can plug in: why renewable additions are about to fall | Transitions Lab",
        "description": "Roughly 2,500 GW of advanced-stage projects wait in connection queues. Barzel's theory of rationing by waiting explains who they filter out, and why the biggest industrial users have started building their way around them.",
    },
    "insight-sized-to-the-rules": {
        "title": "Sized to the rules, not the roof: industrial solar in Kenya | Transitions Lab",
        "description": "Unilever's 800 kW array covers about 30% of its Nairobi factory's electricity. The number is not caution; it is what Kenya's net-metering rules make worth building. Teece 1986 on appropriability and complementary assets, applied to commercial solar.",
    },
    "insight-four-hours-at-the-hub": {
        "title": "Four hours at the hub: time is the real fuel of Nairobi's electric boda bodas | Transitions Lab",
        "description": "Field essay from Nairobi. Kenya's electric motorcycle story is told per kilometre, but a rider owing 530 shillings a day cannot spend four of them waiting for a battery to charge. Seventeen interviews with Roam riders, mechanics, M-KOPA and Roam leadership.",
    },
    "insight-hands-never-still": {
        "title": "Hands never still: the jua kali fundis Nairobi's electric transition cannot afford to lose | Transitions Lab",
        "description": "Field essay from Nairobi. Informal mechanics keep petrol boda bodas running on an open market of Indian originals and Chinese copies. Electric motorcycles route repair through operators' service centres instead. What that does to Kenya's largest informal trade.",
    },
    "insight-hidden-energy-economy": {
        "title": "The hidden energy economy: what Nairobi's unofficial battery chargers say about the swap network | Transitions Lab",
        "description": "Field essay from Nairobi. A hidden battery-charging cabinet in Industrial Area shows how boda boda riders route around thin swap networks. What operators and regulators can learn, and how an M-Pesa-style agent model would bring sites like it inside.",
    },
    "insight-where-transition-minerals-go": {
        "title": "Where transition minerals actually go | Transitions Lab",
        "description": "Where the minerals in an electric vehicle come from, who processes them, and who captures the value. A headline reading of 36 studies on the transition mineral chain.",
    },
    "expertise-e-mobility": {
        "title": "E-Mobility & Transport Research | Transitions Lab",
        "description": "How electric and shared transport crosses from novelty to default in markets built around petrol, and whether the infrastructure keeps pace.",
    },
    "expertise-energy": {
        "title": "Energy & Water Systems Research | Transitions Lab",
        "description": "How energy and water systems are built, paid for and relied on, where the network reaches and where it never did. Mini-grids, grid integration, water delivery.",
    },
    "expertise-agriculture": {
        "title": "Agriculture & Ecosystems Research | Transitions Lab",
        "description": "How farmers and fishers adopt and benefit from new technology, and what the monitoring behind a payment actually costs them. Waste-to-value, verification, coastal work.",
    },
    "expertise-manufacturing": {
        "title": "Industry & Materials Research | Transitions Lab",
        "description": "How productive capacity is built where things are used, who captures the value, and whether the workforce capability a plant assumes actually arrives with it.",
    },
    "expertise-ai-digital": {
        "title": "AI & Digital Systems Research | Transitions Lab",
        "description": "How AI and digital tools land in contexts they were not designed for. Data centres, automation, and who a deployed system fails for.",
    },
    "expertise-finance": {
        "title": "Financial Inclusion Research | Transitions Lab",
        "description": "How payment, credit and financing systems carry, or block, every other transition that depends on someone being able to pay over time, and who is left outside them.",
    },
    "case-studies": {
        "title": "Case Studies | Field Research in Action | Transitions Lab",
        "description": "Where the Lab has worked on the ground: electric transport in Nairobi, biochar in Lombok, marine rangers in Indonesia. Real transitions, studied.",
    },
    "case-roam": {
        "title": "Electric Transport in Nairobi | Transitions Lab",
        "description": "How electric two-wheelers cross the affordability threshold in a petrol-dominated market, and what carries riders across it. A field case study.",
    },
    "case-pyropower": {
        "title": "Biochar & Clean Energy in Lombok: Pyropower | Transitions Lab",
        "description": "What happens when smallholder farmers turn crop waste into energy and soil on a decentralised, open-source kiln. A field case study.",
    },
    "case-reef-support": {
        "title": "Rangers for Marine Ecosystems: Reef Support | Transitions Lab",
        "description": "How community rangers, sensors, and satellite data combine into a shared, trustworthy picture of reef health. A socio-technical monitoring case study.",
    },
    "case-mimaji": {
        "title": "Water Transparency in Nairobi: MiMaji | Transitions Lab",
        "description": "How open data on water price and quality becomes an intervention in its own right, changing who can hold a water market to account. A field case study.",
    },
    "case-motopedia": {
        "title": "Motopedia: The Open Motorcycle Encyclopedia | Transitions Lab",
        "description": "A field engagement with Motopedia on the Nairobi Boda Boda electric transition, pairing the Lab's field evidence with Motopedia's open, visual mechanical encyclopedia. Project publishes February 2027.",
    },
    "insight-encyclopedia-for-the-two-wheeler": {
        "title": "An Encyclopedia for the Two-Wheeler | Transitions Lab",
        "description": "Why an open, visual motorcycle encyclopedia matters for the electric transition in the places where a mechanic learns on the street, and why the Lab is now publishing jointly with Motopedia.",
    },
    "case-statia": {
        "title": "Mobility on a Small Island: St. Eustatius | Transitions Lab",
        "description": "Planning transport for a Dutch Caribbean community of a few thousand, where mainland tools fail. A public-sector field case study, in Dutch and English.",
    },
    "case-context-entry": {
        "title": "Before the Capital: A Market-Entry Study | Transitions Lab",
        "description": "What a mobility venture learned before committing capital to a new market, and how field evidence turned a hopeful expansion into a reasoned one.",
    },
    "insight-eu-us": {
        "title": "Europe Invents, America Scales: The Innovation Gap | Transitions Lab",
        "description": "Europe produces world-class innovation and struggles to commercialise it; the US does the reverse. What the asymmetry means, and where evidence fits.",
    },
    "insight-eu-africa": {
        "title": "The EU and Africa: Opportunity and the Evidence In Between | Transitions Lab",
        "description": "Europe is committing hundreds of billions to Africa, and Africa is the growth market of the century. Where the two fit, and what stands between.",
    },
    "insight-transitions-outcomes": {
        "title": "Four Ways a Transition Lands: State Capacity Against Niche Success | Transitions Lab",
        "description": "A two-axis diagnostic sorting every real socio-technical transition into one of four patterns: directed, coordinated, stalled, or bounded leapfrogging.",
    },
    "insight-ai-absorptive-capacity": {
        "title": "The Asymmetry Nobody Is Metering: AI, Climate & Absorptive Capacity | Transitions Lab",
        "description": "The AI-and-climate debate is stuck on data-centre electricity. The decisive variable is which sectors are ready to convert AI into productivity, and the fossil economy has a head start.",
    },
    "insight-absorbing-the-gap": {
        "title": "Who Absorbs the Gap: Electric Mobility Where the Grid Cannot Be Assumed | Transitions Lab",
        "description": "Where the grid is unreliable, adoption is decided by which party absorbs the volatility. A reliability ledger for reading market-entry decisions in e-mobility.",
    },
    "insight-incumbents-second-life": {
        "title": "The Incumbent's Second Life: What Travels With a Capability | Transitions Lab",
        "description": "When mining incumbents redeploy into critical minerals, capability transfers with them. So does conduct. Why one is verified and the other is not.",
    },
    "qualitative-vs-quantitative": {
        "title": "Qualitative vs Quantitative: What Numbers Can and Cannot Measure | Transitions Lab",
        "description": "A plain-language guide to the two kinds of research evidence, and how they work together. What qualitative work can tell you that numbers, on their own, never will.",
    },
    "for-funders": {
        "title": "For Funders | Portfolio Verification, SROI & the Funder Dashboard | Transitions Lab",
        "description": "Independent, field-verified evidence of what a grant portfolio is actually achieving. SROI to standard, portfolio benchmarking, and a dashboard behind which every figure has been checked.",
    },
    "for-consortia": {
        "title": "For Horizon Europe Consortia | Impact, Evaluation & Engagement Work Packages | Transitions Lab",
        "description": "A non-academic partner for the impact, socio-economic evaluation, stakeholder engagement and exploitation work packages in Horizon Europe, MSCA Staff Exchanges, Erasmus+ and WIDERA consortia. Four standard WPs ready to paste into Part B.",
    },
    "research": {
        "title": "Research | Working Papers and Studies | Transitions Lab",
        "description": "The Lab's longer-form research series: working papers and studies on socio-technical transitions, published open access. One framework and one body of evidence per paper. Updated as new papers land.",
    },
    "paper-e-mobility-01-anatomy-of-the-switch": {
        "title": "Anatomy of a switch: How Nairobi riders choose electric motorcycles | Transitions Lab Working Paper No. 01",
        "description": "Twenty-three in-depth interviews read against a six-decision frame of the switch to electric motorcycles. The cost argument is settled. The remaining five decisions are where the evidence actually sits. Nairobi fieldwork, January to April 2026.",
    },
    "paper-industry-02-values-in-the-niche": {
        "title": "Values in the niche: Responsible development of waste pyrolysis at Moerdijk | Transitions Lab Working Paper No. 02",
        "description": "A qualitative case study of the Pyrolyse Proeftuin Zuid-Nederland. Strategic niche management, Quadruple Helix and values-in-design read together: three value conflicts, three policy interventions, and a value-mapping procedure other niche technologies can adopt.",
    },
    "paper-agriculture-03-biochar-at-three-scales": {
        "title": "Biochar at three scales: Lombok kilns, Dutch pilots and the industrial route | Transitions Lab Working Paper No. 03",
        "description": "One chemistry, three economic logics. A binding-constraint reading of biochar at smallholder scale on Lombok with Pyropower, at pilot scale with Charcotec at the Pyrolyse Proeftuin, and at the industrial route through Waste4ME. Three scale-specific interventions and a scale-adaptive certification protocol.",
    },
    "paper-energy-04-water-at-the-household-meter": {
        "title": "Water at the household meter: What MiMaji shows about pricing, distance and the value of knowing | Transitions Lab Working Paper No. 04",
        "description": "Six months of MiMaji platform data from one Nairobi sub-county: 138,642 posted prices, 66,118 verifications, 2,800 households using the comparator, 23 vendor interviews. Five findings on price variance, distance, platform use, vendor-side flattening and a real-time utility-side evidence source.",
    },
    "paper-ai-05-absorbing-not-deploying": {
        "title": "Absorbing, not deploying: Europe's strategic sectors and the AI absorption gap | Transitions Lab Working Paper No. 05",
        "description": "Why Europe's ten strategic sectors are the slowest AI adopters, and what the absorption gap is actually made of. Four components (capability, integration, regulation, management time), 22 interviews across six Cluster 5 firms, and the one component no instrument targets.",
    },
    "paper-study-01-four-hours-at-the-hub": {
        "title": "Four hours at the hub: Time is the real fuel of Nairobi's electric boda bodas | Transitions Lab Study No. 01",
        "description": "Thirteen riders, six hubs, 182 shift-days, 1,420 swap events, 11,400 rider-hours. Minute-level reconstruction of what the Nairobi electric boda boda economy actually costs the rider, and why the shift structure matters more than the queue.",
    },
    "paper-study-02-asset-switch-economy": {
        "title": "The asset-switch economy: PAYG lending from solar to motorcycles | Transitions Lab Study No. 02",
        "description": "The switchable collateral at the heart of PAYG lending, read across off-grid solar, electric motorcycles, water platforms and clean cookstoves. Volatility transfer, infrastructure as unpriced risk, and a cumulative switch-exposure index for the regulator.",
    },
    "paper-study-03-mine-waste-from-above": {
        "title": "Mine waste as a resource, read from above: Strata at scale for CRMA Article 27 | Transitions Lab Study No. 03",
        "description": "4,618 closed mine-waste sites across Finland, Spain, Portugal, Sweden and Poland, each read through the Strata satellite lifecycle card. What the satellite settles at scale, what it doesn't, and how to spend the field budget on the 16 per cent cluster that matters for critical raw materials.",
    },
    "capability-statement": {
        "title": "Capability Statement | Transitions Lab",
        "description": "The Lab's field-research capabilities, methods, programme reach and engagement types. Independent, evidence-first work designed for decisions that cannot be settled from a desk.",
    },
    "insight-the-reporting-loop": {
        "title": "The Reporting Loop: Why Funders Learn From Grantees | Transitions Lab",
        "description": "The structural reason grant portfolios keep looking rosier than they are, why more dashboards and more indicators don't fix it, and what a genuine alternative would have to look like.",
    },
    "insight-distance-work-reward": {
        "title": "The Distance Between the Work and the Reward | Transitions Lab",
        "description": "One climate venture needs a verification apparatus to function. Another needs a purchase order. The difference is the distance between the person who bears the cost of change and the person who receives the benefit.",
    },
    "insight-one-month-not-a-trend": {
        "title": "One Month Is Not a Trend: Venture Money and Infrastructure Economics | Transitions Lab",
        "description": "Southeast Asian startup funding fell 84% in a month while climate companies kept raising. A percentage without its base is not a finding, and infrastructure economics do not fit a ten-year fund.",
    },
    "insight-anchor-tenant": {
        "title": "The Anchor Tenant: How Platforms Became the Utility Nobody Elected | Transitions Lab",
        "description": "Grab is putting a charging network inside its driver app. Yulu is renting out 200,000 electric bikes. Both solve an infrastructure-financing problem by owning the demand, and concentrate three dependencies on one counterparty.",
    },
    "insight-benefits-nobody-looked-for": {
        "title": "The Benefits Nobody Was Looking For | Transitions Lab",
        "description": "New evidence that upgrading informal settlements produces heat resilience raises a harder question than whether it is true. The benefit was not hidden; it was never in the results framework.",
    },
    "insight-same-queue": {
        "title": "Standing in the Same Queue | Transitions Lab",
        "description": "A 74 MW solar plant in Timor-Leste and an AI data-centre order from the same factories. Transformer lead times have doubled since 2021. Nobody publishes what small buyers in small markets are actually paying, or waiting.",
    },
    "insight-what-the-bond-secures": {
        "title": "What the Bond Is Actually Secured On | Transitions Lab",
        "description": "African off-grid solar has become an asset class by turning household repayments into collateral. The security is not the hardware. It is the ability to switch the light off, and water has no equivalent.",
    },
    "insight-hurdle-not-risk": {
        "title": "The Hurdle Is Not the Risk | Transitions Lab",
        "description": "A new vehicle aims to channel Nigerian pension savings into climate infrastructure, backed by a US$253m first-loss commitment. The evidence suggests credit risk is not what has been keeping the funds out.",
    },
    "insight-capability-slow-part": {
        "title": "Capability Is the Slow Part | Transitions Lab",
        "description": "A fabrication programme in Nigeria and a 24 GW target in Indonesia are constrained by the same thing, and it is not money. Capability formation runs on a decade timescale, not a twelve-month one.",
    },
    "insight-who-holds-the-pen": {
        "title": "Who Holds the Pen on the Standard | Transitions Lab",
        "description": "An open battery-swapping network in Kenya solves the fragmentation problem holding African motorcycle electrification back. Open architecture is a technical property; whether the standard is governed is a separate question.",
    },
    "insight-paying-for-what-we-curtail": {
        "title": "Paying for Power You Curtail | Transitions Lab",
        "description": "Kenya generates around 93 per cent of its electricity from renewables and has some of the region's most expensive power. A plan to more than triple generation does not address why.",
    },
    "insight-downstream-of-the-buyer": {
        "title": "Resilience Is Downstream of the Buyer | Transitions Lab",
        "description": "A development bank lent US$100 million to a commodity trader to reach smallholders. That is a diagnosis, and it revives an old question about bundled credit, inputs and offtake.",
    },
    "insight-own-the-battery": {
        "title": "Own the Battery, Rent the Shopfront | Transitions Lab",
        "description": "Two battery-swapping companies raised money this month with opposite architectures. The choice is a make-or-buy decision with a testable answer.",
    },
    "insight-nobody-buys-a-chiller": {
        "title": "Nobody Buys a Chiller | Transitions Lab",
        "description": "Industrial efficiency projects with three-year paybacks routinely do not get done. A new US$100 million platform treats that as a financing problem. It is mostly a risk and attention problem, and the product being sold is a counterfactual.",
    },
    "insight-second-step": {
        "title": "The Value Is in the Second Step | Transitions Lab",
        "description": "Firm power was the binding constraint on African mineral processing. It now has a working answer in the Congolese copperbelt. The tariff schedule was always the other half.",
    },
    "insight-right-to-the-tree": {
        "title": "The Right That Matters Is to the Tree | Transitions Lab",
        "description": "A US$2 billion restoration programme has launched for Asia and the Pacific. The evidence says the constraint is not ownership of the land but permission to cut the tree down.",
    },
    "insight-behind-the-border": {
        "title": "Behind the Border | Transitions Lab",
        "description": "Around 60 per cent of Africa's trade costs sit inside countries rather than at their borders. Variance, not price, is what stops firms depending on each other.",
    },
    "insight-the-smelter-contract": {
        "title": "The Smelter Contract | Transitions Lab",
        "description": "A US$45 billion compute deal includes 460 MW at one site. That is how smelters buy power, and there is sixty years of evidence about those bargains.",
    },
    "insight-cheaper-to-verify": {
        "title": "The Cheaper It Gets to Verify, the Less Anyone Visits | Transitions Lab",
        "description": "Satellite radar can now confirm whether a rice paddy was flooded, plot by plot. That is a real advance. It also removes the last budgeted reason anybody had to go and look.",
    },
    "insight-customers-who-can-leave": {
        "title": "The Customers Who Can Leave | Transitions Lab",
        "description": "South African miners are building three gigawatts of their own power. Every large customer that leaves the grid takes its share of the fixed costs with it. Tariff design decides who pays.",
    },
    "insight-warm-house-not-cheaper": {
        "title": "A Warm House Is Not a Cheaper One | Transitions Lab",
        "description": "Greece has €4.77 billion for vulnerable households. The prebound effect says the poorest will receive comfort rather than savings, which is a real benefit and not the one the fund promised.",
    },
    "insight-enough-demonstrations": {
        "title": "Europe Has Enough Demonstrations | Transitions Lab",
        "description": "European crop forecasts are down and the pilots have done their job. Feasibility evidence is not adoption evidence, because of who volunteers for a demonstration.",
    },
    "insight-lock-in-both-ways": {
        "title": "The Lock-In Runs Both Ways | Transitions Lab",
        "description": "The DRC wants to make battery precursor rather than export cobalt. The barrier is qualification, and the same mechanism that shuts the door is why it is worth opening, if the window stays open.",
    },
    "insight-stacking-not-switching": {
        "title": "Stacking, Not Switching | Transitions Lab",
        "description": "Africa will install 17 GW of solar this year and three quarters of it is invisible to official statistics. We can see it because China publishes what it ships. Capacity installed is not fuel displaced.",
    },
    "insight-ban-is-not-the-policy": {
        "title": "The Ban Is Not the Policy | Transitions Lab",
        "description": "Zimbabwe will stop lithium concentrate exports in January and has one processing plant. Morocco is starting battery production without needing a restriction at all. The difference is whether the threat is credible and whether the plant is open.",
    },
    "insight-fire-and-livelihood": {
        "title": "The Fire Was Put Out by People Making a Living | Transitions Lab",
        "description": "Europe's landscapes did not burn like this when people grazed, coppiced and farmed them. Fuel management was a by-product of a livelihood. You cannot purchase a by-product directly without changing what it costs.",
    },
    "insight-recycled-is-a-promise": {
        "title": "A Recycled Material Is a Promise | Transitions Lab",
        "description": "The Commission reviewed 120 Horizon projects to find out why circular technologies fail to scale. Not one of the recurring bottlenecks it identified is a recycling technology.",
    },
    "insight-who-does-it-fail-for": {
        "title": "Who Does It Fail For? | Transitions Lab",
        "description": "An accuracy figure is an average and a clinic experiences a distribution. The errors from a system built to include underserved speakers will fall along the same axis as the exclusion.",
    },
    "insight-municipality-is-the-instrument": {
        "title": "The Municipality Is the Instrument | Transitions Lab",
        "description": "Only 16 per cent of Europe's small municipalities have an adaptation plan. Every adaptation instrument assumes an organisation of a certain size. Below that, more funding does not help.",
    },
    "insight-symbiosis-not-a-site-plan": {
        "title": "Symbiosis Does Not Arrive on a Site Plan | Transitions Lab",
        "description": "Rwanda and Namibia are taking the industrial ecosystem as the unit of intervention. The model they are borrowing accreted over twenty years and was never designed.",
    },
    "insight-twenty-kilometres-off": {
        "title": "The Village Twenty Kilometres Off the Road | Transitions Lab",
        "description": "A corridor redistributes market access before it creates it, and the places that lose experience no measurable event.",
    },
    "insight-wrong-money-for-a-warehouse": {
        "title": "Equity Is the Wrong Money for a Warehouse | Transitions Lab",
        "description": "A Nigerian agritech has raised working capital on the domestic commercial paper market. The right instrument arriving for the first time changes what a founder should be optimising for.",
    },
    "insight-the-mandate-is-the-mine": {
        "title": "The Mandate Is the Mine | Transitions Lab",
        "description": "A R47 billion synthetic aviation fuel project in the Northern Cape is being built against demand that exists only because of an EU quota. The resource underneath this asset is legislative.",
    },
    "insight-trough-before-the-dividend": {
        "title": "The Trough Before the Dividend | Transitions Lab",
        "description": "European farm-resilience evidence shows the practice is profitable across ten years and unaffordable in year two. Adaptive capacity is a balance-sheet variable, not a knowledge variable.",
    },
    "insight-who-pays-decides": {
        "title": "Who Pays Decides What Gets Built | Transitions Lab",
        "description": "Firm clean power has a buyer willing to pay a premium. That solves the hardest problem in energy innovation and hands the direction of technical change to one class of customer.",
    },
    "insight-when-the-agent-pays": {
        "title": "When the Agent Pays | Transitions Lab",
        "description": "India is extending a family delegation framework to software agents on UPI. The mechanism transfers and the thing that made it safe does not.",
    },
    "insight-whose-field-becomes-a-wetland": {
        "title": "Whose Field Becomes a Wetland | Transitions Lab",
        "description": "Europe's restoration law's hard part is allocation. Costs are concentrated and benefits are diffuse, which predicts who organises and where the sites end up.",
    },
    "insight-a-thousand-cars-one-risk": {
        "title": "A Thousand Cars, One Risk | Transitions Lab",
        "description": "Tesla put around a thousand driverless Cybercabs on Austin streets. A taxi fleet with drivers is a thousand independent risks. A robotaxi fleet is one risk repeated a thousand times.",
    },
    "insight-survey-first-act-of-the-mine": {
        "title": "The Survey Is the First Act of the Mine | Transitions Lab",
        "description": "Congo is spending $180 million to map what is under its own ground and intends to keep the result in a state databank with tiered access. Owning the survey is the negotiation, conducted in advance.",
    },
    "insight-adoption-is-the-research": {
        "title": "Adoption Is Not the End of the Research | Transitions Lab",
        "description": "Europe has identified the gap between research and uptake. Filling it means treating uptake as science rather than outreach, with a method, a budget line and an independent evaluator.",
    },
    "insight-load-that-grows-when-hot": {
        "title": "The Load That Grows When It Is Hot | Transitions Lab",
        "description": "Data centres are planned as flat demand. Cooling load rises with temperature, which is the same day the rest of the system peaks. That is not baseload, and grid planning treats it as the opposite.",
    },
    "insight-strategic-not-financeable": {
        "title": "Strategic Is Not the Same as Financeable | Transitions Lab",
        "description": "Twenty-three of sixty EU strategic critical mineral projects may not reach a final investment decision. Instruments that raise the mean and instruments that narrow the distribution are not the same thing.",
    },
    "insight-factory-and-the-town": {
        "title": "The Factory Cannot Transition Without the Town | Transitions Lab",
        "description": "An Italian court has upheld the shutdown of the Taranto blast furnaces. The displaced-worker evidence says most of the loss is not unemployment. It is lower wages, permanently.",
    },
    "insight-evidence-arrives-too-early": {
        "title": "The Evidence Arrives Too Early | Transitions Lab",
        "description": "Hungary's central bank is considering climate scenarios in monetary policy. Climate models run to 2100. Monetary policy runs to two years. Carney called it the tragedy of the horizon.",
    },
    "insight-when-is-a-mine-green": {
        "title": "When Is a Mine Green Infrastructure? | Transitions Lab",
        "description": "Europe is deciding how sustainable finance frameworks should treat critical minerals mining. It sounds like a classification question. It is really a distributional one.",
    },
    "insight-extent-of-the-market": {
        "title": "The Extent of the Market | Transitions Lab",
        "description": "The AfCFTA Secretariat wants two or three cross-border anchor projects rather than fifty-four national strategies. Adam Smith explained why in 1776, and the obstacles are not tariffs.",
    },
    "insight-who-buys-the-outcome": {
        "title": "Who Buys the Outcome? | Transitions Lab",
        "description": "The Commission's carbon farming buyers club identifies the right problem. A farmer produces six outputs, one has a price, and the other five beneficiaries are not on the invoice.",
    },
    "insight-no-going-back": {
        "title": "When There Is No Going Back | Transitions Lab",
        "description": "A €40 million European research programme has opened on novel ecosystems. Once a historical baseline is off the table, restoration becomes a choice about which future counts.",
    },
    "insight-the-saving-is-agreed": {
        "title": "The Saving Is Agreed | Transitions Lab",
        "description": "Twenty-three interviews with riders, mechanics, a lender's agent, a manufacturer and a policy advocate in Nairobi. Nobody disputes that an electric motorcycle is cheaper to run - and very little else about the transition is settled.",
    },
    "insight-values-in-the-niche": {
        "title": "Values in the Niche: Dutch Waste Pyrolysis at Moerdijk | Transitions Lab",
        "description": "Whether pyrolysis is being developed responsibly in the Netherlands turns less on its chemistry than on whether the actors around it share a value system strong enough to carry an immature technology to market. A case study of the Pyrolyse Proeftuin Zuid-Nederland.",
    },
    "insight-scheduled-not-summoned": {
        "title": "Scheduled, Not Summoned | Transitions Lab",
        "description": "A Lagos operator is halving mobility fares by scheduling passengers rather than summoning them. It removed the most expensive feature in urban mobility, which is spontaneity.",
    },
    "insight-first-customer": {
        "title": "Nobody Wants to Be the First Customer | Transitions Lab",
        "description": "Europe is reforming procurement to weight quality, resilience and supply chains against price. The gap is real. The first buyer pays for everybody else, and lowest-price tendering makes it worse.",
    },
    "insight-local-content-local-benefit": {
        "title": "Local Content Is Not the Same as Local Benefit | Transitions Lab",
        "description": "Ghana is transferring mining work to Ghanaian contractors and workers warn wages will fall. Competition among sellers to one buyer transmits the pressure to labour by design.",
    },
    "insight-permit-is-not-the-project": {
        "title": "The Permit Is Not the Project | Transitions Lab",
        "description": "Europe is reopening its water law to speed mineral permits. The statistic being measured is application-to-decision. The one that decides whether the plant is built is decision-to-operation.",
    },
    "insight-china-ships-the-factory": {
        "title": "China Ships the Factory, Not Just the Car | Transitions Lab",
        "description": "Where Chinese EV makers are actually building now, which Western plants they are buying, and how fast their share of the car market is moving outside their own. A map of ten operating overseas plants and five more on the way.",
    },
    "insight-the-charger-and-the-tax": {
        "title": "The Charger and the Tax: Kenya's Electric Signal | Transitions Lab",
        "description": "Kenya's electric-mobility signal is pulling both ways. Ruto directed duty-free import for 100,000 EVs and signed a US$3bn charging-hub MOU; the Finance Bill 2026 proposes 16% VAT on the same vehicles, batteries and chargers. Five findings, three alert signals, one source per line.",
    },
    "insight-fuel-price-not-theirs": {
        "title": "The Fuel Price Was Never Theirs to Set | Transitions Lab",
        "description": "Coal overtook gas in Bangladeshi generation in July, despite years of investment in LNG import infrastructure. The terminals work. The plants work. The one variable the country did not control turned out to be the one that decided whether any of it would run.",
    },
    "insight-twenty-million-to-move": {
        "title": "Twenty Million to Move Twenty-Three Billion | Transitions Lab",
        "description": "The African Development Bank is putting $20 million of project preparation support behind four green hydrogen projects representing $23 billion of prospective investment. The ratio is the story, and so is one word in the instrument: reimbursable.",
    },
    "insight-why-a-policy-travels": {
        "title": "Why a Policy Travels | Transitions Lab",
        "description": "New comparative work across forty European contexts finds five governance configurations for just transitions and no universally superior one. That is not a disappointing result. It is the finding, and it changes what a successful pilot is evidence of.",
    },
    "insight-ten-winners-slowest": {
        "title": "Europe Picked Ten Strategic Sectors for AI. They're Adopting It Slowest. | Transitions Lab",
        "description": "New Commission figures show AI use in the EU's ten strategic sectors rising from 7 to 18 per cent. In the economy those sectors were carved out of, it went from 8 to 20. The gap did not close. It widened.",
    },
    "insight-salad-lying-about-its-age": {
        "title": "Your Salad Is Lying About Its Age: Smart Expiry Dates | Transitions Lab",
        "description": "A Horizon project can now predict spoilage from sensors instead of a printed date. Buried in its own reporting is the finding that should slow everyone down: the treatment that keeps salad fresh longer does nothing to the pathogens.",
    },
    "insight-nothing-to-fix": {
        "title": "You Can't Train a Technician Who Has Nothing to Fix | Transitions Lab",
        "description": "Africa Skills Week is in Harare this week with a roadmap for turning training into industrial value. The plants that would do the teaching are still being negotiated, and the skill that matters has never been transferable by certificate.",
    },
    "economics-of-transitions": {
        "title": "The Economics of Transitions | Transitions Lab",
        "description": "A working glossary of the economic ideas behind how technologies actually land, each anchored to a canonical source and tied to a Lab case where the concept applies.",
    },
    "innovation-dynamics": {
        "title": "Technology & Innovation Dynamics | Transitions Lab",
        "description": "Management of technology, how technologies and the firms behind them evolve, compete, and win. Five clusters, each anchored to its canonical source and, where the Lab has one, an applied case.",
    },
    "human-side-of-technology": {
        "title": "The Human Side of Technology | Transitions Lab",
        "description": "Social science and human behaviour: why people adopt, resist, trust, and abandon technologies, and why none of it shows up in the specification. Six clusters, each anchored to its canonical source.",
    },
    "readiness-levels": {
        "title": "TRL and SRL Explained: The Two Axes of Readiness | Transitions Lab",
        "description": "Technology Readiness Levels and Societal Readiness Levels explained, with references: what the nine levels mean, and why both axes decide success.",
    },
    "resources": {
        "title": "Resources | Frameworks, Methods & Guides | Transitions Lab",
        "description": "Frameworks, methods, and tools from the Lab's research, published openly: the BRW framework, measurement method, TRL and SRL guides, and more.",
    },
    "interview-guide": {
        "title": "In-Depth Interview Guide | Field Research Method | Transitions Lab",
        "description": "How the Lab reaches depth in qualitative fieldwork: the five-levels-down principle, the funnel structure, and the probing techniques behind it.",
    },
    "impact-tracking-template": {
        "title": "European Impact-Tracking Template | Transitions Lab",
        "description": "A fill-in framework for measuring the before-and-after impact of a European project or demonstration: baseline, midline, endline.",
    },
    "brw": {
        "title": "The BRW Framework: Bypass, Repurpose, Weaken | Transitions Lab",
        "description": "A mechanism-based typology of how niche technologies engage entrenched regimes: bypass, repurpose, or weaken, matched to the barriers they face.",
    },
}

# Pages that exist in the site map but content is not yet supplied.
# The build creates a lightweight, noindex stub so links resolve.
STUB_TITLES: dict[str, str] = {
    "field-research": "Field Research",
    "impact-measurement": "Impact Measurement",
    "european-impact-tracking": "European Impact Tracking",
    "monitoring-evaluation-dissemination": "Monitoring, Evaluation & Dissemination",
    "how-it-works": "How It Works",
    "contact": "Contact",
    "resources": "Resources",
    "interview-guide": "Interview Guide",
    "impact-tracking-template": "Impact Tracking Template",
    "brw": "The BRW Framework",
    "case-roam": "Electric Transport in Nairobi",
    "case-pyropower": "Pyropower - Biochar in Lombok",
    "case-reef-support": "Reef Support - Community Marine Rangers",
    "case-mimaji": "MiMaji - Water Transparency in Nairobi",
    "case-motopedia": "Motopedia - The Open Motorcycle Encyclopedia",
    "case-statia": "St. Eustatius - Small-Island Mobility",
    "case-context-entry": "Market-Entry Study, East Africa",
    "insight-eu-us": "Europe Invents, America Scales",
    "insight-eu-africa": "The EU and Africa",
    "insight-transitions-outcomes": "Four Ways a Transition Lands",
    "insight-ai-absorptive-capacity": "The Asymmetry Nobody Is Metering",
    "insight-absorbing-the-gap": "Who Absorbs the Gap",
    "insight-incumbents-second-life": "The Incumbent's Second Life",
    "qualitative-vs-quantitative": "Qualitative vs Quantitative",
    "for-funders": "For Funders",
    "for-consortia": "For Consortia",
    "research": "Research",
    "paper-e-mobility-01-anatomy-of-the-switch": "Working Paper No. 01",
    "paper-industry-02-values-in-the-niche": "Working Paper No. 02",
    "paper-agriculture-03-biochar-at-three-scales": "Working Paper No. 03",
    "paper-energy-04-water-at-the-household-meter": "Working Paper No. 04",
    "paper-ai-05-absorbing-not-deploying": "Working Paper No. 05",
    "paper-study-01-four-hours-at-the-hub": "Study No. 01",
    "paper-study-02-asset-switch-economy": "Study No. 02",
    "paper-study-03-mine-waste-from-above": "Study No. 03",
    "insight-the-reporting-loop": "The Reporting Loop",
    "expertise-energy": "Energy & Water Systems",
    "expertise-agriculture": "Agriculture & Ecosystems",
    "expertise-manufacturing": "Industry & Materials",
    "expertise-ai-digital": "AI & Digital Systems",
    "expertise-finance": "Financial Inclusion",
}

# Sitemap priority per section (approximate).
SITEMAP_PRIORITY = {
    "/": 1.0,
    "/about": 0.8,
    "/what-we-do": 0.9,
    "/entering-a-new-context": 0.85,
    "/research-development": 0.8,
    "/measuring-change": 0.85,
    "/reporting-to-funders": 0.85,
    "/expertise": 0.9,
    "/who-we-serve": 0.8,
    "/for-funders": 0.75,
    "/case-studies": 0.85,
    "/contact": 0.6,
}


# ────────────────────────────────────────────────────────────────────────────
# Minimal markdown → HTML converter, scoped to what our content uses
# ────────────────────────────────────────────────────────────────────────────

BOLD_RE = re.compile(r"\*\*([^*][^*]*?)\*\*")
ITALIC_RE = re.compile(r"(?<![*A-Za-z0-9])\*([^*\n]+?)\*(?![*A-Za-z0-9])")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
IMAGE_COMMENT_RE = re.compile(r"^<!--\s*IMAGE\s+.*?-->\s*$", re.DOTALL)
HTML_BLOCK_OPEN_RE = re.compile(r"^<(figure|div|section|video|iframe|table|aside|picture|form|ul|ol|blockquote|nav|article|main|header|footer|script|canvas|style)\b", re.IGNORECASE)
HTML_ENTITY_RE = re.compile(r"&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]{1,31});")
SECTION_EYEBROW_RE = re.compile(r"^\*\*(§[^*]+)\*\*\s*$")
TOPLINE_SECTION_RE = re.compile(r"^§\s+/\s*(.+)$")
ABS_LINK_RE = re.compile(r"https?://(?:www\.)?transitionslab\.org(/[^\"' )]*)?")


def rewrite_links(url: str) -> str:
    """Turn https://www.transitionslab.org/xxx.html into /xxx."""
    m = ABS_LINK_RE.match(url)
    if not m:
        return url
    path = m.group(1) or "/"
    if path.endswith(".html"):
        path = path[:-5]
    if path == "/index":
        path = "/"
    return path


IMAGE_COMMENT_INLINE_RE = re.compile(r"<!--\s*IMAGE\b.*?-->", re.DOTALL)
INLINE_SPAN_RE = re.compile(r"<span\b[^>]*>.*?</span>", re.DOTALL)
# Common inline HTML tags allowed to pass through paragraphs
# untouched. Matches openings, closings and self-closings, with
# any attribute list. Just the tag boundary is stashed — text
# between the tags is still html-escaped and markdown-processed.
INLINE_HTML_TAG_RE = re.compile(
    r"</?(?:a|strong|em|code|br|mark|sub|sup|abbr|time|kbd|small|"
    r"i|b|u|s|del|ins|q|cite|figure|img|figcaption)"
    r"(?:\s+[^>]*)?/?>",
    re.IGNORECASE,
)
TABLE_SEP_RE = re.compile(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$")


def _split_row(line: str) -> list[str]:
    """Split a markdown table row on unescaped pipes."""
    s = line.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _parse_table(lines: list[str], i: int) -> tuple[str, int]:
    """Parse a pipe-table starting at lines[i]. Returns (html, next_i)."""
    header = _split_row(lines[i])
    i += 2  # skip header line + separator
    rows: list[list[str]] = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append(_split_row(lines[i]))
        i += 1

    parts = ['<div class="table-wrap"><table class="tbl">']
    parts.append("<thead><tr>")
    for h in header:
        parts.append(f"<th>{inline(h)}</th>")
    parts.append("</tr></thead>")
    if rows:
        parts.append("<tbody>")
        for row in rows:
            parts.append("<tr>")
            for cell in row:
                parts.append(f"<td>{inline(cell)}</td>")
            parts.append("</tr>")
        parts.append("</tbody>")
    parts.append("</table></div>")
    return "".join(parts), i


def inline(text: str) -> str:
    """Apply inline transforms to a run of text. Assumes text is *not* HTML-escaped yet.

    HTML IMAGE placeholder comments (`<!-- IMAGE ... -->`) are preserved as
    real HTML comments in the output so they stay invisible on the page but
    remain visible in view-source for whoever is later swapping images in.
    """
    # Stash any inline IMAGE comments and <span> tags so HTML escaping does
    # not turn them into literal text on the page.
    stashed: list[str] = []

    def _stash(m: re.Match) -> str:
        stashed.append(m.group(0))
        return f"\x00IMG{len(stashed) - 1}\x00"

    text = IMAGE_COMMENT_INLINE_RE.sub(_stash, text)
    text = INLINE_SPAN_RE.sub(_stash, text)
    # Preserve raw inline HTML tags (a, strong, em, code, br, mark,
    # sub, sup, etc.) authored directly in markdown. Only the tag
    # boundary is stashed — content between an <a> and </a> is
    # still html-escaped and markdown-processed as usual.
    text = INLINE_HTML_TAG_RE.sub(_stash, text)
    # Preserve any pre-existing HTML entities (&amp;, &rarr;, &middot;,
    # numeric refs) so the escape step below does not double-escape them
    # into &amp;amp;, &amp;rarr;, etc.
    text = HTML_ENTITY_RE.sub(_stash, text)

    # Escape first so we don't corrupt user text; then re-inject our tags
    text = htmllib.escape(text, quote=False)

    # Links
    def link_sub(m: re.Match) -> str:
        label = m.group(1)
        raw = m.group(2)
        url = rewrite_links(raw)
        external = url.startswith("http")
        attrs = ' target="_blank" rel="noopener"' if external else ""
        return f'<a href="{htmllib.escape(url, quote=True)}"{attrs}>{label}</a>'

    text = LINK_RE.sub(link_sub, text)

    # Bold before italic (so **x** doesn't get eaten by italic pass)
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITALIC_RE.sub(r"<em>\1</em>", text)
    text = INLINE_CODE_RE.sub(r"<code>\1</code>", text)

    # Restore the stashed HTML. For <span> tags, recursively process the inner
    # content so markdown links, bold, italic, and code inside a highlight or
    # other inline span still get rendered.
    span_split = re.compile(r"(<span\b[^>]*>)(.*)(</span>)", re.DOTALL)
    for idx, comment in enumerate(stashed):
        if comment.startswith("<span"):
            m = span_split.match(comment)
            if m:
                open_tag, inner, close_tag = m.group(1), m.group(2), m.group(3)
                comment = open_tag + inline(inner) + close_tag
        text = text.replace(f"\x00IMG{idx}\x00", comment)
    return text


@dataclass
class Page:
    slug: str
    title: str                      # H1 text
    eyebrow_top: str | None         # top "§ / label" if present
    standfirst_html: str | None     # italic lede paragraph
    body_html: str                  # body prose
    description: str                # meta description


CITE_TAG_RE = re.compile(r"</?cite\b[^>]*>", re.IGNORECASE)


def strip_author_notes(md: str) -> str:
    """Remove author-only artefacts before rendering.

      - <!-- NOTE ... --> comments (keeps <!-- IMAGE ... --> placeholders).
      - <cite index="X-Y">...</cite> tags: research-tool artefacts that
        would otherwise render as literal HTML on the page. The enclosed
        text is preserved as ordinary prose; the source list at the
        bottom of each insight/case remains the readable backlink set.
    """
    def _drop_comment(match: re.Match) -> str:
        body = match.group(0)
        if re.search(r"IMAGE", body, re.IGNORECASE):
            return body
        return ""
    md = re.sub(r"<!--.*?-->", _drop_comment, md, flags=re.DOTALL)
    md = CITE_TAG_RE.sub("", md)
    return md


def parse_markdown(md: str) -> tuple[str | None, str, str | None, str]:
    """Return (top_eyebrow, title, standfirst_html, body_html).

    Consumes the top "§ / label" line, the H1, and the first italic-only
    paragraph after it (as standfirst). Everything else becomes body.
    """
    md = strip_author_notes(md)
    lines = md.split("\n")
    top_eyebrow: str | None = None
    title: str | None = None
    standfirst: str | None = None
    body_lines: list[str] = []

    i = 0
    # 1. Optional top-line "§ / label"
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines):
        m = TOPLINE_SECTION_RE.match(lines[i].strip())
        if m:
            top_eyebrow = m.group(1).strip()
            i += 1

    # 2. H1
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        title = lines[i][2:].strip()
        i += 1
    else:
        raise ValueError("Missing H1 title")

    # 3. First italic-only paragraph = standfirst
    while i < len(lines) and not lines[i].strip():
        i += 1
    para: list[str] = []
    while i < len(lines) and lines[i].strip():
        para.append(lines[i])
        i += 1
    if para:
        joined = " ".join(l.strip() for l in para)
        if joined.startswith("*") and joined.endswith("*") and not joined.startswith("**"):
            standfirst = joined.strip("*").strip()
        else:
            # Not a standfirst - put it back in the body
            body_lines.extend(para)

    # 4. Rest is body
    body_lines.extend(lines[i:])
    body_html = md_body_to_html("\n".join(body_lines))
    standfirst_html = inline(standfirst) if standfirst else None

    return top_eyebrow, title, standfirst_html, body_html


def md_body_to_html(md: str) -> str:
    """Very small markdown parser for the subset used by these content files."""
    out: list[str] = []
    lines = md.split("\n")
    i = 0

    def close_list(kind: str | None):
        if kind:
            out.append(f"</{kind}>")

    list_kind: str | None = None  # 'ul' or 'ol'

    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()

        # blank line
        if not stripped:
            close_list(list_kind); list_kind = None
            i += 1
            continue

        # HTML passthrough (IMAGE placeholders)
        if IMAGE_COMMENT_RE.match(stripped):
            close_list(list_kind); list_kind = None
            out.append(stripped)
            i += 1
            continue

        # HTML block passthrough (<figure>…</figure>, <div>…</div>, etc.)
        # Counts nested opens/closes of the same tag so that a block like
        # <div class="stage">…<div class="stage-num">01</div>…</div> is
        # captured as ONE block instead of stopping at the inner </div>.
        block_open = HTML_BLOCK_OPEN_RE.match(stripped)
        if block_open:
            close_list(list_kind); list_kind = None
            tag = block_open.group(1).lower()
            open_re = re.compile(rf"<{tag}\b", re.IGNORECASE)
            close_re = re.compile(rf"</{tag}\s*>", re.IGNORECASE)
            block: list[str] = [raw]
            depth = len(open_re.findall(raw)) - len(close_re.findall(raw))
            i += 1
            # Slurp until every open of this tag has its matching close.
            while i < len(lines) and depth > 0:
                block.append(lines[i])
                depth += len(open_re.findall(lines[i])) - len(close_re.findall(lines[i]))
                i += 1
            out.append("\n".join(block))
            continue

        # section eyebrow: **§ ... ** - drop entirely; the H2 that follows
        # carries the meaning, so the eyebrow is redundant.
        m = SECTION_EYEBROW_RE.match(stripped)
        if m:
            close_list(list_kind); list_kind = None
            i += 1
            continue

        # One-line raw HTML: starts with a tag and either self-closes or
        # completes on the same line. Passes through unescaped so inline
        # <a>, <img>, and <p><a></p> markup stops being HTML-escaped.
        if stripped.startswith("<") and (
            stripped.endswith("/>") or
            re.search(r"</\w+\s*>\s*$", stripped) or
            re.match(r"^<img\s", stripped, re.IGNORECASE)
        ):
            close_list(list_kind); list_kind = None
            out.append(stripped)
            i += 1
            continue

        # horizontal rule
        if stripped == "---" or stripped == "***":
            close_list(list_kind); list_kind = None
            out.append("<hr>")
            i += 1
            continue

        # table: line starts with '|' AND next line is a separator ('|---|---|')
        if stripped.startswith("|") and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1].strip()):
            close_list(list_kind); list_kind = None
            table_html, i = _parse_table(lines, i)
            out.append(table_html)
            continue

        # headings
        for level in (3, 2):
            prefix = "#" * level + " "
            if stripped.startswith(prefix):
                close_list(list_kind); list_kind = None
                text = stripped[len(prefix):].strip()
                out.append(f"<h{level}>{inline(text)}</h{level}>")
                i += 1
                break
        else:
            # bullet list
            if stripped.startswith("- "):
                if list_kind != "ul":
                    close_list(list_kind)
                    out.append("<ul>")
                    list_kind = "ul"
                item = stripped[2:].strip()
                out.append(f"<li>{inline(item)}</li>")
                i += 1
                continue

            # ordered list
            if re.match(r"^\d+\.\s+", stripped):
                if list_kind != "ol":
                    close_list(list_kind)
                    out.append("<ol>")
                    list_kind = "ol"
                item = re.sub(r"^\d+\.\s+", "", stripped)
                out.append(f"<li>{inline(item)}</li>")
                i += 1
                continue

            # blockquote
            if stripped.startswith("> "):
                close_list(list_kind); list_kind = None
                # collect all consecutive > lines
                parts: list[str] = []
                while i < len(lines) and lines[i].strip().startswith("> "):
                    parts.append(lines[i].strip()[2:])
                    i += 1
                out.append(f"<blockquote>{inline(' '.join(parts))}</blockquote>")
                continue

            # paragraph - collect until blank line
            close_list(list_kind); list_kind = None
            para = [raw]
            i += 1
            while i < len(lines) and lines[i].strip() and not any(
                lines[i].strip().startswith(x) for x in ("#", "- ", "> ", "---", "***", "**§", "|", "<figure", "<div", "<section", "<video", "<iframe", "<aside", "<picture")
            ) and not IMAGE_COMMENT_RE.match(lines[i].strip()):
                para.append(lines[i])
                i += 1
            joined = " ".join(l.strip() for l in para)
            out.append(f"<p>{inline(joined)}</p>")
            continue

    close_list(list_kind)
    return "\n".join(out)


# ────────────────────────────────────────────────────────────────────────────
# Page template
# ────────────────────────────────────────────────────────────────────────────

FONT_LINKS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300;400;500;600;700;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,400;1,6..72,500&display=swap" rel="stylesheet">'
)


# ────────────────────────────────────────────────────────────────────────────
# Structured data (JSON-LD)
# ────────────────────────────────────────────────────────────────────────────

def _page_jsonld(slug: str, title: str, description: str, canonical: str) -> str:
    """Per-page JSON-LD. Emits BreadcrumbList + a page-type-specific schema
    (Article for insight-*, Report for case-*, WebPage for the rest)."""
    if slug == "index":
        # Home already carries a fuller WebSite + Organization graph injected
        # by build_home(); avoid duplicating it here.
        return ""
    # Breadcrumb
    crumbs = [("Home", f"{SITE_URL}/")]
    section_parent = SECTION_NAV_PARENT.get(slug) if "SECTION_NAV_PARENT" in globals() else None
    # Pick a section anchor by slug prefix for common families
    if slug.startswith("insight-"):
        crumbs.append(("Articles", f"{SITE_URL}/articles"))
    elif slug.startswith("case-"):
        crumbs.append(("Case studies", f"{SITE_URL}/case-studies"))
    elif slug.startswith("expertise-"):
        crumbs.append(("What we do", f"{SITE_URL}/what-we-do"))
    elif slug in {"about","contact","who-we-serve","for-funders","for-consortia",
                   "capability-statement","researchers","how-it-works"}:
        crumbs.append(("About the Lab", f"{SITE_URL}/about"))
    crumbs.append((title, canonical))
    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type":"ListItem","position":i+1,"name":name,"item":url}
            for i,(name,url) in enumerate(crumbs)
        ],
    }
    # Page-type schema
    org_ref = {"@type":"Organization","@id":f"{SITE_URL}/#org","name":"Transitions Lab"}
    publisher_full = {
        "@type":"Organization","@id":f"{SITE_URL}/#org","name":"Transitions Lab",
        "logo":{"@type":"ImageObject","url":f"{SITE_URL}/assets/logo-dark.png"},
    }
    extra_payloads: list[dict] = []
    if slug.startswith("insight-"):
        iso_date = None
        try:
            md = _read_md(slug)
            iso_date, _, _ = extract_pub_date(md)
        except Exception:
            pass
        page = {
            "@context": "https://schema.org",
            "@type": ["Article", "NewsArticle", "BlogPosting"],
            "headline": title,
            "description": description,
            "url": canonical,
            "mainEntityOfPage": canonical,
            "inLanguage": "en-GB",
            "author": org_ref,
            "publisher": publisher_full,
            "image": f"{SITE_URL}/assets/og/{slug}.png",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "copyrightHolder": org_ref,
            "copyrightYear": 2026,
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "isAccessibleForFree": True,
        }
        if iso_date:
            page["datePublished"] = iso_date
            page["dateModified"] = iso_date
        # Speakable schema → Google Assistant / voice reading of the intro.
        page["speakable"] = {
            "@type": "SpeakableSpecification",
            "cssSelector": [".article-standfirst", "h1", ".article-meta"],
        }
    elif slug.startswith("case-"):
        page = {
            "@context": "https://schema.org",
            "@type": ["Report", "CreativeWork"],
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "author": org_ref,
            "publisher": org_ref,
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "copyrightHolder": org_ref,
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "isAccessibleForFree": True,
        }
    elif slug == "articles":
        # ItemList/CollectionPage so Google can treat /articles as a hub
        # and surface individual insight URLs as sitelinks from it.
        page = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
            "about": {"@type":"Thing","name":"Transitions research insights"},
        }
    elif slug == "case-studies":
        page = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
            "about": {"@type":"Thing","name":"Transitions Lab case studies"},
        }
    elif slug == "join":
        # Each active role becomes a JobPosting with employmentType VOLUNTEER.
        # Google picks these up for the Jobs experience and for Google
        # for Nonprofits discovery.
        roles = [
            ("Communications lead",                    "communications",                      "#B4552F",
             "Own how the Lab shows up in writing: newsletters, LinkedIn, the report series, partner updates."),
            ("Programme Manager · pick your two programmes", "program-manager",                 "#1D473A",
             "Run the research for two of the eight 2027 programmes. Shape the research agenda, line up field partners."),
            ("Volunteer",                              "volunteer",                           "#4A1F58",
             "Open hours, open scope. Walk field sites, help at workshops, translate, transcribe."),
            ("Outreach",                               "outreach",                            "#255E6B",
             "Help the Lab reach the places and partners that most need the evidence."),
            ("Data analysis",                          "data-analysis",                       "#C99531",
             "Clean, model, chart. Python, pandas, geopandas. Work with messy field data."),
            ("Verification",                           "verification",                        "#1D473A",
             "Walk a claim back to its source. Help us stand behind every number in a report."),
            ("Editor",                                 "editor",                              "#B4552F",
             "Make our writing clearer. Edit insight pieces, case studies, the 2026 reports."),
            ("Publishing",                             "publisher",                           "#4A1F58",
             "Package the research for the web, LinkedIn, newsletters, the admin system."),
        ]
        postings = []
        for role_title, role_slug, _colour, role_desc in roles:
            postings.append({
                "@type": "JobPosting",
                "title": role_title,
                "description": role_desc,
                "datePosted": "2026-12-22",
                "validThrough": "2027-06-30T23:59:00+01:00",
                "employmentType": "VOLUNTEER",
                "jobLocationType": "TELECOMMUTE",
                "applicantLocationRequirements": {"@type":"Country","name":"Worldwide"},
                "hiringOrganization": {"@id": f"{SITE_URL}/#org", "name":"Transitions Lab"},
                "url": f"{SITE_URL}/join#{role_slug}",
                "directApply": True,
                "identifier": {"@type":"PropertyValue","name":"Transitions Lab role","value": role_slug},
                "baseSalary": {"@type":"MonetaryAmount","currency":"EUR",
                               "value":{"@type":"QuantitativeValue","minValue":0,"maxValue":0,"unitText":"YEAR"}},
                "workHours": "4 to 8 hours per week",
            })
        page = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        }
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Open volunteer roles at Transitions Lab",
            "numberOfItems": len(postings),
            "itemListElement": [
                {"@type": "ListItem", "position": i+1, "item": p}
                for i, p in enumerate(postings)
            ],
        })
    elif slug == "about":
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": title,
            "description": description,
            "url": canonical,
            "mainEntity": {"@id": f"{SITE_URL}/#org"},
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        })
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type":"Question","name":"What does Transitions Lab do?",
                 "acceptedAnswer":{"@type":"Answer","text":"Independent research on how technology meets real people. Field studies, impact measurement, evidence reports, work with funders and consortia across energy, water, mobility, agriculture, AI, industry and finance."}},
                {"@type":"Question","name":"Where is Transitions Lab based?",
                 "acceptedAnswer":{"@type":"Answer","text":"Delft, The Netherlands. The research is global. Fieldwork sites include East Africa, South-East Asia, Latin America and across Europe."}},
                {"@type":"Question","name":"Does Transitions Lab publish openly?",
                 "acceptedAnswer":{"@type":"Answer","text":"Yes. The 2026 Report Series and every insight piece on the site are open access under Creative Commons CC BY 4.0. You can read, share and build on them with attribution."}},
                {"@type":"Question","name":"How can I work with Transitions Lab?",
                 "acceptedAnswer":{"@type":"Answer","text":"Commissioned research: start a study by writing to the Lab. Open roles: see the /join page for the 2027 volunteer call. Partnerships: the team is active across European Commission projects, academic consortia and field partners."}},
            ],
        })
        page = {
            "@context": "https://schema.org",
            "@type": "AboutPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        }
    elif slug == "contact":
        page = {
            "@context": "https://schema.org",
            "@type": "ContactPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
            "mainEntity": {"@id": f"{SITE_URL}/#org"},
        }
    elif slug == "what-we-do":
        services = [
            ("Field research", "/field-research",
             "Site visits, interviews, observation. Primary evidence from where the technology actually meets its users."),
            ("Impact measurement", "/impact-measurement",
             "Baseline, midline, endline. Attribution-aware measurement for commissioned projects and consortia."),
            ("Entering a new context", "/entering-a-new-context",
             "Rapid context assessment for a country, market or region before a programme is designed."),
            ("Measuring change", "/measuring-change",
             "Monitoring and evaluation of complex change across energy, mobility, water, agriculture, industry, AI and finance."),
            ("Reporting to funders", "/reporting-to-funders",
             "Evidence-first reports for European Commission, foundation and development-bank partners."),
        ]
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Services offered by Transitions Lab",
            "itemListElement": [
                {"@type":"ListItem","position":i+1,
                 "item":{"@type":"Service","name":s_name,"url": f"{SITE_URL}{s_url}",
                         "description": s_desc, "provider": org_ref, "areaServed":"Worldwide",
                         "serviceType":"Research & evaluation"}}
                for i, (s_name, s_url, s_desc) in enumerate(services)
            ],
        })
        page = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        }
    elif slug == "how-it-works":
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "HowTo",
            "name": "How Transitions Lab works with a client",
            "description": "From a short brief to a published study, in six concrete steps.",
            "totalTime": "P12W",
            "step": [
                {"@type":"HowToStep","position":1,"name":"Brief","text":"Tell the Lab what decision you are facing."},
                {"@type":"HowToStep","position":2,"name":"Shape","text":"The Lab writes a short study design and timeline."},
                {"@type":"HowToStep","position":3,"name":"Agree","text":"You sign off on scope, budget and the evidence the study will produce."},
                {"@type":"HowToStep","position":4,"name":"Field","text":"The Lab runs the fieldwork, the interviews and the data analysis."},
                {"@type":"HowToStep","position":5,"name":"Review","text":"Draft findings are checked with you and the partners who gave evidence."},
                {"@type":"HowToStep","position":6,"name":"Publish","text":"The study ships. Confidential sections stay private; open sections publish under CC BY 4.0."},
            ],
        })
        page = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        }
    elif slug in ("brw", "readiness-levels"):
        page = {
            "@context": "https://schema.org",
            "@type": ["WebPage", "TechArticle"],
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
            "proficiencyLevel":"Expert",
            "dependencies":"Research methodology",
            "about": {"@type":"Thing","name":"Transitions research methodology"},
        }
    elif slug == "reports":
        # Reports hub: CollectionPage + CreativeWorkSeries tying the six
        # 2026 reports together. Each Report page carries its own Book /
        # Report schema; the series here binds them so Google can show
        # the set together in search.
        series_parts = []
        for no, rslug, rtitle in [
            ("01","report-industry",     "Industry & Materials Transitions · 2026 Report"),
            ("02","report-e-mobility",   "E-Mobility and Transport Transitions · 2026 Report"),
            ("03","report-energy-water", "Energy and Water Transitions · 2026 Report"),
            ("04","report-agriculture",  "Agriculture and Ecosystems Transitions · 2026 Report"),
            ("05","report-ai-digital",   "AI and Digital Transitions · 2026 Report"),
            ("06","report-finance",      "Finance Transitions · 2026 Report"),
        ]:
            series_parts.append({
                "@type": ["Report","Book"],
                "name": rtitle,
                "url": f"{SITE_URL}/{rslug}",
                "position": int(no),
                "isPartOf": {"@id": f"{SITE_URL}/#report-series-2026"},
                "publisher": org_ref,
                "author": org_ref,
                "inLanguage": "en-GB",
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "isAccessibleForFree": True,
            })
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "CreativeWorkSeries",
            "@id": f"{SITE_URL}/#report-series-2026",
            "name": "Transitions Lab 2026 Report Series",
            "alternateName": "2026 Reports",
            "description": "Six open-access research reports across Industry & Materials, E-Mobility & Transport, Energy & Water, Agriculture & Ecosystems, AI & Digital, and Finance.",
            "url": f"{SITE_URL}/reports",
            "inLanguage": "en-GB",
            "numberOfItems": 6,
            "publisher": org_ref,
            "author": org_ref,
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "isAccessibleForFree": True,
            "hasPart": series_parts,
        })
        # Dataset schema so Google Dataset Search (datasetsearch.research.google.com)
        # discovers the 2026 figures and data as a single named dataset.
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "Dataset",
            "@id": f"{SITE_URL}/#dataset-2026",
            "name": "Transitions Lab 2026 Report Series · Data and Figures",
            "alternateName": "Transitions Lab 2026 Data",
            "description": "Every figure in the six 2026 reports: manufacturing value added, R&D spend, FDI, battery-swap density, clean cooking, energy & water access, soil-carbon verification costs, digital access, mobile-money account ownership, non-performing loans and private credit. Sourced to World Bank, IEA, IRENA, FAO, WHO, ITU and Global Findex.",
            "url": f"{SITE_URL}/reports",
            "sameAs": f"{SITE_URL}/reports",
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "isAccessibleForFree": True,
            "keywords": [
                "transitions research", "energy transition", "water and sanitation",
                "e-mobility", "agriculture", "ecosystems", "artificial intelligence",
                "digital inclusion", "industrial policy", "critical raw materials",
                "financial inclusion", "mobile money", "field evidence",
                "Africa", "Asia", "Europe", "Latin America",
            ],
            "temporalCoverage": "2024/2026",
            "spatialCoverage": [
                {"@type":"Place","name":"Worldwide"},
                {"@type":"Place","name":"Africa"},
                {"@type":"Place","name":"Asia"},
                {"@type":"Place","name":"Europe"},
            ],
            "creator": org_ref,
            "publisher": org_ref,
            "distribution": [
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-01-industry.pdf",     "encodingFormat":"application/pdf","name":"Report 01 · Industry & Materials"},
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-02-e-mobility.pdf",   "encodingFormat":"application/pdf","name":"Report 02 · E-Mobility & Transport"},
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-03-energy-water.pdf", "encodingFormat":"application/pdf","name":"Report 03 · Energy & Water Systems"},
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-04-agriculture.pdf",  "encodingFormat":"application/pdf","name":"Report 04 · Agriculture & Ecosystems"},
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-05-ai-digital.pdf",   "encodingFormat":"application/pdf","name":"Report 05 · AI & Digital Systems"},
                {"@type":"DataDownload","contentUrl": f"{SITE_URL}/assets/papers/transitions-lab-2026-report-06-finance.pdf",      "encodingFormat":"application/pdf","name":"Report 06 · Financial Inclusion"},
            ],
            "citation": "Transitions Lab (2026). 2026 Report Series. Delft, The Netherlands. Open access, CC BY 4.0.",
            "datePublished":"2026-12-01",
            "dateModified":"2026-12-22",
            "inLanguage":"en-GB",
            "variableMeasured": [
                "Manufacturing value added",
                "R&D spend as share of GDP",
                "Foreign direct investment",
                "Battery-swap station density",
                "Clean cooking access",
                "Mini-grid credit per capita",
                "Wind + solar generation share",
                "Soil-carbon verification cost",
                "Internet usage share",
                "Account ownership share",
                "Non-performing loan ratios",
                "Private credit to GDP",
            ],
        })
        # Add a ReadAction on the WebSite so the "Read" verb is discoverable
        extra_payloads.append({
            "@context": "https://schema.org",
            "@type": "ReadAction",
            "target": [f"{SITE_URL}/reports"],
            "object": {"@id": f"{SITE_URL}/#report-series-2026"},
            "agent": {"@type":"Audience","audienceType":"researchers, funders, operators, journalists, policymakers"},
        })
        page = {
            "@context": "https://schema.org",
            "@type": ["CollectionPage","ItemList"],
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
            "mainEntity": {"@id": f"{SITE_URL}/#report-series-2026"},
            "numberOfItems": 6,
            "itemListElement": [
                {"@type":"ListItem","position": p["position"],
                 "url": p["url"], "name": p["name"]}
                for p in series_parts
            ],
        }
    else:
        page = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": title,
            "description": description,
            "url": canonical,
            "inLanguage": "en-GB",
            "isPartOf": {"@id": f"{SITE_URL}/#website"},
            "publisher": org_ref,
        }
    out = (
        '<script type="application/ld+json">' + json.dumps(breadcrumb, separators=(',',':')) + '</script>'
        '<script type="application/ld+json">' + json.dumps(page,       separators=(',',':')) + '</script>'
    )
    for extra in extra_payloads:
        out += '<script type="application/ld+json">' + json.dumps(extra, separators=(',',':')) + '</script>'
    return out


def _article_og_tags(slug: str, body: str) -> str:
    """OG and twitter article:* tags (published_time, section) for insight/case."""
    if not (slug.startswith("insight-") or slug.startswith("case-")):
        return ""
    try:
        _, _, iso_z = extract_pub_date(body)
    except NameError:
        iso_z = None
    out = []
    if iso_z:
        out.append(f'<meta property="article:published_time" content="{iso_z}">')
    out.append('<meta property="article:author" content="Transitions Lab">')
    section = "Articles" if slug.startswith("insight-") else "Case studies"
    out.append(f'<meta property="article:section" content="{section}">')
    return "\n".join(out)


def page_shell(*, slug: str, title: str, description: str, body: str,
               noindex: bool = False, extra_head: str = "") -> str:
    """Wrap body content in the shared page shell."""
    canonical = f"{SITE_URL}/{slug}" if slug != "index" else f"{SITE_URL}/"
    og_url = canonical
    # Prefer a slug-specific 1200x627 OG card if one exists, otherwise fall
    # back to the site-wide default. LinkedIn needs an absolute URL to a
    # real 1.91:1 image plus explicit width/height to render the large card.
    slug_og = ROOT / "assets" / "og" / f"{slug}.png"
    if slug_og.exists():
        og_image = f"{SITE_URL}/assets/og/{slug}.png"
    else:
        og_image = f"{SITE_URL}/assets/og-image.png"
    robots = "noindex, follow" if noindex else "index, follow"
    meta_title = META.get(slug, {}).get("title")
    full_title = meta_title or (title if slug == "index" else f"{title} | Transitions Lab")

    # Lock pinch-to-zoom on articles and case studies. Those pages
    # carry the reader toolbar (A- / A+ font-size + serif toggle +
    # theme) so users have a controlled way to increase text size
    # without pinch-zoom, and locking prevents the accidental zoom
    # that scrolls the article sideways on iOS. Everywhere else the
    # standard responsive viewport applies.
    if slug.startswith("case-") or slug.startswith("insight-"):
        viewport_content = ("width=device-width, initial-scale=1.0, "
                            "maximum-scale=1.0, minimum-scale=1.0, user-scalable=no")
    else:
        viewport_content = "width=device-width, initial-scale=1.0"

    nav_html = render_nav(slug)

    head = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="{viewport_content}">
<title>{htmllib.escape(full_title)}</title>
<meta name="description" content="{htmllib.escape(description, quote=True)}">
<meta name="author" content="Transitions Lab">
<meta name="publisher" content="Transitions Lab B.V., Delft, The Netherlands">
<meta name="copyright" content="© Transitions Lab B.V. · CC BY 4.0 where marked">
<meta name="rating" content="general">
<meta name="robots" content="{robots}">
<meta name="googlebot" content="{robots}, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<meta name="bingbot" content="{robots}, max-snippet:-1, max-image-preview:large">
<meta name="google-site-verification" content="REPLACE_WITH_GSC_TOKEN">
<meta name="theme-color" content="#F5EDDD">
<meta name="format-detection" content="telephone=no, email=no, address=no">
<meta name="referrer" content="strict-origin-when-cross-origin">
<!-- Dublin Core (used by academic indexers, library discovery, Zotero, Mendeley) -->
<meta name="DC.title" content="{htmllib.escape(full_title, quote=True)}">
<meta name="DC.creator" content="Transitions Lab">
<meta name="DC.publisher" content="Transitions Lab B.V.">
<meta name="DC.language" scheme="ISO639-1" content="en">
<meta name="DC.rights" content="© Transitions Lab · CC BY 4.0 where marked">
<meta name="DC.type" content="Text">
<meta name="DC.format" content="text/html">
<meta name="DC.identifier" scheme="URI" content="{canonical}">
<!-- Geo tags for local search and Google Business discovery -->
<meta name="geo.region" content="NL-ZH">
<meta name="geo.placename" content="Delft">
<meta name="geo.position" content="52.0116;4.3571">
<meta name="ICBM" content="52.0116, 4.3571">
<meta http-equiv="Cache-Control" content="no-cache, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
{FLASH_INIT}
<link rel="canonical" href="{canonical}">
<!-- Explicit hreflang self-link + x-default so Google treats this as the single canonical language variant -->
<link rel="alternate" hreflang="en-gb" href="{canonical}">
<link rel="alternate" hreflang="en" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
<link rel="alternate" type="application/rss+xml" title="Transitions Lab" href="{SITE_URL}/feed.xml">
<link rel="alternate" type="application/atom+xml" title="Transitions Lab" href="{SITE_URL}/feed.xml">
<link rel="alternate" type="application/feed+json" title="Transitions Lab (JSON Feed)" href="{SITE_URL}/feed.json">
<link rel="search" type="application/opensearchdescription+xml" title="Transitions Lab" href="{SITE_URL}/opensearch.xml">
<link rel="sitemap" type="application/xml" title="Sitemap" href="{SITE_URL}/sitemap-index.xml">
<!-- IndieWeb webmention + me-links so other sites that interact with ours get picked up -->
<link rel="webmention" href="https://webmention.io/transitionslab.org/webmention">
<link rel="pingback" href="https://webmention.io/transitionslab.org/xmlrpc">
<link rel="me" href="https://www.linkedin.com/company/transitions-lab-org/">
<link rel="me" href="https://github.com/marcelkempers96/transitions-lab">
<link rel="me" href="mailto:marcel@transitionslab.org">
<link rel="author" href="/about">
<link rel="license" href="https://creativecommons.org/licenses/by/4.0/">
<!-- Preconnect + DNS-prefetch to the font CDN so first paint is faster (Core Web Vitals / SEO) -->
<link rel="dns-prefetch" href="https://fonts.googleapis.com">
<link rel="dns-prefetch" href="https://fonts.gstatic.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="96x96" href="/assets/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="/assets/icon-512.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="{'website' if slug == 'index' else 'article'}">
<meta property="og:site_name" content="Transitions Lab">
{_article_og_tags(slug, body)}
<meta property="og:title" content="{htmllib.escape(full_title, quote=True)}">
<meta property="og:description" content="{htmllib.escape(description, quote=True)}">
<meta property="og:url" content="{og_url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="{htmllib.escape(full_title, quote=True)}">
<meta property="og:locale" content="en_GB">
<meta property="og:image:secure_url" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@transitionslab">
<meta name="twitter:creator" content="@transitionslab">
<meta name="twitter:title" content="{htmllib.escape(full_title, quote=True)}">
<meta name="twitter:description" content="{htmllib.escape(description, quote=True)}">
<meta name="twitter:image" content="{og_image}">
<meta name="twitter:image:alt" content="{htmllib.escape(full_title, quote=True)}">
<meta name="twitter:domain" content="transitionslab.org">
<meta name="twitter:url" content="{canonical}">
<meta property="fb:pages" content="">
<meta property="fb:app_id" content="">
<meta property="og:see_also" content="{SITE_URL}/reports">
<meta property="og:see_also" content="{SITE_URL}/articles">
<meta name="pinterest-rich-pin" content="true">
<meta name="pinterest:description" content="{htmllib.escape(description, quote=True)}">
<meta name="pinterest:url" content="{canonical}">
{FONT_LINKS}
<link rel="stylesheet" href="/assets/theme.css?v={ASSET_CSS_V}">
{_page_jsonld(slug, title, description, canonical)}
{extra_head}
</head>
<body data-page="{slug}">

<header class="site">
  <div class="wrap nav">
    <a href="/" class="brand" aria-label="Transitions Lab, home"><img src="/assets/logo-dark.png" alt="Transitions Lab" class="brand-logo"></a>
    {nav_html}
    <div class="header-tools" role="group" aria-label="Search">
      <button class="search-btn" type="button" aria-label="Search this site" aria-haspopup="dialog"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg></button>
    </div>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false">☰</button>
  </div>
</header>

<div class="search-overlay" hidden role="dialog" aria-modal="true" aria-label="Search">
  <div class="search-panel">
    <div class="search-input-row">
      <svg class="search-input-icon" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>
      <input type="search" class="search-input" placeholder="Search articles, cases, methods…" autocomplete="off" spellcheck="false">
      <button class="search-close" type="button" aria-label="Close search">&#215;</button>
    </div>
    <div class="search-results" role="listbox" aria-label="Search results"></div>
    <p class="search-hint"><span class="search-hint-empty">Start typing to search.</span></p>
  </div>
</div>

{body}

<footer class="site">
  <div class="wrap">
    <div>
      <a href="/" class="brand" aria-label="Transitions Lab, home"><img src="/assets/logo.png" alt="Transitions Lab" class="brand-logo brand-logo--footer"></a>
      <p class="mission">An independent research team that studies how technologies meet real people, and turns what it finds into evidence institutions and innovators can act on.</p>
      <form class="footer-subscribe" data-source="footer" novalidate>
        <label for="footer-subscribe-email" class="fs-label">New essays and findings, straight to your inbox.</label>
        <div class="fs-row">
          <input id="footer-subscribe-email" type="email" name="email" required placeholder="you@example.com" autocomplete="email">
          <button type="submit" class="fs-btn">Subscribe</button>
        </div>
        <p class="fs-note" aria-live="polite"></p>
      </form>
    </div>
    <div>
      <h4>What we do</h4>
      <a href="/what-we-do">Overview</a>
      <a href="/entering-a-new-context">Entering a new context</a>
      <a href="/measuring-change">Measuring change</a>
      <a href="/reporting-to-funders">Reporting to funders</a>
      <a href="/how-it-works">How it works</a>
    </div>
    <div>
      <h4>Methods</h4>
      <a href="/field-research">Field research</a>
      <a href="/impact-measurement">Impact measurement</a>
      <a href="/interview-guide">Interview guide</a>
      <a href="/qualitative-vs-quantitative">Qualitative vs quantitative</a>
      <a href="/impact-tracking-template">Impact-tracking template</a>
    </div>
    <div>
      <h4>Research</h4>
      <a href="/expertise">Programmes</a>
      <a href="/case-studies">Case studies</a>
      <a href="/articles">Articles</a>
      <a href="/resources">Resources</a>
      <a href="/sdgs">Research by SDG</a>
      <a href="/brw">BRW framework</a>
      <a href="/readiness-levels">TRL &amp; SRL</a>
    </div>
    <div>
      <h4>2026 Reports</h4>
      <a href="/reports">All six reports</a>
      <a href="/report-industry">01 · Industry &amp; Materials</a>
      <a href="/report-e-mobility">02 · E-Mobility &amp; Transport</a>
      <a href="/report-energy-water">03 · Energy &amp; Water Systems</a>
      <a href="/report-agriculture">04 · Agriculture &amp; Ecosystems</a>
      <a href="/report-ai-digital">05 · AI &amp; Digital Systems</a>
      <a href="/report-finance">06 · Financial Inclusion</a>
    </div>
    <div>
      <h4>The Lab</h4>
      <a href="/join"><strong>Join the team</strong> &middot; 2027 open call</a>
      <a href="/about">About</a>
      <a href="/who-we-serve">Who we serve</a>
      <a href="/for-funders">For Funders</a>
      <a href="/capability-statement">Capability statement</a>
      <a href="/strata"><strong>STRATA</strong> &middot; satellite monitor</a>
      <a href="/contact">Contact</a>
      <a href="https://www.linkedin.com/company/transitions-lab-org/" target="_blank" rel="noopener">LinkedIn</a>
    </div>
    <div class="footer-lang">
      <span class="footer-lang-label">Language</span>
      <div class="lang lang--footer">
        <button class="lang-btn" type="button" aria-haspopup="true" aria-expanded="false"><span class="lang-code">EN</span><svg class="lang-caret" viewBox="0 0 10 6" width="10" height="6" aria-hidden="true"><path d="M1 1l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
        <div class="lang-menu" hidden role="menu">
          <a class="lang-option is-active" href="#" data-lang="en" role="menuitem" aria-current="true">English</a>
          <a class="lang-option" href="#" data-lang="nl" role="menuitem">Nederlands</a>
          <a class="lang-option" href="#" data-lang="de" role="menuitem">Deutsch</a>
          <a class="lang-option" href="#" data-lang="fr" role="menuitem">Français</a>
          <a class="lang-option" href="#" data-lang="es" role="menuitem">Español</a>
          <a class="lang-option" href="#" data-lang="it" role="menuitem">Italiano</a>
          <a class="lang-option" href="#" data-lang="pt" role="menuitem">Português</a>
          <a class="lang-option" href="#" data-lang="pl" role="menuitem">Polski</a>
          <a class="lang-option" href="#" data-lang="sv" role="menuitem">Svenska</a>
          <a class="lang-option" href="#" data-lang="da" role="menuitem">Dansk</a>
          <a class="lang-option" href="#" data-lang="no" role="menuitem">Norsk</a>
          <a class="lang-option" href="#" data-lang="fi" role="menuitem">Suomi</a>
          <a class="lang-option" href="#" data-lang="is" role="menuitem">Íslenska</a>
          <a class="lang-option" href="#" data-lang="cs" role="menuitem">Čeština</a>
          <a class="lang-option" href="#" data-lang="sk" role="menuitem">Slovenčina</a>
          <a class="lang-option" href="#" data-lang="sl" role="menuitem">Slovenščina</a>
          <a class="lang-option" href="#" data-lang="hu" role="menuitem">Magyar</a>
          <a class="lang-option" href="#" data-lang="ro" role="menuitem">Română</a>
          <a class="lang-option" href="#" data-lang="bg" role="menuitem">Български</a>
          <a class="lang-option" href="#" data-lang="hr" role="menuitem">Hrvatski</a>
          <a class="lang-option" href="#" data-lang="sr" role="menuitem">Srpski</a>
          <a class="lang-option" href="#" data-lang="el" role="menuitem">Ελληνικά</a>
          <a class="lang-option" href="#" data-lang="lt" role="menuitem">Lietuvių</a>
          <a class="lang-option" href="#" data-lang="lv" role="menuitem">Latviešu</a>
          <a class="lang-option" href="#" data-lang="et" role="menuitem">Eesti</a>
          <a class="lang-option" href="#" data-lang="ca" role="menuitem">Català</a>
          <a class="lang-option" href="#" data-lang="uk" role="menuitem">Українська</a>
          <a class="lang-option" href="#" data-lang="ru" role="menuitem">Русский</a>
          <a class="lang-option" href="#" data-lang="tr" role="menuitem">Türkçe</a>
          <a class="lang-option" href="#" data-lang="ar" role="menuitem">العربية</a>
          <a class="lang-option" href="#" data-lang="he" role="menuitem">עברית</a>
          <a class="lang-option" href="#" data-lang="fa" role="menuitem">فارسی</a>
          <a class="lang-option" href="#" data-lang="ur" role="menuitem">اردو</a>
          <a class="lang-option" href="#" data-lang="hi" role="menuitem">हिन्दी</a>
          <a class="lang-option" href="#" data-lang="bn" role="menuitem">বাংলা</a>
          <a class="lang-option" href="#" data-lang="ta" role="menuitem">தமிழ்</a>
          <a class="lang-option" href="#" data-lang="te" role="menuitem">తెలుగు</a>
          <a class="lang-option" href="#" data-lang="mr" role="menuitem">मराठी</a>
          <a class="lang-option" href="#" data-lang="pa" role="menuitem">ਪੰਜਾਬੀ</a>
          <a class="lang-option" href="#" data-lang="gu" role="menuitem">ગુજરાતી</a>
          <a class="lang-option" href="#" data-lang="zh-CN" role="menuitem">简体中文</a>
          <a class="lang-option" href="#" data-lang="zh-TW" role="menuitem">繁體中文</a>
          <a class="lang-option" href="#" data-lang="ja" role="menuitem">日本語</a>
          <a class="lang-option" href="#" data-lang="ko" role="menuitem">한국어</a>
          <a class="lang-option" href="#" data-lang="vi" role="menuitem">Tiếng Việt</a>
          <a class="lang-option" href="#" data-lang="th" role="menuitem">ภาษาไทย</a>
          <a class="lang-option" href="#" data-lang="id" role="menuitem">Bahasa Indonesia</a>
          <a class="lang-option" href="#" data-lang="ms" role="menuitem">Bahasa Melayu</a>
          <a class="lang-option" href="#" data-lang="tl" role="menuitem">Filipino</a>
          <a class="lang-option" href="#" data-lang="sw" role="menuitem">Kiswahili</a>
          <a class="lang-option" href="#" data-lang="am" role="menuitem">አማርኛ</a>
          <a class="lang-option" href="#" data-lang="ha" role="menuitem">Hausa</a>
          <a class="lang-option" href="#" data-lang="yo" role="menuitem">Yorùbá</a>
          <a class="lang-option" href="#" data-lang="ig" role="menuitem">Igbo</a>
          <a class="lang-option" href="#" data-lang="zu" role="menuitem">isiZulu</a>
          <a class="lang-option" href="#" data-lang="xh" role="menuitem">isiXhosa</a>
          <a class="lang-option" href="#" data-lang="af" role="menuitem">Afrikaans</a>
          <a class="lang-option" href="#" data-lang="rw" role="menuitem">Kinyarwanda</a>
          <a class="lang-option" href="#" data-lang="so" role="menuitem">Soomaali</a>
        </div>
      </div>
      <a href="#" class="footer-lang-reset" data-lang-reset hidden>Show original</a>
    </div>
    <div class="legal">
      <span>© Transitions Lab B.V. 2026 · Delft, The Netherlands · KVK 42170233</span>
      <span><a href="/ethics">Research ethics</a> · <a href="/privacy">Privacy</a> · <a href="/terms">Terms</a> · <a href="/cookies">Cookies</a> · <a href="#" data-consent-manage>Cookie preferences</a></span>
    </div>
  </div>
</footer>

<!-- Google Translate widget: renders a hidden gadget the JS in
     site.js drives. Free, no API key required. Live languages
     translate automatically; ones marked "Soon" are held back so
     the layout isn't broken by RTL / CJK edge cases yet. -->
<div id="google_translate_element" aria-hidden="true"></div>
<script>
  function googleTranslateElementInit(){{
    if (!window.google || !google.translate) return;
    new google.translate.TranslateElement({{
      pageLanguage: 'en',
      includedLanguages: 'en,nl,de,fr,es,it,pt,pl,sv,da',
      layout: google.translate.TranslateElement.InlineLayout.SIMPLE,
      autoDisplay: false
    }}, 'google_translate_element');
  }}
</script>
<script src="https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit" defer></script>

<div id="cookie-banner" hidden>
  <div class="cookie-inner">
    <div class="cookie-text">
      <strong>A note on cookies.</strong>
      <p>The Lab uses privacy-respecting analytics (page views, no personal identifiers). They load only if you accept. See our <a href="/cookies">cookie policy</a> for details, and change your mind any time via <em>Cookie preferences</em> in the footer.</p>
    </div>
    <div class="cookie-actions">
      <button id="cookie-reject" class="cookie-btn cookie-btn-ghost" type="button">Reject</button>
      <button id="cookie-accept" class="cookie-btn cookie-btn-primary" type="button">Accept</button>
    </div>
  </div>
</div>

<script src="/assets/consent.js?v={ASSET_CONSENT_V}" defer></script>
<script src="/assets/reader.js?v={ASSET_READER_V}" defer></script>
<script src="/assets/site.js?v={ASSET_JS_V}" defer></script>
</body>
</html>
"""
    return head


# ────────────────────────────────────────────────────────────────────────────
# Breadcrumbs — Home > Section > Current, rendered above every H1
# ────────────────────────────────────────────────────────────────────────────

CRUMB_PARENT: dict[str, str | None] = {
    # Programmes tree
    "expertise-manufacturing":  "expertise",
    "expertise-e-mobility":     "expertise",
    "expertise-energy":         "expertise",
    "expertise-agriculture":    "expertise",
    "expertise-ai-digital":     "expertise",
    "expertise-finance":        "expertise",
    "sdgs":                     "expertise",
    "esf-social-innovation":    "expertise",

    # What we do tree
    "entering-a-new-context":   "what-we-do",
    "measuring-change":         "what-we-do",
    "reporting-to-funders":     "what-we-do",
    "how-it-works":             "what-we-do",
    "field-research":           "what-we-do",
    "impact-measurement":       "what-we-do",
    "market-expansion":         "what-we-do",
    "research-development":     "what-we-do",
    "european-impact-tracking": "what-we-do",
    "monitoring-evaluation-dissemination": "what-we-do",

    # Resources tree
    "brw":                      "resources",
    "readiness-levels":         "resources",
    "human-side-of-technology": "resources",
    "economics-of-transitions": "resources",
    "innovation-dynamics":      "resources",
    "interview-guide":          "resources",
    "impact-tracking-template": "resources",
    "qualitative-vs-quantitative": "resources",

    # The Lab tree (About is the section landing)
    "who-we-serve":             "about",
    "for-funders":              "about",
    "for-consortia":            "about",
    "research":                 "about",
    "paper-e-mobility-01-anatomy-of-the-switch": "research",
    "paper-industry-02-values-in-the-niche": "research",
    "paper-agriculture-03-biochar-at-three-scales": "research",
    "paper-energy-04-water-at-the-household-meter": "research",
    "paper-ai-05-absorbing-not-deploying": "research",
    "paper-study-01-four-hours-at-the-hub": "research",
    "paper-study-02-asset-switch-economy": "research",
    "paper-study-03-mine-waste-from-above": "research",
    "capability-statement":     "about",
    "contact":                  "about",
    "researchers":              "about",
    "ethics":                   "about",
    "privacy":                  "about",
    "terms":                    "about",
    "cookies":                  "about",

    # Mineral flows research + companion article live under Articles.
    "mineral-flows-research":              "articles",
    "mineral-flows-guide":                 "articles",
    "mineral-flows-attribution":           "articles",
    "insight-where-transition-minerals-go": "articles",

    # Strata pages sit under Resources.
    "strata":                "resources",
    "strata-method":         "resources",
    "strata-paper":          "resources",
    "strata-guide":          "resources",
}

CRUMB_LABELS: dict[str, str] = {
    "": "Home",
    "index": "Home",
    "expertise": "Programmes",
    "what-we-do": "What we do",
    "resources": "Resources",
    "about": "About",
    "articles": "Articles",
    "case-studies": "Case studies",
    "contact": "Contact",
}


def _crumb_label(slug: str) -> str:
    if slug in CRUMB_LABELS:
        return CRUMB_LABELS[slug]
    # Fall back to the page's own H1 title where the build knows it.
    m = META.get(slug, {})
    if "title" in m:
        return m["title"].split("|")[0].strip()
    if slug in STUB_TITLES:
        return STUB_TITLES[slug]
    return slug.replace("-", " ").title()


def _crumb_chain(slug: str) -> list[tuple[str, str]]:
    """Return breadcrumb items from Home down to (and including) the current
    page's parent (not the current page itself)."""
    chain: list[tuple[str, str]] = []
    # Prefix-based routing catches every case-* and insight-* slug.
    parent: str | None
    if slug.startswith("case-") and slug != "case-studies":
        parent = "case-studies"
    elif slug.startswith("insight-") and slug in CRUMB_PARENT:
        parent = CRUMB_PARENT[slug]
    elif slug.startswith("insight-"):
        parent = "articles"
    else:
        parent = CRUMB_PARENT.get(slug)
    while parent and parent != "index":
        chain.append((_crumb_label(parent), "/" + parent))
        parent = CRUMB_PARENT.get(parent)
    chain.reverse()
    return [("Home", "/")] + chain


def build_breadcrumbs_html(slug: str) -> str:
    if slug in {"index", "404"}:
        return ""
    items = _crumb_chain(slug)
    parts = []
    for label, url in items:
        parts.append(f'<a href="{url}">{htmllib.escape(label)}</a>')
    parts.append(f'<span aria-current="page">{htmllib.escape(_crumb_label(slug))}</span>')
    inner = '<span class="crumb-sep" aria-hidden="true">&rsaquo;</span>'.join(parts)
    return f'<nav class="breadcrumb" aria-label="Breadcrumb">{inner}</nav>'


def build_content_page(slug: str, md: str) -> str:
    """Convert a content markdown file to a full HTML page."""
    top_eyebrow, title, standfirst_html, body_html = parse_markdown(md)

    # Retire the italic 'see also' footer paragraph site-wide, both on
    # pages that end with it directly (case studies, /about, /articles)
    # and on insight pages where an <div class="article-nav"> block
    # follows the italic paragraph.
    body_html = _TRAILING_ITALIC_RE.sub("", body_html)

    # Description falls back to plain-text standfirst
    meta = META.get(slug, {})
    description = meta.get("description")
    if not description:
        if standfirst_html:
            description = re.sub(r"<[^>]+>", "", standfirst_html).strip()
        else:
            description = title

    # Eyebrow in the page-hero: either the top "§ / label" or a slug-appropriate default
    hero_eyebrow = top_eyebrow or ""
    hero_color = HERO_COLOR.get(slug, "")
    hero_class = f"page-hero hero-{hero_color}" if hero_color else "page-hero"
    topic_icon = TOPIC_ICONS.get(slug, "")
    icon_html = f'<img src="{topic_icon}" alt="" class="topic-icon" aria-hidden="true">' if topic_icon else ''

    # Layer the article/case-study hero photograph behind the tinted
    # hero band when a matching image exists on disk. The image is
    # stamped as an inline --hero-bg custom property and the tint
    # goes on top via CSS. Case-roam uses case-mobility-hero.jpg
    # as its historical filename; every other slug follows
    # <slug>-hero.jpg.
    hero_bg_style = ""
    hero_bg_filename_map = {
        "case-roam": "nairobi-bol-pov.jpg",
    }
    hero_bg_filename = hero_bg_filename_map.get(slug, f"{slug}-hero.jpg")
    if (slug.startswith("case-") or slug.startswith("insight-")) and \
       (ROOT / "assets" / "img" / hero_bg_filename).exists():
        hero_bg_style = (
            f' style="--hero-bg:url(/assets/img/{hero_bg_filename})"'
            f' data-hero-bg="1"'
        )

    # Small-caps eyebrow above the h1 (parsed from the '§ / …' line
    # at the top of each markdown source) is suppressed site-wide.
    # It was duplicating the h1 ('Resources' above 'Resources',
    # 'About' above 'About', etc.) and adding no information on
    # article and case pages either. The category information now
    # lives in the meta chips and the URL slug alone.
    is_article = slug.startswith("case-") or slug.startswith("insight-")
    hero_share_html = (
        ARTICLE_SHARE_HTML.replace(
            'class="article-share"', 'class="article-share article-share--hero"'
        )
        if is_article else ""
    )
    breadcrumb_html = build_breadcrumbs_html(slug)
    page_hero = f"""<section class="{hero_class}"{hero_bg_style}>
  <div class="wrap">
    {breadcrumb_html}
    {icon_html}
    <h1>{inline(title)}</h1>
    {'<p class="lede">' + standfirst_html + '</p>' if standfirst_html else ''}
    {hero_share_html}
  </div>
</section>"""

    # Byline on the article page: inject a separate line right after the
    # <p class="article-meta"> paragraph so the reader sees date, reading
    # time, then the author. No-op on pages that never render that meta
    # paragraph (expertise pages, resources, indexes).
    author = author_for(slug)
    if slug not in NO_BYLINE_SLUGS:
        body_html = re.sub(
            r'(<p class="article-meta">.*?</p>)',
            rf'\1\n<p class="article-byline">By <span class="article-author">{author}</span></p>',
            body_html,
            count=1,
            flags=re.S,
        )

    # Byline on the /articles listing: inject a small line inside each
    # article-item body, right after the date meta div, using the same
    # per-slug author lookup so overrides propagate here automatically.
    if slug == "articles":
        def _inject_listing_byline(m: re.Match) -> str:
            item_slug = m.group(1)
            title_html = m.group(2)
            date_html = m.group(3)
            au = author_for(item_slug)
            byline_html = (
                f'\n      <div class="article-item-byline">By {au}</div>'
                if item_slug not in NO_BYLINE_SLUGS else ""
            )
            return (
                f'<a class="article-title" href="/{item_slug}">{title_html}</a>\n'
                f'      <div class="article-meta">{date_html}</div>'
                f'{byline_html}'
            )
        body_html = re.sub(
            r'<a class="article-title" href="/([a-z0-9\-]+)">([^<]+)</a>\s*<div class="article-meta">([^<]+)</div>',
            _inject_listing_byline,
            body_html,
        )

    # Featured case study card, injected at the top of expertise-page prose
    featured = FEATURED_CASE.get(slug)
    featured_html = ""
    if featured:
        kind = featured.get("kind", "case")
        kind_label = "Featured field case" if kind == "case" else "Featured Lab reading (illustrative)"
        read_label = "Read the case" if kind == "case" else "Read the reading"
        featured_html = (
            f'<a class="case-feature c-{featured["colour"]} kind-{kind}" href="/{featured["slug"]}">'
            f'  <div class="stripe"><span class="kicker">{kind_label}</span>'
            f'<span class="tag">{featured["kicker"]}</span></div>'
            f'  <div class="body">'
            f'    <h3>{featured["title"]}</h3>'
            f'    <p>{featured["blurb"]}</p>'
            f'    <span class="read">{read_label} &rarr;</span>'
            f'  </div>'
            f'</a>'
        )

    toolbar_html = READER_TOOLBAR_HTML if is_article else ""
    share_html = ARTICLE_SHARE_HTML if is_article else ""
    prose_section = f"""<section class="light">
  <div class="wrap-prose">
    <div class="prose">
      {toolbar_html}
      {featured_html}
      {body_html}
      {share_html}
    </div>
  </div>
</section>"""

    body = page_hero + "\n\n" + prose_section
    if _wants_final_cta(slug):
        body += "\n\n" + ARTICLE_CTA_HTML
    # Pages hidden from public discovery while under private review.
    # They still render at their URL, but carry <meta name="robots"
    # content="noindex, follow"> and are skipped from the sitemap
    # (see build_all()). Restore this set when the review clears.
    is_hidden = slug in HIDDEN_SLUGS

    return page_shell(slug=slug, title=title, description=description,
                      body=body, noindex=is_hidden)


# Pages hidden from public discovery — noindex on the page, skipped
# from sitemap.xml and from the /articles list. Keep in one place so
# it's easy to lift all four (or five) when the review clears.
HIDDEN_SLUGS: set = {
    "mineral-flows-research",
    "mineral-flows-guide",
    "mineral-flows-attribution",
    "insight-where-transition-minerals-go",
}


def build_stub_page(slug: str, title: str) -> str:
    """Build a 'coming soon' stub for a page whose content isn't in yet.

    noindex so search engines don't index the placeholder.
    """
    description = f"{title} - content coming soon."
    hero_color = HERO_COLOR.get(slug, "")
    hero_class = f"page-hero hero-{hero_color}" if hero_color else "page-hero"
    body = f"""<section class="{hero_class}">
  <div class="wrap">
    <p class="eyebrow">Coming soon</p>
    <h1>{inline(title)}</h1>
    <p class="lede">This page is on its way. In the meantime, see <a href="/">the home page</a> for an overview, or <a href="/contact">get in touch</a>.</p>
  </div>
</section>

<section class="light">
  <div class="wrap-prose">
    <div class="prose">
      <p>Transitions Lab is an independent research team. This page is being written as part of the site's ongoing build; it will be published shortly.</p>
      <p>If you were looking for something specific, please <a href="/contact">contact us</a>.</p>
    </div>
  </div>
</section>"""
    return page_shell(slug=slug, title=title, description=description,
                      body=body, noindex=True)


# ────────────────────────────────────────────────────────────────────────────
# Home page (custom template, uses the animated hero + sections)
# ────────────────────────────────────────────────────────────────────────────

def _build_home_insight_pool() -> str:
    """Emit the full pool of insight cards with hero images for the
    home-page "Latest insights" section. JS in site.js picks 2 at
    random on load and hides the rest, so the home page always shows
    two but shuffles which two across reloads."""
    pool = [
        ("insight-encyclopedia-for-the-two-wheeler", "E-Mobility &middot; Africa",
         "A free, open, visual encyclopedia of the motorcycle, 500 bikes, 369 3D models, 208 parts, 300+ diagnosed problems, is one of the quiet pieces of infrastructure that lets year four of the electric transition hold. Why the Lab is now publishing jointly with Motopedia.",
         "The Motopedia home page: dark photograph of a classic motorcycle engine, with headline 'Learn how motorcycles work, and how to work on them.' and tiles for 3D Overview, Cockpit, Bike builder, Wiring Lab, Course and Under the Engine."),
        ("insight-doesnt-wait-for-you-to-rebuild", "Measurement &middot; Asia",
         "Adaptation is assessed one event at a time. New JRC work on the Philippines and Vietnam points at the variable that decides outcomes: whether recovery finishes before the next storm starts.",
         "A coastal street partway through reconstruction, half the roofs new and the other half under tarpaulins, scaffolding standing, a dark bank of cloud building offshore."),
        ("insight-see-the-field-not-the-bargain", "Finance &middot; Africa",
         "Two financings this month make the same bet on smallholder agriculture, one by satellite and one by registry. Making an action observable changes who can be paid for it, not who gets paid.",
         "A woman collecting shea nuts under scattered trees, a phone on a lanyard at her chest showing a registration screen, a buying station with a weighing scale in the distance."),
        ("insight-more-than-it-can-plug-in", "Energy &middot; Global",
         "Around 2,500 GW of projects wait in connection queues. The constraint has moved from the cost of generation to the right to deliver it, and the biggest industrial users have started buying their way out.",
         "A completed solar array in low afternoon light with its inverter cabinets closed and a substation in the middle distance, the connecting line between them unfinished and ending at a bare steel pylon."),
        ("insight-warning-arrived-nobody-moved", "Measurement &middot; Europe",
         "Seven in ten adults in England saw a heat-health alert this summer. Four in ten took no action, and the commonest reason was not confusion but irrelevance. A single conversion rate will not locate that loss.",
         "A line-art sequence of narrowing gateways left to right, a crowd of small figures entering the widest gateway and a single figure emerging from the narrowest carrying a water bottle, with small groups standing in the gaps."),
        ("insight-right-where-it-can-be-counted", "Finance &middot; Global",
         "Kenya has capped what it will sell and withheld land carbon from trading. Indonesia has sent grants to 300 community groups instead. Two opposite instruments in one week, same measurement problem.",
         "A line-art balance scale: on one pan a stack of certificates tied with a ribbon, on the other a weighing cylinder half filled and marked with a question mark; behind the scale a forest canopy drawn in outline and partly erased."),
        ("insight-sized-to-the-rules", "Energy &middot; Africa",
         "Unilever's new array covers about 30% of its Nairobi factory's electricity. That figure is not caution; it is what Kenya's net-metering rules make worth building, and it shows where the value accrues.",
         "A line-art factory roof carrying a modest run of solar panels that stops well short of the roof's edge, with a metering cabinet on the wall below."),
        ("insight-four-hours-at-the-hub", "E-Mobility &middot; Africa",
         "Kenya's electric boda boda story is told per kilometre. From the back of a Roam bike and at the hub, it reads very differently. A rider owing 530 shillings a day cannot spend four of them waiting for a battery to charge.",
         "Electric boda boda riders at a Roam charging hub in Nairobi, a line of Bolt- and Roam-branded bikes parked beside a solar-canopied container with the ROAM sign above."),
        ("insight-hands-never-still", "E-Mobility &middot; Africa",
         "Nairobi's informal mechanics keep petrol boda bodas running on an open market of Indian originals and Chinese copies. Electric motorcycles route repair through operators' service centres instead. A field essay from two rounds of interviews.",
         "Three jua kali fundis working on a motorcycle at a roadside workshop in Nairobi, a chain and sprocket laid out on the pavement, the wheel off and parts spread across a rag."),
        ("insight-hidden-energy-economy", "E-Mobility &middot; Africa",
         "A hidden battery-charging cabinet in Nairobi's Industrial Area, protected by riders who will not even tell a familiar researcher where it is, is what the shortage of charged batteries looks like when someone decides to sell a solution to it.",
         "The unofficial charging site behind a fabrication yard in Nairobi: a solar panel bolted above a corrugated-iron door, a locker cabinet visible inside the open gate, an electric boda boda with a green 100% Electric sticker waiting outside."),
        ("insight-the-charger-and-the-tax", "E-Mobility &middot; Africa",
         "Ruto directed duty-free import for 100,000 EVs and signed a US$3bn charging-hub MOU. The Finance Bill 2026 proposes 16% VAT on the same vehicles, batteries and chargers.",
         "A boda-boda rider on an electric motorcycle at a solar-canopied charging station on the edge of Nairobi, Mount Longonot and the city skyline on the horizon, a yellow fast-charger cable in the foreground."),
        ("insight-ten-winners-slowest", "AI &amp; Digital &middot; Europe",
         "AI use in the EU's ten strategic sectors rose from 7 to 18 per cent. In the economy those sectors were carved out of, it went from 8 to 20. The gap widened.",
         "A European factory floor with a newly installed AI dashboard mounted on a stanchion beside an older control panel, two workers walking past without looking up."),
        ("insight-salad-lying-about-its-age", "Agriculture &middot; Europe",
         "A Horizon project can predict spoilage from sensors instead of a printed date. In its own files is the finding that should slow everyone down: the treatment that keeps salad fresh longer does nothing to the pathogens.",
         "A bagged ready-to-eat salad on a chilled supermarket shelf with a printed USE BY date, and a small sensor module beside it with an indicator light."),
        ("insight-nothing-to-fix", "Industrial Policy &middot; Africa",
         "Africa Skills Week is in Harare with a roadmap for turning training into industrial value. The plants that would do the teaching are still being negotiated, and the skill that matters has never been transferable by certificate.",
         "Three apprentices around a cutaway electric motor in a training workshop, the instructor pointing at the stator; through the windows behind them an empty industrial plot with surveying markers."),
        ("insight-why-a-policy-travels", "Method &middot; Europe",
         "Forty European contexts, five governance configurations, and no best one. A null result that is really an instruction: characterise the context with the same care as the instrument.",
         "An identical mechanical component drawn being fitted into four different machines with differently shaped housings, in a workshop with Dutch rooftops visible through tall windows."),
        ("insight-fuel-price-not-theirs", "Energy &middot; Asia",
         "Coal overtook gas in Bangladeshi generation in July. The terminals work, the plants work; the one variable the country did not control turned out to be the one that decided whether any of it would run.",
         "An LNG tanker moored at a regasification terminal with pipelines running to a gas power station, and a coal plant with a full plume on the far bank of the estuary."),
        ("insight-twenty-million-to-move", "Finance &middot; Africa",
         "AfDB puts $20m of reimbursable preparation support behind four African green hydrogen projects worth $23bn. The ratio is the story, and so is one word in the instrument: reimbursable.",
         "Two surveyors in high-vis vests with a blueprint on a trestle table, looking out across a desert site towards an outlined green hydrogen facility and the sea."),
        ("insight-china-ships-the-factory", "Industrial Policy &middot; Global",
         "Ten overseas Chinese EV plants running, five more under build. The map matters more than the tariff headlines, and the mineral chain behind every plant still runs back to China.",
         "A shipping container at a tropical port with a Chinese industrial robot arm packed inside, two workers inspecting it, with the assembly line of a new EV plant visible through the open shutter beyond."),
        ("insight-permit-is-not-the-project", "EU Policy &middot; Europe",
         "Europe is measuring application-to-decision time. The number that decides whether a plant gets built is decision-to-operation, and nobody publishes it.",
         "Line-art scene: a stopwatch in the foreground stopped at a short reading, sitting on a stamped permit document; behind it and much larger, an unbuilt processing plant drawn in outline with scaffolding, a group of small figures holding placards at its gate, and a courthouse in the far distance."),
        ("insight-factory-and-the-town", "Industrial Policy &middot; Europe",
         "Taranto's blast furnaces are being closed by court order. The displaced-worker evidence says most of the loss is not unemployment. It is lower wages, permanently.",
         "Line-art scene: a large steelworks with cooling towers and a blast furnace drawn in outline at the top of the frame, and beneath it, connected by fine radiating lines, a dense town of small buildings so that the works and the town read as one structure."),
        ("insight-the-saving-is-agreed", "E-Mobility &middot; Africa",
         "Twenty-three interviews with riders, mechanics, a lender's agent, a manufacturer and a policy advocate in Nairobi. Nobody disputes that an electric motorcycle is cheaper to run - and very little else about the transition is settled.",
         "Field photograph of a Spiro Smart Energy Network battery-swap station in Nairobi: a red Spiro-branded electric boda boda parked beside a bank of numbered green swap lockers under a green and blue canopy, riders in yellow and green hi-vis vests queuing at the kiosk, a KFC storefront in the background. Transitions Lab field research, 2026."),
        ("insight-values-in-the-niche", "Circular Economy &middot; Europe",
         "Whether waste pyrolysis is being developed responsibly in the Netherlands turns less on its chemistry than on whether the actors around it share a value system strong enough to carry an immature technology to market. A case study of the Pyrolyse Proeftuin Zuid-Nederland at Moerdijk, with a working paper behind it.",
         "Pyrolysis process plant at dusk against a deep blue sky: tall vertical distillation column with white access ladders and platforms, an orange flare stack burning on the right, horizontal and vertical process piping threading through the structure."),
        ("insight-when-is-a-mine-green", "Finance &middot; Global",
         "Europe is deciding how sustainable finance frameworks should treat critical minerals mining. It sounds like a classification question. It is really a distributional one.",
         "Line-art scene: a set of old balance scales, with a wind turbine, a battery and a power line stacked on one pan, and on the other pan a river, a small settlement and a hillside, the two pans hanging almost level, with a label plate on the central column that has been left blank."),
        ("insight-extent-of-the-market", "Industrial Policy &middot; Africa",
         "The AfCFTA Secretariat wants two or three cross-border anchor projects rather than fifty-four national strategies. Adam Smith explained why in 1776, and the obstacles are not tariffs.",
         "Line-art scene: fifty-four small identical workshops each containing a complete miniature production line, drawn in a crowded grid; beside them, one large open-sided factory whose production line runs continuously across three separate ground sections divided by dotted border lines."),
        ("insight-who-buys-the-outcome", "Agriculture &middot; Europe",
         "The Commission's carbon farming buyers club identifies the right problem. A farmer produces six outputs, one has a price, and the other five beneficiaries are not on the invoice.",
         "Line-art scene: a single farmer standing in a field holding one invoice, with five separate arrows running from the field outward to a water utility building, a town hall, an insurance office, a food company warehouse and a distant row of houses; only one thin line returns to the farmer's hand."),
        ("insight-local-content-local-benefit", "Industrial Policy &middot; Africa",
         "Ghana is transferring mining work to Ghanaian contractors and workers warn wages will fall. Competition among sellers to one buyer transmits the pressure to labour by design.",
         "Line-art scene: a mine gate with a single tender box mounted beside it, and three contractor vans queued at the gate each with a bid envelope, while behind the vans a group of workers stands holding wage slips; an arrow runs from the workers' slips toward the bid envelopes."),
        ("insight-no-going-back", "EU Policy &middot; Europe",
         "A &euro;40 million European research programme has opened on novel ecosystems. Once a historical baseline is off the table, restoration becomes a choice about which future counts.",
         "Line-art scene: a wetland drawn in three overlapping states, a faint historical version with reeds and wading birds, a present version with lower water and different vegetation, and a solid future version containing unfamiliar species, with three small groups of figures standing at the edge pointing at different versions."),
        ("insight-scheduled-not-summoned", "E-Mobility &middot; Africa",
         "A Lagos operator is halving mobility fares by scheduling passengers rather than summoning them. It removed the most expensive feature in urban mobility, which is spontaneity.",
         "Line-art comparison: on the left a saloon car with one passenger and three empty seats, drawn with a smartphone icon above it showing an instant summons; on the right the same car with four passengers seated, drawn with a clock and a route line above it showing a planned departure."),
        ("insight-first-customer", "Industrial Policy &middot; Europe",
         "Europe is reforming procurement to weight quality, resilience and supply chains against price. The first buyer pays for everybody else, and lowest-price tendering makes it worse.",
         "Line-art scene: a small factory with a finished prototype product on a pallet at its gate, and a queue of municipal and corporate buyers standing some distance away, each looking at the next person rather than at the product, with an empty space directly in front of the pallet where the first buyer would stand."),
        ("insight-survey-first-act-of-the-mine", "Industrial Policy &middot; Africa",
         "Congo is spending $180 million to map what is under its own ground and intends to keep the result in a state databank with tiered access. Owning the survey is the negotiation, conducted in advance.",
         "Line-art: a small satellite in orbit emitting straight optical rays and concentric radar arcs through a band of cloud onto a landscape of contour lines, with a locked archive cabinet standing at the edge between the landscape and small figures."),
        ("insight-adoption-is-the-research", "Agriculture &middot; Europe",
         "Europe has identified the gap between research and uptake. Filling it means treating uptake as science rather than outreach, with a method, a budget line and an independent evaluator.",
         "Line-art kitchen scene: a clean improved cookstove standing unlit and dusty with a pot stacked on top as storage, while beside it a traditional three-stone fire is in use with a cooking pot over it and a figure tending it."),
        ("insight-strategic-not-financeable", "Finance &middot; Europe",
         "Twenty-three of sixty EU strategic critical mineral projects may not reach a final investment decision. Instruments that raise the mean and instruments that narrow the distribution are not the same thing.",
         "Line-art scene: a processing plant drawn in outline as an unbuilt proposal on a drawing board, with a large ornate stamp reading STRATEGIC pressed across it, while beside the board a banker's desk holds a closed ledger and a calendar with no date circled."),
        ("insight-the-mandate-is-the-mine", "Industrial Policy &middot; Africa",
         "A R47 billion synthetic aviation fuel project in the Northern Cape is being built against demand that exists only because of an EU quota. The resource underneath this asset is legislative.",
         "Line-art scene: a mandate scroll acting as the floor of a mine shaft, with a drill rig standing on top of it and a conveyor belt carrying symbolic fuel barrels upward out of the pit."),
        ("insight-trough-before-the-dividend", "Agriculture &middot; Europe",
         "European farm-resilience evidence shows the practice is profitable across ten years and unaffordable in year two. Adaptive capacity is a balance-sheet variable, not a knowledge variable.",
         "Line-art scene: a farm balance sheet drawn as a long line that dips sharply in year two before rising; a farmer stands at the bottom of the trough looking up, with a bank's loan folder closed beside them."),
        ("insight-who-pays-decides", "Energy &middot; Global",
         "Firm clean power has a buyer willing to pay a premium. That solves the hardest problem in energy innovation and hands the direction of technical change to one class of customer.",
         "Line-art scene: a hyperscale data centre on one side and a cluster of smaller demand points on the other, with a single power line running to the data centre and a thinner shared line to the rest."),
        ("insight-when-the-agent-pays", "AI &amp; Digital &middot; Asia",
         "India is extending a family delegation framework to software agents on UPI. The mechanism transfers and the thing that made it safe does not.",
         "Line-art scene: an elder handing a payment card to a younger relative on one side, and on the other a human handing the same card to a stylised robot agent standing at a payment terminal; both are drawn under the same arching legal rubric at the top."),
        ("insight-whose-field-becomes-a-wetland", "EU Policy &middot; Europe",
         "Europe's restoration law's hard part is allocation. Costs are concentrated and benefits are diffuse, which predicts who organises and where the sites end up.",
         "Line-art scene: a plot of farmland being converted into a wetland, with the farmer standing at the gate holding a notice, and in the distance a city skyline whose residents are depicted holding small symbolic benefits."),
        ("insight-a-thousand-cars-one-risk", "E-Mobility &middot; Americas",
         "Tesla put around a thousand driverless Cybercabs on Austin streets. A taxi fleet with drivers is a thousand independent risks. A robotaxi fleet is one risk repeated a thousand times.",
         "Line-art scene: a thousand identical driverless taxis drawn in a dense city grid, with every single car bearing the same stylised circuit motif across its roof, and one shared cloud icon above the whole fleet."),
        ("insight-load-that-grows-when-hot", "Energy &middot; Global",
         "Data centres are planned as flat demand. Cooling load rises with temperature, which is the same day the rest of the system peaks. That is not baseload, and grid planning treats it as the opposite.",
         "Line-art scene: a horizontal flat line labelled plan on the left, next to an irregular rising curve labelled actual on the right that spikes on a hot afternoon alongside residential cooling peaks, drawn against a shared sun motif."),
        ("insight-evidence-arrives-too-early", "Finance &middot; Europe",
         "Hungary's central bank is considering climate scenarios in monetary policy. Climate models run to 2100. Monetary policy runs to two years. Carney called it the tragedy of the horizon.",
         "Line-art scene: a very long horizontal chart of a climate projection stretching far beyond the edges of a desk, being read by an official whose own desk calendar shows only eighteen months, with the far end of the chart hanging off the table and curling onto the floor."),
    ]
    cards = []
    for slug, kicker, pitch, alt in pool:
        cards.append(
            f'      <a class="insight-card has-photo" href="/{slug}">\n'
            f'        <div class="card-photo">\n'
            f'          <img src="/assets/img/{slug}-hero.jpg" alt="{alt}" loading="lazy">\n'
            f'          <span class="kicker">Insight &middot; {kicker}</span>\n'
            f'        </div>\n'
            f'        <div class="body">\n'
            f'          <p>{pitch}</p>\n'
            f'          <span class="read">Read &rarr;</span>\n'
            f'        </div>\n'
            f'      </a>'
        )
    # The desktop "See all articles" boxed button lives below the row,
    # so this inline tail link only shows on mobile where the boxed
    # button is less obvious. Hidden on desktop via CSS so only one
    # entry point is visible per breakpoint.
    return (
        '<div class="insight-row insight-pool">\n'
        + "\n".join(cards)
        + '\n      <a class="insight-tail-link insight-tail-link--mobile-only" href="/articles">Read all articles &rarr;</a>'
        + '\n    </div>'
    )


def build_home() -> str:
    """The home page is hand-built to use the animated hero and section flow.

    Content is drawn from content/home.md thematically, but the structure
    is bespoke - this is the marketing surface of the site.
    """
    slug = "index"
    title = "Transitions Lab - Aligning technology with the people it is meant to serve"
    description = "Transitions Lab is an independent research team. We build deep, honest understanding of socio-technical transitions in the places they actually happen, so human values and lived experience shape how technologies arrive."

    nav_html = render_nav(slug)
    canonical = f"{SITE_URL}/"
    og_image = f"{SITE_URL}/assets/og-image.png"

    body = """
<!-- HERO - full-bleed crossfade slideshow of 9 real field photos -->
<section class="hero hero-photo">
  <div class="hero-slideshow" aria-hidden="true">
    <div class="hero-slide is-active" style="background-image:url(/assets/img/hero-slide-01.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-03.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-04.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-05.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-06.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-07.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-08.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-09.jpg)"></div>
    <div class="hero-slide" style="background-image:url(/assets/img/hero-slide-10.jpg)"></div>
  </div>
  <div class="hero-veil" aria-hidden="true"></div>
  <div class="wrap">
    <h1><span id="hero-headline" data-text="A transition is a decision.">A transition is a decision.</span><span class="cursor" id="hero-cursor" aria-hidden="true"></span></h1>
    <p class="lede" id="hero-subhead" data-text="Every transition - energy, mobility, industry - is decisions taken by some and landing on others. We are the independent evidence that keeps them honest, turning macro insights into micro decisions." data-html='Every transition - energy, mobility, industry - is decisions taken by some and landing on others. We are the independent evidence that keeps them honest, <a href="/how-it-works#macro-to-micro" class="hero-tagline-link">turning macro insights into micro decisions</a>.'>Every transition - energy, mobility, industry - is decisions taken by some and landing on others. We are the independent evidence that keeps them honest, <a href="/how-it-works#macro-to-micro" class="hero-tagline-link">turning macro insights into micro decisions</a>.</p>
    <div class="cta-row">
      <a href="/how-it-works" class="btn btn-ink">Start a study →</a>
      <a href="/what-we-do" class="btn btn-ghost">See what we do</a>
    </div>
  </div>
</section>

<!-- FLASH BANNER - thin coloured announcement of the latest flagship article -->
<a class="flash-banner flash-banner--ink" href="/insight-the-saving-is-agreed">
  <span class="flash-eyebrow">New field findings</span>
  <span class="flash-body">Read the latest article on <em>Nairobi's electric transition</em>.</span>
  <span class="flash-cue" aria-hidden="true">→</span>
</a>

<!-- WHAT WE DO - service cards on a background video (portrait on mobile, landscape on desktop) -->
<section class="section-paper what-we-do-section has-video">
  <video class="section-video section-video-mobile" autoplay muted loop playsinline preload="auto" aria-hidden="true">
    <source src="/assets/media/what-we-do-mobile.mp4" type="video/mp4">
  </video>
  <video class="section-video section-video-desktop" autoplay muted loop playsinline preload="auto" aria-hidden="true">
    <source src="/assets/media/what-we-do-desktop.mp4" type="video/mp4">
  </video>
  <div class="section-video-veil" aria-hidden="true"></div>
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">What we do</p>
      <h2>Independent evidence, three ways in.</h2>
    </div>
    <div class="what-grid">
      <a class="what-card c-butter" href="/entering-a-new-context">
        <img class="what-flag" src="/assets/icons/icon-entering-context.png" alt="" aria-hidden="true">
        <span class="what-tag">Client question 01</span>
        <h3>Entering a new context</h3>
        <p>An independent understanding of a new context: who really adopts, at what price, and where the plan will break.</p>
        <span class="what-more">Read more →</span>
      </a>
      <a class="what-card c-coral" href="/measuring-change">
        <img class="what-flag" src="/assets/icons/icon-measuring-change.png" alt="" aria-hidden="true">
        <span class="what-tag">Client question 02</span>
        <h3>Measuring change</h3>
        <p>The evidence of what your programme is changing, for whom, and how much. Read across reach, depth and experience.</p>
        <span class="what-more">Read more →</span>
      </a>
      <a class="what-card c-cobalt" href="/reporting-to-funders">
        <img class="what-flag" src="/assets/icons/icon-eu.png" alt="" aria-hidden="true">
        <span class="what-tag">Client question 03</span>
        <h3>Reporting to funders</h3>
        <p>A baseline-through-endline evidence pack that survives review. Set up with your consortium, closed with proof.</p>
        <span class="what-more">Read more →</span>
      </a>
    </div>
  </div>
</section>

<!-- NETWORK - short intro, expertise strip, partner-logo marquee -->
<section class="section-forest has-video" style="color:var(--paper);">
  <video class="section-video" autoplay muted loop playsinline preload="auto" aria-hidden="true">
    <source src="/assets/media/network.mp4" type="video/mp4">
  </video>
  <div class="section-veil" aria-hidden="true"></div>
  <div class="wrap">
    <div class="section-head reveal">
      <h2 style="color:var(--paper);">A global team of researchers, analysts, and field partners.</h2>
      <p style="color:var(--paper);">The Lab is a small core in Delft and a wider network of trained field <a href="/researchers" style="color:var(--butter);font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px;">researchers</a>, local analysts and long-standing <a href="/#partners" style="color:var(--butter);font-weight:500;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px;">partners</a>.</p>
    </div>

    <p class="net-expertise-label">Current programmes</p>
    <div class="net-expertise-row">
      <a href="/expertise-manufacturing">Industry &amp; Materials</a>
      <a href="/expertise-e-mobility">E-Mobility &amp; Transport</a>
      <a href="/expertise-energy">Energy &amp; Water Systems</a>
      <a href="/expertise-agriculture">Agriculture &amp; Ecosystems</a>
      <a href="/expertise-ai-digital">AI &amp; Digital</a>
      <a href="/expertise-finance">Financial Inclusion</a>
    </div>

    <p style="margin-top:36px;"><a href="/expertise" class="btn btn-ghost">See all programmes &rarr;</a></p>
  </div>
</section>

<!-- WHO WE SERVE - five audience cards, deep-linked to /who-we-serve#anchor -->
<section class="section-paper">
  <div class="wrap">
    <div class="section-head reveal">
      <h2>We work with <span class="h2-sub">Five kinds of partner, each with a different question in front of them.</span></h2>
    </div>
    <div class="serve-grid">
      <a href="/who-we-serve#companies">
        <h3>Companies &amp; innovators</h3>
        <p>Field evidence for a market you are about to enter. Who actually adopts, and why.</p>
        <span class="arrow">→</span>
      </a>
      <a href="/who-we-serve#funders">
        <h3>Funders &amp; public bodies</h3>
        <p>Portfolio-wide impact evidence that survives review and travels across projects.</p>
        <span class="arrow">→</span>
      </a>
      <a href="/who-we-serve#consortia">
        <h3>European consortia <img src="/assets/img/eu-flag-small.jpg" alt="" class="serve-flag" aria-hidden="true"></h3>
        <p>The independent measurement partner, from baseline through endline.</p>
        <span class="arrow">→</span>
      </a>
      <a href="/who-we-serve#ngos">
        <h3>NGOs &amp; programmes</h3>
        <p>Honest evidence of what is changing on the ground, reported truthfully.</p>
        <span class="arrow">→</span>
      </a>
      <a href="/who-we-serve#researchers">
        <h3>Research teams</h3>
        <p>A field partner with reach, and real technical understanding of the systems being studied.</p>
        <span class="arrow">→</span>
      </a>
    </div>
    <p style="text-align:center;margin-top:48px;"><a href="/who-we-serve" class="btn btn-ghost">See who we serve →</a></p>
  </div>
</section>

<!-- STATEMENT - forest block with big text on a video background -->
<section class="statement has-video">
  <video class="statement-video" autoplay muted loop playsinline preload="auto" aria-hidden="true">
    <source src="/assets/media/hero.mp4" type="video/mp4">
  </video>
  <div class="statement-veil" aria-hidden="true"></div>
  <div class="wrap">
    <blockquote class="reveal">The most useful thing we do is <span class="highlight">listen to the people</span> a technology is about to meet, and report what they say honestly.</blockquote>
    <p style="margin-top:36px;"><a href="/field-research" class="btn">See how we listen &rarr;</a></p>
  </div>
</section>

<!-- CASE STUDIES - four field cases -->
<section class="section-paper">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Case studies</p>
      <h2>Where we've worked on the ground.</h2>
    </div>
    <div class="insight-row insight-row--4">
      <a class="insight-card has-photo" href="/case-roam">
        <div class="card-photo">
          <img src="/assets/img/nairobi-electric-boda-workshop.jpg" alt="A bright-orange electric boda boda with twin detachable battery packs under the seat and an orange helmet on the tank, parked in front of a Nairobi roadside workshop with three mechanics seated beside it.">
        </div>
        <div class="body">
          <h3>How Nairobi's boda-bodas go electric</h3>
          <p>Twenty-three interviews with riders, mechanics, a lender and a manufacturer on what actually decides whether the switch to electric holds after the first month.</p>
          <span class="read">Read the case &rarr;</span>
        </div>
      </a>
      <a class="insight-card has-photo insight-card--video" href="/case-pyropower">
        <div class="card-photo">
          <img src="/assets/img/case-pyropower-village-meeting.jpg" alt="Freeze frame from the Lombok field video: the researcher sitting on the pavement with the village chief and members of the farmers' association discussing the biochar kiln.">
          <span class="card-play" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>
          </span>
        </div>
        <div class="body">
          <h3>Turning crop waste into fuel in Lombok</h3>
          <p>An open-source kiln that turns rice husks and coconut shells into cooking fuel and soil, tested household by household with the farmers who would run it.</p>
          <span class="read">Read the case &rarr;</span>
        </div>
      </a>
      <a class="insight-card has-photo" href="/case-mimaji">
        <div class="card-photo">
          <img src="/assets/img/case-mimaji-comparator-kiosk.jpg" alt="A small blue-and-white metered water kiosk with a chalked tariff and a queue of women and children filling green and yellow jerry cans at the counter window.">
        </div>
        <div class="body">
          <h3>Who watches Nairobi's water?</h3>
          <p>An open data layer for informal-settlement water kiosks, co-designed with the residents who had never been on any water utility's map.</p>
          <span class="read">Read the case &rarr;</span>
        </div>
      </a>
      <a class="insight-card has-photo" href="/case-reef-support">
        <div class="card-photo">
          <img src="/assets/img/case-reef-support-mou.jpg" alt="Five people standing under a Lombok beach gazebo, holding signed agreements between them; palms and the water visible in the background.">
        </div>
        <div class="body">
          <h3>Guarding Lombok's reef with rangers and satellites</h3>
          <p>Village rangers, in-water sensors and satellite imagery braided into one trustworthy picture of reef health, and a governance model to defend it.</p>
          <span class="read">Read the case &rarr;</span>
        </div>
      </a>
    </div>
    <p style="text-align:center;margin-top:48px;"><a href="/case-studies" class="btn btn-ghost">See all case studies →</a></p>
  </div>
</section>

<!-- LATEST INSIGHTS - three cards with coloured stripes -->
<section class="section-white">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Latest insights</p>
      <h2>Independent reading of the transitions we study.</h2>
      <p>Published openly, alongside our commissioned work. The same evidence-first posture, applied to the big picture.</p>
    </div>
    """ + _build_home_insight_pool() + """
    <p style="text-align:center;margin-top:48px;"><a href="/articles" class="btn btn-ghost">See all articles →</a></p>
  </div>
</section>

<!-- THEORY MAPS - four compact reference-page cards -->
<section class="section-paper theory-maps-section">
  <div class="wrap">
    <div class="section-head reveal" style="margin-bottom:24px;">
      <p class="eyebrow">Theory maps</p>
      <h2 style="font-size:28px;">Four lenses on the same terrain.</h2>
    </div>
    <div class="theory-maps-row">
      <a class="theory-map-card" href="/human-side-of-technology">
        <h3>The Human Side of Technology</h3>
        <p>Why people adopt, resist, trust, and abandon technologies.</p>
        <span class="tm-cta">See 26 concepts &rarr;</span>
      </a>
      <a class="theory-map-card" href="/economics-of-transitions">
        <h3>The Economics of Transitions</h3>
        <p>Who bears the cost, who captures the value, what the market prices.</p>
        <span class="tm-cta">See 48 concepts &rarr;</span>
      </a>
      <a class="theory-map-card" href="/innovation-dynamics">
        <h3>Technology &amp; Innovation Dynamics</h3>
        <p>How the technology evolves, how firms compete, how it spreads.</p>
        <span class="tm-cta">See 31 concepts &rarr;</span>
      </a>
      <a class="theory-map-card" href="/resources">
        <h3>Transitions primer</h3>
        <p>How niches, regimes, and landscapes interact to move a whole system.</p>
        <span class="tm-cta">Open the primer &rarr;</span>
      </a>
    </div>
  </div>
</section>

<!-- STRATA SPOTLIGHT - the Lab's live satellite tool (dark theme) -->
<section class="strata-spotlight strata-spotlight--dark">
  <div class="wrap">
    <a class="strata-spot-lockup" href="/strata-demo" aria-label="Launch Strata">
      <img src="/assets/logos/strata-lockup-white.svg" alt="Strata">
    </a>
    <div class="strata-spot-grid">
      <div class="strata-spot-body">
        <p class="eyebrow">Live satellite tool · ongoing project</p>
        <h2>A lifecycle card for every closed mine waste site in Europe.</h2>
        <p class="strata-spot-pitch">Open Copernicus data read in the browser: Sentinel-2 pixel classes, DEM volume proxy, EGMS ground motion, Natura 2000 overlap, population within 1 and 5 km, hyperspectral discharge indicator. Exports a single row keyed to the Critical Raw Materials Act Article 27 database.</p>
        <p class="strata-spot-actions">
          <a href="/strata-demo" class="btn btn-paper">Launch Strata &rarr;</a>
          <a href="/strata-guide" class="btn btn-ghost-paper">Guide &amp; use cases</a>
        </p>
        <p class="strata-spot-foot">16 flagship sites · 8 EU Member States · growing with each release.</p>
      </div>
    </div>
  </div>
</section>

<!-- FREE RESOURCES - grid of downloadable frameworks and method pages -->
<section class="section-paper">
  <div class="wrap">
    <div class="section-head reveal">
      <p class="eyebrow">Free resources</p>
      <h2>Frameworks, methods, and tools, published openly.</h2>
      <p>The intellectual apparatus behind the Lab's work, free to download, use, and cite. A working understanding of how technologies meet real people is more useful in the world than in a drawer.</p>
    </div>
    <div class="resource-grid">
      <a class="resource-card" href="/brw">
        <span class="resource-tag">Framework</span>
        <h3>The BRW Framework</h3>
        <p>Bypass, Repurpose, Weaken. Three mechanisms matched to the three barriers a niche technology actually meets, and why the choice decides what a transition reaches.</p>
        <span class="resource-cta">Read &rarr;</span>
      </a>
      <a class="resource-card" href="/insight-transitions-outcomes">
        <span class="resource-tag">Diagnostic</span>
        <h3>Four Ways a Transition Lands</h3>
        <p>State capacity against niche success. A two-axis diagnostic that sorts every real transition into directed, coordinated, stalled or bounded leapfrogging.</p>
        <span class="resource-cta">Read &rarr;</span>
      </a>
      <a class="resource-card" href="/readiness-levels">
        <span class="resource-tag">Page + 2 PDFs</span>
        <h3>TRL &amp; SRL Explained</h3>
        <p>Technology and Societal Readiness Levels. Two nine-level scales and the missing middle where most technologies fail to cross.</p>
        <span class="resource-cta">Read &rarr;</span>
      </a>
      <a class="resource-card" href="/assets/resource-transitions-primer.pdf">
        <span class="resource-tag">PDF &middot; 8 pages</span>
        <h3>Reading a Transition: A Primer</h3>
        <p>What a socio-technical system is, why the human side comes first, and how to turn that reading into evidence.</p>
        <span class="resource-cta">Download &rarr;</span>
      </a>
      <a class="resource-card" href="/impact-measurement">
        <span class="resource-tag">Framework</span>
        <h3>The Evidence Strength Pyramid</h3>
        <p>Five tiers from activity data at the base to attributable impact at the top. The honest answer to whether a report's number is a claim, an observation, or a conclusion.</p>
        <span class="resource-cta">Read &rarr;</span>
      </a>
      <a class="resource-card" href="/impact-tracking-template">
        <span class="resource-tag">Template</span>
        <h3>Impact-Tracking Template</h3>
        <p>A fill-in baseline-midline-endline framework for any programme that needs to prove what a transition actually changed.</p>
        <span class="resource-cta">Open &rarr;</span>
      </a>
    </div>
    <p style="text-align:center;margin-top:48px;"><a href="/resources" class="btn btn-ghost">See all resources &rarr;</a></p>
  </div>
</section>

<!-- PARTNERS - logo strip -->
<section id="partners" class="section-paper" style="padding:72px 0;">
  <div class="wrap" style="text-align:center;">
    <p class="eyebrow">Partners &amp; collaborators</p>
    <p style="max-width:56ch;margin:0 auto 40px;font-size:17px;line-height:1.5;">Organisations whose engagements or research base the Lab has worked with, published with, or built its methods alongside.</p>
    <div class="logo-strip">
      <a href="/case-mimaji" title="MiMaji Foundation - water transparency in Nairobi"><img src="/assets/logos/logo-mimaji.png" alt="MiMaji Foundation"></a>
      <a href="/case-reef-support" title="Reef Support - community reef monitoring"><img src="/assets/logos/logo-reef-support.png" alt="Reef Support"></a>
      <a href="/case-pyropower" title="Pyropower - open-source biochar in Lombok"><img src="/assets/logos/logo-pyropower.png" alt="Pyropower"></a>
      <a href="/case-motopedia" title="Motopedia - the open motorcycle encyclopedia"><img src="/assets/logos/logo-motopedia.png" alt="Motopedia"></a>
      <a href="/esf-social-innovation" title="Social Innovation Europe - ESF+ social-innovation measurement partner"><img src="/assets/logos/logo-social-innovation-europe.png" alt="Social Innovation Europe"></a>
    </div>
  </div>
</section>

<!-- CTA - light-sky block -->
<section class="section-sky-light" style="text-align:center;">
  <div class="wrap" style="max-width:820px;">
    <p class="eyebrow">Start a study</p>
    <h2 style="font-size:clamp(34px,5vw,60px);letter-spacing:-.02em;line-height:1.05;">Tell us the decision. We will design the study.</h2>
    <p style="font-size:20px;margin:22px auto 42px;max-width:56ch;color:var(--ink);font-weight:500;">Send a short note about what you need to know and who it concerns. We will come back with an approach, a timeline, and an honest view of what evidence can and cannot settle.</p>
    <a href="/how-it-works" class="btn">Start a study →</a>
  </div>
</section>
"""

    # No canvas animation on the home page - the ambient gradient in the
    # .hero rules gives enough visual life without a moving canvas.
    #
    # JSON-LD site-name markup. Google reads the WebSite name off the
    # homepage and uses it as the site name in search results, in place
    # of the raw domain 'www.transitionslab.org'. Also declares the
    # Organization so a sitelinks card can pick it up.
    site_ld = (
        '<script type="application/ld+json">'
        '{'
        '"@context":"https://schema.org",'
        '"@graph":['
        '{'
        '"@type":"WebSite",'
        '"@id":"' + SITE_URL + '/#website",'
        '"url":"' + SITE_URL + '/",'
        '"name":"Transitions Lab",'
        '"alternateName":"transitionslab.org",'
        '"description":' + json.dumps(description) + ','
        '"inLanguage":"en-GB",'
        '"publisher":{"@id":"' + SITE_URL + '/#org"},'
        '"potentialAction":{"@type":"SearchAction","target":{"@type":"EntryPoint","urlTemplate":"' + SITE_URL + '/articles?q={search_term_string}"},"query-input":"required name=search_term_string"}'
        '},'
        '{'
        '"@type":"Organization",'
        '"@id":"' + SITE_URL + '/#org",'
        '"name":"Transitions Lab",'
        '"legalName":"Transitions Lab B.V.",'
        '"alternateName":"transitionslab.org",'
        '"url":"' + SITE_URL + '/",'
        '"logo":{"@type":"ImageObject","@id":"' + SITE_URL + '/#logo","url":"' + SITE_URL + '/assets/logo-dark.png","contentUrl":"' + SITE_URL + '/assets/logo-dark.png","width":1024,"height":1024,"caption":"Transitions Lab"},'
        '"image":{"@id":"' + SITE_URL + '/#logo"},'
        '"foundingDate":"2024",'
        '"foundingLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Delft","addressCountry":"NL"}},'
        '"vatID":"","taxID":"42170233",'
        '"identifier":[{"@type":"PropertyValue","propertyID":"KVK","value":"42170233"}],'
        '"address":{"@type":"PostalAddress","streetAddress":"Stieltjesweg 302 A","postalCode":"2628 CK","addressLocality":"Delft","addressRegion":"Zuid-Holland","addressCountry":"NL"},'
        '"areaServed":["Africa","Asia","Europe","Latin America","Worldwide"],'
        '"knowsAbout":["energy transition","water and sanitation","e-mobility","agriculture and ecosystems","industrial policy","financial inclusion","artificial intelligence","healthcare transitions","field research","impact measurement","monitoring and evaluation"],'
        '"contactPoint":[{"@type":"ContactPoint","contactType":"customer support","email":"marcel@transitionslab.org","areaServed":"Worldwide","availableLanguage":["en","nl"]}],'
        '"sameAs":["https://www.linkedin.com/company/transitions-lab-org/","https://github.com/marcelkempers96/transitions-lab"]'
        '}'
        ']'
        '}'
        '</script>'
    )
    return page_shell(slug=slug, title=title, description=description,
                      body=body, extra_head=site_ld)


# ────────────────────────────────────────────────────────────────────────────
# 404
# ────────────────────────────────────────────────────────────────────────────

def build_404() -> str:
    body = """<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">404</p>
    <h1>Page not found.</h1>
    <p class="lede">The URL you followed does not resolve to a published page. It may have been moved, renamed, or never existed. The places below cover where most things sit.</p>
  </div>
</section>

<section class="light">
  <div class="wrap">
    <div class="approach">
      <a class="cell" href="/">
        <div class="step">Start here</div>
        <h3>Home</h3>
        <p>The Lab's overview, positioning, and routes into every part of the site.</p>
      </a>
      <a class="cell" href="/what-we-do">
        <div class="step">Services</div>
        <h3>What we do</h3>
        <p>Field research, impact measurement, European impact tracking, monitoring and evaluation, market and expansion research.</p>
      </a>
      <a class="cell" href="/case-studies">
        <div class="step">Work</div>
        <h3>Case studies</h3>
        <p>Where the Lab has worked on the ground, with named partners.</p>
      </a>
      <a class="cell" href="/contact">
        <div class="step">Contact</div>
        <h3>Talk to us</h3>
        <p>Tell us the decision you are facing and we will tell you honestly whether research can help.</p>
      </a>
    </div>
  </div>
</section>"""
    return page_shell(slug="404", title="Page not found",
                      description="The requested page does not exist. See the home page or contact the Lab.",
                      body=body, noindex=True)


# ────────────────────────────────────────────────────────────────────────────
# Sitemap
# ────────────────────────────────────────────────────────────────────────────

def _path_lastmod(path: str) -> str:
    """Return a UTC ISO date for the HTML file backing a site path,
    falling back to today's date if the file is missing or unreadable."""
    import datetime as _dt
    fname = (path.strip("/") or "index") + ".html"
    f = ROOT / fname
    try:
        mtime = f.stat().st_mtime
        return _dt.datetime.utcfromtimestamp(mtime).strftime("%Y-%m-%d")
    except Exception:
        return _dt.datetime.utcnow().strftime("%Y-%m-%d")


def _sitemap_url(path: str, changefreq: str = "monthly", priority: float | None = None,
                  images: list[tuple[str, str]] | None = None) -> str:
    """One <url> entry. If `images` is a list of (loc, title) tuples, emit the
    image: namespace so Google Image Search can tie each hero image to the page."""
    prio = SITEMAP_PRIORITY.get(path, 0.7) if priority is None else priority
    lastmod = _path_lastmod(path)
    entry = [f"  <url>"]
    entry.append(f"<loc>{SITE_URL}{path}</loc>")
    entry.append(f"<lastmod>{lastmod}</lastmod>")
    entry.append(f"<changefreq>{changefreq}</changefreq>")
    entry.append(f"<priority>{prio}</priority>")
    for img_loc, img_title in (images or []):
        entry.append(
            "<image:image>"
            f"<image:loc>{img_loc}</image:loc>"
            f"<image:title>{htmllib.escape(img_title, quote=True)}</image:title>"
            "</image:image>"
        )
    entry.append("</url>")
    return "".join(entry)


def build_sitemap(paths: list[str]) -> str:
    # Main sitemap: every indexable page, with lastmod, changefreq, priority
    # and (where the page is a report cover) an inline image entry so Google
    # Image Search picks up each report cover alongside the page.
    report_covers = {
        "/report-industry":     ("01-industry",     "Industry & Materials Transitions · 2026 Report"),
        "/report-e-mobility":   ("02-e-mobility",   "E-Mobility and Transport Transitions · 2026 Report"),
        "/report-energy-water": ("03-energy-water", "Energy and Water Transitions · 2026 Report"),
        "/report-agriculture":  ("04-agriculture",  "Agriculture and Ecosystems Transitions · 2026 Report"),
        "/report-ai-digital":   ("05-ai-digital",   "AI and Digital Transitions · 2026 Report"),
        "/report-finance":      ("06-finance",      "Finance Transitions · 2026 Report"),
    }
    urls = []
    for p in paths:
        images = None
        if p in report_covers:
            slug, title = report_covers[p]
            images = [(f"{SITE_URL}/assets/papers/previews/transitions-lab-2026-report-{slug}.png", title)]
        urls.append(_sitemap_url(p, images=images))
    xmlns = (
        'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemaps/image/0.9" '
        'xmlns:news="http://www.google.com/schemas/sitemaps/news/0.9"'
    )
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset ' + xmlns + '>\n' + "\n".join(urls) + "\n</urlset>\n"


def build_sitemap_index() -> str:
    """Sitemap index pointing at the main sitemap, the news/articles sitemap
    and the image sitemap. Search Console reports each sub-sitemap
    separately so individual sections show up in index coverage.
    """
    import datetime as _dt
    today = _dt.datetime.utcnow().strftime("%Y-%m-%d")
    entries = []
    for name in ("sitemap.xml", "sitemap-articles.xml", "sitemap-reports.xml",
                 "sitemap-case-studies.xml", "sitemap-images.xml"):
        entries.append(
            f"  <sitemap><loc>{SITE_URL}/{name}</loc><lastmod>{today}</lastmod></sitemap>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries) + "\n</sitemapindex>\n"
    )


def build_section_sitemap(paths: list[str], prefix: str) -> str:
    """Emit a section-scoped sitemap (e.g. only /insight-*, only /report-*)."""
    xmlns = (
        'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemaps/image/0.9"'
    )
    urls = [_sitemap_url(p) for p in paths if p.startswith(prefix)]
    if not urls:
        urls = [_sitemap_url("/")]  # avoid an empty file 404
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset ' + xmlns + '>\n' + "\n".join(urls) + "\n</urlset>\n"


def build_image_sitemap() -> str:
    """Dedicated image sitemap: every report cover, every hero image Google
    should know about. Images listed here are more likely to appear in
    Google Images and to anchor the page they belong to."""
    imgs = []
    reports = [
        ("industry",     "Industry & Materials Transitions · 2026 Report cover"),
        ("e-mobility",   "E-Mobility and Transport Transitions · 2026 Report cover"),
        ("energy-water", "Energy and Water Transitions · 2026 Report cover"),
        ("agriculture",  "Agriculture and Ecosystems Transitions · 2026 Report cover"),
        ("ai-digital",   "AI and Digital Transitions · 2026 Report cover"),
        ("finance",      "Finance Transitions · 2026 Report cover"),
    ]
    rows = []
    for i, (slug, title) in enumerate(reports, start=1):
        num = f"{i:02d}"
        rows.append(
            "  <url>"
            f"<loc>{SITE_URL}/report-{slug}</loc>"
            "<image:image>"
            f"<image:loc>{SITE_URL}/assets/papers/previews/transitions-lab-2026-report-{num}-{slug}.png</image:loc>"
            f"<image:title>{htmllib.escape(title, quote=True)}</image:title>"
            f"<image:caption>Transitions Lab 2026 Report No. {num}, open access, CC BY 4.0.</image:caption>"
            "</image:image>"
            "</url>"
        )
    # Reports index page carries all six as a gallery
    rows.append(
        "  <url>"
        f"<loc>{SITE_URL}/reports</loc>"
        + "".join(
            "<image:image>"
            f"<image:loc>{SITE_URL}/assets/papers/previews/transitions-lab-2026-report-{i:02d}-{slug}.png</image:loc>"
            f"<image:title>Transitions Lab 2026 Report No. {i:02d} · {htmllib.escape(title, quote=True)}</image:title>"
            "</image:image>"
            for i, (slug, title) in enumerate(reports, start=1)
        )
        + "</url>"
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemaps/image/0.9">\n'
        + "\n".join(rows) + "\n</urlset>\n"
    )


# ────────────────────────────────────────────────────────────────────────────
# Feeds, llms.txt, IndexNow, humans.txt, security.txt
# ────────────────────────────────────────────────────────────────────────────

# Stable IndexNow key. Lives at /{key}.txt as a plain-text file whose body
# is exactly this value, which Bing, Yandex, DuckDuckGo, Seznam and Naver
# fetch to verify ownership. Rotate only if the current one is compromised.
INDEXNOW_KEY = "3e8a7b9c2d4f6815a9c3e5b7d1f0a8c6"

import datetime as _dt

_MONTHS = {m:i for i,m in enumerate(
    ['January','February','March','April','May','June',
     'July','August','September','October','November','December'], start=1)}

def extract_pub_date(md_text: str):
    """Return (iso_date, rfc822, iso_datetime_z) from the article-date span,
    or (None, None, None) if no date is present."""
    m = re.search(r'<span class="article-date">(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})</span>', md_text)
    if not m:
        return (None, None, None)
    day, month, year = int(m.group(1)), m.group(2), int(m.group(3))
    mo = _MONTHS.get(month)
    if not mo:
        return (None, None, None)
    d = _dt.date(year, mo, day)
    rfc822 = _dt.datetime(year, mo, day).strftime('%a, %d %b %Y 00:00:00 GMT')
    return (d.isoformat(), rfc822, d.isoformat() + 'T00:00:00Z')


def _read_md(slug: str) -> str:
    p = ROOT / "content" / f"{slug}.md"
    try: return p.read_text(encoding="utf-8")
    except Exception: return ""


def _slug_description(slug: str) -> str:
    return META.get(slug, {}).get("description", "")


def build_rss_feed(all_slugs: list[str]) -> str:
    """RSS 2.0 for every insight-* and case-* page, newest first by
    article-date. Items without a date fall to the bottom."""
    import html as _h
    items = []
    for slug in all_slugs:
        if not (slug.startswith("insight-") or slug.startswith("case-")):
            continue
        md = _read_md(slug)
        iso, rfc, _ = extract_pub_date(md)
        title = META.get(slug, {}).get("title", "").split(" | ")[0] or slug
        desc = _slug_description(slug)
        items.append((iso or "0000-00-00", rfc, slug, title, desc))
    items.sort(reverse=True)
    now_rfc = _dt.datetime.utcnow().strftime('%a, %d %b %Y %H:%M:%S GMT')
    parts = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">',
             '<channel>',
             '<title>Transitions Lab</title>',
             f'<link>{SITE_URL}/</link>',
             f'<atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml" />',
             '<description>Independent research on socio-technical transitions, read from the ground up. Articles and case studies from Transitions Lab.</description>',
             '<language>en-GB</language>',
             '<copyright>Transitions Lab</copyright>',
             f'<lastBuildDate>{now_rfc}</lastBuildDate>',
             '<generator>Transitions Lab build</generator>']
    for _iso, rfc, slug, title, desc in items[:60]:
        url = f"{SITE_URL}/{slug}"
        parts.append('<item>')
        parts.append(f'<title>{_h.escape(title)}</title>')
        parts.append(f'<link>{url}</link>')
        parts.append(f'<guid isPermaLink="true">{url}</guid>')
        parts.append(f'<description>{_h.escape(desc)}</description>')
        parts.append('<dc:creator>Transitions Lab</dc:creator>')
        if rfc:
            parts.append(f'<pubDate>{rfc}</pubDate>')
        parts.append('</item>')
    parts.append('</channel></rss>')
    return "\n".join(parts) + "\n"


def build_llms_txt(all_slugs: list[str]) -> str:
    """Curated index for AI crawlers (claude.ai, Perplexity, ChatGPT etc).
    Follows the proposed llms.txt convention: an H1 site name, a short
    description, then sections of important links with one-line summaries."""
    parts = [
        "# Transitions Lab",
        "",
        "> Independent research team based in Delft, studying how technologies and policies land in the places they actually arrive. Field research, impact measurement, socio-technical transitions.",
        "",
        "Transitions Lab works with funders, consortia, companies and public bodies to produce field-verified evidence of what interventions actually change for the people they are meant to serve. Method stack covers in-depth interviews, before-and-after measurement, stakeholder mapping, and the Horizon Europe Key Impact Pathway logic.",
        "",
        "## Core",
        f"- [Home]({SITE_URL}/): overview of the Lab, services and portfolio",
        f"- [About]({SITE_URL}/about): mission, problem, how the Lab works",
        f"- [What we do]({SITE_URL}/what-we-do): services and method summary",
        f"- [Measuring change]({SITE_URL}/measuring-change): the three-dimension impact frame",
        f"- [How it works]({SITE_URL}/how-it-works): the engagement model and process",
        f"- [For funders]({SITE_URL}/for-funders): portfolio verification and the funder dashboard",
        f"- [For consortia]({SITE_URL}/for-consortia): the four standard Horizon Europe work packages",
        f"- [Contact]({SITE_URL}/contact): how to reach the Lab",
        "",
        "## Case studies",
    ]
    for slug in sorted(s for s in all_slugs if s.startswith("case-") and s != "case-studies"):
        title = META.get(slug, {}).get("title", "").split(" | ")[0] or slug
        desc = _slug_description(slug)
        parts.append(f"- [{title}]({SITE_URL}/{slug}): {desc}")
    parts.extend(["", "## Articles"])
    article_rows = []
    for slug in all_slugs:
        if not slug.startswith("insight-"): continue
        md = _read_md(slug)
        iso, _, _ = extract_pub_date(md)
        title = META.get(slug, {}).get("title", "").split(" | ")[0] or slug
        desc = _slug_description(slug)
        article_rows.append((iso or "0000-00-00", slug, title, desc))
    article_rows.sort(reverse=True)
    for _iso, slug, title, desc in article_rows:
        parts.append(f"- [{title}]({SITE_URL}/{slug}): {desc}")
    parts.extend(["", "## Method and resources",
                  f"- [Field research]({SITE_URL}/field-research)",
                  f"- [Impact measurement]({SITE_URL}/impact-measurement)",
                  f"- [European impact tracking]({SITE_URL}/european-impact-tracking)",
                  f"- [BRW framework]({SITE_URL}/brw)",
                  f"- [Readiness levels (TRL/SRL)]({SITE_URL}/readiness-levels)",
                  f"- [Innovation dynamics]({SITE_URL}/innovation-dynamics)",
                  f"- [Economics of transitions]({SITE_URL}/economics-of-transitions)",
                  f"- [Human side of technology]({SITE_URL}/human-side-of-technology)",
                  f"- [Strata (satellite lifecycle cards for mine waste)]({SITE_URL}/strata)",
                  "",
                  "## Feeds",
                  f"- [RSS]({SITE_URL}/feed.xml)",
                  f"- [Sitemap]({SITE_URL}/sitemap.xml)",
                  ""])
    return "\n".join(parts)


def build_humans_txt() -> str:
    return (
        "/* TEAM */\n"
        "Organisation: Transitions Lab\n"
        "Site: https://transitionslab.org\n"
        "Email: marcel@transitionslab.org\n"
        "Location: Delft, The Netherlands\n"
        "\n"
        "/* THANKS */\n"
        "Field partners, interview respondents, and the communities who open their time to this work.\n"
        "\n"
        "/* SITE */\n"
        "Last update: " + _dt.date.today().isoformat() + "\n"
        "Language: English\n"
        "Doctype: HTML5\n"
    )


def build_security_txt() -> str:
    exp = (_dt.date.today() + _dt.timedelta(days=365)).isoformat()
    return (
        f"Contact: mailto:marcel@transitionslab.org\n"
        f"Expires: {exp}T23:59:59Z\n"
        f"Preferred-Languages: en, nl\n"
        f"Canonical: {SITE_URL}/.well-known/security.txt\n"
        f"Policy: {SITE_URL}/privacy\n"
        f"Acknowledgments: {SITE_URL}/about\n"
        f"Hiring: {SITE_URL}/join\n"
    )


def build_json_feed(all_slugs: list[str]) -> str:
    """JSON Feed (jsonfeed.org v1.1) — a modern alternative to RSS that
    many readers and aggregators (Feedly, Inoreader, NetNewsWire,
    Tiny Tiny RSS) prefer. Discovered via <link rel="alternate" type="application/feed+json">
    which is injected in the head block alongside the RSS link."""
    items = []
    for slug in all_slugs:
        if not (slug.startswith("insight-") or slug.startswith("case-")):
            continue
        if slug in HIDDEN_SLUGS:
            continue
        m = META.get(slug) or {}
        title = m.get("title", slug)
        desc  = m.get("description", "")
        url   = f"{SITE_URL}/{slug}"
        iso   = None
        try:
            md = _read_md(slug)
            iso, _, _ = extract_pub_date(md)
        except Exception:
            pass
        item = {
            "id": url,
            "url": url,
            "title": title,
            "summary": desc,
            "content_text": desc,
            "image": f"{SITE_URL}/assets/og/{slug}.png",
            "authors": [{"name": "Transitions Lab", "url": SITE_URL + "/about"}],
            "language": "en-GB",
        }
        if iso:
            item["date_published"] = iso + "T00:00:00Z"
        items.append(item)
    feed = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": "Transitions Lab",
        "home_page_url": SITE_URL + "/",
        "feed_url": SITE_URL + "/feed.json",
        "description": "Independent research on how technology meets real people. Articles, case studies and reports.",
        "icon": SITE_URL + "/assets/icon-512.png",
        "favicon": SITE_URL + "/assets/favicon.ico",
        "language": "en-GB",
        "authors": [{"name": "Transitions Lab", "url": SITE_URL + "/about"}],
        "items": items,
    }
    return json.dumps(feed, separators=(",", ":"), ensure_ascii=False)


def build_h_feed_json() -> str:
    """Microformats2 h-feed JSON representation (IndieWeb discovery)."""
    return json.dumps({
        "type": ["h-feed"],
        "properties": {
            "name": ["Transitions Lab"],
            "url":  [SITE_URL + "/articles"],
            "author": [{"type":["h-card"],"properties":{"name":["Transitions Lab"],"url":[SITE_URL + "/"]}}],
        }
    }, separators=(",", ":"))


# ────────────────────────────────────────────────────────────────────────────
# Main
# ────────────────────────────────────────────────────────────────────────────

def build_strata_demo_shell() -> str:
    """The standalone /strata-demo app page.

    Hand-authored full-screen HTML (no site chrome). Loads
    /assets/strata-demo.css and /assets/strata-demo.js with cache
    busters so updates to either are picked up without stale
    caches on repeat visits.
    """
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8">
  <title>Strata: satellite lifecycle cards for closed mine waste sites (demo)</title>
  <meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">
  <meta name="robots" content="noindex, nofollow">
  <meta name="description" content="Strata gives each closed mine waste site a satellite lifecycle card: what it looks like now, how it has changed over ten years, how big the heap is, who lives nearby, and what the three pathways (leave and monitor, rehabilitate, reprocess) would involve.">
  <meta name="theme-color" content="#F6F5F2" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#111110" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="/assets/logos/strata-mark-black.svg">
  <link rel="apple-touch-icon" href="/assets/logos/strata-icon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
  <script>
    (function(){{
      try {{
        var saved = localStorage.getItem('strata-theme');
        if (saved === 'dark' || saved === 'light') {{
          document.documentElement.setAttribute('data-theme', saved);
        }}
      }} catch(_) {{}}
    }})();
  </script>
  <link rel="stylesheet" href="/assets/strata/styles.css?v={ASSET_STRATA_CSS_V}">
  <!-- Leaflet: real raster-tile map behind the pins. ESRI World
       Imagery + OSM labels are added in app.js. -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="anonymous">
  <script src="https://cdn.jsdelivr.net/npm/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin="anonymous" defer></script>
  <!-- Import map so the bare 'geotiff' specifier in strata/core.js
       resolves to a browser-ready ES build on jsdelivr. Must come
       before any <script type="module">. -->
  <script type="importmap">
  {{
    "imports": {{
      "geotiff": "https://cdn.jsdelivr.net/npm/geotiff@2.1.3/+esm"
    }}
  }}
  </script>
</head>
<body class="strata-standalone">
  <div id="strata-root"></div>
  <script type="module" src="/assets/strata/app.js?v={ASSET_STRATA_APP_V}"></script>
</body>
</html>
"""


def main() -> None:
    # Delete old .html files at repo root that aren't going to be rebuilt.
    # We regenerate everything, so wipe any stale HTML first - but keep .git,
    # assets, content, config files.
    # admin.html is hand-authored, hidden, and not part of the content build,
    # so leave it alone so a build doesn't delete it.
    PRESERVE_HTML = {
        "admin.html", "strata-demo.html",
        "deploy-check.html",
        "join.html",
        # 2026 Reports — hand-authored download system, kept across builds.
        # The content-driven build has no markdown source for these pages,
        # so without this preserve list they'd be wiped on every deploy
        # and /reports + /report-<slug> would 404.
        "reports.html",
        "report-industry.html",
        "report-e-mobility.html",
        "report-energy-water.html",
        "report-agriculture.html",
        "report-ai-digital.html",
        "report-finance.html",
    }
    for old in ROOT.glob("*.html"):
        if old.name in PRESERVE_HTML:
            continue
        old.unlink()

    written: list[str] = []

    # 1. Home
    home_html = _cache_bust_images(_add_reading_card_heroes(build_home()))
    (ROOT / "index.html").write_text(home_html, encoding="utf-8")
    written.append("/")
    print("[home]  index.html")

    # 2. Content pages
    real_slugs: set[str] = set()
    for md_path in sorted(CONTENT_DIR.glob("*.md")):
        slug = md_path.stem
        if slug == "home":
            continue  # home is bespoke
        try:
            page = build_content_page(slug, md_path.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"[skip]  {slug}.md: {e}")
            continue
        (ROOT / f"{slug}.html").write_text(_cache_bust_images(_add_reading_card_heroes(page)), encoding="utf-8")
        real_slugs.add(slug)
        if slug not in HIDDEN_SLUGS:
            written.append(f"/{slug}")
        print(f"[page]  {slug}.html" + ("  [hidden]" if slug in HIDDEN_SLUGS else ""))

    # 3. Stubs - for pages the site links to but haven't been written yet
    for slug, title in STUB_TITLES.items():
        if slug in real_slugs:
            continue
        (ROOT / f"{slug}.html").write_text(_cache_bust_images(build_stub_page(slug, title)), encoding="utf-8")
        print(f"[stub]  {slug}.html")
        # stubs deliberately excluded from sitemap

    # 4. 404
    (ROOT / "404.html").write_text(_cache_bust_images(build_404()), encoding="utf-8")
    print("[404]   404.html")

    # 5. Static tool routes — self-contained HTML pages that live at
    # their own path under the repo root and are not regenerated by
    # the build. Register them for the sitemap and (below) the search
    # index. The Mineral Flows Map lives at /mineral-flows/index.html
    # with its data fetched from /assets/data/mineral-flows.json.
    # The Mineral Flows Map is currently hidden from public discovery
    # (see HIDDEN_SLUGS above). The static /mineral-flows tool still
    # ships at its URL for direct-link review, but it isn't listed
    # in the sitemap. Restore this line when the review clears.
    if False and (ROOT / "mineral-flows" / "index.html").exists():
        written.append("/mineral-flows")

    # Strata demo app: standalone, full-screen interactive. Rebuilt
    # from the string below on every build so its <link>/<script>
    # tags carry fresh asset-hash cache busters.
    (ROOT / "strata-demo.html").write_text(build_strata_demo_shell(), encoding="utf-8")
    print("[app]   strata-demo.html")

    # 5c. 2026 Reports — hand-authored download system kept across
    # builds (see PRESERVE_HTML above). Register each page for the
    # sitemap so crawlers find them.
    for _rpage in ["/reports", "/report-industry", "/report-e-mobility",
                   "/report-energy-water", "/report-agriculture",
                   "/report-ai-digital", "/report-finance"]:
        if (ROOT / (_rpage.lstrip("/") + ".html")).exists():
            written.append(_rpage)
    print("[reports] 7 report pages registered")

    # 5d. Post-build overlays: re-apply manual edits that would
    # otherwise be wiped by the content build on every deploy.
    # Lives in _site_overlay.py to keep this script readable.
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "_site_overlay", ROOT / "_site_overlay.py")
        if spec and spec.loader:
            _ov = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(_ov)
            for _line in _ov.apply_all():
                print("[overlay]", _line)
    except Exception as _e:  # noqa: BLE001
        print(f"[overlay failed] {_e}")

    # 6. Sitemap + split sub-sitemaps + sitemap index + image sitemap
    (ROOT / "sitemap.xml").write_text(build_sitemap(written), encoding="utf-8")
    (ROOT / "sitemap-articles.xml").write_text(build_section_sitemap(written, "/insight-"), encoding="utf-8")
    (ROOT / "sitemap-reports.xml").write_text(build_section_sitemap(written, "/report"), encoding="utf-8")
    (ROOT / "sitemap-case-studies.xml").write_text(build_section_sitemap(written, "/case-"), encoding="utf-8")
    (ROOT / "sitemap-images.xml").write_text(build_image_sitemap(), encoding="utf-8")
    (ROOT / "sitemap-index.xml").write_text(build_sitemap_index(), encoding="utf-8")
    print(f"[map]   sitemap.xml ({len(written)} urls) + 5 sub-sitemaps")

    # 6b. RSS feed, llms.txt, humans.txt, security.txt, IndexNow key.
    #     Slugs from META keep order; filter is inside each builder.
    all_slugs = list(META.keys())
    (ROOT / "feed.xml").write_text(build_rss_feed(all_slugs), encoding="utf-8")
    (ROOT / "feed.json").write_text(build_json_feed(all_slugs), encoding="utf-8")
    print("[feed]  feed.xml + feed.json")
    (ROOT / "llms.txt").write_text(build_llms_txt(all_slugs), encoding="utf-8")
    print("[llms]  llms.txt")
    (ROOT / "humans.txt").write_text(build_humans_txt(), encoding="utf-8")
    (ROOT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n", encoding="utf-8")
    (ROOT / ".well-known").mkdir(exist_ok=True)
    (ROOT / ".well-known" / "security.txt").write_text(build_security_txt(), encoding="utf-8")
    print(f"[seo]   humans.txt, security.txt, indexnow-key ({INDEXNOW_KEY[:8]}...)")

    # 6. Client-side search index (JSON consumed by site.js).
    idx_json, idx_count = build_search_index()
    (ROOT / "assets" / "search-index.json").write_text(idx_json, encoding="utf-8")
    print(f"[search] search-index.json ({idx_count} items)")


# ────────────────────────────────────────────────────────────────────────────
# Search index
# ────────────────────────────────────────────────────────────────────────────

_SEARCH_MD_STRIP = re.compile(
    r"<!--.*?-->|<[^>]+>|`+|~+|\*{1,3}|_{1,3}|#{1,6}\s|\[|\]\([^)]*\)|>\s|\|[-|: ]+\|",
    re.DOTALL,
)

def build_search_index() -> tuple[str, int]:
    """Build a compact JSON search index of every real page.

    Each entry is {url, title, description, snippet, kind}. The client
    fetches this once, tokenises the input, and ranks entries whose
    title / description / snippet contain every token.
    """
    import json

    def kind_of(slug: str) -> str:
        if slug.startswith("case-"): return "Case study"
        if slug.startswith("insight-"): return "Article"
        if slug.startswith("expertise-"): return "Programme"
        if slug == "expertise": return "Programme"
        if slug in {"about", "contact", "who-we-serve", "for-funders", "for-consortia",
                    "capability-statement", "researchers"}: return "The Lab"
        if slug in {"field-research", "impact-measurement", "interview-guide",
                    "qualitative-vs-quantitative", "impact-tracking-template",
                    "how-it-works", "monitoring-evaluation-dissemination",
                    "european-impact-tracking", "market-expansion",
                    "research-development"}: return "Method"
        if slug in {"resources", "brw", "readiness-levels",
                    "economics-of-transitions", "human-side-of-technology",
                    "innovation-dynamics"}: return "Resource"
        if slug in {"ethics", "privacy", "terms", "cookies"}: return "Policy"
        if slug in {"articles", "case-studies", "sdgs"}: return "Index"
        if slug in {"entering-a-new-context", "measuring-change",
                    "reporting-to-funders"}: return "Service"
        return ""

    items: list[dict] = []

    # Home entry
    items.append({
        "url": "/",
        "title": "Transitions Lab",
        "description": "Independent research team studying how technologies meet real people.",
        "snippet": "Field research, impact measurement, European impact tracking, case studies and articles from Transitions Lab.",
        "kind": "Home",
    })

    # Static tool: Mineral Flows Map (self-contained HTML at /mineral-flows/).
    if (ROOT / "mineral-flows" / "index.html").exists():
        items.append({
            "url": "/mineral-flows",
            "title": "Mineral Flows Map",
            "description": "Interactive map of where transition minerals are mined, refined and shipped for eight minerals the energy transition depends on.",
            "snippet": "lithium cobalt nickel copper graphite rare earths manganese platinum group metals PGM DRC Congo China Chile Australia Indonesia mining refining stage concentration trade corridors Lobito Dar es Salaam BACI",
            "kind": "Tool",
        })

    for md_path in sorted(CONTENT_DIR.glob("*.md")):
        slug = md_path.stem
        if slug == "home":
            continue
        text = md_path.read_text(encoding="utf-8")

        # Title: first '# ' heading in the file.
        title_m = re.search(r"^#\s+(.+?)\s*$", text, re.M)
        title = (title_m.group(1) if title_m else slug).strip()

        meta = META.get(slug, {})
        description = (meta.get("description") or "").strip()
        if not description:
            sf_m = re.search(r"^\*(.+?)\*\s*$", text, re.M)
            if sf_m:
                description = sf_m.group(1).strip()

        # Snippet: strip HTML/markdown decoration to leave prose, then
        # keep the first ~700 characters after the standfirst.
        body = _SEARCH_MD_STRIP.sub(" ", text)
        body = re.sub(r"§\s*/[^\n]*", " ", body)
        body = re.sub(r"\s+", " ", body).strip()
        snippet = body[:700]

        items.append({
            "url": f"/{slug}",
            "title": title,
            "description": description,
            "snippet": snippet,
            "kind": kind_of(slug),
        })

    return json.dumps(items, ensure_ascii=False, separators=(",", ":")), len(items)


if __name__ == "__main__":
    main()
