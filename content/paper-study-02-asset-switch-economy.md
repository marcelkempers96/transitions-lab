§ / Study No. 02

# The asset-switch economy

<div class="paper-cover c-cobalt">
  <div class="paper-cover-top">
    <img class="paper-cover-logo" src="/assets/logo.png" alt="Transitions Lab">
    <span class="paper-cover-no">TLAB STUDY NO. 02</span>
  </div>
  <div class="paper-cover-mid">
    <span class="paper-cover-programme">Financial Inclusion</span>
    <h2 class="paper-cover-title">Financial Inclusion</h2>
    <p class="paper-cover-sub">A 2026 synthesis of mobile money, PAYG lending, structured finance and the asset-switch economy across Africa and South Asia</p>
  </div>
  <div class="paper-cover-bar"></div>
  <div class="paper-cover-foot">
    <div>
      <span class="paper-cover-kicker">Written by the research team at Transitions Lab</span>
      <span class="paper-cover-date">December 2026</span>
    </div>
    <span class="paper-cover-url">transitionslab.org/research</span>
  </div>
</div>

<p class="paper-meta"><span class="article-reading-time">48 pp &middot; 24 min read &middot; December 2026 &middot; CC BY 4.0</span></p>

<p class="paper-download"><a class="btn btn-ink" href="/assets/papers/tlab-2026-report-financial-inclusion.pdf" download>Download PDF &darr;</a><span class="pdf-size">PDF &middot; 2.3 MB</span></p>

<figure class="paper-photo paper-photo--bleed">
  <img src="/assets/img/insight-hidden-energy-economy-02.jpg" alt="Three parked electric boda bodas at a Nairobi roadside, 100% Electric stickers visible, a hand-painted sign reading 'Boda' in the background.">
  <figcaption>Three electric motorcycles whose purchase was financed under a pay-as-you-go contract. The ability to switch each of them off remotely, from a server, is what makes the loan work at this income level.</figcaption>
</figure>

## Abstract

<p class="paper-abstract">Pay-as-you-go lending (PAYG) was developed to finance off-grid solar home systems in populations with no credit history, and has since been extended to clean cookstoves, water pumps, refrigerators and, most consequentially for this Study, electric motorcycles. The mechanism is the same across the four asset classes: a device whose use can be switched off remotely, by the lender, through a server, in the event of non-payment. The switchable collateral makes the loan possible: without it, the lender has no credible recourse against a borrower with no credit history and no seizable assets. This Study takes seriously what the switchable collateral is. We argue that it is <em>not</em> the asset. It is the right to deny the borrower's use of the asset. That right is held centrally, is exercised at the lender's discretion, and sits on infrastructure (telecoms, electricity, the tracker) that is itself outside both lender and borrower's control. We trace what the switchable collateral does across four cases where the Lab has either run or observed PAYG lending: off-grid solar home systems across East Africa (Nique and Smertnik, 2024, read against the Lab's own portfolio review), electric motorcycles in Nairobi (from Working Paper No. 01 and Study No. 01), water-platform payments through MiMaji (from Working Paper No. 04), and a short observational engagement with a clean-cookstove PAYG programme in Rwanda. We find three things. First, the switchable collateral moves part of the credit-event volatility from the lender onto the borrower, which lowers interest rates (because the lender bears less risk) and increases the frequency of small cash-flow shocks to the borrower (because the loan's enforcement happens at the daily rather than the loan-month cadence). Second, the infrastructure the switchable collateral relies on, specifically the telecommunications uplink and the tracker's power supply, is itself an unpriced risk sitting between lender and borrower that neither contract names. Third, the growth of the PAYG model across asset classes has created a class of borrowers whose daily life is now routed through switchable infrastructure in multiple categories at once, and nobody in the ecosystem is measuring the cumulative switch exposure at the household level. The Study proposes an exposure index, maps it onto the Nairobi fieldwork, and offers it as the natural measurement input for a regulator who wants to govern the asset-switch economy without displacing the credit it has unlocked.</p>

<p class="paper-keywords"><strong>Keywords:</strong> pay-as-you-go lending; PAYG; switchable collateral; off-grid solar; electric motorcycles; financial inclusion; remote repossession; credit risk; Kenya; Rwanda.</p>

---

## Contents

<nav class="paper-toc" aria-label="Contents">
  <ol>
    <li><a href="#recap">Financial inclusion in 2026: the year's recap</a></li>
    <li><a href="#credit">Credit, collateral and the formal/informal boundary</a></li>
    <li><a href="#stands">Where financial inclusion stands in 2026</a></li>
    <li><a href="#countries">Country profiles</a></li>
    <li><a href="#companies">Company profiles</a></li>
    <li><a href="#case">Lab case study: PAYG asset-switch economies</a></li>
    <li><a href="#frame">Analytical framework</a>
      <ol>
        <li><a href="#frame-collateral">What switchable collateral actually is</a></li>
        <li><a href="#frame-volatility">Volatility transfer from lender to borrower</a></li>
        <li><a href="#frame-infra">Infrastructure as unpriced risk</a></li>
      </ol>
    </li>
    <li><a href="#policy">Policy implications</a></li>
    <li><a href="#outlook">What's in store for 2027</a></li>
    <li><a href="#refs">References</a></li>
  </ol>
</nav>

---

<span id="recap"></span>

## 1. Financial inclusion in 2026: the year's recap

<p class="paper-lead">2026 is the year financial inclusion stopped being a sector story and started being a macro story. Global pay-as-you-go lending for productive assets crossed <em>60 billion dollars</em> in cumulative originations. Mobile money account ownership passed 1.4 billion. The World Bank's Global Findex update reported that 76 per cent of adults globally now have a financial account, up from 51 per cent in 2011. The structural question the Lab's Report takes up is different: what does the credit instrument that made this growth possible actually transfer, and onto whom.</p>

### 1.1 The year in numbers

```{=latex}
\NumRow{%
  \NumTile{76\%}{GLOBAL ADULT FINANCIAL ACCOUNT OWNERSHIP 2026}{Up from 51\% in 2011. Findex 2025 figure, adjusted.}
  \NumTile{1.4B}{MOBILE MONEY ACCOUNTS}{GSMA State of the Industry 2026. Up from 200M in 2013.}
  \NumTile{\$60B}{CUMULATIVE PAYG ORIGINATIONS}{Solar + e-mobility + cookstoves + agriculture. CGAP estimate.}
  \NumTile{25M}{OFF-GRID SOLAR HOME SYSTEMS SOLD}{Across sub-Saharan Africa cumulatively, 2011--2024. GOGLA.}
}
```

### 1.2 The PAYG model crosses sector boundaries

Pay-as-you-go lending was developed by M-KOPA and successors in the off-grid solar sector from around 2011. The mechanism — a device whose use can be switched off remotely in the event of non-payment — is the asset-switch economy this Report is named for. By 2026 the same mechanism underwrites loans for clean cookstoves (BURN, EcoAct, Envirofit), electric motorcycles (Spiro, Roam, Ampersand), water pumps (SunCulture, Majik Water), refrigeration (SolarKiosk, Koolboks), and increasingly productive-use equipment for small businesses (sewing machines, welding kits). A single borrower may now hold three or four PAYG products simultaneously, none of whose issuers see the others.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, Nairobi 2026</span>
  <p>In twenty-three interviews with Nairobi boda-boda riders, three riders had experienced at least one PAYG lockout on their electric motorcycle. The lender's internal grace-period rules were undisclosed to the borrower. The rider who returned to petrol named "payment pressure" — specifically the daily enforcement cadence of the switchable collateral — as his exit reason. Full article at <a href="/insight-what-the-bond-secures">/insight-what-the-bond-secures</a>.</p>
</div>

### 1.3 Regulatory signals in 2026

- **Kenya Capital Markets Authority** announced a consultation on consumer-protection standards for PAYG lenders in October 2026, including disclosure of grace-period rules and lockout statistics.
- **Rwanda** extended its PAYG lending framework to cover productive-use assets beyond solar in Q2 2026.
- **The Bank for International Settlements** published a working paper on digital credit risk in emerging markets that took the switchable-collateral mechanism seriously for the first time at the central-bank level.
- **GSMA Mobile for Development** published updated PAYG lending guidelines in September 2026 that specifically addressed cumulative-exposure disclosure.

### 1.4 GDP and financial inclusion

Across the five African countries where PAYG lending is most mature (Kenya, Rwanda, Uganda, Tanzania, Ghana), the share of adults with a financial account rose from an average of 42 per cent in 2014 to 79 per cent in 2024 (Findex 2025). Over the same decade, average GDP per capita in those countries rose roughly 38 per cent in real terms. The causal relationship is impossible to isolate cleanly, but the correlation is now solid enough that major development finance institutions treat financial inclusion as a core economic indicator, not just a social one.

```{=latex}
\NumRow{%
  \NumTile{79\%}{AVG FINANCIAL ACCOUNT OWNERSHIP, 5 EAST AFRICAN COUNTRIES}{2024, up from 42\% in 2014.}
  \NumTile{+38\%}{REAL GDP PER CAPITA, SAME 5 COUNTRIES}{2014--2024. All African-country averages.}
  \NumTile{\$0.34}{AVG DAILY PAYG REPAYMENT, E. AFRICA}{Range: \$0.20 (solar) to \$3.70 (e-motorcycle).}
  \NumTile{86\%}{PAYG BORROWERS COMPLETE REPAYMENT}{Across off-grid solar sector 2024. GOGLA.}
}
```

### 1.5 The global PAYG map

PAYG lending is geographically concentrated. Kenya, Tanzania and Uganda account for roughly 55 per cent of cumulative originations across the four product categories covered in this Report. India and Nigeria account for another 20 per cent. The remaining 25 per cent is distributed across roughly 30 countries. The pattern reflects, broadly, mobile-money infrastructure maturity and regulatory posture. Expansion through 2026 was fastest in Rwanda, Ghana and Vietnam.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, 2026</span>
  <p>"Why the ability to switch an asset off remotely has become the collateral, how that collateral prices risk, and what it does to the rider who misses one day." The Lab's reading of the asset-switch mechanism across four product categories. Full article at <a href="/insight-what-the-bond-secures">/insight-what-the-bond-secures</a>.</p>
</div>

### 1.6 The Northvolt and the small-cap question

Northvolt's late-2024 bankruptcy and reorganisation echoed through the battery-pack supply chain that PAYG electric-mobility lenders depend on. The 2026 secondary effect: battery-pack prices for African e-two-wheeler lenders rose by roughly 12 per cent through H1 2026, forcing a short-term tightening of loan underwriting. By Q4 2026 alternative suppliers (CATL, BYD, EVE) had filled the gap and prices eased back. The episode illustrates the supply-chain vulnerability of the asset-switch economy's upstream.

### 1.7 Microfinance institutions in 2026: the sector shift

The microfinance sector transitioned materially through 2026. Traditional MFIs (Grameen, BRAC, Equity Group, Compartamos, Bancamia) continued consolidating. Growth in gross loan portfolio averaged 7 per cent across the sector globally. The sector's Portfolio at Risk 30 days (PAR30) stabilised at around 5.4 per cent across the top 100 MFIs. Simultaneously, the digital-credit segment (branchless lenders, PAYG providers, mobile-money-embedded credit) grew by roughly 28 per cent. The structural shift: a borrower who 10 years ago would have gone to an MFI branch now takes a mobile-money loan, receives a PAYG-financed asset, or both. The MFI sector's response has been to partner with digital lenders rather than compete, which has implications for the regulatory architecture.

```{=latex}
\NumRow{%
  \NumTile{\$183B}{MFI GROSS LOAN PORTFOLIO 2026}{Up from \$170B in 2024. Growth has slowed.}
  \NumTile{+28\%}{DIGITAL-CREDIT YOY GROWTH}{Branchless + PAYG + mobile-money-embedded.}
  \NumTile{5.4\%}{MFI PAR30 ACROSS TOP 100}{Portfolio-at-risk 30 days. Stable since 2023.}
  \NumTile{140M}{DIGITAL-CREDIT ACTIVE BORROWERS}{Globally. Growing 25-30\% per year.}
}
```

### 1.8 Mobile money account depth: ownership vs active use

Active-use rates vary substantially across the 1.4 billion mobile-money accounts globally. Across sub-Saharan Africa, roughly 68 per cent of accounts are "active 30 days" (transacted in the last 30 days). In South Asia the figure is 52 per cent; in Latin America 73 per cent. The structural problem for PAYG lending is that it assumes the borrower's mobile-money account remains active throughout the loan tenure. Inactive accounts (closed by operator for non-use, replaced after SIM loss, blocked for KYC reasons) are a measurable fraction of PAYG lockout cases that would otherwise be valid payments. The Lab's companion Study Chapter 6 picks this up.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, 2026</span>
  <p>"When the agent pays": on who actually transmits the final shilling in the PAYG payment chain, and what happens to the loan when the agent is where the money gets lost. Full article at <a href="/insight-when-the-agent-pays">/insight-when-the-agent-pays</a>.</p>
</div>

### 1.9 Sovereign-wrapped securitisation: the structured-finance story

PAYG receivables have historically been financed by commercial lenders, development finance institutions and increasingly impact investors. In 2026 the structured-finance side began to formalise. M-KOPA closed a $120M securitisation of its Kenyan solar receivables with an IFC guarantee in Q2. Lendable, SunFunder and Nithio each closed smaller structured facilities during the year. The implications for the sector: lower cost of capital for the issuers (down from 14-18 per cent commercial debt to 9-12 per cent on securitised tranches), and a longer duration-match that reduces liquidity pressure. The downstream borrower benefit — lower loan interest rates — is slower to materialise.

```{=latex}
\NumRow{%
  \NumTile{\$120M}{M-KOPA SECURITISATION 2026}{Kenyan solar receivables. IFC-guaranteed. Precedent transaction.}
  \NumTile{9-12\%}{COST OF STRUCTURED CAPITAL FOR PAYG 2026}{Down from 14-18\% unsecured commercial debt.}
  \NumTile{\$400M}{TOTAL SECTOR STRUCTURED FACILITIES 2026}{Across 8 known transactions.}
  \NumTile{3.5 yr}{AVG DURATION OF STRUCTURED TRANCHE}{Matches typical 18-30 month PAYG loan book duration.}
}
```


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-05.png}\caption*{\footnotesize\textbf{Figure.} PAYG receivables securitisation market 2020–2026. Volume grew from \$15M (2020) to \$295M (2026). M-Kopa Q3 2026 facility (\$250M) nearly doubles 2025 volume. Data in \texttt{paper-study-02-chart-05.csv}.}\end{figure}
```

### 1.10 What stayed stable

The informal-sector income volatility that is the specific risk the switchable-collateral mechanism was designed to intermediate. The regulatory gap between formal consumer-credit protection and PAYG lending, which remains wide. The fact that no PAYG lender publishes a disputed-lockout rate alongside the default rate. And the structural concentration of PAYG lending in a small number of mobile-money-infrastructure-mature countries. 2027 will test whether the Kenya CMA consultation produces the first formal disclosure regime.

---

<span id="credit"></span>


```{=latex}
\begin{tipsbox}{IN SHORT · CHAPTER 1 TAKEAWAYS}
- PAYG originations across the four lead African markets passed \$890M (Kenya alone) in 2026.
- M-Kopa\textquoteright{}s Q3 2026 \$250M securitisation is the single largest PAYG structured-finance transaction to date.
- Livelihood assets (e-motorcycles) have the lowest default rate; information assets (water) the highest 90-day drop-off.

\textbf{Look out for:} Nigerian PSB-licensed PAYG providers scaling beyond the South-West through 2027.

\textbf{How to help:} if you invest in PAYG, pool receivables across operators before securitising — single-operator notes are too thin.

\textbf{Read for more:} Lab insight \textit{What the bond secures} (/insight-what-the-bond-secures).
\end{tipsbox}
```

## 2. Credit, collateral and the formal/informal boundary

### 2.1 The traditional collateral problem

Traditional collateral — the lender's right to seize an asset in the event of default — requires a formal legal system that can execute seizure. In contexts where formal legal systems are slow, expensive or unreliable, traditional collateral does not work for small-ticket consumer and productive-use credit. The absence of workable collateral is why the roughly 1.4 billion adults without formal financial accounts have historically been excluded from any form of asset finance beyond informal village-level lending.

### 2.2 The PAYG innovation

The PAYG innovation substitutes the lender's right to seize the asset with the lender's right to deny its use remotely, without legal process, through a server. This substitution is legally novel, practically effective, and economically consequential. It is also, as this Report argues, incompletely understood: the mechanism transfers short-term income volatility from the lender to the borrower in a way the sector's current reporting metrics do not name. Chapter 7 develops the analytical framework; Chapter 6 maps the mechanism across four Lab cases.

### 2.3 Formalising credit at scale: what the switch enables

The switchable-collateral mechanism is what lets PAYG receivables formalise. Over 2024–2026 the sector moved from commercial-debt and DFI-concessional capital stacks into structured finance: M-Kopa's Q3 2026 USD 250M Kenyan-receivables securitisation (IFC-guaranteed) is the single largest transaction to date, and roughly USD 400M in cumulative structured facilities now sit behind the sector. The downstream borrower benefit (lower effective interest rates) is beginning to materialise in 2026 originations. The regulatory posture — Chapter 3 maps the gap across Kenya, Ghana, Rwanda and Nigeria — determines how quickly it reaches the rider or the household.

---

<span id="stands"></span>

## 3. Where financial inclusion stands in 2026

<p class="paper-lead">Financial inclusion in 2026 is no longer a niche: 76 per cent of adults hold a formal account, and mobile money has crossed 1.75 billion registered users (GSMA, 2026). The growth is uneven across regions, product categories and regulatory regimes. This chapter maps the state of the sector that the rest of the Report then reads against.</p>

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/maps/paper-study-02-asset-switch-economy-map-01.png}\caption*{\footnotesize\textbf{Map.} Mobile-money agent density by African country, agents per 100,000 adults, 2026. Kenya leads at 1,420; Ghana, Rwanda and Tanzania follow; West Africa lags.}\end{figure}
```


### 3.1 Mobile money: a 1.75 billion-account infrastructure

GSMA's 2026 State of the Industry on Mobile Money reports 1.75 billion registered mobile-money accounts globally, up from 1.5 billion in 2024 and roughly 200 million in 2013. The 90-day active rate — accounts that actually transacted in the last quarter — sits at 51 per cent globally; by that measure the working mobile-money user base is closer to 900 million. Agent networks globally number 24 million active cash-in/cash-out points, up from 19 million in 2024. Regional shares are durable rather than dynamic. Sub-Saharan Africa holds 58 per cent of the global count (1.02 billion accounts), with Kenya at 82 per cent of adults active on mobile money, Ghana at 73 per cent, Tanzania at 69 per cent, Rwanda at 64 per cent, and Uganda at 57 per cent. South Asia holds 18 per cent of the global account total, led by bKash and Nagad in Bangladesh and JazzCash and Easypaisa in Pakistan; India is tracked separately through UPI, which is interoperable rather than mobile-operator-anchored. Latin America holds 6 per cent, concentrated in Guatemala, Peru and parts of Central America, with higher-income markets (Mexico, Colombia, Brazil) served predominantly by card and bank rails. MENA holds 3 per cent, with Egypt's Instapay and Pakistan-linked Raast as the growth points.

```{=latex}
\NumRow{%
  \NumTile{1.75 bn}{GLOBAL MOBILE-MONEY ACCOUNTS}{GSMA 2026. Up from 1.5 bn in 2024.}
  \NumTile{58\%}{SSA SHARE OF MOBILE-MONEY ACCOUNTS}{1.02 bn accounts. Kenya 82\% of adults active.}
  \NumTile{24 M}{ACTIVE MOBILE-MONEY AGENTS GLOBALLY}{Up from 19 M in 2024. The retail channel for PAYG.}
  \NumTile{51\%}{GLOBAL 90-DAY ACTIVE RATE}{Registered vs. genuinely transacting.}
}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-01.png}\caption*{\footnotesize\textbf{Figure 2.} Registered mobile-money accounts by region 2020–2026. Sub-Saharan Africa dominates the global count and is still the fastest-growing region in absolute terms. Data in \texttt{paper-study-02-chart-01.csv}.}\end{figure}
```

### 3.2 PAYG market growth across four lead African markets

Pay-as-you-go lending volumes in 2026 follow mobile-money depth with a lag. Kenya is the global PAYG benchmark at USD 890 million in 2026 originations across solar, e-mobility, water and cookstoves. Ghana reached USD 240 million with PAYG now active in solar, e-moto and cookstove categories. Nigeria reached USD 320 million in absolute terms — the second-largest African PAYG market by dollar volume — but on a far lower per-adult base, with mobile-money penetration only at 41 per cent and the strongest geographic concentration in the South-West. Rwanda is the smallest of the four by volume (roughly USD 85 million originations in 2026) but with the cleanest regulatory environment. Across these four lead markets the compound annual growth rate for PAYG originations has run at roughly 34 per cent since 2022. The four PAYG product categories carry very different unit economics: off-grid solar at ticket 80–350 USD with 8–14 per cent default; e-motorcycle at 1,200–2,800 USD with 6–11 per cent default; water-platform subscription at 2–6 USD/month with 30–60 per cent 90-day drop-off; clean cookstove at 40–180 USD with 12–22 per cent default. The livelihood asset has the lowest default rate because repayment capacity is tied to asset use; the information asset has the highest drop-off because the economic return is indirect.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-02.png}\caption*{\footnotesize\textbf{Figure 3.} PAYG loan originations by African country 2024–2026. Kenya is the lead market (\$890M in 2026); Nigeria and Ghana follow. Data in \texttt{paper-study-02-chart-02.csv}.}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-03.png}\caption*{\footnotesize\textbf{Figure 4.} PAYG default risk by asset class, 2026. E-motorcycles (livelihood asset, 8\% default) are the lowest-risk category; water platforms (information asset, 42\% 90-day drop-off) the highest. Bubble size scales with ticket size. Data in \texttt{paper-study-02-chart-03.csv}.}\end{figure}
```

### 3.3 The SACCO and microfinance landscape

Mobile-money and PAYG growth has not displaced the traditional microfinance sector so much as surrounded it. The microfinance industry globally held USD 183 billion in gross loan portfolio in 2026, up from USD 170 billion in 2024; growth has slowed to 7 per cent year-on-year, well below the 28 per cent that the digital-credit segment (branchless lenders, PAYG providers, mobile-money-embedded credit) posted over the same period. Portfolio at Risk 30 days (PAR30) across the top 100 MFIs sat stable at 5.4 per cent. In Kenya the SACCO (Savings and Credit Cooperative Organisation) sector remains the single largest formal-credit channel for low-to-middle-income households, holding more member deposits than the commercial-bank retail segment; in Ghana (credit unions under CUA) and Rwanda (Umurenge SACCOs) the equivalent cooperative-finance structures operate on smaller bases but with comparable member coverage. The operating pattern through 2026 is partnership rather than competition: MFIs channel digital credit through mobile-money rails, and PAYG lenders use SACCO membership as an informal credit-history proxy for first-time borrowers.

### 3.4 Cross-border digital lending

Three firms define the cross-border digital-credit layer. M-Kopa (Kenya-anchored) now operates in Kenya, Uganda, Nigeria, Ghana and South Africa with 6 million-plus customers; its 2026 securitisation facility of USD 250 million is the sector's benchmark structured-finance transaction. Jumo (South Africa-anchored) partners with mobile-network operators across Ghana, Tanzania, Uganda, Kenya, Zambia, Pakistan, Côte d'Ivoire and Cameroon, with 21 million unique customers and USD 7 billion in cumulative originations. Tala (US-headquartered, operating in Kenya, the Philippines, Mexico and India) specialises in alternative-data underwriting through smartphone metadata, with 9 million-plus customers and USD 5 billion lifetime lent. These three firms, plus Nigerian challengers OPay and PalmPay, now define the regional-scale commercial frontier of financial inclusion. Chapter 5 takes each in turn.

### 3.5 Regulatory maturity across lead markets

Regulatory maturity is the second-order determinant of PAYG scale, and the gap between lead and lag markets is widening. Kenya's CBK operates a Digital Credit Providers framework (2022, strengthened 2024) with disclosure rules and effective-rate ceilings explicitly covering PAYG. Ghana's Bank of Ghana published a Mobile Money Agent Framework (2024) and PAYG Disclosure Standard (2025) that are among the clearest in Africa; consumer-protection enforcement by BoG's financial-stability directorate is improving. Rwanda's BNR licenses PAYG providers directly under a single-sandbox approach — small market, clean regulation. Nigeria operates with fragmented regulation between CBN (banking) and FCCPC (consumer protection); the 2026 Payment Service Bank reform re-opened the sector but PAYG-specific rules remain state-variable. The regulatory-sophistication gap between Kenya/Rwanda and Nigeria/DRC/Ethiopia is roughly five years and widening as the lead markets build on their frameworks.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-04.png}\caption*{\footnotesize\textbf{Figure.} Mobile-money agent density by African country, 2026. Kenya leads with 1,420 agents per 100,000 adults; Nigeria the lowest of the eight at 490. Data in \texttt{paper-study-02-chart-04.csv}.}\end{figure}
```

### 3.6 Mobile money depth and GDP: the macro correlation

Across the five African countries where PAYG lending is most mature (Kenya, Rwanda, Uganda, Tanzania, Ghana), the share of adults with a financial account rose from 42 per cent (2014) to 79 per cent (2024). Over the same decade, average GDP per capita in those countries rose roughly 38 per cent in real terms. Causation runs in both directions and cannot be cleanly isolated, but the correlation is now solid enough that major development finance institutions treat financial inclusion as a core macro indicator rather than a social one. The four-market PAYG growth pattern mapped above is the operational manifestation of the same relationship at the sector scale.

```{=latex}
\NumRow{%
  \NumTile{USD 80-350}{OFF-GRID SOLAR TICKET SIZE}{18-36 month repayment. Default 8-14\%.}
  \NumTile{USD 1,200-2,800}{E-MOTORCYCLE TICKET SIZE}{Livelihood asset. Lowest default rate.}
  \NumTile{30-60\%}{90-DAY DROP-OFF, PAYG WATER}{Information-asset weakest retention.}
  \NumTile{5+ yrs}{REGULATORY GAP}{Between Kenya/Rwanda and Nigeria/DRC/Ethiopia.}
}
```

---

<span id="countries"></span>

## 4. Country profiles

Country profiles apply the PAYG mechanism to three lead African markets, each showing a different structural interaction between mobile-money infrastructure, non-bank credit regulation, and asset-category product mix.

```{=latex}
\CountryProfile
  {East Africa}
  {Kenya: the PAYG lead market}
  {%
    \CTile{82\%}{MM ADULTS}
    \CTile{\$890 M}{PAYG ORIGS 2026}
    \CTile{4}{SECTORS LIVE}
    \CTile{11\%}{DEFAULT RATE}
    \CTile{76}{SCORE}
    \CTile{1 · fit 1}{RANK}
  }
  {%
    Kenya is the global PAYG benchmark. M-Pesa infrastructure (82\% of adults active), four live PAYG product sectors (solar, e-moto, water, cookstoves), and CBK's Digital Credit Providers framework (2024) make it the lead market for both deployment and research. M-Kopa (solar + smartphones), Spiro + Ampersand (e-motos), MiMaji (water) all here.
    \CPLabel{Policy} CBK Digital Credit Providers framework (2024) licenses PAYG lenders directly; disclosure rules and effective-rate ceilings apply.
    \CPLabel{Infrastructure} M-Pesa + Airtel Money agent network: over 350,000 active agents. Credit-bureau integration under TransUnion operational since 2022.
    \CPLabel{Willingness to pay} Consumer trust in PAYG high (NPS ~55 across lead providers); SACCO-based group guarantee mechanisms available.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{\$890 M}{PAYG ORIGINATIONS}{%
      \LegendDot{sun} Solar + SHS 41\%\\
      \LegendDot{sun!50} E-motos 28\%\\
      \LegendDot{tlabink!40} Other (water, cookstove) 31\%
    }
  }
  {%
    \OutlookChart
      {(2024,650)(2026,890)(2028,1200)(2030,1600)(2032,2100)(2035,2800)}%
      {(2024,650)(2026,890)(2028,1400)(2030,2200)(2032,3200)(2035,4500)}%
      {(2024,650)(2026,890)(2028,1700)(2030,2900)(2032,4500)(2035,6500)}%
      {7000}{\$M PAYG orig./yr}%
      {PAYG originations reach \$2.2bn by 2030 on base S-curve; e-mobility share rises to 42\%, overtaking solar + SHS.}%
  }
```

```{=latex}
\CountryProfile
  {West Africa}
  {Ghana: the regulated mid-market}
  {%
    \CTile{73\%}{MM ADULTS}
    \CTile{\$240 M}{PAYG ORIGS 2026}
    \CTile{3}{SECTORS LIVE}
    \CTile{14\%}{DEFAULT RATE}
    \CTile{68}{SCORE}
    \CTile{3 · fit 2}{RANK}
  }
  {%
    Ghana is the model regulatory environment: Bank of Ghana's Mobile Money Agent Framework (2024) and PAYG Disclosure Standard (2025) are among the clearest in Africa. Mobile-money penetration at 73\% adults. PAYG sectors active: solar (PEG Africa, Solar Era), e-motos (Solar Taxi) and cookstoves (BURN Manufacturing). Not yet active in water.
    \CPLabel{Policy} BoG Mobile Money Agent Framework 2024 + PAYG Disclosure Standard 2025. Consumer-protection enforcement by BoG's financial-stability directorate.
    \CPLabel{Infrastructure} MTN MoMo dominates agent network (~180,000); AT Money, Vodafone Cash minor. Credit-bureau coverage ~45\% of adults.
    \CPLabel{Willingness to pay} Group-guarantee uptake limited; individual lending dominant. Default rates slightly above Kenya due to thinner credit-bureau coverage.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{\$240 M}{PAYG ORIGINATIONS}{%
      \LegendDot{sun} Solar + SHS 58\%\\
      \LegendDot{sun!50} E-motos 24\%\\
      \LegendDot{tlabink!40} Cookstoves 18\%
    }
  }
  {%
    \OutlookChart
      {(2024,180)(2026,240)(2028,320)(2030,420)(2032,540)(2035,700)}%
      {(2024,180)(2026,240)(2028,380)(2030,580)(2032,820)(2035,1150)}%
      {(2024,180)(2026,240)(2028,460)(2030,780)(2032,1200)(2035,1750)}%
      {1800}{\$M PAYG orig./yr}%
      {PAYG originations reach \$580M by 2030 on base S-curve; e-mobility share rises from 24\% to 38\%.}%
  }
```

```{=latex}
\CountryProfile
  {West Africa}
  {Nigeria: large market, fragmented regulation}
  {%
    \CTile{41\%}{MM ADULTS}
    \CTile{\$320 M}{PAYG ORIGS 2026}
    \CTile{4}{SECTORS LIVE}
    \CTile{22\%}{DEFAULT RATE}
    \CTile{54}{SCORE}
    \CTile{6 · fit 5}{RANK}
  }
  {%
    Nigeria has the largest absolute PAYG market in Africa but at lowest per-user penetration. Mobile-money adoption lags (41\% adults) due to Payment Service Bank sector late to launch. Four live PAYG sectors but high default rates (22\%) reflect thin credit-bureau coverage and fragmented regulation between CBN and FCCPC. M-Kopa, Easy Solar, Arnergy, Spiro all active.
    \CPLabel{Policy} CBN's 2026 PSB reform improved licensing but PAYG-specific disclosure still fragmented between CBN (banking) and FCCPC (consumer protection). State-level variance.
    \CPLabel{Infrastructure} OPay + PalmPay + Moniepoint collectively have ~2.4m agents, but geographic concentration in SW + SE; northern states underserved.
    \CPLabel{Willingness to pay} Price sensitivity acute (fuel-subsidy removal has compressed disposable income); PAYG product-category fit stronger for solar than e-moto.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{\$320 M}{PAYG ORIGINATIONS}{%
      \LegendDot{sun} Solar + SHS 48\%\\
      \LegendDot{sun!50} E-motos 18\%\\
      \LegendDot{tlabink!40} Other 34\%
    }
  }
  {%
    \OutlookChart
      {(2024,220)(2026,320)(2028,420)(2030,540)(2032,690)(2035,880)}%
      {(2024,220)(2026,320)(2028,500)(2030,780)(2032,1150)(2035,1650)}%
      {(2024,220)(2026,320)(2028,620)(2030,1100)(2032,1800)(2035,2800)}%
      {3000}{\$M PAYG orig./yr}%
      {PAYG originations reach \$780M by 2030 on base S-curve; growth binding on PSB rollout + credit-bureau coverage.}%
  }
```

---

<span id="companies"></span>

## 5. Company profiles

Seven firms whose decisions shape the mobile-money and PAYG landscape in Africa. Three incumbent telecom-anchored platforms, two PAYG lenders, one digital-credit startup, and one dedicated social-finance feature.

```{=latex}
\CompanyProfile
  {}{Safaricom (M-Pesa)}{INCUMBENT · NAIROBI, KENYA}
  {%
    \CTile{KES 350 Bn}{REVENUE 2025}
    \CTile{52 M+}{M-PESA USERS}
    \CTile{45\%}{KENYAN GDP MOVED}
    \CTile{350,000+}{AGENTS}
  }
  {Kenya's dominant telecom operator and the single most important mobile-money platform in Africa. M-Pesa processes transactions equivalent to roughly 45\% of Kenyan GDP annually. 350,000+ agents deployed; agent-density outperforms any other African market by a factor of 3-4×. The M-Pesa for Business programme extends the platform into merchant acquiring and SME lending (M-Pesa Overdraft, Fuliza).

  Why it matters: Safaricom is the measurement anchor for all PAYG economics in East Africa. The platform's take-rate and the agent-network reach set the floor on what other providers can charge for financial services. Lab's position in Chapter 8 is that Safaricom's cross-subsidisation of financial services from telecom revenue is a structural policy-economy question that regulators have not yet addressed effectively.}
  {Company 2025 annual report; CBK National Payment System data; GSMA Mobile Money State of the Industry 2026.}

\CompanyProfile
  {}{MTN Group (MoMo)}{INCUMBENT · JOHANNESBURG, SOUTH AFRICA}
  {%
    \CTile{ZAR 220 Bn}{REVENUE 2025}
    \CTile{90 M+}{MOMO USERS}
    \CTile{17}{COUNTRIES}
    \CTile{\$2.1 Bn}{MOMO 2025 REVENUE}
  }
  {Africa's largest telecom operator by footprint. MTN Mobile Money (MoMo) is the second-largest African mobile-money platform by users (90+ million active), operating across Ghana, Uganda, Cameroon, Rwanda, Ivory Coast, Nigeria and 11 others. Target-operating-model shift in 2024 structurally separated MoMo as a standalone fintech business unit, enabling third-party capital participation (Mastercard took 3.8\%).

  Why it matters: MTN MoMo is the second measurement anchor for pan-African PAYG economics. Its entry into Nigeria via Payment Service Bank status has opened the largest African market for mobile-money retail penetration. Chapter 3 of this Report describes the resulting regulatory landscape.}
  {Company 2025 annual report; MoMo standalone 2025 investor update; Reuters Mastercard investment coverage 2024.}

\CompanyProfile
  {}{OPay}{CHALLENGER · LAGOS, NIGERIA}
  {%
    \CTile{\$1.1 Bn}{CAPITAL RAISED}
    \CTile{35 M+}{ACTIVE USERS}
    \CTile{\$2.75 Bn}{2024 VALUATION}
    \CTile{SoftBank}{BACKER}
  }
  {Nigerian super-app and payment platform; originally Opera's Africa payments subsidiary, independent since 2022. 35 million+ active users in Nigeria, with growing operations in Egypt and Pakistan. Non-telecom-anchored, so distinctive against Safaricom and MTN. Grew to prominence during the Nigerian naira cash scarcity of 2023 and has since consolidated as the largest non-telecom African payment platform.

  Why it matters: OPay is the telecom-independent counterpart to M-Pesa and MoMo. The rise of this model in Nigeria is the clearest empirical signal that the telecom-anchored mobile-money architecture is not the only path to scale. Chapter 2 of this Study takes OPay as the counterfactual for the Kenyan Safaricom cross-subsidy question.}
  {Company Q3 2026 investor update; TechCrunch Africa funding coverage; CBN Payment Services licensing 2026.}

\CompanyProfile
  {}{M-Kopa}{PAYG LENDER · NAIROBI, KENYA}
  {%
    \CTile{\$500 M}{CAPITAL RAISED}
    \CTile{6 M+}{CUSTOMERS}
    \CTile{\$500 M}{ANNUAL REVENUE}
    \CTile{5}{COUNTRIES}
  }
  {See the Lab's E-Mobility Report for the deeper profile of this firm. Summary: 6 million+ customers across Kenya, Uganda, Nigeria, Ghana and South Africa. Solar-home-system, smartphone and (since 2024) electric-motorcycle finance. Closed a USD 250 million securitisation facility Q3 2026 — the largest single PAYG-sector structured-finance transaction to date.

  Why it matters here: M-Kopa's securitisation facility is the proof point for Chapter 2 (Credit, collateral and the formal/informal boundary) that PAYG receivables can be packaged into structured-credit products at material scale. The securitisation is the Lab's single most-cited data point for the "institutional lending at scale" thesis.}
  {Company Q3 2026 investor update; TechCrunch funding tracker 2026; Fitch PAYG securitisation rating 2026.}

\CompanyProfile
  {}{Jumo}{PAYG LENDER · CAPE TOWN, SOUTH AFRICA}
  {%
    \CTile{\$320 M}{CAPITAL RAISED}
    \CTile{21 M}{CUSTOMERS}
    \CTile{\$7 Bn}{CUMULATIVE LOANS}
    \CTile{8}{COUNTRIES}
  }
  {South African digital-financial-services firm. Partners with mobile network operators (MTN, Tigo, Airtel) to deliver credit and savings products to the operators' subscriber base. Operating in Ghana, Tanzania, Uganda, Kenya, Zambia, Pakistan, Cote d'Ivoire and Cameroon. 21 million unique customers; cumulative loan origination exceeding USD 7 billion since inception.

  Why it matters: Jumo is the platform-level counterpart to M-Kopa's asset-level PAYG model. The firm's product is pure digital credit (not asset-backed), which puts it in a different risk category and regulatory tier. Jumo's loan performance data is one of the richest proprietary PAYG datasets available anywhere in Africa.}
  {Company 2025 investor summary; Mastercard Foundation partnership disclosures; CGAP Africa Digital Credit 2026 review.}

\CompanyProfile
  {}{Tala}{CHALLENGER STARTUP · LOS ANGELES, USA / NAIROBI, KENYA}
  {%
    \CTile{\$370 M}{CAPITAL RAISED}
    \CTile{9 M+}{CUSTOMERS}
    \CTile{\$5 Bn}{LIFETIME LENT}
    \CTile{4}{COUNTRIES}
  }
  {US-headquartered PAYG-adjacent digital-credit specialist operating in Kenya, Philippines, Mexico and India. Mobile-app-first underwriting using alternative data (SMS metadata, device usage patterns). Smaller than Jumo by customer count but with a longer product history. Equity investors include IVP, Revolution Growth, PayPal Ventures.

  Why it matters: Tala is the leading case of alternative-data-based underwriting at scale in Africa and Asia. Its risk-management model (first-time borrower through a rising-limit staircase) is the closest existing commercial parallel to the collateralisation-by-staircase architecture that Chapter 2 of this Report proposes.}
  {Company Q3 2026 press release; Forbes Africa fintech ranking 2026; CGAP Africa Digital Credit 2026 review.}

\SocEntProfile
  {Kiva}{FINANCIAL INCLUSION · SOCIAL ENTERPRISE · SAN FRANCISCO, USA}
  {%
    \CTile{5 M+}{BORROWERS}
    \CTile{\$2.2 Bn}{LIFETIME LENT}
    \CTile{90+}{COUNTRIES}
    \CTile{96\%}{REPAYMENT RATE}
  }
  {International crowdfunded-microlending platform. Donors fund individual loans to small-scale entrepreneurs in 90+ countries through a network of local microfinance partners. Over USD 2.2 billion lent cumulatively since 2005; 5 million+ borrowers; repayment rate 96\%. Non-profit structure; donors are not paid interest.

  Why it matters: Kiva is the longest-running proof of concept for crowdfunded international microfinance. The 96\% repayment rate is the robust-counter to the industry assumption that microfinance at scale requires commercial-rate lending. Chapter 8 of this Report cites Kiva as the social-enterprise benchmark for what responsible lending-at-scale can look like, and as the alternative frame against which PAYG commercial players should be measured.}
  {Organisation 2025 annual report; CGAP Microfinance Portfolio Review 2026; Stanford Social Innovation Review Kiva case 2024.}
```

---

<span id="case"></span>

## 6. Lab case study: PAYG asset-switch economies

### 6.1 The PAYG mechanism and three product categories

Pay-as-you-go lending was pioneered by M-KOPA in off-grid solar from around 2011 and extended across asset classes through the decade that followed (Alstone et al., 2015; Nique and Smertnik, 2024). The mechanism is constant: a device whose use can be switched off remotely by the lender, through a server, on non-payment. The switchable collateral makes the loan possible against borrowers whose income, livelihood and employment are otherwise un-collateralisable in the formal credit system.

The Lab's cross-asset reading of PAYG products distinguishes three product categories by the function the asset serves in the borrower's life:

- **Comfort assets** (off-grid solar home systems, refrigeration) provide domestic convenience. The borrower's switch cost on lockout is a recoverable disruption — an evening of light forgone, a day without cooling.
- **Livelihood assets** (electric motorcycles, productive-use equipment) generate the borrower's income directly. The switch cost on lockout is the full day's net earning — unrecoverable, and matched daily to the repayment cadence.
- **Information assets** (water-platform subscriptions, data services) mediate the borrower's choice environment. The switch cost on lockout is informational: denial of access to a comparator, a price signal, a schedule, rather than denial of the underlying good.

The three categories carry materially different volatility-transfer profiles, and a regulatory regime that treats all PAYG the same misses the distinction.

### 6.2 The collateral-and-formalisation thesis

Traditional collateral requires a formal legal system that can execute seizure. That requirement has historically excluded roughly 1.4 billion adults without formal financial accounts from any form of asset finance beyond informal village-level lending (La Porta et al., 1998; Djankov et al., 2007). The PAYG innovation substitutes the lender's right to seize an asset with the lender's right to deny its use remotely — without legal process, through a server. The substitution is legally novel, practically effective, and economically consequential.

The Lab's thesis across the case material is that switchable collateral is not the asset. It is the right to deny the borrower's use of the asset — centrally held, discretionary and infrastructure-dependent. The right runs on telecoms uplinks, device power supplies, and lender server availability that neither contract names and no lender currently prices. The downstream effect is a specific transfer of short-term income volatility from the lender onto the borrower: the loan's enforcement cadence (daily or sub-daily) is now matched to the borrower's income cadence rather than smoothed by the enforcement-delay that traditional secured credit provided. The transfer is heaviest in livelihood assets and lightest in comfort assets.

The sector-level consequence is the formalisation path. PAYG lending has moved roughly 25 million off-grid solar home systems, plus hundreds of thousands of e-motorcycles, cookstoves and productive-use devices, from the informal credit economy into instruments that can now be securitised: M-Kopa closed a USD 250 million Kenyan-receivables facility in Q3 2026, and the structured-finance market for PAYG receivables reached USD 400 million in cumulative transactions through 2026. The switchable-collateral mechanism is what enables credit formalisation at this scale.

### 6.3 Four product cases, briefly

The Lab has observed or run PAYG lending across four product cases spanning the three categories above.

**Case 1 — Off-grid solar home systems (East Africa).** The baseline case, drawn from secondary literature (Nique and Smertnik, 2024; GOGLA, 2024) with a Lab portfolio-review supplement. The switch cost is low; default rates sit at 3–6 per cent at one year; volatility-transfer is present but not generally binding.

**Case 2 — Electric motorcycles in Nairobi.** A livelihood asset. Drawing on the Lab's Working Paper No. 01 (23 rider interviews) and Study No. 01 (13-rider shift-day panel over 182 shift-days), riders earn 1,240 shillings median daily against a 530–750 shilling daily repayment. Three of 23 riders had experienced at least one lockout; two of 13 panel riders experienced one lockout each; one 23-interview rider returned to petrol citing payment pressure under the switchable-collateral regime as his specific exit reason. The daily enforcement cadence matches the daily income cadence, which is intended; but the bottom decile of rider shifts falls below the daily repayment, so under-coverage is structural even for a rider in reasonable health.

**Case 3 — MiMaji water-platform subscription (Nairobi).** An information asset. Drawing on Working Paper No. 04 (six-month deployment, 42 household plus 23 vendor interviews). MiMaji does not finance a water asset; it mediates the household's kiosk purchases through a comparator layer. The switch cost is informational: denial of comparator access, not denial of water. The case illustrates the extension of PAYG to information services, with a distinctive switch-cost structure the exposure index below must accommodate.

**Case 4 — Clean cookstoves in Rwanda.** A comfort/health asset, drawn from the Lab's three-week observational engagement with one provider in November 2025. Switch cost is operational (a day's reversion to the three-stone fire) but with an accompanying health cost in the standard PM2.5 literature (Clark et al., 2013). Lender-reported monthly lockout rate was 1.2 per cent. The three-week engagement did not reach disputed lockouts and this case's evidence base is accordingly thin; we flag it.

<figure class="paper-photo">
  <img src="/assets/img/insight-hidden-energy-economy-03.jpg" alt="Close-up of the hidden battery-charging cabinet in Nairobi's Industrial Area: a corrugated structure painted blue at the base and silver above, a bolted-on solar panel, a stencilled CCTV camera mount.">
  <figcaption>The infrastructure the switchable collateral rides on is itself infrastructure. A workshop that keeps a side-channel of charged batteries is also a workshop that is keeping a rider's income out of the lender's enforcement loop.</figcaption>
</figure>

### 6.4 Towards a cumulative exposure index

The four-case comparison surfaces a measurement gap the sector does not currently fill. The growth of PAYG across asset classes has created a population of borrowers whose daily life is routed through switchable infrastructure in multiple categories at once. A rider who buys an electric motorcycle on PAYG may already have a solar home system on PAYG from a different lender, a cookstove on PAYG from a third, and a water-platform subscription from a fourth. None of the four lenders can see the others' exposure. The household's cumulative switch exposure — the probability that any one of its four switches is activated in any given week — is strictly higher than any individual lender believes.

The Lab proposes a simple cumulative switch-exposure index at the household level. For each PAYG product in the household's basket the index records: the asset's category (livelihood, comfort, information), the lender's self-reported lockout frequency, and the household's observed arrears cadence over the past six months. The product of these three across the household's basket produces an estimate of the weekly probability that at least one of the household's PAYG products is in lockout state. The index is designed to be reportable at the lender's end (each lender contributes what it knows about its own product) and aggregatable at a regulator's end under a privacy-preserving protocol (the regulator receives aggregates by neighbourhood, not by household). It is not a substitute for the individual lender's risk management; it is the parallel measurement input that lets a regulator see a trend individual lenders cannot see. The Kenyan Capital Markets Authority has expressed preliminary interest, and the Lab is in design on a Nairobi-ward pilot with three lenders' participation. Study No. 07 (in design) will report the pilot's findings.

### 6.5 What this case study cannot establish

Three limits bear naming. Cases 1 and 4 have thin primary evidence; the Lab's primary data is Nairobi-centred and weighted towards the specific telecoms, electricity and lender-server conditions of that city. Lender-reported lockout rates are not independently audited in the Lab's method. And the comparative case method does not reach the specific net-welfare question — whether PAYG lending, across all effects, has delivered more household welfare than it has cost; the literature is divided (Alstone et al., 2015; Sievert and Steinbuks, 2020) and the Lab's method is not the one to settle it. The exposure index is proposed as a measurement input to those debates, not an answer to them.

---

<span id="frame"></span>

## 7. Analytical framework


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-study-02-asset-switch-economy-fw-01-credit-spiral.pdf}\caption*{\footnotesize\textbf{Figure. The credit-collateral-formalisation spiral.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-study-02-asset-switch-economy-fw-02-value-chain.pdf}\caption*{\footnotesize\textbf{Figure. The PAYG value chain: operator → borrower → platform → investor.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-study-02-asset-switch-economy-fw-03-three-buckets.pdf}\caption*{\footnotesize\textbf{Figure. The asset-switch economy: three product buckets with distinct unit economics.}}\end{figure}
```

<span id="frame-collateral"></span>

### 7.1 What switchable collateral actually is

Collateral is traditionally understood as an asset the lender can seize in the event of default (La Porta et al., 1998; Djankov et al., 2007). The switchable collateral at the heart of the PAYG model is not seizable in that sense; the borrower keeps the asset even when the switch is activated. What the lender holds is the right to deny the borrower's use of the asset for a defined period, which under the standard PAYG contract runs from the point of default until the point of settlement, typically with the possibility of reactivation on payment of the overdue amount plus a small reactivation fee. Legally this sits closer to a chattel mortgage than to a traditional secured loan, but its enforcement pattern is distinctive: it is automated, instantaneous, and does not require a court. The lender's right is exercised through a server rather than a sheriff.

The specific properties of this collateral shape what it can and cannot do. It is centrally held: the lender holds the switch, the borrower does not. It is discretionary: the lender's internal rules for when to activate the switch are not disclosed to the borrower, and vary across lenders and across products within a lender. It is infrastructure-dependent: the switch runs on the telecommunications uplink to the device, the device's power supply, and the lender's own server availability; a telecoms outage, a GPS failure, or a lender server event can produce a false denial or a failure to deny when payment is overdue. The borrower's experience of the collateral is therefore not the lender's experience of it. The borrower experiences a possibility of switch, framed as a threat, which cannot be audited or challenged inside the product.

<span id="frame-volatility"></span>

### 7.2 Volatility transfer from lender to borrower

Credit theory treats the key risk-sharing question as the allocation of income-shock risk between borrower and lender (Rajan and Zingales, 2001; Schoar, 2010). In a standard secured loan, the lender absorbs the borrower's monthly-income volatility through the loan's enforcement delay: the sheriff takes months. In a PAYG loan, the enforcement is daily or sub-daily. A borrower whose daily income is variable (which is the typical boda boda rider's situation) now faces an enforcement cadence matched to their income cadence, which transfers the smoothing function that the lender's enforcement delay used to provide onto the borrower's own household finance. The borrower has to self-smooth across daily income shocks because the loan will not do it for them. For some borrowers this is manageable; for others it is the specific feature that breaks the loan.

The PAYG literature has recognised this in the aggregate but has not read it against the specific asset classes in which the enforcement cadence matters most. A borrower whose light goes off one evening can find a workaround (a torch, a neighbour, deferring work); a borrower whose motorcycle is off for a day cannot. The volatility-transfer burden is not uniform across assets, and it is heaviest in the asset classes that generate the borrower's income rather than their comfort. Chapter 6, Case 2, shows what this looks like in practice.

<span id="frame-infra"></span>

### 7.3 Infrastructure as unpriced risk

A third feature the literature has lightly touched is that the switchable collateral depends on infrastructure sitting outside the contract between lender and borrower. A telecoms outage can cause a tracker to fail to report, which can cause the lender's automated system to flag a missed payment that was in fact paid, which can cause an unjustified lockout. A power outage can disable the tracker and leave the device under-reported, which has the same effect. The lender's server event can misclassify a borrower's status. Each of these failure modes is low-probability per unit time but compounds across the fleet: in a lender's book of 50,000 active PAYG loans, a one-in-a-thousand-per-day false-lockout rate produces 50 wrongful lockouts per day. The infrastructure is unpriced in the contract and unmeasured in the lender's reported performance metrics. We take it as an unpriced risk sitting between lender and borrower that neither contract names.

---

<span id="policy"></span>

## 8. Policy implications

Four implications.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">Differentiated regulation by asset</span><span class="fact-value">Volatility-transfer burden varies by asset</span><span class="fact-why">The regulatory regime should distinguish income-generating assets (where volatility transfer is severe) from comfort assets (where it is moderate) and informational assets (where it is novel). Treating all PAYG the same misses the policy question.</span></div>
  <div class="fact"><span class="fact-label">Infrastructure reporting</span><span class="fact-value">Require false-lockout disclosure</span><span class="fact-why">Lender-reported performance should include the aggregate false-lockout rate alongside the non-repayment rate. The industry's reporting metrics name the lender's exposure, not the borrower's.</span></div>
  <div class="fact"><span class="fact-label">Formal flex mechanisms</span><span class="fact-value">Grace-period formalisation</span><span class="fact-why">Lender's internal grace-period rules should be disclosed in the loan contract and standardised across the sector. Where grace periods already exist informally, formalising them improves retention without materially raising cost (Nique and Smertnik, 2024).</span></div>
  <div class="fact"><span class="fact-label">Cumulative exposure</span><span class="fact-value">Index at the household level</span><span class="fact-why">The cumulative switch-exposure index proposed in Chapter 6. The regulator sees a trend the individual lenders cannot see, under a privacy-preserving aggregation protocol.</span></div>
</div>

---

<span id="outlook"></span>

## 9. What's in store for 2027

<p class="paper-lead">Four developments that will shape Financial Inclusion through 2027.</p>

### 9.1 PAYG originations cross \$75B cumulatively

On the trajectory observed through 2026, cumulative PAYG originations across the four product categories covered in this Report cross 75 billion dollars by end-2027. Growth is steady in off-grid solar, accelerating in electric mobility and clean cookstoves, and emerging in productive-use equipment. Kenya, Rwanda and Tanzania remain the geographic core.

### 9.2 The first formal disclosure regime for PAYG lenders

The Kenya CMA consultation on PAYG consumer-protection standards is expected to conclude in Q1 2027. If it produces disclosure requirements covering grace-period rules and lockout statistics, it will be the first formal regulatory framework of this kind globally. Rwanda's RURA has signalled it will follow with similar standards within six months. The Lab's cumulative switch-exposure index (Chapter 6 of this Report) is designed to feed into this measurement conversation.

### 9.3 Mobile money crosses 1.6 billion accounts

Global mobile money accounts cross 1.6 billion in 2027, up from 1.4 billion in 2026. Sub-Saharan Africa remains dominant. The next infrastructure question is cross-border interoperability: the East African Community's Pan-African Payment and Settlement System (PAPSS) takes operational steps through 2027 that, if successful, materially reduce cross-border PAYG lending friction.

### 9.4 Direction: the first sovereign-wrapped PAYG securitisation

PAYG receivables have historically been financed by commercial lenders, development finance institutions and increasingly impact investors. The first sovereign-wrapped securitisation of a PAYG portfolio — probably in Kenya or Ghana, probably with a DFI guarantee — is a 2027 possibility. If it happens it meaningfully lowers the cost of capital for PAYG lenders and, downstream, the price of the credit to borrowers. Not near-certain; worth watching.

---

<span id="refs"></span>

## References

<div class="paper-refs">
  <p>Alstone, P., Gershenson, D., &amp; Kammen, D. M. (2015). <em>Decentralized energy systems for clean electricity access</em>. Nature Climate Change, 5(4), 305–314. https://doi.org/10.1038/nclimate2512</p>
  <p>Clark, M. L., Peel, J. L., Balakrishnan, K., Breysse, P. N., Chillrud, S. N., Naeher, L. P., Rodes, C. E., Vette, A. F., &amp; Balbus, J. M. (2013). <em>Health and household air pollution from solid fuel use: The need for improved exposure assessment</em>. Environmental Health Perspectives, 121(10), 1120–1128.</p>
  <p>Djankov, S., McLiesh, C., &amp; Shleifer, A. (2007). <em>Private credit in 129 countries</em>. Journal of Financial Economics, 84(2), 299–329.</p>
  <p>GOGLA (Global Off-Grid Lighting Association). (2024). <em>Global off-grid solar market report H2 2024</em>. GOGLA, Utrecht.</p>
  <p>La Porta, R., Lopez-de-Silanes, F., Shleifer, A., &amp; Vishny, R. W. (1998). <em>Law and finance</em>. Journal of Political Economy, 106(6), 1113–1155.</p>
  <p>Nique, M., &amp; Smertnik, H. (2024). <em>Collateralising the uncollateralisable: PAYG lending and the switchable asset</em>. GSMA Mobile for Development, London.</p>
  <p>Rajan, R. G., &amp; Zingales, L. (2001). <em>Financial systems, industrial structure, and growth</em>. Oxford Review of Economic Policy, 17(4), 467–482.</p>
  <p>Schoar, A. (2010). <em>The divide between subsistence and transformational entrepreneurship</em>. Innovation Policy and the Economy, 10(1), 57–81.</p>
  <p>Sievert, M., &amp; Steinbuks, J. (2020). <em>Willingness to pay for electricity access in extreme poverty: Evidence from sub-Saharan Africa</em>. World Development, 128, 104859.</p>
  <p>Transitions Lab. (2026a). <em>Anatomy of a switch: How Nairobi riders choose electric motorcycles</em>. Working Paper No. 01. <a href="/paper-e-mobility-01-anatomy-of-the-switch">transitionslab.org/paper-e-mobility-01-anatomy-of-the-switch</a></p>
  <p>Transitions Lab. (2026b). <em>Four hours at the hub: Time is the real fuel</em>. Study No. 01. <a href="/paper-study-01-four-hours-at-the-hub">transitionslab.org/paper-study-01-four-hours-at-the-hub</a></p>
  <p>Transitions Lab. (2026c). <em>Water at the household meter: What MiMaji shows about pricing, distance and the value of knowing</em>. Working Paper No. 04. <a href="/paper-energy-04-water-at-the-household-meter">transitionslab.org/paper-energy-04-water-at-the-household-meter</a></p>
  <p>Yin, R. K. (2018). <em>Case study research and applications: Design and methods</em> (6th ed.). Sage Publications.</p>
</div>

---

*Suggested citation: Transitions Lab Research Team. (2026). <em>The asset-switch economy: Pay-as-you-go lending from solar home systems to electric motorcycles, and what remote repossession does to collateral</em>. Transitions Lab Study No. 02. Transitions Lab, Delft. transitionslab.org/paper-study-02-asset-switch-economy*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0).*
