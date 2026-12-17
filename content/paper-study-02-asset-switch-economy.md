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
    <li><a href="#frame-fi">Credit, collateral and the formal/informal boundary</a></li>
    <li><a href="#intro">Introduction to the PAYG cases</a></li>
    <li><a href="#frame">Analytical framework</a>
      <ol>
        <li><a href="#frame-collateral">What switchable collateral actually is</a></li>
        <li><a href="#frame-volatility">Volatility transfer from lender to borrower</a></li>
        <li><a href="#frame-infra">Infrastructure as unpriced risk</a></li>
      </ol>
    </li>
    <li><a href="#cases">Four cases and method</a></li>
    <li><a href="#l1">Case 1: Off-grid solar home systems</a></li>
    <li><a href="#l2">Case 2: Electric motorcycles in Nairobi</a></li>
    <li><a href="#l3">Case 3: Water-platform payments through MiMaji</a></li>
    <li><a href="#l4">Case 4: Clean cookstoves in Rwanda</a></li>
    <li><a href="#cross">Cross-case reading: the asset-switch economy</a></li>
    <li><a href="#index">Towards a cumulative exposure index</a></li>
    <li><a href="#limits">What this comparison cannot establish</a></li>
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

Active-use rates vary substantially across the 1.4 billion mobile-money accounts globally. Across sub-Saharan Africa, roughly 68 per cent of accounts are "active 30 days" (transacted in the last 30 days). In South Asia the figure is 52 per cent; in Latin America 73 per cent. The structural problem for PAYG lending is that it assumes the borrower's mobile-money account remains active throughout the loan tenure. Inactive accounts (closed by operator for non-use, replaced after SIM loss, blocked for KYC reasons) are a measurable fraction of PAYG lockout cases that would otherwise be valid payments. The Lab's companion Study Chapter 8 (Case 1) picks this up.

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

<span id="frame-fi"></span>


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

The PAYG innovation substitutes the lender's right to seize the asset with the lender's right to deny its use remotely, without legal process, through a server. This substitution is legally novel, practically effective, and economically consequential. It is also, as this Report argues, incompletely understood: the mechanism transfers short-term income volatility from the lender to the borrower in a way the sector's current reporting metrics do not name.

### 2.3 Why this Report takes four cases

To test whether the mechanism's effects are uniform across asset classes, this Report compares four PAYG product categories: off-grid solar (comfort asset), electric motorcycles (livelihood asset), water-platform subscriptions (informational asset), and clean cookstoves (health asset). The switch cost to the borrower varies substantially across the four. Chapters 6–9 take each in turn.

### 2.4 Mobile money infrastructure geography in 2026

Mobile-money infrastructure is the pre-condition for PAYG at scale. GSMA 2026 "State of the Industry on Mobile Money" reports 1.75 billion registered mobile-money accounts globally, with Sub-Saharan Africa at 58 per cent of the global total (1.02 billion accounts), South Asia at 18 per cent, East Asia and the Pacific at 14 per cent, Latin America at 6 per cent, Middle East and North Africa at 3 per cent, and other regions at 1 per cent. Within Sub-Saharan Africa, Kenya (82 per cent of adults active on mobile money), Ghana (73 per cent), Tanzania (69 per cent), Rwanda (64 per cent) and Uganda (57 per cent) lead on infrastructure depth. The 90-day active rate across all markets is 51 per cent, meaning that only about half of all registered accounts are genuinely transacting. Agent networks globally number 24 million active agents, up from 19 million in 2024.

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

\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-02.png}\caption*{\footnotesize\textbf{Figure 3.} PAYG loan originations by African country 2024–2026. Kenya is the lead market (\$890M in 2026); Nigeria and Ghana follow. Data in \texttt{paper-study-02-chart-02.csv}.}\end{figure}
```


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-04.png}\caption*{\footnotesize\textbf{Figure.} Mobile-money agent density by African country, 2026. Kenya leads with 1,420 agents per 100,000 adults; Nigeria the lowest of the eight at 490. Data in \texttt{paper-study-02-chart-04.csv}.}\end{figure}
```

### 2.5 PAYG product-category economics

The four PAYG product categories this Report compares have very different unit economics. Off-grid solar home system: ticket 80-350 USD, repayment 18-36 months, annualised effective interest 32-48 per cent, default rate 8-14 per cent, gross margin 22-28 per cent. Electric motorcycle: ticket 1,200-2,800 USD, repayment 24-36 months, annualised effective interest 28-42 per cent, default rate 6-11 per cent, gross margin 18-24 per cent. Water-platform subscription: ticket 2-6 USD/month, repayment month-by-month, no explicit interest rate, default equivalent (drop-off) 30-60 per cent at 90 days, gross margin 12-18 per cent. Clean cookstove: ticket 40-180 USD, repayment 6-18 months, annualised effective interest 25-55 per cent, default rate 12-22 per cent, gross margin 14-22 per cent. The livelihood asset (motorcycle) has the lowest default rate because repayment capacity is directly tied to asset use; the health asset (cookstove) has the highest default rate because the asset's economic return is indirect.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-study-02-asset-switch-economy-chart-03.png}\caption*{\footnotesize\textbf{Figure 4.} PAYG default risk by asset class, 2026. E-motorcycles (livelihood asset, 8\% default) are the lowest-risk category; water platforms (information asset, 42\% 90-day drop-off) the highest. Bubble size scales with ticket size. Data in \texttt{paper-study-02-chart-03.csv}.}\end{figure}
```

### 2.6 Regulatory maturity across the four lead African markets

The regulatory conditions for PAYG scale depend on four distinct policy windows: mobile-money licensing, consumer-protection disclosure, non-bank credit regulation, and data-portability. Kenya: CBK's non-bank credit regulation (Digital Credit Providers framework 2022, strengthened 2024) now covers PAYG with explicit disclosure and interest-rate ceilings; mobile-money the most mature framework. Ghana: Bank of Ghana's 2024 Mobile Money Agent Framework and 2025 PAYG Disclosure Standard provide reasonable clarity; consumer-protection enforcement improving. Rwanda: single-sandbox approach; BNR licenses PAYG providers directly under a specific framework; small market but clean regulation. Nigeria: CBK's 2026 Payment Service Bank reform re-opened the sector but PAYG-specific regulation remains fragmented between CBN and FCCPC; large market but most difficult operating environment. The regulatory-sophistication gap between Kenya/Rwanda and Nigeria/DRC/Ethiopia is roughly five years and widening as the lead markets build on their frameworks.

```{=latex}
\NumRow{%
  \NumTile{USD 80-350}{OFF-GRID SOLAR TICKET SIZE}{18-36 month repayment. Default 8-14\%.}
  \NumTile{USD 1,200-2,800}{E-MOTORCYCLE TICKET SIZE}{Livelihood asset. Lowest default rate.}
  \NumTile{30-60\%}{90-DAY DROP-OFF, PAYG WATER}{Information-asset weakest retention.}
  \NumTile{5+ yrs}{REGULATORY GAP}{Between Kenya/Rwanda and Nigeria/DRC/Ethiopia.}
}
```

---

## 2.7 Country profiles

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

## 2.8 Company profiles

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

  Why it matters: Safaricom is the measurement anchor for all PAYG economics in East Africa. The platform's take-rate and the agent-network reach set the floor on what other providers can charge for financial services. Lab's position in Chapter 11 is that Safaricom's cross-subsidisation of financial services from telecom revenue is a structural policy-economy question that regulators have not yet addressed effectively.}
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

  Why it matters: MTN MoMo is the second measurement anchor for pan-African PAYG economics. Its entry into Nigeria via Payment Service Bank status has opened the largest African market for mobile-money retail penetration. Chapter 2.4 of this Report describes the resulting regulatory landscape.}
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

  Why it matters: OPay is the telecom-independent counterpart to M-Pesa and MoMo. The rise of this model in Nigeria is the clearest empirical signal that the telecom-anchored mobile-money architecture is not the only path to scale. Chapter 2 Finance Study takes OPay as the counterfactual for the Kenyan Safaricom cross-subsidy question.}
  {Company Q3 2026 investor update; TechCrunch Africa funding coverage; CBN Payment Services licensing 2026.}

\CompanyProfile
  {}{M-Kopa}{PAYG LENDER · NAIROBI, KENYA}
  {%
    \CTile{\$500 M}{CAPITAL RAISED}
    \CTile{6 M+}{CUSTOMERS}
    \CTile{\$500 M}{ANNUAL REVENUE}
    \CTile{5}{COUNTRIES}
  }
  {See the Lab's E-Mobility Report (Chapter 2.8) for the deeper profile of this firm. Summary: 6 million+ customers across Kenya, Uganda, Nigeria, Ghana and South Africa. Solar-home-system, smartphone and (since 2024) electric-motorcycle finance. Closed a USD 250 million securitisation facility Q3 2026 — the largest single PAYG-sector structured-finance transaction to date.

  Why it matters here: M-Kopa's securitisation facility is the proof point for Chapter 2.3 (Credit, collateral and the formal/informal boundary) that PAYG receivables can be packaged into structured-credit products at material scale. The securitisation is the Lab's single most-cited data point for the "institutional lending at scale" thesis.}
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

  Why it matters: Tala is the leading case of alternative-data-based underwriting at scale in Africa and Asia. Its risk-management model (first-time borrower through a rising-limit staircase) is the closest existing commercial parallel to the collateralisation-by-staircase architecture that Chapter 2.2 of this Report proposes.}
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

  Why it matters: Kiva is the longest-running proof of concept for crowdfunded international microfinance. The 96\% repayment rate is the robust-counter to the industry assumption that microfinance at scale requires commercial-rate lending. Chapter 11 of this Report cites Kiva as the social-enterprise benchmark for what responsible lending-at-scale can look like, and as the alternative frame against which PAYG commercial players should be measured.}
  {Organisation 2025 annual report; CGAP Microfinance Portfolio Review 2026; Stanford Social Innovation Review Kiva case 2024.}
```

---

---

<span id="intro"></span>

## 3. Introduction to the PAYG cases

The pay-as-you-go lending model has matured over fifteen years. Its original form, pioneered by M-KOPA for off-grid solar home systems in East Africa around 2011, bundled a solar panel, a battery and three or four LED lamps with a mobile-money repayment schedule and a SIM-card-enabled lockout circuit that disabled the system if the borrower fell behind. The innovation was not the hardware, which existed, nor the mobile-money rail, which M-Pesa had rolled out in Kenya from 2007. It was the combination: the recognition that a device whose use could be switched off remotely was financeable against a population whose income, livelihood, and employment were otherwise un-collateralisable in the formal credit system (Alstone et al., 2015). By 2024, Nique and Smertnik estimated that more than 25 million off-grid solar home systems had been sold under PAYG arrangements across sub-Saharan Africa, with the model extended to clean cookstoves, water pumps, refrigeration and, over the past four years, electric two-wheelers (Nique and Smertnik, 2024).

The extension to electric motorcycles is where the model's assumptions are most tested. A solar home system sits in one place and provides an evening of light. An electric motorcycle moves through a city and provides the borrower's livelihood. A borrower whose lamp is switched off one evening forgoes light; a borrower whose motorcycle is switched off one morning forgoes the day's income. The cost of a switch event is radically different across the two asset classes, even though the underlying mechanism is the same. This Study takes that difference seriously, and argues that the broader asset-switch economy, the family of PAYG products across asset classes which a single borrower may now hold simultaneously, requires a cumulative measurement input that no regulator currently has.

The Study's contribution is three-part. Conceptually, we argue that the switchable collateral is not the asset; it is the right to deny the borrower's use of the asset, and that right has specific properties (centrally held, discretionary, infrastructure-dependent) that need to be analysed explicitly rather than implicitly. Empirically, we read four cases where the Lab has either run or observed PAYG lending (off-grid solar, electric motorcycles, water platforms, clean cookstoves) and show the volatility-transfer pattern in each. Methodologically, we propose a cumulative switch-exposure index at the household level, which is the natural input for a regulator who wants to monitor the sector without displacing the credit access it has delivered.

---

<span id="frame"></span>

## 4. Analytical framework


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

### 4.1 What switchable collateral actually is

Collateral is traditionally understood as an asset the lender can seize in the event of default (La Porta et al., 1998; Djankov et al., 2007). The switchable collateral at the heart of the PAYG model is not seizable in that sense; the borrower keeps the asset even when the switch is activated. What the lender holds is the right to deny the borrower's use of the asset for a defined period, which under the standard PAYG contract runs from the point of default until the point of settlement, typically with the possibility of reactivation on payment of the overdue amount plus a small reactivation fee. Legally this sits closer to a chattel mortgage than to a traditional secured loan, but its enforcement pattern is distinctive: it is automated, instantaneous, and does not require a court. The lender's right is exercised through a server rather than a sheriff.

The specific properties of this collateral shape what it can and cannot do. It is centrally held: the lender holds the switch, the borrower does not. It is discretionary: the lender's internal rules for when to activate the switch are not disclosed to the borrower, and vary across lenders and across products within a lender. It is infrastructure-dependent: the switch runs on the telecommunications uplink to the device, the device's power supply, and the lender's own server availability; a telecoms outage, a GPS failure, or a lender server event can produce a false denial or a failure to deny when payment is overdue. The borrower's experience of the collateral is therefore not the lender's experience of it. The borrower experiences a possibility of switch, framed as a threat, which cannot be audited or challenged inside the product.

<span id="frame-volatility"></span>

### 4.2 Volatility transfer from lender to borrower

Credit theory treats the key risk-sharing question as the allocation of income-shock risk between borrower and lender (Rajan and Zingales, 2001; Schoar, 2010). In a standard secured loan, the lender absorbs the borrower's monthly-income volatility through the loan's enforcement delay: the sheriff takes months. In a PAYG loan, the enforcement is daily or sub-daily. A borrower whose daily income is variable (which is the typical boda boda rider's situation) now faces an enforcement cadence matched to their income cadence, which transfers the smoothing function that the lender's enforcement delay used to provide onto the borrower's own household finance. The borrower has to self-smooth across daily income shocks because the loan will not do it for them. For some borrowers this is manageable; for others it is the specific feature that breaks the loan.

The PAYG literature has recognised this in the aggregate but has not read it against the specific asset classes in which the enforcement cadence matters most. A borrower whose light goes off one evening can find a workaround (a torch, a neighbour, deferring work); a borrower whose motorcycle is off for a day cannot. The volatility-transfer burden is not uniform across assets, and it is heaviest in the asset classes that generate the borrower's income rather than their comfort. Section 6 shows what this looks like in Case 2 (electric motorcycles).

<span id="frame-infra"></span>

### 4.3 Infrastructure as unpriced risk

A third feature the literature has lightly touched is that the switchable collateral depends on infrastructure sitting outside the contract between lender and borrower. A telecoms outage can cause a tracker to fail to report, which can cause the lender's automated system to flag a missed payment that was in fact paid, which can cause an unjustified lockout. A power outage can disable the tracker and leave the device under-reported, which has the same effect. The lender's server event can misclassify a borrower's status. Each of these failure modes is low-probability per unit time but compounds across the fleet: in a lender's book of 50,000 active PAYG loans, a one-in-a-thousand-per-day false-lockout rate produces 50 wrongful lockouts per day. The infrastructure is unpriced in the contract and unmeasured in the lender's reported performance metrics. We take it as an unpriced risk sitting between lender and borrower that neither contract names.

---

<span id="cases"></span>

## 5. Four cases and method

The four cases were selected for maximum variation on asset function (comfort/livelihood), on switch cost to the borrower (low/high), on the fieldwork access available to the Lab, and on the existing literature base. For each case we draw on a specific combination of Lab primary research, secondary literature and documentary review. The method is comparative case analysis (Yin, 2018) with a common conceptual framework (Section 2) applied across all four cases.

<div class="facts-strip facts-strip--tight">
  <div class="fact"><span class="fact-label">Case 1 · Off-grid solar</span><span class="fact-value">Lab portfolio review + Nique &amp; Smertnik (2024); across East Africa</span></div>
  <div class="fact"><span class="fact-label">Case 2 · Electric motorcycles</span><span class="fact-value">Working Paper No. 01 (23 interviews) + Study No. 01 (13-rider panel)</span></div>
  <div class="fact"><span class="fact-label">Case 3 · MiMaji water platform</span><span class="fact-value">Working Paper No. 04 (6-month deployment, 42 household + 23 vendor interviews)</span></div>
  <div class="fact"><span class="fact-label">Case 4 · Clean cookstoves, Rwanda</span><span class="fact-value">3-week observational engagement with one PAYG provider, November 2025</span></div>
</div>

Four limits of the method bear on interpretation. First, Cases 2 and 3 have direct Lab primary data, Case 1 is drawn from secondary literature with a Lab portfolio-review supplement, and Case 4 is a three-week observational engagement with a single provider; the depth of the evidence base varies across cases. Second, the three-case primary data is Nairobi-centred, so our volatility-transfer and infrastructure findings are weighted towards the specific telecoms, electricity and lender-server conditions of Nairobi in 2026, which are better than many sub-Saharan African cities and worse than many European ones. Third, the lender-side interviews we conducted (one lender in Case 2 and one lender in Case 4) are a small sample of the PAYG ecosystem; the industry's reporting practices are our main source for the aggregates. Fourth, we do not independently audit the lenders' false-lockout rates; we use the rates reported by the lenders and the borrower-reported disputes as independent triangulation.

---

<span id="l1"></span>

## 6. Case 1: Off-grid solar home systems

Off-grid solar home systems are where the PAYG model was invented and remain its largest deployment, with roughly 25 million units in sub-Saharan Africa by 2024 (Nique and Smertnik, 2024). The asset's switch cost to the borrower is comparatively low: a missed evening of light is recoverable the next day. The volatility-transfer pattern is present but mild: most borrowers in the sector smooth cash flow by paying a few days ahead when they can. Lender-side reported performance shows default rates of 3 to 6 per cent at the one-year horizon (GOGLA, 2024), which is low by the standards of the formal consumer-credit book and high by the standards of the subsidised solar programmes that preceded PAYG. The switch cost at the household level is observable in the Lab's portfolio review but is not binding on most borrowers. Case 1 is included in the comparative analysis as the baseline against which the other three cases' higher switch costs become visible.

<div class="key-findings">
  <span class="key-findings-label">Case 1: Off-grid solar</span>
  <ol>
    <li>Asset's switch cost is low (an evening of light); borrowers smooth cash flow by paying ahead where they can.</li>
    <li>Default rates 3–6 per cent at one year; low by formal-credit standards, high by subsidised-programme standards.</li>
    <li>Switch-mediated volatility transfer is present but not generally binding; the case serves as the baseline for the comparative analysis.</li>
  </ol>
</div>

---

<span id="l2"></span>

## 7. Case 2: Electric motorcycles in Nairobi

Case 2 is the case where the switch's cost to the borrower is highest, because the asset is the borrower's livelihood. Working Paper No. 01 (Transitions Lab, 2026a) and Study No. 01 (Transitions Lab, 2026b) document the rider's daily net earning at 1,240 shillings median, against a 530 to 750 shilling daily repayment. A lockout removes the full day's net earning and defers it to the reactivation. In the Lab's 23-interview sample, three riders had experienced at least one lockout; in the 13-rider panel over 182 shift-days, two riders experienced one lockout each, both subsequently judged by the lender's internal review as justified. The rider who returned to petrol (Working Paper No. 01, Section 4.6) identified payment pressure under the switchable-collateral regime as his specific exit reason.

Case 2's volatility-transfer is severe. The daily enforcement cadence matches the daily income cadence, which is intended; but the rider's income is variable by construction (Section 4.3 of Study No. 01 shows the shift distribution's bottom decile at 420 shillings against a 530-shilling repayment), so the repayment schedule has a structural probability of being under-covered even by a rider in reasonable health. The lender's internal grace-period rules, where they exist, are not disclosed to the rider and are not the same as a formal flex mechanism. We note that the lender in our interviews has begun an internal review of grace-period formalisation at the time of writing, which the Lab welcomes.

<figure class="paper-photo">
  <img src="/assets/img/insight-hidden-energy-economy-03.jpg" alt="Close-up of the hidden battery-charging cabinet in Nairobi's Industrial Area: a corrugated structure painted blue at the base and silver above, a bolted-on solar panel, a stencilled CCTV camera mount.">
  <figcaption>The infrastructure the switchable collateral rides on is itself infrastructure. A workshop that keeps a side-channel of charged batteries is also a workshop that is keeping a rider's income out of the lender's enforcement loop.</figcaption>
</figure>

<div class="key-findings">
  <span class="key-findings-label">Case 2: Electric motorcycles</span>
  <ol>
    <li>Switch cost is the full day's net earning; daily enforcement cadence matches income cadence.</li>
    <li>In the 13-rider panel over 182 shift-days, two lockouts; both internally reviewed as justified.</li>
    <li>Structural under-coverage in the bottom decile of shifts; formal flex mechanism is the natural response (Working Paper No. 01's D6 intervention).</li>
  </ol>
</div>

---

<span id="l3"></span>

## 8. Case 3: Water-platform payments through MiMaji

Case 3 is distinctive in that the switchable collateral is not the asset itself; it is the household's access to a mediating platform. MiMaji (Transitions Lab, 2026c) does not finance a water asset; it mediates the household's kiosk purchases through a comparator layer, with vendor-posted prices and buyer-verified prices. A household that does not pay the platform's tiny subscription (which exists in a pilot form at 20 shillings per month) can be denied access to the comparator, which is not the same as being denied water. The switch cost here is informational, not operational. We include the case because it illustrates a more general pattern: the PAYG mechanism is now being extended to information services whose switch cost sits between the solar-home-system low end and the motorcycle high end, and the cumulative exposure index proposed in Section 9 has to accommodate asset classes whose switch cost is specifically informational.

<div class="key-findings">
  <span class="key-findings-label">Case 3: Water platform</span>
  <ol>
    <li>The switch cost is informational: denial of comparator access, not denial of water.</li>
    <li>Illustrates the extension of PAYG mechanisms to information services with distinctive switch cost structures.</li>
    <li>The cumulative exposure index needs to accommodate asset classes with purely informational switch costs.</li>
  </ol>
</div>

---

<span id="l4"></span>

## 9. Case 4: Clean cookstoves in Rwanda

Case 4 draws on the Lab's three-week observational engagement with one PAYG clean-cookstove provider in Rwanda in November 2025. The asset is a biomass-pellet or ethanol cookstove whose use is enabled by a sensor-controlled valve or ignition module. The switch cost is medium: a household can revert to the traditional three-stone fire when the stove is locked out, so the operational cost is a day of less-clean cooking. The health cost is higher, with the standard PM2.5 literature establishing that a day's reversion to the three-stone fire produces measurable exposure on the household's women and young children (Clark et al., 2013). The lender's internal lockout rate was 1.2 per cent in November 2025 per the provider's own figures. The three-week engagement did not reach disputed lockouts, so our evidence for unjust lockouts in this case is weak and we flag it.

<div class="key-findings">
  <span class="key-findings-label">Case 4: Clean cookstoves</span>
  <ol>
    <li>Switch cost is medium: operational (a day's less-clean cooking) but with a health cost in the standard PM2.5 literature.</li>
    <li>Lender-reported lockout rate 1.2 per cent per month.</li>
    <li>Three-week engagement is not long enough to independently assess the lockout rate or to identify disputed lockouts.</li>
  </ol>
</div>

---

<span id="cross"></span>

## 10. Cross-case reading: the asset-switch economy

Reading the four cases together produces three cross-case findings.

First, the volatility transfer from lender to borrower that the switchable collateral enables is heaviest in the asset classes that generate borrower income (Case 2). It is moderate in the asset classes that affect borrower health and comfort (Cases 1 and 4). It is informational in the asset classes that mediate borrower choice (Case 3). A regulatory regime that treats all PAYG the same misses these differences.

Second, the infrastructure the switchable collateral rides on is unpriced in the contract across all four cases. Telecoms outage, tracker-power failure and lender-server events can produce false lockouts, and the aggregate false-lockout rate across the four cases is not reported by any lender in our sample. The direction of the resulting bias is clear: a borrower who has been falsely locked out is less likely to receive restitution than a lender who has been genuinely defaulted on is to receive repayment, because the enforcement machinery runs in one direction. The industry's reporting metrics name the lender's non-repayment exposure; they do not name the borrower's wrongful-lockout exposure.

Third, the growth of the PAYG model across asset classes has created a population of borrowers whose daily life is now routed through switchable infrastructure in multiple categories at once. A rider who buys an electric motorcycle on PAYG may already have a solar home system on PAYG from a different lender, a cookstove on PAYG from a third, and a water-platform subscription from a fourth. None of the four lenders can see the others' exposure. The household's cumulative switch exposure, specifically the probability that any one of its four switches is activated in any given week, is strictly higher than any individual lender believes. This cumulative exposure is what we propose to measure in Section 9.

---

<span id="index"></span>

## 11. Towards a cumulative exposure index

The Lab proposes a simple cumulative switch exposure index at the household level. For each PAYG product in the household's basket, the index records: the asset's category (income-generating, comfort, health, informational), the lender's self-reported lockout frequency, and the household's observed arrears cadence over the past six months. The product of these three across the household's basket produces an estimate of the weekly probability that at least one of the household's PAYG products is in lockout state. The index is designed to be reportable at the lender's end (each lender contributes what they know about their own product) and aggregatable at a regulator's end under a privacy-preserving protocol (the regulator receives aggregates by neighbourhood, not by household).

The index is not a substitute for the individual lender's risk management. It is a parallel measurement input that lets a regulator see a trend the individual lenders cannot see. The Kenyan Capital Markets Authority has expressed preliminary interest in the index; the Lab is in design on a pilot that would cover one Nairobi ward with three lenders' participation. Study No. 07 (in design) will report the pilot's findings.

---

<span id="limits"></span>

## 12. What this comparison cannot establish

The study's limits bear naming. Case 1 is secondary literature; Case 4 is three weeks of observation; the primary data is Nairobi-centred. Lender-reported lockout rates are not independently audited in our method. The volatility-transfer finding at Case 2 is robust against the 13-rider panel's observations but the 23-interview sample at Working Paper No. 01 is the base; extensions to larger samples are a natural next step. We do not reach the specific question of whether PAYG lending, net of all effects, has delivered more household welfare than it has cost; the literature on this is divided (Alstone et al., 2015; Sievert and Steinbuks, 2020) and our method is not the one to settle it.

---

<span id="policy"></span>

## 13. Policy implications

Four implications.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">Differentiated regulation by asset</span><span class="fact-value">Volatility-transfer burden varies by asset</span><span class="fact-why">The regulatory regime should distinguish income-generating assets (where volatility transfer is severe) from comfort assets (where it is moderate) and informational assets (where it is novel). Treating all PAYG the same misses the policy question.</span></div>
  <div class="fact"><span class="fact-label">Infrastructure reporting</span><span class="fact-value">Require false-lockout disclosure</span><span class="fact-why">Lender-reported performance should include the aggregate false-lockout rate alongside the non-repayment rate. The industry's reporting metrics name the lender's exposure, not the borrower's.</span></div>
  <div class="fact"><span class="fact-label">Formal flex mechanisms</span><span class="fact-value">Grace-period formalisation</span><span class="fact-why">Lender's internal grace-period rules should be disclosed in the loan contract and standardised across the sector. Where grace periods already exist informally, formalising them improves retention without materially raising cost (Nique and Smertnik, 2024).</span></div>
  <div class="fact"><span class="fact-label">Cumulative exposure</span><span class="fact-value">Index at the household level</span><span class="fact-why">The cumulative switch-exposure index proposed in Section 9. The regulator sees a trend the individual lenders cannot see, under a privacy-preserving aggregation protocol.</span></div>
</div>

---

<span id="refs"></span>


---

<span id="outlook"></span>

## 14. What's in store for 2027

<p class="paper-lead">Four developments that will shape Financial Inclusion through 2027.</p>

### 14.1 PAYG originations cross \$75B cumulatively

On the trajectory observed through 2026, cumulative PAYG originations across the four product categories covered in this Report cross 75 billion dollars by end-2027. Growth is steady in off-grid solar, accelerating in electric mobility and clean cookstoves, and emerging in productive-use equipment. Kenya, Rwanda and Tanzania remain the geographic core.

### 14.2 The first formal disclosure regime for PAYG lenders

The Kenya CMA consultation on PAYG consumer-protection standards is expected to conclude in Q1 2027. If it produces disclosure requirements covering grace-period rules and lockout statistics, it will be the first formal regulatory framework of this kind globally. Rwanda's RURA has signalled it will follow with similar standards within six months. The Lab's cumulative switch-exposure index (Chapter 11 of this Report) is designed to feed into this measurement conversation.

### 14.3 Mobile money crosses 1.6 billion accounts

Global mobile money accounts cross 1.6 billion in 2027, up from 1.4 billion in 2026. Sub-Saharan Africa remains dominant. The next infrastructure question is cross-border interoperability: the East African Community's Pan-African Payment and Settlement System (PAPSS) takes operational steps through 2027 that, if successful, materially reduce cross-border PAYG lending friction.

### 14.4 Direction: the first sovereign-wrapped PAYG securitisation

PAYG receivables have historically been financed by commercial lenders, development finance institutions and increasingly impact investors. The first sovereign-wrapped securitisation of a PAYG portfolio — probably in Kenya or Ghana, probably with a DFI guarantee — is a 2027 possibility. If it happens it meaningfully lowers the cost of capital for PAYG lenders and, downstream, the price of the credit to borrowers. Not near-certain; worth watching.

---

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
