#!/usr/bin/env python3
"""Build proper typeset PDFs for each Transitions Lab working paper and
study, using pandoc + XeLaTeX with the Lab's paper-template.tex.

Reads each content/paper-*.md. Strips the HTML scaffolding that the web
build uses (paper-cover div, facts-strip div, key-findings div, etc.)
and translates the structured blocks into pandoc-flavoured markdown
plus a handful of raw-LaTeX inserts. Each paper's pandoc source is
written to scratchpad/latex/<slug>.md and compiled against
scripts/paper-template.tex.

Output: assets/papers/tlab-<slug>.pdf, one per paper.
"""
from __future__ import annotations
import re, sys, subprocess, shutil, pathlib, textwrap, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = pathlib.Path('/tmp/claude-0/-home-user-transitions-lab/576b8780-b6d9-5189-b99a-32a597007bfb/scratchpad/latex')
SCRATCH.mkdir(parents=True, exist_ok=True)

PAPERS = [
    # (md slug,                                          pdf name,                        accent colour, pub label,            cite label)
    ('paper-e-mobility-01-anatomy-of-the-switch',       'tlab-wp-01-anatomy-of-a-switch',       'cobalt',  'WORKING PAPER NO. 01', 'Working Paper No. 01'),
    ('paper-industry-02-values-in-the-niche',           'tlab-wp-02-values-in-the-niche',       'forest',  'WORKING PAPER NO. 02', 'Working Paper No. 02'),
    ('paper-agriculture-03-biochar-at-three-scales',    'tlab-wp-03-biochar-at-three-scales',   'butterdark','WORKING PAPER NO. 03', 'Working Paper No. 03'),
    ('paper-energy-04-water-at-the-household-meter',    'tlab-wp-04-water-at-the-household-meter','coral', 'WORKING PAPER NO. 04', 'Working Paper No. 04'),
    ('paper-ai-05-absorbing-not-deploying',             'tlab-wp-05-absorbing-not-deploying',   'plum',    'WORKING PAPER NO. 05', 'Working Paper No. 05'),
    ('paper-study-01-four-hours-at-the-hub',            'tlab-study-01-four-hours-at-the-hub',  'sage',    'STUDY NO. 01',        'Study No. 01'),
    ('paper-study-02-asset-switch-economy',             'tlab-study-02-asset-switch-economy',   'cobalt',  'STUDY NO. 02',        'Study No. 02'),
    ('paper-study-03-mine-waste-from-above',            'tlab-study-03-mine-waste-from-above',  'ink',     'STUDY NO. 03',        'Study No. 03'),
]

# ── Helpers to translate a paper's HTML-markup markdown to pandoc-md ────

def strip_html_entities(s: str) -> str:
    s = s.replace('&middot;', '·').replace('&rarr;', '→').replace('&larr;', '←')
    s = s.replace('&darr;', '↓').replace('&uarr;', '↑')
    s = s.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    s = s.replace('&euro;', '€').replace('&nbsp;', ' ')
    return s

def latex_escape(s: str) -> str:
    """Escape minimal LaTeX specials in a plain string."""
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
    """Pull title, subtitle, programme, publication-number label from the
    paper-cover div in the markdown."""
    m = re.search(r'<div class="paper-cover[^"]*">(.*?)</div>\s*\n', md, re.S)
    if not m:
        return None
    block = m.group(1)
    title = re.search(r'<h2 class="paper-cover-title">(.*?)</h2>', block, re.S)
    sub   = re.search(r'<p class="paper-cover-sub">(.*?)</p>', block, re.S)
    prog  = re.search(r'<span class="paper-cover-programme">(.*?)</span>', block, re.S)
    date  = re.search(r'<span class="paper-cover-date">(.*?)</span>', block, re.S)
    return {
        'title': strip_html_entities(title.group(1).strip() if title else ''),
        'subtitle': strip_html_entities(re.sub(r'<[^>]+>', '', sub.group(1)).strip() if sub else ''),
        'programme': strip_html_entities((prog.group(1) if prog else '').strip()),
        'date': strip_html_entities((date.group(1) if date else '').strip()),
    }


def translate_body(md: str) -> str:
    """Strip HTML scaffolding, keep text; translate structured blocks."""

    # Remove the toplevel §-line and the two-line cover block + figure-bleed.
    md = re.sub(r'^§[^\n]*\n', '', md, count=1)

    # Strip the paper-cover div entirely (cover is produced by LaTeX).
    md = re.sub(r'<div class="paper-cover[^"]*">.*?</div>\s*\n', '', md, count=1, flags=re.S)

    # Drop the markdown H1 (we reprint title on the meta page).
    md = re.sub(r'^# .*\n', '', md, count=1, flags=re.M)

    # Drop the paper-meta line (page count / read time / CC).
    md = re.sub(r'<p class="paper-meta">.*?</p>\s*\n', '', md, flags=re.S)

    # Drop the download-PDF line.
    md = re.sub(r'<p class="paper-download">.*?</p>\s*\n', '', md, flags=re.S)

    # Convert the bleed figure at the top to an in-body figure.
    def _figfix(m):
        src = re.search(r'src="([^"]+)"', m.group(0))
        cap = re.search(r'<figcaption>(.*?)</figcaption>', m.group(0), re.S)
        if not src: return ''
        s = src.group(1).lstrip('/')
        c = ''
        if cap:
            c = strip_html_entities(re.sub(r'<[^>]+>', '', cap.group(1)).strip())
        return f'\n![{c}]({ROOT / s})\n\n'
    md = re.sub(r'<figure class="paper-photo[^"]*">.*?</figure>', _figfix, md, flags=re.S)

    # Convert <figure class="paper-figure"> (the placeholder-style blocks
    # in Paper 01) to an in-body "boxed" labelled figure.
    def _figblock(m):
        inner = m.group(1)
        label = re.search(r'<div class="paper-figure-label">(.*?)</div>', inner, re.S)
        title = re.search(r'<div class="paper-figure-title">(.*?)</div>', inner, re.S)
        img   = re.search(r'<img class="paper-figure-photo" src="([^"]+)"', inner)
        cap   = re.search(r'<p class="paper-figure-caption">(.*?)</p>', inner, re.S)
        src_s = re.search(r'<p class="paper-figure-source">(.*?)</p>', inner, re.S)
        ph    = re.search(r'<div class="paper-figure-placeholder"[^>]*role="img" aria-label="([^"]+)"', inner)
        parts = []
        if img:
            parts.append(f'![{strip_html_entities((title.group(1) if title else "").strip())}]({ROOT / img.group(1).lstrip("/")})')
        elif ph:
            # No image, placeholder — render as a bordered pandoc block with the aria label as caption
            parts.append('> ' + strip_html_entities(ph.group(1)) + '\n>\n> *Figure to be set in the typeset edition.*')
        lines = []
        if label: lines.append(f'**{strip_html_entities(re.sub(r"<[^>]+>", "", label.group(1)).strip())}**  ')
        if title: lines.append(strip_html_entities(re.sub(r'<[^>]+>', '', title.group(1)).strip()))
        if parts: parts = ['\n' + '\n'.join(lines) + '\n'] + parts
        if cap: parts.append('\n*' + strip_html_entities(re.sub(r'<[^>]+>', '', cap.group(1)).strip()) + '*')
        if src_s: parts.append('\n' + strip_html_entities(re.sub(r'<[^>]+>', '', src_s.group(1)).strip()))
        return '\n' + '\n'.join(parts) + '\n\n'
    md = re.sub(r'<figure class="paper-figure">(.*?)</figure>', _figblock, md, flags=re.S)

    # Abstract paragraph.
    md = re.sub(
        r'<p class="paper-abstract">(.*?)</p>',
        lambda m: '\n' + strip_html_entities(re.sub(r'<[^>]+>', '', m.group(1)).strip()) + '\n',
        md, flags=re.S)

    # Keywords line.
    md = re.sub(
        r'<p class="paper-keywords">(.*?)</p>',
        lambda m: '\n' + strip_html_entities(re.sub(r'<[^>]+>', '', m.group(1)).strip()) + '\n',
        md, flags=re.S)

    # Paper lead paragraphs: italic.
    md = re.sub(
        r'<p class="paper-lead[^"]*">(.*?)</p>',
        lambda m: '\n*' + strip_html_entities(re.sub(r'<[^>]+>', '', m.group(1)).strip()) + '*\n',
        md, flags=re.S)

    # Contents nav → drop (pandoc generates TOC separately).
    md = re.sub(r'<nav class="paper-toc"[^>]*>.*?</nav>\s*\n', '', md, flags=re.S)

    # Facts strip: translate to a pandoc `fenced div` with raw LaTeX inside.
    def _facts(m):
        inner = m.group(1)
        rows = []
        for f in re.finditer(r'<div class="fact">(.*?)</div>', inner, re.S):
            fr = f.group(1)
            parts = re.findall(r'<span[^>]*>(.*?)</span>', fr, re.S)
            parts = [strip_html_entities(re.sub(r'<[^>]+>', '', p).strip()) for p in parts]
            rows.append(parts)
        out = ['\n```{=latex}', r'\begin{factsbox}']
        for parts in rows:
            if len(parts) >= 2:
                lbl = latex_escape(parts[0])
                val = latex_escape(parts[1])
                why = latex_escape(parts[2]) if len(parts) > 2 else ''
                out.append(r'\noindent {\monofont\footnotesize\color{mute}\MakeUppercase{' + lbl + r'}}\\')
                out.append(r'{\titlefont ' + val + r'}\par')
                if why:
                    out.append(r'{\small ' + why + r'}\par')
                out.append(r'\vspace{0.4em}')
        out.append(r'\end{factsbox}')
        out.append('```\n')
        return '\n'.join(out)
    md = re.sub(r'<div class="facts-strip[^"]*">(.*?)</div>\s*\n', _facts, md, flags=re.S)

    # Key findings box: translate to pandoc fenced div with raw LaTeX.
    def _kf(m):
        inner = m.group(1)
        label = re.search(r'<span class="key-findings-label">(.*?)</span>', inner, re.S)
        lbl = strip_html_entities(label.group(1).strip() if label else 'Key findings')
        items = re.findall(r'<li>(.*?)</li>', inner, re.S)
        out = ['\n```{=latex}', r'\begin{keyfindings}{' + latex_escape(lbl) + r'}', r'\begin{enumerate}[leftmargin=1.4em,topsep=0pt,itemsep=1pt]']
        for it in items:
            t = strip_html_entities(re.sub(r'<[^>]+>', '', it).strip())
            out.append(r'  \item ' + latex_escape(t))
        out.append(r'\end{enumerate}')
        out.append(r'\end{keyfindings}')
        out.append('```\n')
        return '\n'.join(out)
    md = re.sub(r'<div class="key-findings">(.*?)</div>\s*\n', _kf, md, flags=re.S)

    # References: translate the paper-refs div into a plain "References"
    # list; use pandoc markdown for hanging indent.
    def _refs(m):
        inner = m.group(1)
        items = re.findall(r'<p>(.*?)</p>', inner, re.S)
        out = []
        for it in items:
            t = re.sub(r'<em>(.*?)</em>', r'*\1*', it)
            t = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'\2 (\1)', t)
            t = strip_html_entities(re.sub(r'<[^>]+>', '', t).strip())
            out.append('\n' + t + '\n')
        return '\n'.join(out) + '\n'
    md = re.sub(r'<div class="paper-refs">(.*?)</div>', _refs, md, flags=re.S)

    # Strip anchor spans.
    md = re.sub(r'<span id="[^"]+"></span>\s*\n?', '', md)

    # Inline tags: <em>text</em> → *text*
    md = re.sub(r'<em>(.*?)</em>', r'*\1*', md)
    # <strong> → **x**
    md = re.sub(r'<strong>(.*?)</strong>', r'**\1**', md)
    # <a href="url">text</a> → [text](url)
    md = re.sub(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'[\2](\1)', md)
    # Any lingering spans: keep inner text
    md = re.sub(r'<span[^>]*>(.*?)</span>', r'\1', md)
    md = re.sub(r'<p>(.*?)</p>', r'\1\n', md, flags=re.S)
    # Remaining HTML tags: strip.
    md = re.sub(r'</?(div|p|span|nav|section|ol|ul|li|blockquote|br|hr)[^>]*>', '', md)

    # Entities after strip.
    md = strip_html_entities(md)

    # Collapse 3+ newlines.
    md = re.sub(r'\n{3,}', '\n\n', md)

    return md


def build_one(slug: str, pdf_name: str, colour: str, pub_label: str, cite_label: str):
    src_md = (ROOT / 'content' / f'{slug}.md').read_text(encoding='utf-8')
    cover = extract_cover(src_md)
    if not cover:
        raise RuntimeError(f'no cover found in {slug}')
    body = translate_body(src_md)

    # Write pandoc source.
    pandoc_src = SCRATCH / f'{slug}.md'
    pandoc_src.write_text(body, encoding='utf-8')

    # Produce a per-paper tex template with placeholders substituted.
    tpl = (ROOT / 'scripts' / 'paper-template.tex').read_text(encoding='utf-8')
    run_head = cover['title']
    if len(run_head) > 46: run_head = run_head[:46] + '…'
    programme_txt = cover['programme'].upper()
    replacements = {
        r'\PAPERNODEF': pub_label,
        r'\PAPERRUNHEADDEF': run_head.upper(),
        r'\ACCENTCOLOR': colour,
        r'\COVERNO': pub_label,
        r'\COVERPROGRAMME': programme_txt,
        r'\COVERPROGRAMMETXT': programme_txt,
        r'\COVERTITLE': cover['title'],
        r'\COVERSUB': cover['subtitle'],
        r'\COVERDATE': cover['date'].upper(),
        r'\COVERDATETXT': cover['date'],
        r'\PAPERNOCITE': cite_label,
        r'\PAPERSLUG': slug,
    }
    tex_tpl_path = SCRATCH / f'{slug}.template.tex'
    out_tpl = tpl
    for k, v in replacements.items():
        # Protect any LaTeX-special chars inside the value (very light).
        safe = v.replace('&','\\&').replace('%','\\%').replace('$','\\$').replace('#','\\#').replace('_','\\_')
        out_tpl = out_tpl.replace(k, safe)
    tex_tpl_path.write_text(out_tpl, encoding='utf-8')

    # Run pandoc → xelatex → PDF via a template that itself contains $body$.
    out_pdf = ROOT / 'assets' / 'papers' / f'{pdf_name}.pdf'
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        'pandoc', str(pandoc_src),
        '--pdf-engine=xelatex',
        '--template', str(tex_tpl_path),
        '--toc',
        '--toc-depth=2',
        '--standalone',
        '-H', '/dev/stdin',
        '-o', str(out_pdf),
    ]
    # Inject a minimal header include via /dev/stdin to bring in enumitem
    # (needed by our LaTeX enumerate options).
    header = r'''
\usepackage{enumitem}
'''
    r = subprocess.run(cmd, input=header, text=True, capture_output=True)
    if r.returncode != 0:
        print(f'  ✗ {pdf_name} FAILED')
        print(r.stderr[-2000:])
        return False
    size_kb = out_pdf.stat().st_size // 1024
    print(f'  ✓ {pdf_name}.pdf  ({size_kb} kB)')
    return True


def main():
    ok = 0
    for slug, pdf_name, colour, pub_label, cite_label in PAPERS:
        if build_one(slug, pdf_name, colour, pub_label, cite_label):
            ok += 1
    print(f'\nBuilt {ok}/{len(PAPERS)} PDFs.')

if __name__ == '__main__':
    main()
