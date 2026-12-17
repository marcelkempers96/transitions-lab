#!/usr/bin/env python3
"""Bundle per-report CSV data into one Excel workbook per report.

For each report, writes assets/papers/data/<slug>-data.xlsx with one
sheet per chart (3 sheets per workbook). Readers can download the Excel
file alongside the PDF to work with the underlying numbers.
"""
from __future__ import annotations
import pathlib, csv
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHARTS = ROOT / 'assets' / 'papers' / 'charts'
OUT = ROOT / 'assets' / 'papers' / 'data'
OUT.mkdir(parents=True, exist_ok=True)

PAPERS = {
    'paper-industry-02-values-in-the-niche': (
        'Industry & Materials 2026',
        {'01': 'CRMA self-sufficiency', '02': 'Chemical recycling capacity', '03': 'H2-DRI ramp-up'},
    ),
    'paper-e-mobility-01-anatomy-of-the-switch': (
        'E-Mobility & Transport 2026',
        {'01': 'African 2W market', '02': 'PAYG unit economics', '03': 'Global 2W scenarios'},
    ),
    'paper-agriculture-03-biochar-at-three-scales': (
        'Agriculture & Ecosystems 2026',
        {'01': 'Global biochar production', '02': 'Verification cost', '03': 'Farm-size distribution'},
    ),
    'paper-energy-04-water-at-the-household-meter': (
        'Energy & Water 2026',
        {'01': 'Utility non-revenue water', '02': 'Urban supply modality', '03': 'Nairobi kiosk prices'},
    ),
    'paper-ai-05-absorbing-not-deploying': (
        'AI & Digital 2026',
        {'01': 'EU AI sector adoption', '02': 'Global compute share', '03': 'Absorption gap by archetype'},
    ),
    'paper-study-02-asset-switch-economy': (
        'Financial Inclusion 2026',
        {'01': 'Mobile money accounts', '02': 'PAYG originations', '03': 'Default by asset class'},
    ),
}

HEADER_FONT = Font(bold=True, color='FFFFFF')
HEADER_FILL = PatternFill('solid', fgColor='1F3A60')  # cobalt
TITLE_FONT = Font(bold=True, size=14, color='1F3A60')


def build_workbook(slug: str, title: str, sheets: dict[str, str]):
    wb = Workbook()
    wb.remove(wb.active)
    # Cover sheet
    cover = wb.create_sheet('Overview', 0)
    cover['A1'] = f'Transitions Lab · 2026 Report · {title}'
    cover['A1'].font = TITLE_FONT
    cover['A3'] = 'Chart'
    cover['B3'] = 'CSV source'
    cover['C3'] = 'Description'
    for c in ('A3', 'B3', 'C3'):
        cover[c].font = HEADER_FONT
        cover[c].fill = HEADER_FILL
    for i, (ch_no, desc) in enumerate(sheets.items(), start=4):
        cover[f'A{i}'] = f'Chart {ch_no}'
        cover[f'B{i}'] = f'{slug}-chart-{ch_no}.csv'
        cover[f'C{i}'] = desc
    cover['A' + str(5 + len(sheets))] = 'Licence: Creative Commons Attribution 4.0 International (CC BY 4.0). Cite as: Transitions Lab (2026).'
    cover.column_dimensions['A'].width = 18
    cover.column_dimensions['B'].width = 52
    cover.column_dimensions['C'].width = 38

    # Per-chart sheets
    for ch_no, desc in sheets.items():
        csv_path = CHARTS / f'{slug}-chart-{ch_no}.csv'
        if not csv_path.exists():
            continue
        ws = wb.create_sheet(f'Chart {ch_no}')
        ws['A1'] = desc
        ws['A1'].font = TITLE_FONT
        with csv_path.open() as f:
            reader = csv.reader(f)
            for r, row in enumerate(reader, start=3):
                for c, cell in enumerate(row, start=1):
                    v = ws.cell(row=r, column=c, value=_coerce(cell))
                    if r == 3:
                        v.font = HEADER_FONT
                        v.fill = HEADER_FILL
                        v.alignment = Alignment(horizontal='left')
        # auto-width for first 6 columns
        for col_letter in 'ABCDEF':
            maxw = 12
            for cell in ws[col_letter]:
                if cell.value is not None:
                    maxw = max(maxw, len(str(cell.value)) + 2)
            ws.column_dimensions[col_letter].width = min(maxw, 48)

    out_path = OUT / f'{slug}-data.xlsx'
    wb.save(out_path)
    print(f'  wrote {out_path.name}')


def _coerce(s: str):
    try:
        if '.' in s:
            return float(s)
        return int(s)
    except (ValueError, TypeError):
        return s


def main():
    for slug, (title, sheets) in PAPERS.items():
        build_workbook(slug, title, sheets)
    print(f'\nDone. {len(PAPERS)} workbooks in', OUT)


if __name__ == '__main__':
    main()
