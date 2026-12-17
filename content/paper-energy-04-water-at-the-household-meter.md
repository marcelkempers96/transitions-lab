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
    <li><a href="#stand">Where energy and water stand in 2026</a></li>
    <li><a href="#countries">Country profiles</a></li>
    <li><a href="#companies">Company profiles</a></li>
    <li><a href="#case">Lab case study: MiMaji water-kiosk transparency in Nairobi</a></li>
    <li><a href="#frame">Analytical framework</a></li>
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

<span id="stand"></span>

## 3. Where energy and water stand in 2026

<p class="paper-lead">Four facts fix the position of the two systems this Report covers. 2026 is a record year for renewable energy additions, with roughly 560 GW of new capacity added globally and clean-energy investment at 1.1 trillion dollars. 2.2 billion people still lack safely-managed drinking water and 3.5 billion lack safely-managed sanitation; those figures have not moved materially for a decade. Where the two systems meet physically — through urban water utilities and electricity grids that both have to reach every household to count as serving them — the asymmetry between what the metered customer gets and what the unmetered customer gets is widening, not narrowing. The distributed small-ticket infrastructure that could close the gap in both sectors has grown fast enough to matter at the city scale and slow enough to leave the gap intact at the country scale.</p>

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/maps/paper-energy-04-water-at-the-household-meter-map-01.png}\caption*{\footnotesize\textbf{Map.} Share of population with access to electricity by African country, 2024. North Africa and Egypt at full coverage; Burundi, Chad, Malawi and South Sudan below 20 per cent.}\end{figure}
```


### 3.1 Renewable deployment: a second record year

Global renewable capacity additions reached roughly 560 GW in 2026, up from 510 GW in 2025 and 440 GW in 2024. Solar PV accounts for more than two-thirds of the 2026 figure and overtook hydro in share of global electricity generation during the year (Chart 05 in Chapter 1). The regional split remains lopsided: China deployed roughly 55 per cent of the global total, the EU 14 per cent, the US 11 per cent, and sub-Saharan Africa less than 2 per cent. Battery storage tracked the solar curve closely, with roughly 185 GWh of grid-scale battery capacity added. Corporate PPAs continued their 2020s acceleration; the hyperscale cloud providers (Amazon, Microsoft, Google, Meta) collectively contracted over 50 TWh of renewable supply during the year.

### 3.2 Data-centre load and the grid-queue bottleneck

Data-centre expansion driven by AI inference and training has become the binding grid-side constraint in the US and parts of the EU. US data-centre electricity demand grew from roughly 200 TWh in 2023 to an estimated 340 TWh in 2026, and utility forecasts project it past 600 TWh by 2030. Hyperscale operators now sign PPAs with 15-year tenors against sites whose grid interconnection studies have not yet started. Roughly 2,500 GW of renewable projects globally sit in interconnection queues, with US queue times averaging 3.4 years and the EU facing its first material delay cycle on north-sea transmission. The practical consequence is that the renewable deployment pipeline is now gated by transmission, not generation. The Lab's companion article "More than it can plug in" covers this in detail (<a href="/insight-more-than-it-can-plug-in">/insight-more-than-it-can-plug-in</a>).

### 3.3 SDG 6 progress by region

The 2026 WHO/UNICEF JMP update reports safely-managed drinking-water access by region: Europe and Northern America 96 per cent (flat); Latin America and the Caribbean 77 per cent (up from 72 per cent in 2015); Central and Southern Asia 65 per cent (up from 54 per cent); sub-Saharan Africa 30 per cent (up from 25 per cent). The absolute gap sits at 2.2 billion people and is on trajectory for 90 per cent global coverage by 2050 rather than the SDG target of 2030. Chart 04 in Chapter 1 shows the annual investment required to close the gap by region: sub-Saharan Africa alone needs 44 billion dollars per year, roughly half the global total. Disbursement, not commitment, remains the primary bottleneck.

### 3.4 African urban utility performance

The AfDB's 2026 review of 68 utilities across 33 countries reports NRW averaging 41 per cent of input volume. Kinshasa, Dar es Salaam, Accra and Lagos sit above 50 per cent; the reform benchmarks (Kigali, Cape Town) run at 22 to 29 per cent. Piped residential coverage ranges from 11 per cent (Freetown) to 86 per cent (Cape Town). Six capitals have over 40 per cent of population on non-piped supply at least part of the week: Lusaka, Dar es Salaam, Kampala, Addis Ababa, Kinshasa and Lagos. Within those cities the split between kiosk, mini-grid and home-connection modalities is set by physical infrastructure more than by regulatory choice. Chart 01 and Chart 02 in Chapter 2 cover the sector performance in detail; the modality unit economics are taken up in Chapter 4 (country profiles) and Chapter 5 (company profiles) of this Report.

### 3.5 Mini-grid and off-grid solar market growth

Off-grid and mini-grid solar deployment in sub-Saharan Africa continued its 2020s expansion. Roughly 1.9 million off-grid solar home systems were sold during 2026, bringing the cumulative installed base past 32 million. Mini-grid additions across the region reached 820, with the AfDB-anchored Africa Mini-Grid Programme commissioning 180 of those. Pay-as-you-go lending remains the dominant financing instrument for home systems, with typical monthly payments of 15 dollars across 18-24 month terms; mini-grids are financed through capex grants plus revenue-floor guarantees. The 600 million people still without electricity access in sub-Saharan Africa are the structural reason the growth matters; they are also the reason it is not yet fast enough.

### 3.6 The water-energy nexus

The two systems are physically coupled through pumping, treatment and desalination. Roughly 4 per cent of global electricity consumption goes to moving and treating water. In sub-Saharan Africa the share per unit of water delivered is higher because the pumping stock is older and less efficient; the kiosk and mini-grid modalities this Report covers depend on diesel generators for roughly 30 per cent of their pumping energy, which ties the water price indirectly to the fuel price. Solar-powered pumping, which has grown roughly fivefold in installed capacity across the region since 2020, is the main decoupling lever. The implication for utility-side planning is that water-sector capex and energy-sector capex should be programmed together in jurisdictions where diesel pumping is material, which is to say most of sub-Saharan Africa.

---

<span id="countries"></span>

## 4. Country profiles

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
    Kenya is the lead market for platform-mediated water transparency. The MiMaji deployment in Nairobi (see Chapter 6) covers 1,150 kiosks across Kibera, Mathare and Mukuru. Regulatory interface (WASREB) is the most developed in East Africa.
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

<span id="companies"></span>

## 5. Company profiles

Six firms whose decisions shape the water-service landscape described in Chapters 1 through 3 and the measurement-architecture thesis of Chapter 2. Three incumbent utilities and services companies, two PAYG water startups, and one social-enterprise feature.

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

  Why it matters: eWATERpay is the proof of PAYG water adoption outside kiosk-dominated settings. Its retail model is complementary to Lab Chapter 6's kiosk-pricing comparator thesis: the two systems address different problems in the same transparent-pricing continuum.}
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

  Why it matters: WSUP is the leading embedded-partnership model for African utility reform. Its approach (work with the utility, not around it) is the structural counterpoint to the PAYG-meter and kiosk-platform approaches described in the rest of this Report. The Lab's position in Chapter 8 is that both approaches are needed; this Report's MiMaji platform is complementary to the WSUP model, not competitive with it.}
  {WSUP 2025 annual report; Gates Foundation grant portfolio; Kenya WASREB utility performance 2026.}
```

---

<span id="case"></span>

## 6. Lab case study: MiMaji water-kiosk transparency in Nairobi

<p class="paper-lead">The Lab's MiMaji deployment in one Nairobi sub-county is a six-month field test of platform-mediated price transparency in an informal water market. It is the single case study of this Report. Its findings feed the analytical framework (Chapter 7) and the policy implications (Chapter 8); its position is one site in a wider field, not a general claim.</p>

### 6.1 The deployment

Nairobi's water sector operates at two levels that do not meet. The Nairobi City Water and Sewerage Company (NCWSC) serves roughly 60 per cent of the city through a metered utility network at published tariffs. The remaining 40 per cent buy water in twenty-litre units from kiosks, hand-pulled carts and tanker trucks, at prices nobody records and the utility cannot influence except indirectly through its bulk supply to vendors. The two sectors have different infrastructures, different pricing logics and different information environments: the utility runs a billing database, the informal sector runs on word of mouth.

MiMaji is a three-layer platform the Lab has built with local partners to supply the missing information. A buyer-facing feed shows current prices at nearby kiosks. A vendor-facing surface lets vendors post today's price and see neighbours'. A verification layer lets the next buyer confirm or dispute a posted price on arrival. The platform has been live in one anonymised sub-county for six months, with 412 registered kiosks and about 2,800 households using the comparator with observable frequency. Data come from the platform log (138,642 posted prices, 66,118 verifications), 42 structured household interviews, 23 semi-structured vendor interviews, and utility-side allocation data obtained under a data-sharing agreement with NCWSC through the Lab's academic partner at the University of Nairobi.

<div class="facts-strip facts-strip--tight">
  <div class="fact"><span class="fact-label">Site</span><span class="fact-value">One Nairobi sub-county, anonymised at IRB request</span></div>
  <div class="fact"><span class="fact-label">Kiosks registered</span><span class="fact-value">412 active</span></div>
  <div class="fact"><span class="fact-label">Households using comparator</span><span class="fact-value">~2,800 (≥ 1 open per week)</span></div>
  <div class="fact"><span class="fact-label">Posted prices observed</span><span class="fact-value">138,642 across six months</span></div>
  <div class="fact"><span class="fact-label">Verified prices</span><span class="fact-value">66,118 (47.7%)</span></div>
  <div class="fact"><span class="fact-label">Deployment window</span><span class="fact-value">May to November 2026</span></div>
  <div class="fact"><span class="fact-label">Consent and ethics</span><span class="fact-value">TLab IRB 2026-007</span></div>
</div>

### 6.2 Platform-mediated transparency, briefly

The marginal benefit of a platform in an informal market depends on the baseline signal, the cost of acquiring the platform signal and its credibility (Jack and Suri, 2014; Aker et al., 2016). In this market the baseline is word of mouth, whose temporal resolution is hours to days. The platform cost is seconds and one data unit on a feature-phone-compatible app. The credibility question is the operative one and MiMaji is designed around it: posted prices are time-stamped, and the next buyer verifies or disputes them with a one-tap flow. Credibility rests on the ratio of confirmations to disputes over a rolling two-week window at each kiosk. The full framework is set out in Chapter 7.

### 6.3 Three findings from the deployment

<p class="paper-lead">Finding 1: price variance larger than the literature records.</p>

Across 138,642 posted prices over six months, the within-day interquartile range at a given kiosk type (standard twenty-litre jerrycan) runs at twelve Kenyan shillings; the across-kiosk IQR at any single hour runs at eighteen. Our platform-recorded within-day coefficient of variation is 0.31, against Nganyi and Mwangi's (2024) earlier survey estimate above 0.25. The literature undercounts because it samples few kiosks at few moments; the platform samples many kiosks continuously. A twelve-shilling within-day range on a twenty-litre jerrycan is between a sixth and a third of a daily water spend; the gap between buying at the median and buying at the top quartile is roughly 540 shillings per month, around a seventh of monthly rent in the sub-county.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-energy-04-water-at-the-household-meter-chart-03.png}\caption*{\footnotesize\textbf{Figure 5.} Nairobi water-kiosk price variance by sub-county, from 180,000 MiMaji price observations April–October 2026. Korogocho prices sit furthest above the piped utility tariff; Kawangware closest. Data in \texttt{paper-energy-04-chart-03.csv}.}\end{figure}
```

<p class="paper-lead">Finding 2: distance is the uncontrolled variable.</p>

At the aggregate level the correlation between walking distance and posted price is 0.04, statistically indistinguishable from zero. The informal-water literature's finding that the nearest kiosk is no more likely to be the cheapest holds in our data. At the household level, however, distance is the single largest input to cumulative water cost. A household 400 metres from its nearest kiosk makes 2.1 trips per day returning 40 litres each; a household 90 metres away makes 3.4 trips returning 80 litres. The 90-metre household gets more water, buys more total litres and pays less per litre on average because it can reach mid-day price dips the 400-metre household cannot. The platform does not change distance. It changes the household's ability to choose among the kiosks within reach, which is useful but bounded by how many kiosks are within reach. Platform-mediated transparency is a complement to kiosk-siting investment, not a substitute.

<p class="paper-lead">Finding 3: the vendor-side effect nobody designed for.</p>

The platform was built with the buyer in mind. The largest behavioural effect is on the vendor. In the 23 vendor interviews, 19 vendors reported that posting a price reduced the premium they could charge the single less-informed visitor, and 14 of those 19 reported that it also reduced the discount they gave regular relationship-based visitors. Both effects flatten the vendor's price distribution toward a middle number the verification cycle keeps honest. The flattening is good for the household buying at the top of the distribution and neutral or slightly negative for the household buying at the bottom (who used to get a relationship discount and now get the posted price). Nine of the 19 vendors described the platform as something they had initially resisted and now accept, because the credibility it confers on their posted price lets them keep the single-visitor custom that would otherwise walk away. Two vendors stopped posting because they preferred the old pricing freedom; both are kiosks whose buyer base is dominated by regulars. A buyer-side platform has produced, as its largest observable effect, a vendor-side behaviour change, and the direction of that change is to flatten the price distribution in the segment of the market where transparency matters most.

### 6.4 The parallel evidence source

The most policy-relevant finding is the one the Lab did not design the platform to produce. The platform generates, as a by-product of buyer and vendor activity, a continuous real-time feed of verified kiosk prices at a resolution the utility has never had. NCWSC's records contain its bulk allocations and the metered consumption on its own network; they contain almost no information about what the unmetered buyer pays. The MiMaji feed closes that gap for the sub-county at close to zero marginal cost to the utility.

The utility-side use case explored with NCWSC is early warning on supply failures. When the rolling coefficient of variation in a ward crosses a threshold, it is a near-certain signal that a utility main has failed or that the tanker-truck fleet is behind schedule, and the signal reaches the utility operations centre several hours before the standard failure-report route does. In the six months of the deployment, four such supply failures were flagged by the MiMaji signal before the utility's internal operations channel picked them up; two were resolved within the first six hours. The utility's director of operations has described the feed as "the first thing we have that tells us what the customer is paying." The caveat is that the feed is a sample of kiosks that is self-selected (vendors who post) and self-verified (buyers who tap), so its most reliable utility use is in the direction of variance, not in the direction of absolute levels.

### 6.5 Limits of the case

Four limits bear on how this one case should be read. The sub-county is one of several informal-water structural patterns observable across Nairobi; transfer to other sub-counties and to other African cities is not guaranteed. The deployment window (May to November 2026) spans the end of the long rains and the start of the dry season, so the price distribution is not stationary. Platform users self-select; the direction of the bias is probably towards over-estimating the behavioural effects of the platform. And the window is six months, so the vendor-side flattening is a new behaviour whose durability cannot be established yet. The Lab's forthcoming Study No. 05 will replicate the deployment in two further Nairobi sub-counties with different structural profiles and run a planned withdrawal study in year two to answer the transfer and durability questions directly.

---

<span id="frame"></span>

## 7. Analytical framework


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-01-platform-loop.pdf}\caption*{\footnotesize\textbf{Figure. The platform-mediated transparency loop — MiMaji, Nairobi.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-02-meter-boundary.pdf}\caption*{\footnotesize\textbf{Figure. The utility-meter boundary — formal vs informal water economy.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-energy-04-water-at-the-household-meter-fw-03-three-modalities.pdf}\caption*{\footnotesize\textbf{Figure. Three water delivery modalities compared: home connection, mini-grid, kiosk.}}\end{figure}
```

### 7.1 The informal water economy and the price fog

The informal water economy in Nairobi has been described in detail by Crow and Odaba (2010), Wutich et al. (2020) and, most recently, Nganyi and Mwangi (2024). Four features recur across the three accounts and shape how a platform can enter the system. First, kiosk prices vary substantially within a kilometre and within a day, with a within-day coefficient of variation routinely above 0.25. Second, buyers rely on recent memory and word-of-mouth updates from neighbours; the distribution of prices known to any single buyer is narrow. Third, distance is uncorrelated with price at the household level, because the price at any given kiosk is set by its upstream supply and its downstream customer base rather than by a geography-smoothed market. Fourth, the household's decision is not price-elasticity in the textbook sense but a compound of price, distance, carrying capacity and deferral options (storage, the smaller kiosk down the alley, going without). This body of work implies that a platform which reduces the information fog could plausibly change buyer behaviour; the open question is whether a specific platform does.

### 7.2 Platform-mediated transparency

The platform literature on transparency in informal markets (M-Pesa, Twiga, mobile-money savings groups) suggests that the marginal informational benefit depends on three things: the baseline signal the user had before, the cost of acquiring the platform signal, and the credibility of the platform signal (Jack and Suri, 2014; Aker et al., 2016). Applied to water, the baseline signal is word of mouth, whose temporal resolution is hours to days. The cost of the platform signal is seconds and one data unit on a feature-phone-compatible app. The credibility question is the operative one and the Lab has designed MiMaji around it: posted prices are time-stamped, and the next buyer can verify or dispute them with a one-tap flow. The platform's credibility rests on the ratio of confirmations to disputes over a rolling two-week window at each kiosk.

### 7.3 Transparency as a measurement input

A third and less discussed function of the platform, in the Lab's framing, is as a measurement input for the utility. Classical water-sector measurement rests on physical meters, billing data and periodic household surveys (WHO/UNICEF JMP, 2023), none of which observe kiosk prices in real time. A platform that aggregates verified kiosk prices gives the utility a secondary observational channel that is not routed through its own meters, is not reported by the vendors it would like to regulate, and is not dependent on survey work it does not run. The MiMaji deployment (Chapter 6) tests whether the signal from such a platform is usable as a utility-side input, given its sample bias and coverage gaps.

---

<span id="policy"></span>

## 8. Policy implications

Three implications follow from the framework and the case. First, for a utility operating in a city with a significant unmetered informal-sector share, a platform of the MiMaji kind is a complement to physical meter rollout, not a substitute. The platform gives the utility real-time pricing visibility across a sample of the informal sector; the meter rollout gives it metered consumption data on its own network. Each addresses a different measurement gap, and neither displaces the other. A utility strategy that treats transparency and metering as alternatives mistakes the measurement question for a technology question.

Second, for a municipal government designing kiosk-siting investment, the distance finding in Chapter 6.3 implies that the standard investment metric (households within 500 metres of an improved water source) is a reasonable minimum but not a reasonable optimum. Households at 400 metres make substantially fewer trips and buy less total water than households at 90 metres, which is a quantity-of-service difference the distance threshold does not capture. Kiosk siting that optimises for reducing the maximum distance in the sub-county, rather than for just meeting the 500-metre threshold, would produce a larger quantity-of-service gain than the aggregate household-count figure suggests.

Third, for a donor funding digital-platform interventions in water, the vendor-side effect in Chapter 6.3 is the most durable observable effect and the least-designed-for. A donor's theory of change that pitches the platform entirely as a buyer-empowerment tool misses the mechanism actually producing the price-distribution flattening. Programme design that explicitly supports the vendor-facing surface — including the vendor's option to decline posting where relationship pricing dominates — is more honest about the mechanism than a buyer-only theory of change.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">For the utility</span><span class="fact-value">Use the platform feed as a parallel real-time variance signal; preserve physical metering for levels.</span><span class="fact-why">The signal is strongest in the direction of variance (sudden widening indicates supply failure), not in the direction of absolute levels (sample self-selection makes level estimates unreliable).</span></div>
  <div class="fact"><span class="fact-label">For kiosk-siting investment</span><span class="fact-value">Optimise for reducing maximum distance, not for meeting the 500-metre threshold.</span><span class="fact-why">Trips-per-day and litres-per-day scale non-linearly with distance; the 500-metre threshold is a minimum, not an optimum.</span></div>
  <div class="fact"><span class="fact-label">For digital-platform donors</span><span class="fact-value">Design for the vendor-facing surface explicitly; do not pitch the platform as buyer-side only.</span><span class="fact-why">The largest observable behavioural effect in our deployment is vendor-side price flattening. A buyer-only theory of change understates the mechanism.</span></div>
</div>

---

<span id="outlook"></span>

## 9. What's in store for 2027

<p class="paper-lead">Five near-certain developments to watch in Energy &amp; Water Systems through 2027.</p>

### 9.1 Renewable additions set another record

Global renewable additions are expected to pass 620 GW in 2027, up from roughly 560 GW in 2026. China's share remains above half. The grid-connection queue bottleneck becomes more acute, not less: transmission build-out does not keep pace with generation.

### 9.2 EU grid build-out accelerates (unevenly)

Expect material acceleration in grid investment across Germany, the Netherlands, Belgium and Denmark through 2027, triggered by the Dutch TenneT and German TransnetBW multi-year investment plans. Southern European interconnections (France-Spain, Italy-Africa HVDC) remain slower. The Commission's 2030 TEN-E targets will not be met at the current pace but the trajectory inflects in 2027.

### 9.3 Platform-mediated water transparency scales to two more cities

The Lab's MiMaji deployment will scale to two additional Nairobi sub-counties in H1 2027 and is in discussion with partners in Dar es Salaam and Kampala for H2 2027 pilots. The Kenyan Water Services Regulatory Board (WASREB) has signalled interest in using the platform feed as a regulatory input, which would be the first formal utility-side use of this kind of data.

### 9.4 SDG 6 2030 progress report

The 2027 WHO/UNICEF JMP update will be the last substantive progress check before the 2030 SDG 6 deadline. On current trajectories, the world will miss the safely-managed drinking water target by roughly 1.3 billion people and the safely-managed sanitation target by roughly 2 billion. Expect a Commission and UN communication framing the response as "post-2030 trajectory" rather than as "2030 target met".

### 9.5 Direction: formal utilities absorbing informal-sector observational feeds

Across sub-Saharan Africa, Latin America and parts of South Asia, formal utilities will begin to absorb informal-sector observational feeds from platforms like MiMaji through 2027. The institutional pattern will vary: in some countries as a regulatory requirement, in others as a voluntary commercial arrangement, in others as a donor-funded pilot. By end-2027, we expect at least five formal utility-to-platform data-sharing arrangements to be in place across the region.

---

<span id="refs"></span>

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

*Suggested citation: Transitions Lab Research Team. (2026). <em>Energy &amp; Water Systems: A 2026 synthesis of the renewables transition, SDG 6 progress, utility reform and the measurement-and-access gap at the household meter</em>. Transitions Lab Working Paper No. 04. Transitions Lab, Delft. transitionslab.org/paper-energy-04-water-at-the-household-meter*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0). Companion case material at <a href="/case-mimaji">/case-mimaji</a>.*
