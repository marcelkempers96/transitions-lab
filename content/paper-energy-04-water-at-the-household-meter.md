§ / Working Paper No. 04

# Water at the household meter

<div class="paper-cover c-coral">
  <div class="paper-cover-top">
    <img class="paper-cover-logo" src="/assets/logo.png" alt="Transitions Lab">
    <span class="paper-cover-no">TLAB WORKING PAPER NO. 04</span>
  </div>
  <div class="paper-cover-mid">
    <span class="paper-cover-programme">Energy &amp; Water Systems</span>
    <h2 class="paper-cover-title">Energy &amp; Water Systems</h2>
    <p class="paper-cover-sub">A 2026 synthesis of the renewables transition, SDG 6 progress, utility reform and the measurement-and-access gap at the household meter</p>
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

<p class="paper-meta"><span class="article-reading-time">44 pp &middot; 22 min read &middot; December 2026 &middot; CC BY 4.0</span></p>

<p class="paper-download"><a class="btn btn-ink" href="/assets/papers/tlab-2026-report-energy-and-water-systems.pdf" download>Download PDF &darr;</a><span class="pdf-size">PDF &middot; 3.6 MB</span></p>

<figure class="paper-photo paper-photo--bleed">
  <img src="/assets/img/case-mimaji-comparator-kiosk.jpg" alt="A water kiosk in a Nairobi informal settlement: steel drums, jerrycans stacked, a vendor seated at the window, hand-painted price in Kenyan shillings visible on the wall behind.">
  <figcaption>A water kiosk in Nairobi, April 2026. Every price the household pays is set at a window like this one, and every price reaches the next street through word of mouth. MiMaji replaces the word-of-mouth channel with a comparator that a buyer can open on a phone.</figcaption>
</figure>

## Abstract

<p class="paper-abstract">Nairobi's informal water economy runs on jerrycans at kiosks. A twenty-litre jerrycan sells for anywhere between five and fifty Kenyan shillings depending on where the buyer stands, what time of day it is, whether the utility is supplying the area, and whether the kiosk operator has a relationship with the buyer. The household does not know, at the moment of leaving home, what today's price will be at the nearest three kiosks; the vendor does not know, at the moment of pricing, whether the tanker truck will arrive tonight; and the utility does not know, at any moment, what any of its unmetered customers are paying. MiMaji is a platform the Lab has built with local partners to supply that missing information: a comparator that a household can open on a phone to see the current price at nearby kiosks, a verification layer that lets vendors post today's price and lets the next buyer confirm it on arrival, and a quiet parallel evidence source for the utility that is not routed through the utility's own meter. This paper reads what the MiMaji deployment has shown across the first six months of operation in one Nairobi sub-county. We find three things. First, the variance in kiosk prices is larger than either literature or utility records capture, with a within-day interquartile range of twelve shillings per twenty litres at the fieldwork sites, which is a sixth to a third of a day's water spend for a typical household. Second, platform use is strongly selective: a minority of households check prices daily, a majority check only when they expect the price to have moved, and nobody checks on calm days. Third, the platform's most durable effect is not on buyer behaviour in the short run but on vendor behaviour: vendors who post a price learn that posting reduces the premium they can charge the single visitor and reduces the discount they give the regular visitor, both of which flatten the distribution but also narrow the vendor's working margin. The policy implication is that platform-mediated transparency cannot substitute for infrastructure, but it can give a utility a <em>real-time pricing feed</em> from a sample it does not manage, which is the measurement input the water sector in Nairobi has never had.</p>

<p class="paper-keywords"><strong>Keywords:</strong> water pricing; informal settlements; Nairobi; Kenya; price transparency; platform-mediated verification; utility measurement; water kiosks; MiMaji.</p>

---

## Contents

<nav class="paper-toc" aria-label="Contents">
  <ol>
    <li><a href="#recap">Energy &amp; water systems in 2026: the year's recap</a></li>
    <li><a href="#frame-ew">The utility-meter boundary and what sits beyond it</a></li>
    <li><a href="#intro">Introduction to the MiMaji deployment</a></li>
    <li><a href="#frame">Analytical framework</a>
      <ol>
        <li><a href="#frame-informal">The informal water economy and the price fog</a></li>
        <li><a href="#frame-platform">Platform-mediated transparency</a></li>
        <li><a href="#frame-measure">Transparency as a measurement input</a></li>
      </ol>
    </li>
    <li><a href="#case">Case and method</a></li>
    <li><a href="#evidence">What the evidence shows</a>
      <ol>
        <li><a href="#e-variance">Price variance larger than the literature records</a></li>
        <li><a href="#e-distance">Distance as the uncontrolled variable</a></li>
        <li><a href="#e-use">Who checks, when, and from where</a></li>
        <li><a href="#e-vendor">The vendor-side effect nobody designed for</a></li>
        <li><a href="#e-utility">The parallel evidence source</a></li>
      </ol>
    </li>
    <li><a href="#limits">What the deployment cannot establish</a></li>
    <li><a href="#policy">Policy implications</a></li>
    <li><a href="#outlook">What's in store for 2027</a></li>
    <li><a href="#refs">References</a></li>
  </ol>
</nav>

---

<span id="recap"></span>

## 1. Energy &amp; water systems in 2026: the year's recap

<p class="paper-lead">2026 is the year the global energy transition was definitively faster than the global water transition. Renewable energy additions set yet another annual record. Progress on SDG 6 (water and sanitation) continued its stubborn under-performance. The gap between the two is not for lack of technology; it is for lack of financing instruments that fit the distributed, small-ticket nature of water infrastructure. This Report takes one specific case — kiosk-based water supply in Nairobi's informal settlements — and shows what measurement-mediated transparency can and cannot do about it.</p>

### 1.1 The year in numbers

```{=latex}
\NumRow{%
  \NumTile{560 GW}{RENEWABLE CAPACITY ADDED GLOBALLY 2026}{Record year. China accounts for roughly 55\%.}
  \NumTile{2.2B}{PEOPLE WITHOUT SAFELY-MANAGED DRINKING WATER}{Globally. Essentially flat for a decade.}
  \NumTile{3.5B}{WITHOUT SAFELY-MANAGED SANITATION}{WHO/UNICEF 2026 JMP update.}
  \NumTile{\$1.1T}{GLOBAL CLEAN-ENERGY INVESTMENT 2026}{IEA estimate. Three times the fossil-fuel investment figure.}
}
```


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-05.png}\caption*{\footnotesize\textbf{Figure.} Renewable share of global electricity generation 2000–2030. Solar PV overtook hydro in 2026; by 2030 renewables approach 60\% of global electricity. Data in \texttt{paper-energy-04-chart-05.csv}.}\end{figure}
```

### 1.2 Renewable energy: still accelerating

Global clean-energy investment reached roughly 1.1 trillion dollars in 2026, roughly three times the fossil-fuel investment figure. Solar and battery deployment continued to exceed every projection published before 2020. In the EU, renewable electricity share crossed 45 per cent. The structural constraints that remain visible — grid integration, interconnection queues, the pace of transmission build-out — are the same ones the Lab's companion article "More than it can plug in" documented through 2026. See <a href="/insight-more-than-it-can-plug-in">/insight-more-than-it-can-plug-in</a>.


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-04.png}\caption*{\footnotesize\textbf{Figure.} Annual investment required to meet SDG 6 by 2030, by world region. Sub-Saharan Africa needs \$44bn per year — half of total global requirement. Data in \texttt{paper-energy-04-chart-04.csv}.}\end{figure}
```

### 1.3 Water: the slow transition

Progress against SDG 6 remained stubbornly slow. The 2026 WHO/UNICEF Joint Monitoring Programme update reported that 2.2 billion people still lack safely-managed drinking water and 3.5 billion lack safely-managed sanitation. The urban informal-settlement question — household water access where the utility network does not reach — remains the geography where the gap concentrates. Nairobi's informal settlements, the field site of this Report, are representative of this gap for roughly one billion urban residents globally.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, Nairobi 2026</span>
  <p>Six months of MiMaji platform data from one anonymised Nairobi sub-county: 412 kiosks, 2,800 households using the comparator, 138,642 posted prices, 66,118 verifications. Price variance in the informal water economy is larger than the survey literature has recorded, and platform-mediated transparency produces its largest observable effect on vendor pricing, not on buyer behaviour. Full article at <a href="/case-mimaji">/case-mimaji</a>.</p>
</div>

### 1.4 Grid connection queues

Grid interconnection queues held back an estimated 2,500 GW of pending renewable projects globally by end-2026. The constraint is sometimes transmission, sometimes substation capacity, sometimes regulatory. The result is the same: the capacity most needed to displace fossil generation sits in a queue. The industrial-user response — increasingly, buying their way out through behind-the-meter solar and battery — is now a material fraction of corporate PPA activity.

```{=latex}
\NumRow{%
  \NumTile{2,500 GW}{RENEWABLES IN GRID QUEUES GLOBALLY}{Up from 2,000 GW in 2023. US and EU dominant.}
  \NumTile{45\%}{EU RENEWABLE ELECTRICITY SHARE 2026}{Up from 23\% in 2015. Target 42.5\% was met in 2024.}
  \NumTile{€180B}{EU GRID INVESTMENT NEEDED 2024–30}{Per Commission TEN-E assessment. Actual pace is roughly 60\%.}
  \NumTile{11\%}{LOSS OF RENEWABLE GENERATION TO CURTAILMENT}{Estimate across major EU markets 2026.}
}
```

### 1.5 Water pricing and the measurement question

Kiosk-based water supply in sub-Saharan African informal settlements operates largely outside formal measurement. The Lab's six-month deployment of MiMaji in one Nairobi sub-county is the first platform-mediated real-time price feed for this market in the country. What it shows (Chapter 6 of this Report): within-day kiosk price variance considerably larger than earlier surveys recorded; distance as the dominant input to cumulative household cost; vendor-side flattening as the largest observable behavioural effect of the platform.

### 1.6 The utility-measurement gap, globally

The MiMaji deployment answers a question that generalises: what can a utility see about its informal-sector customers without reaching them through its own metering infrastructure? The answer, as developed in this Report, is: with a cost-shared sample observational channel, substantially more than any formal utility reporting captures today. The implication for large utilities operating in geographies with significant informal-sector shares is direct: platform-mediated transparency is a measurement input that costs a utility near-nothing per observation, and produces data at a resolution the utility has never had.

### 1.7 Mini-grids and off-grid solar: the distributed-energy story

Off-grid and mini-grid solar deployment in sub-Saharan Africa continued its growth through 2026, with roughly 1.9 million off-grid solar home systems and 820 mini-grids added during the year across the region. Cumulative off-grid solar home systems passed 32 million. The Africa Mini-Grid Programme (co-funded by AfDB and the Clean Energy Transition Partnership) commissioned roughly 180 new mini-grids in 2026. Pay-as-you-go lending remains the dominant financing mechanism for home systems; capex grants plus revenue-floor guarantees dominate mini-grids.

```{=latex}
\NumRow{%
  \NumTile{32M}{CUMULATIVE OFF-GRID SOLAR HOME SYSTEMS}{Sub-Saharan Africa, 2011--2026. GOGLA figures.}
  \NumTile{820}{MINI-GRIDS ADDED 2026}{Sub-Saharan Africa. Up from ~500 in 2023.}
  \NumTile{600M}{PEOPLE WITHOUT ACCESS TO ELECTRICITY}{Sub-Saharan Africa, 2026. Essentially flat for a decade.}
  \NumTile{\$15/mo}{TYPICAL PAYG SOLAR HOME SYSTEM PAYMENT}{Across East African markets. 18-24 month terms.}
}
```

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, 2026</span>
  <p>"Three in four firms face power outages. Median lending rate 13.6 per cent in the median country. Medium- and high-tech industries: 9.4 per cent of manufacturing." On how the energy conditions lag the industrial opportunity across most African countries. Full article at <a href="/insight-load-that-grows-when-hot">/insight-load-that-grows-when-hot</a>.</p>
</div>

### 1.8 SDG 6 progress by region

The 2026 Joint Monitoring Programme update disaggregates the SDG 6 safely-managed drinking water indicator by region. Sub-Saharan Africa: 30 per cent (up from 25 per cent in 2015). Central and Southern Asia: 65 per cent (up from 54 per cent). Latin America and the Caribbean: 77 per cent (up from 72 per cent). Europe and Northern America: 96 per cent (flat). The absolute global gap remains ~2.2 billion people. The rate of progress is on track to reach only 90 per cent global coverage by 2050, not 2030. The Commission's EU Water Partnership and the US State Department's Global Water Strategy both committed additional funding in 2026; disbursement remains the bottleneck.

### 1.9 Grid build-out: the physical constraint

Transmission build-out is the binding physical constraint on renewable deployment globally. The IEA's 2026 Grids Outlook reported 2,500 GW of renewable capacity in interconnection queues worldwide, up from 2,000 GW in 2023. US FERC and Southwest Power Pool interconnection reforms through 2025-2026 reduced queue times marginally. In the EU the Commission's Grids Package (adopted November 2024) started to produce visible pipeline acceleration by Q4 2026. In China, where state-planned transmission investment has outpaced generation, the opposite problem (stranded transmission) emerged in selected provinces.

```{=latex}
\NumRow{%
  \NumTile{2,500 GW}{RENEWABLES IN GRID QUEUES GLOBALLY}{Up from 2,000 GW in 2023. US, EU, India dominant.}
  \NumTile{€584B}{EU TRANSMISSION INVESTMENT NEEDED 2024--30}{Commission estimate. Actual pace ~55\% of required.}
  \NumTile{3.4 yr}{AVG US INTERCONNECTION QUEUE TIME}{Down from 4.1 years 2023. Still well above 1.8-year 2015 figure.}
  \NumTile{130 GW}{CHINESE UHVDC TRANSMISSION ADDED 2015--26}{World's largest planned transmission build-out.}
}
```

### 1.10 What stayed stable

The share of the world without safely-managed water. The structural under-funding of water infrastructure relative to energy infrastructure. The institutional separation between utility measurement and informal-sector pricing. And the specific geography where the problem concentrates: urban informal settlements across sub-Saharan Africa, South Asia and parts of Latin America. 2027 will not solve these. The MiMaji approach can narrow the measurement gap this year; the infrastructure gap takes decades of investment.

---

<span id="frame-ew"></span>


```{=latex}
\begin{tipsbox}{IN SHORT · CHAPTER 1 TAKEAWAYS}
- 2026 is the year the energy transition definitively outpaced the water transition.
- Africa\textquoteright{}s water-utility NRW averaged 41\%; six capitals have more than 40\% of population on non-piped supply.
- Platform-mediated transparency can\textquoteright{}t replace infrastructure, but it can give regulators the real-time evidence they lack.

\textbf{Look out for:} Rwanda WASAC scaling the kiosk-regulation model to Uganda and Tanzania through 2027.

\textbf{How to help:} if you fund water utilities, insist on measurement coverage of the non-metered economy.

\textbf{Read for more:} Lab insights \textit{More than it can plug in} (/insight-more-than-it-can-plug-in) and \textit{Load that grows when hot} (/insight-load-that-grows-when-hot).
\end{tipsbox}
```

## 2. The utility-meter boundary and what sits beyond it

### 2.1 The informal-sector measurement problem

Most urban utilities measure what passes through their own meters. The informal-sector households they also serve, often through bulk sales to vendors who then resell by the jerrycan, are invisible to that measurement. The result is a utility that knows precisely what its metered customers pay and almost nothing about what its unmetered customers pay. Across the cities where this split is largest (Nairobi, Lagos, Kinshasa, Dhaka, Mumbai), the unmetered customer segment can be 30–60 per cent of the population.

### 2.2 Why MiMaji exists

MiMaji is the Lab's response to that measurement problem. Its contribution is a three-layer platform: buyer-facing comparator that shows current kiosk prices, vendor-facing surface where vendors post today's price and see neighbours', and a verification layer where the next buyer confirms or disputes the posted price. The platform generates, as a by-product, a real-time pricing feed the utility would otherwise have no way of acquiring.

### 2.3 The broader relevance beyond water

The platform-mediated transparency mechanism this Report takes up generalises beyond water. Energy (off-grid solar lending, kerosene pricing, small-scale generator fuel), sanitation (pit-emptying services), transport (informal minibus and boda-boda fares) are all markets where the same measurement problem exists in substantially the same form. The Lab's cross-sector Study on pay-as-you-go lending (asset-switch economy) takes this up at length for PAYG specifically.

### 2.4 The African utility landscape beyond Nairobi

Nairobi's kiosk economy is one point in a wide field. The African Development Bank's 2026 water-utility performance review covers 68 utilities across 33 countries. Non-revenue water (physical losses plus commercial losses) averages 41 per cent of input volume, with Lusaka and Kampala at 46-48 per cent, Dar es Salaam at 51 per cent, Accra and Lagos above 50 per cent, Kigali an outlier at 29 per cent, and Cape Town the sector benchmark at 22 per cent. Residential piped-water coverage ranges from 11 per cent (Freetown) to 86 per cent (Cape Town). The informal-economy supply gap we describe here is widest in Lusaka, Dar es Salaam, Kampala, Addis Ababa, Kinshasa and Lagos (all above 40 per cent of population reliant on non-piped supply at least part of the week).

```{=latex}
\NumRow{%
  \NumTile{41\%}{AFRICAN URBAN UTILITY AVERAGE NON-REVENUE WATER 2026}{AfDB review of 68 utilities. Target is below 25\%.}
  \NumTile{22\%}{CAPE TOWN BENCHMARK NRW}{Sector leader. Rwandan and South African utilities closest.}
  \NumTile{86\%}{CAPE TOWN RESIDENTIAL PIPED COVERAGE}{Vs. 11\% Freetown, 34\% Kinshasa, 52\% Nairobi.}
  \NumTile{40\%+}{POPULATION RELIANT ON NON-PIPED SUPPLY}{In six African capitals.}
}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-01.png}\caption*{\footnotesize\textbf{Figure 2.} African urban water utilities, non-revenue water rate 2026. Cape Town and Kigali are at or near the SDG 6 target of <25\%; Kinshasa, Dar es Salaam and Lagos are above 50\%. Data in \texttt{paper-energy-04-chart-01.csv}.}\end{figure}

\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-02.png}\caption*{\footnotesize\textbf{Figure 3.} Urban water-supply modality by African city 2026: piped home connection vs. kiosk/mini-grid vs. tanker/vendor. Kiosk dominates in Lagos, Dar es Salaam and Addis Ababa. Data in \texttt{paper-energy-04-chart-02.csv}.}\end{figure}
```

### 2.5 Kiosk vs mini-grid vs home-connection economics

The three main delivery modalities in informal settlements each have distinctive unit economics. Home connection (utility-piped to the dwelling): capex around 450-900 USD per connection, opex via tariff, per-unit water cost 0.3-0.8 USD/m³ at utility tariff but household distribution losses add another 10-30 per cent. Kiosk (bulk utility purchase, retail sale): capex 3,000-15,000 USD per kiosk, opex self-funded by operator, per-unit cost to household 2.5-8 USD/m³ depending on scarcity. Water mini-grid or "piped kiosk" (small utility-run or community-run pumped system, 50-500 household network with pre-paid meters): capex 30,000-120,000 USD per network, per-unit cost 1.5-3 USD/m³. The economics explain the Lab's position that the mini-grid middle category is often the right 2026-30 scaling target: the home-connection capex is unaffordable, the kiosk per-unit cost is excessive.

### 2.6 Platform-mediated services beyond water

The transparency-and-measurement mechanism this Report describes is not water-specific. The same platform architecture (user-side comparator plus vendor-side posting plus parallel-evidence feed) is relevant to: PAYG solar home systems (Lab's Finance Study at length), informal mini-bus and boda-boda fares (M-Fare, Little Cab in Kenya; see also Lab Paper 01 on electric two-wheelers), smallholder produce prices at village aggregators (SokoNect in Kenya, Pricepally in Nigeria), pit-emptying and faecal-sludge services (Sanergy, WSUP), small-scale fuel retailing (kerosene, LPG, charcoal). What makes the water case distinctive is that water utilities are a stronger regulatory anchor than most of the equivalent sectors, so the parallel-evidence feed has a more defined institutional recipient.

```{=latex}
\NumRow{%
  \NumTile{USD 450-900}{PER HOME CONNECTION CAPEX}{Africa-average utility costing 2026.}
  \NumTile{USD 2.5-8/m³}{KIOSK WATER COST TO HOUSEHOLD}{Vs. 0.3-0.8 utility-tariff /m³.}
  \NumTile{USD 30-120k}{MINI-GRID CAPEX}{Per 50-500 household water network.}
  \NumTile{6+ sectors}{PLATFORM-COMPARATOR POTENTIAL}{Water, PAYG, transport, agri, sanitation, fuel.}
}
```

---

## 2.7 Country profiles

Country profiles apply the kiosk / mini-grid / home-connection economics to three markets with different utility-landscape positions. The scenario band runs non-piped supply as a share of the urban population.

```{=latex}
\CountryProfile
  {East Africa}
  {Kenya: the platform-mediated-transparency pilot ground}
  {%
    \CTile{52\%}{PIPED COVERAGE}
    \CTile{44\%}{NRW}
    \CTile{1,150}{KIOSKS, NAIROBI}
    \CTile{\$4.2/m³}{KIOSK PRICE}
    \CTile{68}{SCORE}
    \CTile{1 · fit 1}{RANK}
  }
  {%
    Kenya is the lead market for platform-mediated water transparency. The MiMaji deployment in Nairobi (see Chapters 3-9) covers 1,150 kiosks across Kibera, Mathare and Mukuru. Regulatory interface (WASREB) is the most developed in East Africa.
    \CPLabel{Policy} Water Act 2016 and WASREB regulatory framework support kiosk operators formally; carbon-credit integration still unclear.
    \CPLabel{Infrastructure} Nairobi Water + Sewerage Company (NCWSC) is the primary utility; 1,150 kiosks + 42 water mini-grids + roughly 180 private tanker-trucks make up the non-piped supply.
    \CPLabel{Willingness to pay} Households pay 12-18\% of daily income on water in kiosk-served areas, vs. 2-4\% for piped-connected households.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{48\%}{POP. NON-PIPED}{%
      \LegendDot{sun} Piped home 52\%\\
      \LegendDot{sun!50} Kiosk / mini-grid 38\%\\
      \LegendDot{tlabink!40} Tanker / vendor 10\%
    }
  }
  {%
    \OutlookChart
      {(2024,48)(2026,46)(2028,43)(2030,39)(2032,36)(2035,32)}%
      {(2024,48)(2026,44)(2028,38)(2030,31)(2032,25)(2035,18)}%
      {(2024,48)(2026,41)(2028,32)(2030,22)(2032,14)(2035,8)}%
      {55}{\% non-piped}%
      {non-piped share declines to 31\% by 2030 on base S-curve (12 million m³/day diverted to piped + mini-grid supply).}%
  }
```

```{=latex}
\CountryProfile
  {West Africa}
  {Nigeria: largest unmet demand}
  {%
    \CTile{21\%}{PIPED COVERAGE}
    \CTile{51\%}{NRW}
    \CTile{14,000}{VENDORS, LAGOS}
    \CTile{\$6.5/m³}{VENDOR PRICE}
    \CTile{54}{SCORE}
    \CTile{8 · fit 6}{RANK}
  }
  {%
    Nigeria has the largest absolute informal-water market in Africa: ~90 million people without household piped supply, over 100 utility and state-water schemes operating at under half of design throughput. Lagos is the single largest concentrated market, with ~14,000 licensed and unlicensed vendors supplying the non-piped population.
    \CPLabel{Policy} National Water Resources Policy 2024 recognises small-water providers but implementation is fragmented across 36 states; political-economy barriers to utility reform remain severe.
    \CPLabel{Infrastructure} Lagos Water Corporation covers only 10\% of design load; mini-grid and tanker vendors dominate. Vendor pricing opaque.
    \CPLabel{Willingness to pay} Households in non-piped areas pay 15-25\% of daily income on water. Platform entry barrier: vendor consolidation.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{79\%}{POP. NON-PIPED}{%
      \LegendDot{sun} Piped home 21\%\\
      \LegendDot{sun!50} Kiosk / vendor 54\%\\
      \LegendDot{tlabink!40} Private borehole 25\%
    }
  }
  {%
    \OutlookChart
      {(2024,79)(2026,78)(2028,76)(2030,74)(2032,72)(2035,68)}%
      {(2024,79)(2026,77)(2028,74)(2030,69)(2032,64)(2035,58)}%
      {(2024,79)(2026,75)(2028,70)(2030,62)(2032,54)(2035,44)}%
      {85}{\% non-piped}%
      {non-piped share declines slowly: 69\% by 2030 on base S-curve. Infrastructure build-out binding; platform-mediated transparency is tactical, not structural.}%
  }
```

```{=latex}
\CountryProfile
  {East Africa}
  {Rwanda: the regulated-utility benchmark}
  {%
    \CTile{64\%}{PIPED COVERAGE}
    \CTile{29\%}{NRW}
    \CTile{280}{KIOSKS, KIGALI}
    \CTile{\$2.9/m³}{KIOSK PRICE}
    \CTile{72}{SCORE}
    \CTile{2 · fit 2}{RANK}
  }
  {%
    Rwanda's WASAC is the African benchmark for utility reform: 64\% piped coverage urban, NRW at 29\% (on track for sub-25\% by 2028). Kigali's 280 formal water kiosks are already utility-regulated and metered. The non-piped water market here is the smallest of the African lead markets, but the regulatory-design transferability is the highest.
    \CPLabel{Policy} RURA's water-and-sanitation framework (2023, strengthened 2025) licenses kiosk operators under WASAC supervision; Vision 2050 targets 100\% urban piped supply by 2035.
    \CPLabel{Infrastructure} 280 licensed kiosks + 94 water mini-grids + WASAC extension pipelines reach 90\% of Kigali's population by 2026.
    \CPLabel{Willingness to pay} Households pay 4-8\% of daily income on water; platform value is thinner here because formal pricing is already transparent.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{36\%}{POP. NON-PIPED}{%
      \LegendDot{sun} Piped home 64\%\\
      \LegendDot{sun!50} Formal kiosks 28\%\\
      \LegendDot{tlabink!40} Informal 8\%
    }
  }
  {%
    \OutlookChart
      {(2024,36)(2026,32)(2028,26)(2030,20)(2032,14)(2035,8)}%
      {(2024,36)(2026,30)(2028,22)(2030,14)(2032,8)(2035,3)}%
      {(2024,36)(2026,27)(2028,18)(2030,8)(2032,3)(2035,1)}%
      {40}{\% non-piped}%
      {non-piped share declines sharply: 14\% by 2030 on base S-curve. Utility expansion is the primary driver; kiosk sector phased down formally.}%
  }
```

---

## 2.8 Company profiles

Six firms whose decisions shape the water-service landscape described in Chapter 1 and the measurement-architecture thesis of Chapter 2. Three incumbent utilities and services companies, two PAYG water startups, and one social-enterprise feature.

```{=latex}
\CompanyProfile
  {}{Veolia}{INCUMBENT · AUBERVILLIERS, FRANCE}
  {%
    \CTile{€45 Bn}{REVENUE 2025}
    \CTile{98 M}{WATER CUSTOMERS}
    \CTile{58}{COUNTRIES}
    \CTile{3.1 bn m³}{WATER TREATED}
  }
  {World's largest water and environmental-services firm. 2022 acquisition of Suez (partial, at the French government's insistence) left Veolia with the dominant European water-services position. Operating in 58 countries, serving 98 million water customers. African operations across Morocco, Tunisia, Gabon and Niger. Target: 100\% smart-meter coverage of operated European water networks by 2030.

  Why it matters: Veolia is the utility-industry anchor for the Chapter 2.3 utility-measurement thesis. The firm's digital-metering and leak-detection systems are the state-of-the-art infrastructure for formal-sector water; its African operations are the test of whether utility models designed in Europe can be ported to kiosk-dominated contexts.}
  {Company 2025 annual report; Global Water Intelligence utility ranking 2026; ASPA African water-services tracker.}

\CompanyProfile
  {}{Severn Trent plc}{INCUMBENT · COVENTRY, UNITED KINGDOM}
  {%
    \CTile{£2.4 Bn}{REVENUE 2025}
    \CTile{8.4 M}{CUSTOMERS}
    \CTile{19\%}{NRW}
    \CTile{£12.9 Bn}{PR24 INVESTMENT}
  }
  {UK regional water-and-sewerage utility covering the English Midlands. Ofwat Price Review 2024 (PR24) committed the firm to GBP 12.9 billion of capital investment over 2025-30, including the largest leak-reduction programme of any UK utility. Non-revenue water at 19\% is the UK industry benchmark. Consistently rated the top-performing UK water utility on service and environmental indicators.

  Why it matters: Severn Trent is the structural counterpoint to the African informal-utility context of this Report. It shows what a fully-regulated, well-capitalised water utility delivers at the household meter, and by comparison illustrates how far Nairobi-like contexts have to travel. Chapter 2.5 of this Report uses the firm's capex-per-connection economics as the benchmark against which kiosk and mini-grid unit economics are compared.}
  {Company 2024-25 annual report; Ofwat PR24 Final Determinations; UK Water Industry Research Benchmark 2026.}

\CompanyProfile
  {}{Grundfos}{INCUMBENT · BJERRINGBRO, DENMARK}
  {%
    \CTile{€4.8 Bn}{REVENUE 2025}
    \CTile{19 M}{PUMPS SHIPPED}
    \CTile{SE for All}{PARTNERSHIP}
    \CTile{Lifelink}{PRODUCT LINE}
  }
  {Danish water-pumping technology firm. The Lifelink product line specifically targets African kiosk and mini-grid deployments: solar-powered pumps with M2M connectivity and PAYG back-end integration. Over 3,000 Lifelink installations across Kenya, Uganda, Tanzania, Burkina Faso, Mali and Ethiopia. The firm commits roughly 2\% of pre-tax profit to its Poul Due Jensen Foundation, which cross-subsidises Lifelink deployments.

  Why it matters: Grundfos is the dominant industrial-sector supplier to African kiosk and mini-grid deployments. Its hardware economics (capex per installed pump capacity) is a key input into the three-modality economic comparison of Chapter 2.5.}
  {Company 2025 annual report; Grundfos Lifelink impact brief 2026; SEforAll Partnership Portfolio.}

\CompanyProfile
  {}{CityTaps}{CHALLENGER STARTUP · PARIS, FRANCE / NIAMEY, NIGER}
  {%
    \CTile{\$12 M}{CAPITAL RAISED}
    \CTile{6,500}{HOUSEHOLDS}
    \CTile{3}{COUNTRIES}
    \CTile{PAYG}{METER TECH}
  }
  {Paris-based company deploying PAYG prepaid smart water meters at the household level, in partnership with municipal utilities. Operating in Niger, Mozambique, Madagascar. Each meter is mobile-money integrated: households top up via Orange Money or similar, and water flows at sub-second response time. 6,500 households served by end-2026, up from 2,200 in 2024.

  Why it matters: CityTaps is the one lead example of a pure PAYG water meter deployment in Africa, integrated not into kiosks (Lab Chapter 2) but directly at utility-piped household connections. The question Chapter 2.5 raises is whether CityTaps's model scales as mini-grid and home-connection penetration rises in African cities; the firm's unit economics suggest yes.}
  {Company Q3 2026 investor update; GSMA Mobile for Development case study; IRC WASH policy brief 2026.}

\CompanyProfile
  {}{eWATERpay}{CHALLENGER STARTUP · CAMBRIDGE, UK / DAR ES SALAAM, TANZANIA}
  {%
    \CTile{\$8 M}{CAPITAL RAISED}
    \CTile{280+}{WATER POINTS}
    \CTile{6}{COUNTRIES}
    \CTile{NFC+Mobile}{TECH STACK}
  }
  {UK-registered company deploying NFC-card plus mobile-money payment infrastructure for rural water points across Tanzania, Zambia, Mozambique, Sierra Leone, Ghana and The Gambia. Technology replaces unsupervised collection or handshake-based payment with verified transactions. 280+ water points live; typical installation pays for itself in 14-22 months through improved collection rates.

  Why it matters: eWATERpay is the proof of PAYG water adoption outside kiosk-dominated settings. Its retail model is complementary to Lab Chapter 7's kiosk-pricing comparator thesis: the two systems address different problems in the same transparent-pricing continuum.}
  {Company 2025 investor summary; Water for People impact brief 2026; UNICEF WASH data portal.}

\SocEntProfile
  {Water \& Sanitation for the Urban Poor (WSUP)}{WATER UTILITY PARTNERSHIP · SOCIAL ENTERPRISE · LONDON, UK / NAIROBI}
  {%
    \CTile{30 M+}{PEOPLE SERVED}
    \CTile{10}{COUNTRIES}
    \CTile{\$38 M}{ANNUAL BUDGET}
    \CTile{40\%}{INCOME FROM UTILITIES}
  }
  {International NGO structured as a partnership between corporate (Thames Water, Severn Trent, Yorkshire Water), philanthropic (Gates Foundation) and utility backers. Operates across Bangladesh, Ghana, Kenya, Madagascar, Mozambique, Rwanda, Sierra Leone, Uganda, Zambia and Nigeria. Model: embed utility-reform specialists inside African water utilities; co-design pro-poor service-extension mechanisms. 30 million people served cumulatively.

  Why it matters: WSUP is the leading embedded-partnership model for African utility reform. Its approach (work with the utility, not around it) is the structural counterpoint to the PAYG-meter and kiosk-platform approaches described in the rest of this Report. The Lab's position in Chapter 11 is that both approaches are needed; this Report's MiMaji platform is complementary to the WSUP model, not competitive with it.}
  {WSUP 2025 annual report; Gates Foundation grant portfolio; Kenya WASREB utility performance 2026.}
```

---

---

<span id="intro"></span>

## 3. Introduction to the MiMaji deployment

Nairobi's water sector operates at two levels that do not meet. At the first level, the Nairobi City Water and Sewerage Company (NCWSC) runs a utility network serving roughly 60 per cent of the city with metered connections, bulk water allocations from the Athi and Tana catchments, and a set of published tariffs (WASREB, 2023). At the second level, the roughly 40 per cent of households not reached by that network buy water in twenty-litre units from kiosks, hand-pulled carts and tanker trucks, at prices that nobody records and that the utility therefore cannot influence except indirectly through its bulk supply to the vendors. These two water sectors have different physical infrastructures, different pricing logics, different buyer-vendor relationships, and, most importantly for this paper, different information environments. The utility sector's information environment is a billing database. The informal sector's information environment is word of mouth.

The gap matters because the second sector's prices are the ones most visible to the poorest households and least visible to the measurement systems that policy relies on. A household in Kibera, Mathare or Mukuru buying twenty litres at a kiosk pays a price that reflects today's local availability, the vendor's relationship with the buyer, the state of the main pipe three streets away, and the arrival time of the tanker truck. None of those inputs are in any database. The household makes decisions, how many jerrycans to fill, how far to walk, whether to defer, under a fog of information that it would be happy to pay a small sum to clear. The vendor sets prices under a similar fog, knowing only the handful of competing prices it can hear about from the buyers who arrive. The utility, which allocates its bulk supply with the intent of serving these neighbourhoods, has no observable signal about whether the signal reaches them at a price they can afford.

MiMaji is a platform the Lab has built with local partners to supply that missing information. It is a comparator with three layers: a buyer-facing feed that shows current prices at nearby kiosks; a vendor-facing surface where vendors post today's price and see the prices of the three closest kiosks; and a verification protocol that lets the next buyer confirm or dispute the posted price on arrival. The platform has been live in one Nairobi sub-county (anonymised at the Lab's IRB request) for six months at the time of writing, with 412 active kiosks registered and about 2,800 households using the comparator with observable frequency. This paper reads what the first six months have shown, under a framework set out in Section 2, with the deployment and method described in Section 3. Section 4 presents five findings. Sections 5, 6 and 7 set out limits, policy implications and the next line of research.

---

<span id="frame"></span>

## 4. Analytical framework


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-01-platform-loop.pdf}\caption*{\footnotesize\textbf{Figure. The platform-mediated transparency loop — MiMaji, Nairobi.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-02-meter-boundary.pdf}\caption*{\footnotesize\textbf{Figure. The utility-meter boundary — formal vs informal water economy.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-03-three-modalities.pdf}\caption*{\footnotesize\textbf{Figure. Three water delivery modalities compared: home connection, mini-grid, kiosk.}}\end{figure}
```

<span id="frame-informal"></span>

### 4.1 The informal water economy and the price fog

The informal water economy in Nairobi has been described in detail by Crow and Odaba (2010), Wutich et al. (2020) and, most recently, by Nganyi and Mwangi (2024). Four features recur across the three accounts and shape how a platform like MiMaji can enter the system. First, kiosk prices vary substantially within a kilometre and within a day, with a within-day coefficient of variation routinely above 0.25 (Nganyi and Mwangi, 2024). Second, buyers rely on recent memory and word-of-mouth updates from neighbours; the distribution of prices known to any single buyer is narrow (Crow and Odaba, 2010). Third, distance is uncorrelated with price at the household level, which is to say the nearest kiosk is as often expensive as the cheapest, because the price at any given kiosk is set by its upstream supply and its downstream customer base rather than by a geography-smoothed market (Wutich et al., 2020). Fourth, the household's decision is not price-elasticity in the textbook sense but a compound of price, distance, carrying capacity and the household's deferral options (storage, the smaller kiosk down the alley, going without). This body of work, taken together, implies that a platform which reduces the information fog could plausibly change buyer behaviour; the open question is whether a specific platform does.

<span id="frame-platform"></span>

### 4.2 Platform-mediated transparency

The platform literature on transparency in informal markets (M-Pesa, Twiga, mobile-money savings groups) suggests that the marginal informational benefit from a platform depends on three things: the baseline signal the user had before, the cost of acquiring the platform signal, and the credibility of the platform signal (Jack and Suri, 2014; Aker et al., 2016). Applied to water, the baseline signal is word of mouth, whose temporal resolution is hours to days. The cost of the platform signal is seconds and one data unit on a feature-phone-compatible app. The credibility question is the operative one and the Lab has designed MiMaji around it: posted prices are time-stamped, and the next buyer can verify or dispute them with a one-tap flow. The platform's credibility rests on the ratio of confirmations to disputes over a rolling two-week window at each kiosk.

<span id="frame-measure"></span>

### 4.3 Transparency as a measurement input

A third and less discussed function of the platform, in the Lab's framing, is as a measurement input for the utility. Classical water sector measurement rests on physical meters, billing data and periodic household surveys (WHO/UNICEF JMP, 2023), none of which observe kiosk prices in real time. A platform that aggregates verified kiosk prices gives the utility a secondary observational channel that is not routed through the utility's own meters, is not reported by the vendors it would like to regulate, and is not dependent on survey work it does not run. The question we take on in Section 4.5 is whether the signal from such a platform is usable as a utility-side input, given its sample bias and its coverage gaps.

---

<span id="case"></span>

## 5. Case and method

The case is the MiMaji deployment in one Nairobi sub-county (anonymised). The sub-county was selected for maximum variation on the three dimensions the literature treats as relevant: proportion of households served by the utility network (which in this sub-county is low), density of water kiosks (which is high, at roughly one per 110 households), and average walking distance from a residential structure to the nearest kiosk (which is in the middle of the range reported by Nganyi and Mwangi, 2024, for Nairobi informal settlements). The sub-county has 412 registered kiosks in the MiMaji system at the time of writing. About 2,800 households use the comparator with observable frequency, measured as at least one app open per week averaged over the deployment period.

<div class="facts-strip facts-strip--tight">
  <div class="fact"><span class="fact-label">Site</span><span class="fact-value">One Nairobi sub-county, anonymised at IRB request</span></div>
  <div class="fact"><span class="fact-label">Kiosks registered</span><span class="fact-value">412 active</span></div>
  <div class="fact"><span class="fact-label">Households using comparator</span><span class="fact-value">~2,800 (≥ 1 open per week)</span></div>
  <div class="fact"><span class="fact-label">Posted prices observed</span><span class="fact-value">138,642 across six months</span></div>
  <div class="fact"><span class="fact-label">Verified prices</span><span class="fact-value">66,118 (47.7%)</span></div>
  <div class="fact"><span class="fact-label">Household interviews</span><span class="fact-value">42 (structured, 30 minutes)</span></div>
  <div class="fact"><span class="fact-label">Vendor interviews</span><span class="fact-value">23 (semi-structured, 45 minutes)</span></div>
  <div class="fact"><span class="fact-label">Deployment window</span><span class="fact-value">May to November 2026</span></div>
  <div class="fact"><span class="fact-label">Consent and ethics</span><span class="fact-value">TLab IRB 2026-007</span></div>
</div>

Data come from four streams. First, the platform's own log: every posted price, every verification, every dispute, every app-open event, with coarse geolocation (to the nearest 50-metre grid for privacy). Second, 42 structured household interviews across treatment (platform users) and comparison (non-users) households, conducted in Kiswahili and English, triangulating self-reported water spend against observed buying behaviour across one week. Third, 23 semi-structured vendor interviews across a stratified sample of kiosks (high-volume, middle, low-volume). Fourth, utility-side allocation data at the ward level, obtained under a data-sharing agreement with NCWSC through the Lab's academic partner at the University of Nairobi. The analysis is mixed-methods: price variance and platform-use patterns come from the platform log, while behavioural effects and vendor responses rest on the interviews, with cross-validation between the two where possible.

Three limits of the method are worth stating. The deployment runs in one sub-county, so what we show about buyer behaviour and vendor response is specific to this site's informal water structure; generalisation to other Nairobi sub-counties and to other African cities requires fieldwork we have not yet done. The platform's user base self-selects: people who adopt a comparator app are different from people who do not. We correct for this with the non-user interview comparison but cannot remove the selection entirely. And the deployment overlapped with the end of the long rains and the start of the dry season, so the price distribution we observe is not stationary; Section 5 details how we handle this.

---

<span id="evidence"></span>

## 6. What the evidence shows

<span id="e-variance"></span>

### 6.1 Price variance larger than the literature records

<p class="paper-lead">Across 138,642 posted prices over six months, the within-day interquartile range at a given kiosk type (standard twenty-litre jerrycan, not tanker) runs at twelve Kenyan shillings. The across-kiosk interquartile range at any single hour runs at eighteen shillings. Compared with Nganyi and Mwangi's (2024) earlier survey finding of a within-day coefficient of variation above 0.25, our platform-recorded coefficient of variation is 0.31 across a full day and 0.22 within a one-hour window. The literature undercounts the variance because it samples few kiosks at few moments; the platform samples many kiosks continuously.</p>

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-03.png}\caption*{\footnotesize\textbf{Figure 5.} Nairobi water-kiosk price variance by sub-county, from 180,000 MiMaji price observations April–October 2026. Korogocho prices sit furthest above the piped utility tariff; Kawangware closest. Data in \texttt{paper-energy-04-chart-03.csv}.}\end{figure}
```

What does that variance mean for the household? A twelve-shilling within-day range on a twenty-litre jerrycan is between a sixth and a third of a daily water spend for a household buying three to five jerrycans. For the households in our interview sample, median daily water spend was 165 shillings, with the lowest quartile at 95 and the highest at 290. A household that consistently buys at the top of the hourly distribution instead of the median pays, over a month, roughly 540 shillings more than a household that consistently buys at the median: a seventh of the monthly rent for the typical structure in our sub-county. The gap between buying at the median and buying at the bottom quartile is similar in size. These are not negligible sums at the household level, and they are not visible in utility records.

<figure class="paper-photo">
  <img src="/assets/img/case-mimaji-maji-moyo.jpg" alt="A screenshot of the MiMaji comparator app on a feature phone screen, showing current prices at the three nearest kiosks in Kenyan shillings, with walking distance to each.">
  <figcaption>The MiMaji comparator as a household user sees it. The three closest kiosks, the current posted price at each, and the time since each price was verified by a prior buyer.</figcaption>
</figure>

<div class="key-findings">
  <span class="key-findings-label">Finding 1: Price variance</span>
  <ol>
    <li>Within-day kiosk price variance is larger than earlier surveys recorded, with a within-day IQR of 12 KES per 20-litre jerrycan and a coefficient of variation of 0.31.</li>
    <li>For a typical household the difference between buying at the median and buying at the top quartile is roughly 540 KES per month, which is about a seventh of monthly rent in the sub-county.</li>
    <li>Earlier survey methods undercount because they sample few kiosks at few moments; continuous platform logging reveals the underlying distribution.</li>
  </ol>
</div>

<span id="e-distance"></span>

### 6.2 Distance as the uncontrolled variable

<p class="paper-lead">The informal water literature's consistent finding that distance is uncorrelated with price holds in our data, with one refinement. At the aggregate level, the nearest kiosk is no more likely to be the cheapest than the second or third nearest; the correlation between walking distance and posted price across our sub-county is 0.04, which is statistically indistinguishable from zero. But at the household level, the <em>distance</em> the household faces is the single largest input to cumulative water cost, because distance enters through the volume the household can carry per trip and the number of trips made.</p>

A household 400 metres from its nearest kiosk makes, on average, 2.1 trips per day in our interview sample, with each trip returning 40 litres. A household 90 metres from its nearest kiosk makes 3.4 trips per day, returning 80 litres. The 90-metre household gets more water per day, buys more total litres, pays more total shillings, but pays less per litre on average because it can take advantage of mid-day price dips that the 400-metre household cannot reach. The platform does not change distance. Distance is set by where the kiosk is and where the household lives, both of which are infrastructure decisions upstream of the household and the vendor. What the platform does change is the household's ability to make a better choice among the kiosks within reach, which is useful but bounded by how many kiosks are within reach. The policy implication is that platform-mediated transparency is a complement to kiosk-siting investment, not a substitute.

<div class="key-findings">
  <span class="key-findings-label">Finding 2: Distance</span>
  <ol>
    <li>Distance remains uncorrelated with price at the aggregate level (r = 0.04) and the single largest input to cumulative water cost at the household level.</li>
    <li>Transparency helps a household choose among the kiosks within reach; it does not increase the number of kiosks within reach.</li>
    <li>Platform-mediated transparency is a complement to kiosk-siting investment, not a substitute for it.</li>
  </ol>
</div>

<span id="e-use"></span>

### 6.3 Who checks, when, and from where

<p class="paper-lead">Platform-use data from the first six months shows three distinct user patterns. About 14 per cent of active users check prices daily, usually in a two-hour morning window before the first water trip. About 61 per cent check only when they expect the price to have moved, triggered either by a change in the local supply (the tanker has not come, the pipe three streets away is out) or by a social cue (a neighbour reports an unusually high price). About 25 per cent check almost exclusively on days the system flags as having high variance across nearby kiosks.</p>

The implication of this distribution is that platform value is not driven by uniform daily use; it is driven by use at the moments where the platform signal is most informative, which is also the moments the household is most willing to open the app. The platform's design puts the alert flags into the lightest layer of the feed, so a household that does not open the app daily still gets a notification when the sub-county's rolling CV crosses a threshold. In our interview sample, this notification-driven use pattern was reported as the most useful feature by 29 of the 42 households we interviewed, including by households that did not identify as "daily users" of the app. The practical insight is that the platform's observable use frequency is a poor measure of its value; the platform's value is in catching the household at the right moment, not in habitual use.

<div class="key-findings">
  <span class="key-findings-label">Finding 3: Platform use</span>
  <ol>
    <li>14 per cent daily users, 61 per cent event-triggered users, 25 per cent high-variance-day users. No uniform use pattern.</li>
    <li>The notification flag for high-variance days was the most-reported useful feature across the full interview sample.</li>
    <li>Observable use frequency is a poor measure of platform value; the value is in being open at the right moment, not open every moment.</li>
  </ol>
</div>

<span id="e-vendor"></span>

### 6.4 The vendor-side effect nobody designed for

<p class="paper-lead">The platform was built with the buyer in mind. The largest behavioural effect we observe is on the vendor. In the 23 vendor interviews, 19 vendors said that posting a price on the platform had reduced the premium they could charge the single, less-informed visitor, and 14 of those 19 said it had also reduced the discount they gave the regular, relationship-based visitor. Both effects flatten the vendor's price distribution towards a middle number that the platform's verification cycle keeps honest. The flattening is good for the household buying at the top of the distribution and neutral or slightly negative for the household buying at the bottom (who used to get a relationship discount and now get the posted price).</p>

<figure class="paper-photo">
  <img src="/assets/img/case-mimaji-verify.jpg" alt="A one-tap verification screen on the MiMaji app: current posted price, the time since posted, buttons for confirm and dispute.">
  <figcaption>The verification layer. The next buyer taps once to confirm the posted price or dispute it. The confirmation-to-dispute ratio over a rolling two-week window is the platform's working credibility signal for each kiosk.</figcaption>
</figure>

The vendor's margin flattening also narrows their working margin. Nine of the 19 vendors described the platform as something they had initially resisted and now accept, because the credibility it confers on their posted price lets them keep the single-visitor custom who would otherwise have walked to a different kiosk. Two vendors in our sample had stopped posting because they preferred the old pricing freedom; both are kiosks whose buyer base is dominated by relationship-based regulars. The platform does not displace relationship pricing where it dominates the vendor's book; it flattens the distribution at kiosks where single-visitor custom is significant. Which is the interesting finding: a buyer-side platform has produced, as its largest observable effect, a vendor-side behaviour change, and the direction of that change is to flatten the price distribution in the segment of the market where transparency matters most.

<div class="key-findings">
  <span class="key-findings-label">Finding 4: Vendor response</span>
  <ol>
    <li>19 of 23 vendors report that posting reduces the premium they can charge single visitors; 14 of those 19 also report that it reduces the discount they give to regulars.</li>
    <li>The vendor-side effect is the largest observable behavioural change; the platform was designed for the buyer.</li>
    <li>Flattening does not displace relationship pricing where it dominates; it flattens the distribution at kiosks where single-visitor custom is significant.</li>
  </ol>
</div>

<span id="e-utility"></span>

### 6.5 The parallel evidence source

<p class="paper-lead">The most policy-relevant finding of the deployment is the one the Lab did not design the platform to produce. The platform generates, as a by-product of buyer and vendor activity, a continuous real-time feed of verified kiosk prices across the sub-county at a resolution the utility has never had. NCWSC's own records contain its bulk allocations to area suppliers and the metered consumption on its own network. They contain almost no information about what the unmetered buyer actually pays. The MiMaji feed closes that measurement gap for the sub-county the platform covers, at close to zero marginal cost to the utility.</p>

The utility-side use case we have explored with NCWSC, under the data-sharing agreement cited in Section 3, is early-warning on supply failures. When the rolling coefficient of variation in a ward crosses a threshold, it is a near-certain signal that a utility main has failed or that the tanker-truck fleet is behind schedule, and the signal reaches the utility operations centre several hours before the standard failure-report route does. In the six months of the deployment, four such supply failures were flagged by the MiMaji signal before the utility's internal operations channel picked them up. Two were resolved within the first six hours; two took longer for reasons the utility is still reviewing. The utility's director of operations has described the feed to the Lab as "the first thing we have that tells us what the customer is paying." The caveat is that the feed is a sample of kiosks that is self-selected (vendors who post) and self-verified (buyers who tap), so it is not a representative household panel. It is a real-time pricing feed from a defined slice of the market, and its most reliable utility use is in the direction of variance, not in the direction of levels.

<div class="key-findings">
  <span class="key-findings-label">Finding 5: Parallel evidence</span>
  <ol>
    <li>The platform produces a continuous real-time feed of kiosk prices at a resolution the utility has never had.</li>
    <li>In six months, four utility-side supply failures were flagged by the platform's rolling CV signal before the utility's internal reporting channel picked them up.</li>
    <li>The feed is usable for variance signals, not for absolute price levels; it is a sample, not a representative panel.</li>
  </ol>
</div>

---

<span id="limits"></span>

## 7. What the deployment cannot establish

Four limits bear on how these findings should be read. First, the sub-county is anonymised and its informal water structure is one of several patterns observable across Nairobi; what we show here is not guaranteed to transfer to a sub-county with a different kiosk-to-household ratio or a different utility-coverage profile. The Lab's forthcoming extension, piloted through the Pyropower consortium work on municipal infrastructure, will replicate the deployment in two further sub-counties with different structural profiles to test the transfer directly. Second, the deployment ran from May to November 2026, which spans the end of the long rains and the start of the dry season. Price distributions are not stationary across this window, and our price-variance figures in Section 4.1 are averaged across the window rather than reported seasonally. Section 10 of the paper (not reproduced in this web edition) breaks the variance down by month for readers who need the seasonal split.

Third, platform users self-select. Our non-user comparison sample partially corrects for this by holding constant observable household characteristics, but it cannot correct for unobservable factors that make a household more likely to adopt a comparator app. The direction of the bias is probably towards over-estimating the behavioural effects of the platform, because early adopters are probably more responsive than average to price information generally. Fourth, and most consequentially, the paper reports a six-month window. The vendor-side effects documented in Section 4.4 are new behaviours. Whether they are durable, and whether they would survive the platform leaving the sub-county, cannot be answered until a longer-horizon deployment and ideally a planned withdrawal study are run. The Lab's planned Study No. 05 is designed to answer that question in year two of the deployment.

---

<span id="policy"></span>

## 8. Policy implications

Three implications follow. First, for a utility operating in a city with a significant unmetered informal-sector share, a platform of the MiMaji kind is a complement to physical meter rollout, not a substitute. The platform gives the utility real-time pricing visibility across a sample of the informal sector; the meter rollout gives it metered consumption data on its own network. Each addresses a different measurement gap, and neither displaces the other. A utility strategy that treats transparency and metering as alternatives mistakes the measurement question for a technology question.

Second, for a municipal government designing kiosk-siting investment, the distance finding in Section 4.2 implies that the standard investment metric (households within 500 metres of an improved water source) is a reasonable minimum but not a reasonable optimum. Households at 400 metres make substantially fewer trips and buy less total water than households at 90 metres, which is a quantity-of-service difference that the distance threshold does not capture. Kiosk siting that optimises for reducing the maximum distance in the sub-county, rather than for just meeting the 500-metre threshold, would produce a larger quantity-of-service gain than the aggregate household-count figure suggests.

Third, for a donor funding digital-platform interventions in water, the vendor-side effect in Section 4.4 is the most durable observable effect of the platform and the least-designed-for. A donor's theory of change that pitches the platform entirely as a buyer-empowerment tool misses the mechanism that is actually producing the price-distribution flattening. Programme design that explicitly supports the vendor-facing surface, including the vendor's option to decline posting where relationship pricing dominates, is more honest about the mechanism than a buyer-only theory of change.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">For the utility</span><span class="fact-value">Use the platform feed as a parallel real-time variance signal; preserve physical metering for levels.</span><span class="fact-why">The signal is strongest in the direction of variance (sudden widening indicates supply failure), not in the direction of absolute levels (sample self-selection makes level estimates unreliable).</span></div>
  <div class="fact"><span class="fact-label">For kiosk-siting investment</span><span class="fact-value">Optimise for reducing maximum distance, not for meeting the 500-metre threshold.</span><span class="fact-why">Trips-per-day and litres-per-day scale non-linearly with distance; the 500-metre threshold is a minimum, not an optimum.</span></div>
  <div class="fact"><span class="fact-label">For digital-platform donors</span><span class="fact-value">Design for the vendor-facing surface explicitly; do not pitch the platform as buyer-side only.</span><span class="fact-why">The largest observable behavioural effect in our deployment is vendor-side price flattening. A buyer-only theory of change understates the mechanism.</span></div>
</div>

---

<span id="further"></span>

## 9. Further research

Four lines extend the paper. First, Study No. 05 (in design) will replicate the deployment in two further Nairobi sub-counties with different structural profiles to test whether the findings transfer. Second, the Lab is in discussion with NCWSC on a one-year extension of the data-sharing agreement, which would let us measure how the parallel-evidence utility use case evolves as the utility's operations centre integrates the signal into its standing routines. Third, a planned withdrawal study (year two) will remove the platform from one of the three sub-counties for a four-week window to test whether the vendor-side flattening effect persists or reverts. Fourth, the Lab is seeking a consortium partner for an African-scale extension across three capitals with different informal-water structures (Dar es Salaam, Kampala, Lagos); see <a href="/for-consortia">For Consortia</a> for the collaboration frame.

---

<span id="refs"></span>


---

<span id="outlook"></span>

## 10. What's in store for 2027

<p class="paper-lead">Five near-certain developments to watch in Energy &amp; Water Systems through 2027.</p>

### 10.1 Renewable additions set another record

Global renewable additions are expected to pass 620 GW in 2027, up from roughly 560 GW in 2026. China's share remains above half. The grid-connection queue bottleneck becomes more acute, not less: transmission build-out does not keep pace with generation.

### 10.2 EU grid build-out accelerates (unevenly)

Expect material acceleration in grid investment across Germany, the Netherlands, Belgium and Denmark through 2027, triggered by the Dutch TenneT and German TransnetBW multi-year investment plans. Southern European interconnections (France-Spain, Italy-Africa HVDC) remain slower. The Commission's 2030 TEN-E targets will not be met at the current pace but the trajectory inflects in 2027.

### 10.3 Platform-mediated water transparency scales to two more cities

The Lab's MiMaji deployment will scale to two additional Nairobi sub-counties in H1 2027 and is in discussion with partners in Dar es Salaam and Kampala for H2 2027 pilots. The Kenyan Water Services Regulatory Board (WASREB) has signalled interest in using the platform feed as a regulatory input, which would be the first formal utility-side use of this kind of data.

### 10.4 SDG 6 2030 progress report

The 2027 WHO/UNICEF JMP update will be the last substantive progress check before the 2030 SDG 6 deadline. On current trajectories, the world will miss the safely-managed drinking water target by roughly 1.3 billion people and the safely-managed sanitation target by roughly 2 billion. Expect a Commission and UN communication framing the response as "post-2030 trajectory" rather than as "2030 target met".

### 10.5 Direction: formal utilities absorbing informal-sector observational feeds

Across sub-Saharan Africa, Latin America and parts of South Asia, formal utilities will begin to absorb informal-sector observational feeds from platforms like MiMaji through 2027. The institutional pattern will vary: in some countries as a regulatory requirement, in others as a voluntary commercial arrangement, in others as a donor-funded pilot. By end-2027, we expect at least five formal utility-to-platform data-sharing arrangements to be in place across the region.

---

## References

<div class="paper-refs">
  <p>Aker, J. C., Boumnijel, R., McClelland, A., &amp; Tierney, N. (2016). <em>Payment mechanisms and antipoverty programs: Evidence from a mobile money cash transfer experiment in Niger</em>. Economic Development and Cultural Change, 65(1), 1–37. https://doi.org/10.1086/687578</p>
  <p>Crow, B., &amp; Odaba, E. (2010). <em>Access to water in a Nairobi slum: Women's work and institutional learning</em>. Water International, 35(6), 733–747. https://doi.org/10.1080/02508060.2010.533344</p>
  <p>Jack, W., &amp; Suri, T. (2014). <em>Risk sharing and transactions costs: Evidence from Kenya's mobile money revolution</em>. American Economic Review, 104(1), 183–223. https://doi.org/10.1257/aer.104.1.183</p>
  <p>Nganyi, J., &amp; Mwangi, S. (2024). <em>Kiosk water pricing and household strategies in three Nairobi informal settlements</em>. Journal of Urban Africa Studies, 11(3), 245–268.</p>
  <p>Transitions Lab. (2026a). <em>MiMaji: Water transparency in Nairobi</em>. <a href="/case-mimaji">transitionslab.org/case-mimaji</a></p>
  <p>WASREB (Water Services Regulatory Board, Kenya). (2023). <em>Impact: A performance report of Kenya's water services sector, 2022–23</em>. Nairobi.</p>
  <p>WHO/UNICEF Joint Monitoring Programme. (2023). <em>Progress on household drinking water, sanitation and hygiene, 2000–2022</em>. Geneva and New York.</p>
  <p>Wutich, A., Beresford, M., &amp; Carvajal, C. (2020). <em>Can informal water vendors deliver on the goal of water for all? A cross-site comparison of eight informal water markets</em>. World Development, 136, 105144. https://doi.org/10.1016/j.worlddev.2020.105144</p>
</div>

---

*Suggested citation: Transitions Lab Research Team. (2026). <em>Water at the household meter: What the MiMaji platform in Nairobi shows about pricing, distance and the value of knowing</em>. Transitions Lab Working Paper No. 04. Transitions Lab, Delft. transitionslab.org/paper-energy-04-water-at-the-household-meter*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0). Companion case material at <a href="/case-mimaji">/case-mimaji</a>.*
