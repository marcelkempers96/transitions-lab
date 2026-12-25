# Transitions Lab · transitionslab.org

[![Website](https://img.shields.io/website?url=https%3A%2F%2Ftransitionslab.org&label=transitionslab.org)](https://transitionslab.org)
[![Reports](https://img.shields.io/badge/2026%20reports-six%2C%20open%20access-C99531)](https://transitionslab.org/reports)
[![Licence](https://img.shields.io/badge/licence-CC%20BY%204.0-1D473A)](https://creativecommons.org/licenses/by/4.0/)

**Transitions Lab** is an independent research team based in Delft,
The Netherlands. We study how technology meets real people and
publish what we find openly. The team is small, flat and remote. All
research on [transitionslab.org](https://transitionslab.org) is
released under Creative Commons CC BY 4.0.

## The 2026 Report Series

Six open-access briefings, December 2026. Each one is free to read,
every figure sourced to the underlying dataset.

| No. | Title | Through-line |
| --- | --- | --- |
| [01](https://transitionslab.org/report-industry)     | Industry & Materials Transitions     | Strategic is not the same as built. |
| [02](https://transitionslab.org/report-e-mobility)   | E-Mobility and Transport Transitions | Two-wheelers lead, the grid decides. |
| [03](https://transitionslab.org/report-energy-water) | Energy and Water Transitions         | Built faster than it can be connected, paid for by those who cannot leave. |
| [04](https://transitionslab.org/report-agriculture)  | Agriculture and Ecosystems Transitions | Measured, but not yet paid. |
| [05](https://transitionslab.org/report-ai-digital)   | AI and Digital Transitions           | Connected, deployed, not yet absorbed. |
| [06](https://transitionslab.org/report-finance)      | Finance Transitions                  | An account for most, credit for few. |

All six, one page: [transitionslab.org/reports](https://transitionslab.org/reports)

## For 2027

Three new programmes open alongside the four existing ones:

1. **Healthcare Transitions** — a new programme. Diagnostics,
   devices, cold chain, universal coverage, frugal innovation.
2. **Energy Systems** becomes its own programme (previously part of
   Energy & Water).
3. **Water & Sanitation (WASH Transitions)** becomes its own
   programme alongside Energy.

Plus **Gender, Migration & Financial Inclusion** (the renamed
Financial Inclusion programme).

Read the full 2027 call: [transitionslab.org/insight-2027-call-for-team](https://transitionslab.org/insight-2027-call-for-team)

We are hiring. Volunteer roles, 4–8 hours a week, fully remote. You
pick which two of the eight programmes to work on inside the form.
Apply: [transitionslab.org/join](https://transitionslab.org/join)

## About

- Legal name: Transitions Lab B.V.
- Registered: Delft, The Netherlands · KVK 42170233
- Site: <https://transitionslab.org>
- About: <https://transitionslab.org/about>
- Press kit: <https://transitionslab.org/press>
- Contact: <marcel@transitionslab.org>
- LinkedIn: <https://www.linkedin.com/company/transitions-lab-org/>

## Working with the Lab

- Commissioned research — start a study: <https://transitionslab.org/contact>
- Fund the Lab — <https://transitionslab.org/for-funders>
- Join a consortium — <https://transitionslab.org/for-consortia>
- How it works — <https://transitionslab.org/how-it-works>

## This repository

Backs the full [transitionslab.org](https://transitionslab.org) site.
Static site generator in Python. Cloudflare Pages hosts the result.

- Build: `python3 _build.py`
- Site content: `content/*.md`
- Hand-authored pages: `report-*.html`, `reports.html`, `join.html`, `admin.html`, etc.
- Data: `data/*.json` (written by the Cloudflare Pages Functions in `functions/api/`)

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for how to contribute,
[`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) for the shared ethics,
[`SECURITY.md`](./SECURITY.md) to report a vulnerability,
[`CITATION.cff`](./CITATION.cff) to cite the work, and
[`DATASETS.md`](./DATASETS.md) for a list of primary datasets.

## Licence

All research content on <https://transitionslab.org> is released under
[Creative Commons CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Attribution: "Transitions Lab" with a link to <https://transitionslab.org>.
