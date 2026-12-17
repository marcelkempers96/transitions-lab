#!/usr/bin/env python3
"""Build RITA-style flagship PDFs for each Transitions Lab programme.

One PDF per programme (six total). Uses pandoc + XeLaTeX with
scripts/paper-template.tex and the per-programme line-art illustration
from assets/papers/illustrations/.
"""
from __future__ import annotations
import re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = pathlib.Path('/tmp/claude-0/-home-user-transitions-lab/576b8780-b6d9-5189-b99a-32a597007bfb/scratchpad/latex')
SCRATCH.mkdir(parents=True, exist_ok=True)

# Programme → flagship paper. One PDF per programme.
# Fields: slug, pdf name, cover colour (hex/name macro), foreground colour,
# paper number label, cover number, illustration SVG slug, programme text.
PAPERS = [
    dict(slug='paper-industry-02-values-in-the-niche',
         pdf='tlab-2026-report-industry-and-materials',
         cover_bg='tlabforest', cover_fg='paperbg',
         pub_no='2026 REPORT · INDUSTRY & MATERIALS',
         pub_no_full='2026 Report, Industry & Materials',
         cover_no='01', cover_paper='2026 REPORT · INDUSTRY & MATERIALS',
         illustration='industry',
         programme_txt='INDUSTRY & MATERIALS',
         date='DECEMBER 2026',
         ),
    dict(slug='paper-e-mobility-01-anatomy-of-the-switch',
         pdf='tlab-2026-report-e-mobility-and-transport',
         cover_bg='tlabcobalt', cover_fg='paperbg',
         pub_no='2026 REPORT · E-MOBILITY & TRANSPORT',
         pub_no_full='2026 Report, E-Mobility & Transport',
         cover_no='02', cover_paper='2026 REPORT · E-MOBILITY & TRANSPORT',
         illustration='e-mobility',
         programme_txt='E-MOBILITY & TRANSPORT',
         date='DECEMBER 2026',
         ),
    dict(slug='paper-energy-04-water-at-the-household-meter',
         pdf='tlab-2026-report-energy-and-water-systems',
         cover_bg='tlabcoral', cover_fg='paperbg',
         pub_no='2026 REPORT · ENERGY & WATER SYSTEMS',
         pub_no_full='2026 Report, Energy & Water Systems',
         cover_no='03', cover_paper='2026 REPORT · ENERGY & WATER SYSTEMS',
         illustration='energy',
         programme_txt='ENERGY & WATER SYSTEMS',
         date='DECEMBER 2026',
         ),
    dict(slug='paper-agriculture-03-biochar-at-three-scales',
         pdf='tlab-2026-report-agriculture-and-ecosystems',
         cover_bg='tlabbutter', cover_fg='ink',
         pub_no='2026 REPORT · AGRICULTURE & ECOSYSTEMS',
         pub_no_full='2026 Report, Agriculture & Ecosystems',
         cover_no='04', cover_paper='2026 REPORT · AGRICULTURE & ECOSYSTEMS',
         illustration='agriculture',
         programme_txt='AGRICULTURE & ECOSYSTEMS',
         date='DECEMBER 2026',
         ),
    dict(slug='paper-ai-05-absorbing-not-deploying',
         pdf='tlab-2026-report-ai-and-digital',
         cover_bg='tlabplum', cover_fg='paperbg',
         pub_no='2026 REPORT · AI & DIGITAL',
         pub_no_full='2026 Report, AI & Digital',
         cover_no='05', cover_paper='2026 REPORT · AI & DIGITAL',
         illustration='ai-digital',
         programme_txt='AI & DIGITAL',
         date='DECEMBER 2026',
         ),
    dict(slug='paper-study-02-asset-switch-economy',
         pdf='tlab-2026-report-financial-inclusion',
         cover_bg='tlabink', cover_fg='paperbg',
         pub_no='2026 REPORT · FINANCIAL INCLUSION',
         pub_no_full='2026 Report, Financial Inclusion',
         cover_no='06', cover_paper='2026 REPORT · FINANCIAL INCLUSION',
         illustration='finance',
         programme_txt='FINANCIAL INCLUSION',
         date='DECEMBER 2026',
         ),
]


def strip_html_entities(s: str) -> str:
    repl = {'&middot;':'·','&rarr;':'→','&larr;':'←','&darr;':'↓','&uarr;':'↑',
            '&amp;':'&','&lt;':'<','&gt;':'>','&euro;':'€','&nbsp;':' '}
    for k,v in repl.items(): s = s.replace(k,v)
    return s


def latex_escape(s: str) -> str:
    out = []
    for ch in s:
        if   ch == '&': out.append(r'\&')
        elif ch == '%': out.append(r'\%')
        elif ch == '$': out.append(r'\$')
        elif ch == '#': out.append(r'\#')
        elif ch == '_': out.append(r'\_')
        elif ch == '~': out.append(r'\textasciitilde{}')
        elif ch == '^': out.append(r'\textasciicircum{}')
        else: out.append(ch)
    return ''.join(out)


def extract_cover(md: str):
    # Each tag appears exactly once per paper (only inside the cover
    # block), so grab them from the full markdown rather than from a
    # pre-extracted block.
    title = re.search(r'<h2 class="paper-cover-title">(.*?)</h2>', md, re.S)
    sub   = re.search(r'<p class="paper-cover-sub">(.*?)</p>', md, re.S)
    prog  = re.search(r'<span class="paper-cover-programme">(.*?)</span>', md, re.S)
    date  = re.search(r'<span class="paper-cover-date">(.*?)</span>', md, re.S)
    if not title:
        return None
    return {
        'title': strip_html_entities(title.group(1).strip()),
        'subtitle': strip_html_entities(re.sub(r'<[^>]+>', '', sub.group(1)).strip() if sub else ''),
        'programme': strip_html_entities((prog.group(1) if prog else '').strip()),
        'date': strip_html_entities((date.group(1) if date else '').strip()),
    }


def _strip_nested_div(md: str, opener_pattern: str) -> str:
    """Remove a <div class=\"...\"> ... </div> block, counting nested divs."""
    out = []
    i = 0
    while i < len(md):
        m = re.search(opener_pattern, md[i:])
        if not m:
            out.append(md[i:])
            break
        out.append(md[i:i + m.start()])
        j = i + m.end()
        depth = 1
        while j < len(md) and depth > 0:
            o = md.find('<div', j)
            c = md.find('</div>', j)
            if c == -1:
                break
            if o != -1 and o < c:
                depth += 1
                j = o + 4
            else:
                depth -= 1
                j = c + 6
        # also eat the following newline
        while j < len(md) and md[j] in '\n\r':
            j += 1
        i = j
    return ''.join(out)


def translate_body(md: str, slug: str) -> str:
    """Strip HTML scaffolding, keep text; translate structured blocks."""

    md = re.sub(r'^§[^\n]*\n', '', md, count=1)
    md = _strip_nested_div(md, r'<div class="paper-cover[^"]*">')
    md = re.sub(r'^# .*\n', '', md, count=1, flags=re.M)
    md = re.sub(r'<p class="paper-meta">.*?</p>\s*\n', '', md, flags=re.S)
    md = re.sub(r'<p class="paper-download">.*?</p>\s*\n', '', md, flags=re.S)

    # Bleed and inline photos
    def _fig(m):
        inner = m.group(0)
        src = re.search(r'src="([^"]+)"', inner)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', inner, re.S)
        if not src: return ''
        s = src.group(1).lstrip('/')
        c = ''
        if cap:
            c = strip_html_entities(re.sub(r'<[^>]+>', '', cap.group(1)).strip())
        return f'\n![{c}]({ROOT / s})\n\n'
    md = re.sub(r'<figure class="paper-photo[^"]*">.*?</figure>', _fig, md, flags=re.S)

    # Figure blocks with their own label + title + caption
    def _figblock(m):
        inner = m.group(1)
        label = re.search(r'<div class="paper-figure-label">(.*?)</div>', inner, re.S)
        title = re.search(r'<div class="paper-figure-title">(.*?)</div>', inner, re.S)
        img   = re.search(r'<img class="paper-figure-photo" src="([^"]+)"', inner)
        cap   = re.search(r'<p class="paper-figure-caption">(.*?)</p>', inner, re.S)
        src_s = re.search(r'<p class="paper-figure-source">(.*?)</p>', inner, re.S)
        ph    = re.search(r'<div class="paper-figure-placeholder"[^>]*role="img" aria-label="([^"]+)"', inner)
        bits = ['']
        if label:
            bits.append(f'**{strip_html_entities(re.sub(r"<[^>]+>", "", label.group(1)).strip())}**\\\n')
        if title:
            bits.append(strip_html_entities(re.sub(r'<[^>]+>', '', title.group(1)).strip()) + '\n')
        if img:
            bits.append(f'\n![]({ROOT / img.group(1).lstrip("/")})\n')
        elif ph:
            bits.append('\n> ' + strip_html_entities(ph.group(1)) + '\n')
        if cap:
            bits.append('\n*' + strip_html_entities(re.sub(r'<[^>]+>', '', cap.group(1)).strip()) + '*\n')
        if src_s:
            bits.append('\n' + strip_html_entities(re.sub(r'<[^>]+>', '', src_s.group(1)).strip()) + '\n')
        return '\n'.join(bits) + '\n'
    md = re.sub(r'<figure class="paper-figure">(.*?)</figure>', _figblock, md, flags=re.S)

    # Drop the ## Abstract heading (the <p class="paper-abstract"> handler
    # below adds its own LabelledHeading, so keeping the markdown heading
    # too would render Abstract twice).
    md = re.sub(r'^## Abstract\s*\n', '', md, flags=re.M)
    md = re.sub(r'^## Contents\s*\n', '', md, flags=re.M)

    # Abstract: wrap in LabelledHeading
    def _abstract(m):
        txt = strip_html_entities(re.sub(r'<[^>]+>', '', m.group(1)).strip())
        return '\n```{=latex}\n\\clearpage\\LabelledHeading{Abstract}\n```\n\n' + txt + '\n\n'
    md = re.sub(r'<p class="paper-abstract">(.*?)</p>', _abstract, md, flags=re.S)

    # Keywords: translate as a small sand table row
    def _kw(m):
        inner = re.sub(r'<[^>]+>', '', m.group(1)).strip()
        inner = strip_html_entities(inner)
        if inner.lower().startswith('keywords:'):
            inner = inner[len('keywords:'):].strip()
        return '\n```{=latex}\n\\vspace{1em}\\noindent\\begin{tabular}{@{}p{2.6cm}@{\\hspace{1em}}p{10cm}@{}}{\\monofont\\small\\color{mute}KEYWORDS} & ' + latex_escape(inner) + ' \\\\ \\end{tabular}\n```\n\n'
    md = re.sub(r'<p class="paper-keywords">(.*?)</p>', _kw, md, flags=re.S)

    # Lead paragraph → italic
    md = re.sub(
        r'<p class="paper-lead[^"]*">(.*?)</p>',
        lambda m: '\n*' + strip_html_entities(re.sub(r'<[^>]+>', '', m.group(1)).strip()) + '*\n',
        md, flags=re.S)

    # Drop the hand-rolled TOC nav (pandoc builds it)
    md = re.sub(r'<nav class="paper-toc"[^>]*>.*?</nav>\s*\n', '', md, flags=re.S)

    # Facts strip: scan with a nested-div walker so inner </div>s don't
    # truncate the match.
    def _render_facts(inner: str) -> str:
        rows = []
        for f in re.finditer(r'<div class="fact">(.*?)</div>', inner, re.S):
            parts = re.findall(r'<span[^>]*>(.*?)</span>', f.group(1), re.S)
            parts = [strip_html_entities(re.sub(r'<[^>]+>', '', p).strip()) for p in parts]
            rows.append(parts)
        out = ['\n```{=latex}', r'\begin{factsbox}']
        for parts in rows:
            if len(parts) >= 2:
                lbl, val = parts[0], parts[1]
                why = parts[2] if len(parts) > 2 else ''
                out.append(r'{\monofont\footnotesize\color{mute}' + latex_escape(lbl) + r'}\\')
                out.append(r'{\titlefont ' + latex_escape(val) + r'}\par')
                if why:
                    out.append(r'{\small ' + latex_escape(why) + r'}\par')
                out.append(r'\vspace{0.3em}')
        out.append(r'\end{factsbox}')
        out.append('```\n')
        return '\n'.join(out)

    def _consume_facts_strips(src: str) -> str:
        out = []
        i = 0
        pat = re.compile(r'<div class="facts-strip[^"]*">')
        while True:
            m = pat.search(src, i)
            if not m:
                out.append(src[i:]); break
            out.append(src[i:m.start()])
            j = m.end()
            depth = 1
            while j < len(src) and depth > 0:
                o = src.find('<div', j)
                c = src.find('</div>', j)
                if c == -1: break
                if o != -1 and o < c:
                    depth += 1; j = o + 4
                else:
                    depth -= 1; j = c + 6
            out.append(_render_facts(src[m.end(): j - 6]))
            while j < len(src) and src[j] in '\n\r': j += 1
            i = j
        return ''.join(out)
    md = _consume_facts_strips(md)

    # Key findings / case-study box with "IN SHORT"-style look.
    # Accepts either <ol>/<li> or a single <p> body; emits an itemize list
    # for the former, a plain paragraph for the latter.
    def _kf(m):
        inner = m.group(1)
        label = re.search(r'<span class="key-findings-label">(.*?)</span>', inner, re.S)
        lbl = strip_html_entities(label.group(1).strip() if label else 'Key findings')
        items = re.findall(r'<li>(.*?)</li>', inner, re.S)
        out = ['\n```{=latex}', r'\begin{keyfindings}{' + latex_escape(lbl) + r'}']
        if items:
            out.append(r'\begin{itemize}')
            for it in items:
                t = strip_html_entities(re.sub(r'<[^>]+>', '', it).strip())
                out.append(r'  \item ' + latex_escape(t))
            out.append(r'\end{itemize}')
        else:
            paras = re.findall(r'<p[^>]*>(.*?)</p>', inner, re.S)
            for p in paras:
                t = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', p)
                t = re.sub(r'<em>(.*?)</em>', r'*\1*', t)
                t = strip_html_entities(re.sub(r'<[^>]+>', '', t).strip())
                out.append(latex_escape(t) + r'\par')
        out.append(r'\end{keyfindings}')
        out.append('```\n')
        return '\n'.join(out)
    md = re.sub(r'<div class="key-findings">(.*?)</div>\s*\n', _kf, md, flags=re.S)

    # References: parse first, number sequentially, build (surname,year)→N
    # map, then number inline citations in the rest of the body.
    refs_map: dict[tuple[str, str], int] = {}
    refs_text: list[str] = []
    m_refs = re.search(r'<div class="paper-refs">(.*?)</div>', md, re.S)
    if m_refs:
        items = re.findall(r'<p>(.*?)</p>', m_refs.group(1), re.S)
        for i, it in enumerate(items, start=1):
            t = re.sub(r'<em>(.*?)</em>', r'*\1*', it)
            t = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', t)
            t = strip_html_entities(re.sub(r'<[^>]+>', '', t).strip())
            refs_text.append(t)
            # Extract first author surname + year. Handles: Smith, J. M. (2024).
            # Also: European Commission. (2024). and Transitions Lab. (2026a).
            km = re.match(r'^([A-Za-zÀ-ÿ&;\-\s]+?)\s*(?:\(((?:n\.d\.-?[a-z]?)|(?:\d{4}[a-z]?))\))?', t)
            year = None; author = None
            # Try: Something before (YYYY).
            y = re.search(r'\((\d{4}[a-z]?)\)', t)
            if y: year = y.group(1)
            # Primary surname: first word before first comma or dot
            a = re.match(r'^([A-Za-zÀ-ÿ\-]+)', t)
            if a: author = a.group(1).lower()
            # Also try an "organisation" first-token key
            org = re.match(r'^([A-Za-zÀ-ÿ\-]+(?:\s+[A-Za-zÀ-ÿ\-]+)+?)\.?\s*\(\d{4}', t)
            org_key = org.group(1).lower() if org else None
            if author and year:
                refs_map[(author, year)] = i
            if org_key and year:
                refs_map[(org_key, year)] = i
        # Rebuild references block as numbered list
        out = ['\n```{=latex}\n\\LabelledHeading{References}\n\\begingroup\\small\n\\begin{enumerate}[leftmargin=2.2em,labelwidth=1.8em,labelsep=0.4em,itemsep=4pt,topsep=0pt,align=left]\n```']
        for t in refs_text:
            # Escape pandoc-sensitive chars lightly: nothing special needed, already plain text
            out.append('\n```{=latex}\n\\item ' + latex_escape(t) + '\n```\n')
        out.append('\n```{=latex}\n\\end{enumerate}\n\\endgroup\n```\n')
        new_refs = '\n'.join(out) + '\n'
        md = re.sub(r'<div class="paper-refs">(.*?)</div>', lambda _m: new_refs, md, flags=re.S)

    # Drop the handwritten "## References" heading (we emit our own above)
    md = re.sub(r'^## References\s*\n', '', md, flags=re.M)

    # Number inline citations in the body against refs_map
    def _parn_cite(m):
        inside = m.group(1)
        # Split multi: (Smith, 2024; Jones, 2025)
        parts = [p.strip() for p in inside.split(';')]
        nums: list[int] = []
        for p in parts:
            yr = re.search(r'(\d{4}[a-z]?)$', p.strip())
            if not yr:
                return m.group(0)
            year = yr.group(1)
            # author key: first word that looks like a name
            fw = re.match(r'([A-Za-zÀ-ÿ\-]+)', p.strip())
            if not fw:
                return m.group(0)
            key = (fw.group(1).lower(), year)
            if key in refs_map:
                nums.append(refs_map[key])
            else:
                # Try a two-word org key
                two = re.match(r'([A-Za-zÀ-ÿ\-]+\s+[A-Za-zÀ-ÿ\-]+)', p.strip())
                if two and (two.group(1).lower(), year) in refs_map:
                    nums.append(refs_map[(two.group(1).lower(), year)])
                else:
                    return m.group(0)
        if not nums: return m.group(0)
        return '[' + ', '.join(str(n) for n in nums) + ']'
    md = re.sub(r'\(([A-ZÀ-Ÿ][^()\n]{0,160}?\d{4}[a-z]?)\)', _parn_cite, md)

    # Narrative citations: Smith (2024), Smith et al. (2024), Smith and Jones (2024)
    def _narr(m):
        full = m.group(0)
        year = m.group(2)
        fw = re.match(r'([A-ZÀ-Ÿ][A-Za-zÀ-ÿ\-]+)', full)
        if not fw: return full
        key = (fw.group(1).lower(), year)
        if key not in refs_map:
            return full
        prefix = full.rsplit('(', 1)[0].rstrip()
        return f'{prefix} [{refs_map[key]}]'
    md = re.sub(r'([A-ZÀ-Ÿ][A-Za-zÀ-ÿ\-]+(?:\s+(?:et\s+al\.|and\s+[A-ZÀ-Ÿ][A-Za-zÀ-ÿ\-]+))?)\s+\((\d{4}[a-z]?)\)', _narr, md)

    # Rename "References" section heading: pandoc will create it via refs block; drop the original
    md = re.sub(r'^## References\s*\n', '', md, flags=re.M)

    md = re.sub(r'<span id="[^"]+"></span>\s*\n?', '', md)
    md = re.sub(r'<em>(.*?)</em>', r'*\1*', md)
    md = re.sub(r'<strong>(.*?)</strong>', r'**\1**', md)
    md = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'[\2](\1)', md)
    md = re.sub(r'<span[^>]*>(.*?)</span>', r'\1', md)
    md = re.sub(r'<p>(.*?)</p>', r'\1\n', md, flags=re.S)
    md = re.sub(r'</?(div|p|span|nav|section|ol|ul|li|blockquote|br|hr)[^>]*>', '', md)

    md = strip_html_entities(md)

    # Demote decimal-numbered headings (## 2.7, ## 1.1, ## 13.1 ...) to
    # proper subsections so the TOC with --toc-depth=1 shows chapters
    # only. Chapter headings stay as ## (## 1. ..., ## 13. ...).
    md = re.sub(r'^## (\d+\.\d+)', r'### \1', md, flags=re.M)

    # Prepend a chapter illustration PDF before each top-level numbered
    # chapter. The illustration is centered, larger (5.5x3.3cm), and
    # forces a \clearpage so every main chapter starts on a fresh page.
    ill_dir = ROOT / 'assets' / 'papers' / 'illustrations' / 'chapters'
    def _ch_ill(m):
        num = int(m.group(1))
        heading = m.group(0)
        pdf = ill_dir / f'{slug}-{num:02d}.pdf'
        if not pdf.exists():
            return '\n```{=latex}\n\\clearpage\n```\n\n' + heading
        latex = (
            '\n```{=latex}\n'
            '\\clearpage\\vspace*{0.3cm}'
            f'\\begin{{center}}\\includegraphics[width=6cm,height=3.4cm,keepaspectratio]{{{pdf}}}\\end{{center}}'
            '\\par\\vspace{-0.4em}\n'
            '```\n\n'
        )
        return latex + heading
    md = re.sub(r'^## (\d+)\. ', _ch_ill, md, flags=re.M)

    # Highlight the "Why it matters" line inside company-profile bodies
    # so it reads as a labelled callout, not run-on prose.
    md = re.sub(
        r'(?<!\\)Why it matters(?: (?:here|to this Report))?:',
        lambda m: '\\par\\vspace{4pt}\\noindent\\textcolor{coverbg}{\\textbf{Why it matters:}}',
        md,
    )

    md = re.sub(r'\n{3,}', '\n\n', md)
    return md


def svg_to_pdf(svg_slug: str, colour_hex: str) -> pathlib.Path:
    """Render an SVG illustration with the cover-foreground colour baked in."""
    src = ROOT / 'assets' / 'papers' / 'illustrations' / f'{svg_slug}.svg'
    out = SCRATCH / f'illustration-{svg_slug}.pdf'
    # Inject currentColor via a wrapper CSS
    r = subprocess.run(
        ['rsvg-convert', '-f', 'pdf', '-w', '1200',
         '--stylesheet', '/dev/stdin',
         str(src), '-o', str(out)],
        input=f'svg {{ color: {colour_hex}; }}', text=True, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f'rsvg-convert failed for {svg_slug}: {r.stderr}')
    return out


COLOUR_HEX = {
    'tlabink':    '#111110',
    'tlabcobalt': '#1F3A60',
    'tlabforest': '#1D473A',
    'tlabcoral':  '#9C3718',
    'tlabbutter': '#E2A93B',
    'tlabplum':   '#4A1F58',
    'tlabsage':   '#4D6049',
    'paperbg':    '#F6F5F2',
    'ink':        '#111110',
}


def build_one(spec: dict) -> bool:
    slug = spec['slug']
    src_md = (ROOT / 'content' / f'{slug}.md').read_text(encoding='utf-8')
    cover = extract_cover(src_md)
    if not cover:
        print(f'  ✗ {slug}: no cover found'); return False
    body = translate_body(src_md, slug)

    # Pandoc input file
    pandoc_src = SCRATCH / f'{slug}.md'
    pandoc_src.write_text(body, encoding='utf-8')

    # Render the illustration PDF using the cover foreground colour as the stroke.
    ill_pdf = svg_to_pdf(spec['illustration'], COLOUR_HEX[spec['cover_fg']])

    # Fill the template.
    tpl = (ROOT / 'scripts' / 'paper-template.tex').read_text(encoding='utf-8')
    run_head = cover['title'].upper()
    if len(run_head) > 46: run_head = run_head[:44] + '…'
    repl = {
        r'\COVERCOLOR': spec['cover_bg'],
        r'\COVERFG': spec['cover_fg'],
        r'\PAPERNODEF': spec['pub_no'],
        r'\PAPERNOFULL': spec['pub_no_full'],
        r'\RUNHEADDEF': run_head,
        r'\RUNFOOTDEF': run_head,
        r'\PAPERNO ': spec['pub_no'] + ' ',   # for front-matter uses before \PAPERNO redef
        r'\COVERPAPERNO': spec['cover_paper'],
        r'\COVERNUMBER': spec['cover_no'],
        r'\COVERTITLE': cover['title'],
        r'\COVERSUB': cover['subtitle'],
        r'\COVERDATE': spec['date'],
        r'\COVERPROGRAMMETXT': spec['programme_txt'],
        r'\COVERILLUSTRATION': str(ill_pdf),
        r'\PAPERSLUG': slug,
    }
    out_tpl = tpl
    for k, v in repl.items():
        safe = v.replace('&','\\&').replace('%','\\%').replace('$','\\$').replace('#','\\#').replace('_','\\_')
        out_tpl = out_tpl.replace(k, safe)
    tex_tpl = SCRATCH / f'{slug}.template.tex'
    tex_tpl.write_text(out_tpl, encoding='utf-8')

    out_pdf = ROOT / 'assets' / 'papers' / f'{spec["pdf"]}.pdf'
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        'pandoc', str(pandoc_src),
        '--pdf-engine=xelatex',
        '--template', str(tex_tpl),
        '--toc',
        '--toc-depth=1',
        '--standalone',
        '-o', str(out_pdf),
    ]
    r = subprocess.run(cmd, text=True, capture_output=True)
    if r.returncode != 0:
        print(f'  ✗ {spec["pdf"]} FAILED')
        print(r.stderr[-2500:])
        return False
    size_kb = out_pdf.stat().st_size // 1024
    print(f'  ✓ {spec["pdf"]}.pdf  ({size_kb} kB)')
    return True


def main():
    ok = 0
    for spec in PAPERS:
        if build_one(spec): ok += 1
    print(f'\nBuilt {ok}/{len(PAPERS)} flagship PDFs.')

if __name__ == '__main__':
    main()
