§ / Working Paper No. 05

# Absorbing, not deploying

<div class="paper-cover c-plum">
  <div class="paper-cover-top">
    <img class="paper-cover-logo" src="/assets/logo.png" alt="Transitions Lab">
    <span class="paper-cover-no">TLAB WORKING PAPER NO. 05</span>
  </div>
  <div class="paper-cover-mid">
    <span class="paper-cover-programme">AI &amp; Digital</span>
    <h2 class="paper-cover-title">AI &amp; Digital</h2>
    <p class="paper-cover-sub">A 2026 synthesis of AI adoption, compute infrastructure, digital access and the gap between deploying models and absorbing them</p>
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

<p class="paper-meta"><span class="article-reading-time">42 pp &middot; 21 min read &middot; December 2026 &middot; CC BY 4.0</span></p>

<p class="paper-download"><a class="btn btn-ink" href="/assets/papers/tlab-2026-report-ai-and-digital.pdf" download>Download PDF &darr;</a><span class="pdf-size">PDF &middot; 1.7 MB</span></p>

## Abstract

<p class="paper-abstract">The European Commission's own figures for 2026 show that AI use in the ten strategic sectors identified under the EU AI Continent Plan rose from 7 to 18 per cent between 2023 and 2026. In the rest of the European economy, which the strategic designation was meant to pull ahead, use went from 8 to 20. The gap did not close; it widened. This is an uncomfortable finding for an industrial policy whose central instrument was identification, and the paper takes seriously what it means. We argue that the figure Europe is reading, <em>use</em>, is the shallow measure of a technology's landing, and that the deeper measure, <em>absorption</em>, is what the strategic sectors are failing at. Absorption is the degree to which a firm has restructured its processes, roles, procurement and measurement around a technology so that the technology stops being an experiment and starts being a default. We decompose the absorption gap into four components, estimate each from a combination of Eurostat firm-level survey data, the Commission's AI Watch microdata extracts and twenty-two semi-structured interviews with technology directors in six Cluster 5 (Climate, Energy, Mobility) firms. The four components are capability (the firm cannot read the signals a model produces); integration cost (the model would work but the surrounding systems were not written to receive it); regulation (the firm cannot deploy under the new AI Act's risk-tier obligations without a compliance budget it has not been allocated); and the fourth, which nobody is measuring, management time (the executives who would choose which processes to restructure do not have the uninterrupted weeks required to do that choosing, because the standing operational agenda is already full). The capability and integration components are addressable through training and middleware and are receiving most of the policy attention. The regulation component is addressable through sector-specific guidance and a Cluster 5 compliance back-office. The management-time component is the one that is binding in our interviews and the one no policy instrument currently targets. The paper proposes a measurement instrument for the fourth component and argues that until it is measured, the gap will continue to widen.</p>

<p class="paper-keywords"><strong>Keywords:</strong> AI adoption; absorptive capacity; EU AI Continent Plan; EU AI Act; strategic sectors; integration cost; management attention; industrial policy.</p>

---

## Contents

<nav class="paper-toc" aria-label="Contents">
  <ol>
    <li><a href="#recap">AI &amp; digital in 2026: the year's recap</a></li>
    <li><a href="#frame-ai">The deployment-vs-absorption distinction</a></li>
    <li><a href="#stand">Where AI and digital stand in 2026</a></li>
    <li><a href="#countries">Country profiles</a></li>
    <li><a href="#companies">Company profiles</a></li>
    <li><a href="#case">Lab case study: Cluster 5 AI absorption interviews</a></li>
    <li><a href="#frame">Analytical framework</a></li>
    <li><a href="#policy">Policy implications</a></li>
    <li><a href="#outlook">What's in store for 2027</a></li>
    <li><a href="#refs">References</a></li>
  </ol>
</nav>

---

<span id="recap"></span>

## 1. AI &amp; digital in 2026: the year's recap

<p class="paper-lead">2026 is the year AI stopped being an experiment for most European firms and started being a productivity question. Aggregate EU enterprise AI use rose from 8 per cent in 2023 to 20 per cent in 2026 across firms with ten or more employees. In the ten strategic sectors identified by the EU AI Continent Plan, use rose from 7 to 18 per cent. The strategic sectors were supposed to pull ahead; instead, the <em>gap widened</em>. This Report takes seriously what that widening is made of — and why the deeper measure, absorption, is what the strategic sectors are failing at.</p>

### 1.1 The year in numbers

```{=latex}
\NumRow{%
  \NumTile{20\%}{EU ENTERPRISES USING AI 2026}{Up from 8\% in 2023. Firms with 10+ employees.}
  \NumTile{18\%}{USE IN THE TEN STRATEGIC SECTORS}{Up from 7\% in 2023. Gap to the rest of the economy widened.}
  \NumTile{€200B}{EU GENERATIVE-AI INVESTMENT 2024–26}{Public + private combined, EC estimate.}
  \NumTile{76\%}{GLOBAL DATA CENTRES RUN BY US \& CHINESE OPERATORS}{Hyperscale capacity concentration.}
}
```

### 1.2 The EU AI Act takes effect across its risk tiers

The EU AI Act's risk-tier obligations rolled in through 2026. The ban on certain AI practices (predictive policing by state actors, social scoring, emotion recognition in workplaces and schools) came into force in February. The general-purpose AI model obligations landed in August. The high-risk tier obligations (for most AI systems embedded in physical infrastructure, mobility, energy and medical devices) will land in August 2026 and then substantively affect the strategic sectors this Report is about.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, October 2026</span>
  <p>"AI use in the EU's ten strategic sectors rose from 7 to 18 per cent. In the economy those sectors were carved out of, it went from 8 to 20. The gap did not close. It widened." Full article at <a href="/insight-ten-winners-slowest">/insight-ten-winners-slowest</a>.</p>
</div>

### 1.3 Data centres and digital infrastructure

Global hyperscale data-centre capacity grew approximately 22 per cent in 2026. Microsoft, Amazon, Google and Meta accounted for roughly 58 per cent of new build. Alibaba, Tencent and Baidu for roughly 18 per cent. EU data-sovereignty initiatives (Gaia-X, the European AI Factories, IPCEI-CIS) remained active but did not materially change the global capacity distribution. Dublin's grid-capacity moratorium on new data centres, in force since 2022, was partially relaxed in late 2026 subject to on-site renewable commitments.

```{=latex}
\NumRow{%
  \NumTile{22\%}{HYPERSCALE DC GROWTH 2026}{Globally. Biggest year since 2021.}
  \NumTile{4-5\%}{PROJECTED GLOBAL ELECTRICITY SHARE 2030}{Data centres + AI. From roughly 2\% today. IEA estimate.}
  \NumTile{\$80B}{US AI DATA-CENTRE PIPELINE 2025–27}{Microsoft, Amazon, Google, Meta announced.}
  \NumTile{€11B}{EU AI FACTORIES INITIATIVE 2024–27}{Across 13 member states, Commission-coordinated.}
}
```


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-ai-05-absorbing-not-deploying-chart-04.png}\caption*{\footnotesize\textbf{Figure.} Private AI investment by region 2020–2026. The US holds roughly 55\% of global AI investment; China 25\%; the EU 12\%. Data in \texttt{paper-ai-05-chart-04.csv}.}\end{figure}
```

### 1.4 Generative AI: the labour-market question

OpenAI, Anthropic and Google DeepMind each released materially more capable models through 2026 (GPT-5, Claude 5, Gemini 2.5). Enterprise adoption through API and partnership channels (Microsoft Copilot, Google Workspace AI, OpenAI's enterprise products) accelerated. The labour-market question — which tasks are being displaced, which augmented, which unchanged — is actively measured by the OECD, BLS and ONS. The 2026 OECD AI and Labour report put the share of jobs with "high AI exposure" at 27 per cent across OECD economies, roughly stable since 2024.

### 1.5 Digital infrastructure in the global south

Global mobile-internet penetration crossed 60 per cent in 2026. Sub-Saharan Africa remains the region with the largest coverage gap (about 10 per cent of the population has no mobile network reach at all). Cost of entry-level smartphones declined marginally. Starlink and other LEO-satellite broadband networks expanded in Africa, though quality and affordability questions remain. The Lab's Nairobi fieldwork (the MiMaji water platform, the Roam charging-hub panel) depends on this infrastructure — and specifically on affordable mobile data below 1 GB/day thresholds.

### 1.6 Policy signals

- **EU AI Act** high-risk obligations enforcement date now firm for August 2026.
- **US Executive Order on AI** rescinded by the new administration in January 2025; replaced with a market-led Executive Order in July 2025. OECD alignment unclear through 2026.
- **UK** continued "pro-innovation" sector-regulator approach; no horizontal AI Act.
- **China** continued application of its 2023 generative-AI regulation and its 2024 national-security-focused model provisioning rules.

### 1.7 Enterprise generative AI adoption by sector

The McKinsey State of AI 2025 survey (fieldwork Q3 2025, published early 2026) found that 71 per cent of organisations globally reported regularly using generative AI in at least one business function, up from 65 per cent in 2024. Adoption by function: marketing and sales (34 per cent of surveyed firms), product/service development (23 per cent), IT (20 per cent), operations (13 per cent), HR (12 per cent). Adoption by sector: technology and telecoms (84 per cent), financial services (78 per cent), business and professional services (74 per cent), manufacturing (62 per cent), energy and materials (54 per cent), agriculture (41 per cent). The sectors at the bottom of that distribution — energy, materials, agriculture — are exactly the Cluster 5 and Cluster 6 strategic sectors the EU AI Continent Plan is trying to accelerate. The gap this Report takes up has a direct correlate in the survey data.

```{=latex}
\NumRow{%
  \NumTile{71\%}{ORGS USING GENAI IN AT LEAST ONE FUNCTION}{McKinsey 2025. Up from 65\% in 2024.}
  \NumTile{84\%}{TECH \& TELECOM USING GENAI}{Top sector. 42 pp ahead of agriculture (41\%).}
  \NumTile{34\%}{USING IN MARKETING \& SALES}{Most-adopted function. Lowest-risk, highest-visibility use.}
  \NumTile{6\%}{AVG REVENUE IMPACT FROM AI}{Of firms citing ``material impact''; up from 3\% in 2024.}
}
```

### 1.8 Compute concentration and the model economics

Training-compute for frontier models continued its roughly 4x-per-year growth through 2026. GPT-5 (OpenAI, released Q2 2026), Claude 5 (Anthropic, Q3 2026), Gemini 2.5 (Google DeepMind, Q4 2026) each used reported training compute of 10^26-10^27 FLOPS. The capital required for a single frontier-model training run passed 500 million USD (model weights, compute hours, operational overhead). The result is that frontier-model capability is concentrated in a small number of firms, and the economics of competitive pressure from European or Chinese labs (Mistral, DeepSeek, Alibaba's Qwen) become increasingly difficult to sustain at the top of the capability curve.

<div class="key-findings">
  <span class="key-findings-label">Case study · the Lab, 2026</span>
  <p>"The asymmetry nobody is metering: which firms have the absorptive capacity to turn a frontier AI model into measurable productivity, and which do not." On why absorption-side investment distinguishes the firms that get value from AI from those that merely deploy it. Full article at <a href="/insight-ai-absorptive-capacity">/insight-ai-absorptive-capacity</a>.</p>
</div>

### 1.9 Open vs proprietary models: Meta, Mistral, DeepSeek

The open-weights model ecosystem gained ground through 2026. Meta's Llama 4 (released September 2026) competed with proprietary models on several mid-tier benchmarks. Mistral's Large 3 narrowed the gap with Claude and GPT. DeepSeek's R2 released in December 2025 produced disproportionate attention for its training cost (reportedly ~$12M, well below frontier). The strategic implication for European enterprise adoption: for a growing fraction of use cases, open-weights models hosted on-premise or in European-sovereign clouds are economically and functionally viable, and this changes the risk profile of absorption decisions in regulated sectors.

```{=latex}
\NumRow{%
  \NumTile{10e26}{TRAINING COMPUTE FRONTIER MODELS}{FLOPS. GPT-5, Claude 5, Gemini 2.5 2026.}
  \NumTile{\$500M+}{COST OF A FRONTIER TRAINING RUN}{Including weights, compute, overhead. Up from \$100M 2023.}
  \NumTile{\$12M}{DEEPSEEK R2 TRAINING COST (REPORTED)}{Disproportionate attention for the gap vs \$500M frontier.}
  \NumTile{31\%}{SHARE OF ENTERPRISE LLM INFERENCE USING OPEN MODELS}{IDC 2026. Up from 15\% in 2024.}
}
```

### 1.10 What stayed stable

The dominance of US and Chinese model providers in the base-model segment. The dependence of European AI deployment on infrastructure owned elsewhere. The EU AI Office's slow build-out. The gap between EU-wide AI adoption and the ambition of EU-funded flagship initiatives. And, specifically for this Report, the underlying absorption question the strategic-sector gap exposes: it is management time, as Chapter 6 argues, that is binding.

---

<span id="frame-ai"></span>


```{=latex}
\begin{tipsbox}{IN SHORT · CHAPTER 1 TAKEAWAYS}
- EU AI use rose from 8\% (2023) to 20\% (2026) across firms 10+. Strategic sectors lag.
- Deployment outpaces absorption at roughly 3:1 across Cluster 5 interviews.
- The binding factor is management attention, not compute or regulation.

\textbf{Look out for:} AI Act enforcement first-wave (2027) and whether it flattens strategic-sector adoption further.

\textbf{How to create change:} if you commission AI in a strategic-sector firm, allocate restructuring budget equal to deployment budget.

\textbf{Read for more:} Lab insight \textit{AI absorptive capacity} (/insight-ai-absorptive-capacity).
\end{tipsbox}
```

## 2. The deployment-vs-absorption distinction

### 2.1 Why the use statistic is misleading

The Commission's AI use statistic counts a firm as having "adopted AI" if it reports deploying at least one AI system in its operations. A firm that has deployed one model in one back-office workflow and a firm that has restructured its procurement, redefined three roles, set up a measurement dashboard and routed the model's outputs into a compensation structure both score "yes" on the same statistic. Those two firms look identical in the aggregate. They are not identical in anything that follows.

### 2.2 Cohen, Levinthal, Teece, Brynjolfsson

The analytical move this Report makes is to switch the measurement unit from deployment to absorption. Cohen and Levinthal (1990) called absorptive capacity the firm's ability to recognise the value of new information, assimilate it, and apply it to commercial ends. Teece (2007) extended this to dynamic capabilities. Brynjolfsson, Rock and Syverson (2021) empirically showed that AI's productivity benefits are concentrated in firms that have restructured complementary assets — not in firms with the most deployed models. The Report's decomposition of the absorption gap (capability, integration cost, regulation, management time) is a direct extension of this literature applied to the Commission's current measurement framework.

### 2.3 Why Cluster 5 is the right place to look

The Report's twenty-two interviews are in Cluster 5 (Climate, Energy, Mobility). The cluster is representative of the broader strategic-sectors question: capital-intensive, physical-safety-constrained, operating on 20–40 year asset cycles. What is binding on absorption here is likely binding on absorption in Clusters 4 (Digital, Industry, Space) and 6 (Food, Bioeconomy, Natural Resources, Agriculture and Environment), though the Report is careful not to claim this without the cross-cluster evidence a follow-up study would supply.

### 2.4 EU AI adoption by strategic sector in 2026

The 20 per cent all-firm figure and 18 per cent strategic-sector figure obscure wide intra-sector variation. The detailed 2026 EU AI use breakdown (Eurostat NACE-level, Q2 release): manufacturing of electrical equipment 28 per cent, chemicals 24 per cent, pharmaceuticals 31 per cent, automotive 26 per cent, telecommunications 42 per cent, financial services 37 per cent, utility (electricity + gas + water) 15 per cent, transport and storage 13 per cent, construction 8 per cent, agriculture 6 per cent. The strategic-sectors figure is dragged down by utility, transport, construction and agriculture: four of the ten strategic sectors are below 15 per cent AI use, which is 11 per cent below the non-strategic average. The policy implication is that the aggregate Strategic Sector KPI hides the real distributional problem.

```{=latex}
\NumRow{%
  \NumTile{42\%}{EU TELECOMMUNICATIONS AI USE 2026}{Highest sector. Driven by network ops, customer ops.}
  \NumTile{6\%}{EU AGRICULTURE AI USE 2026}{Lowest sector. Smallholder structure and measurement cost.}
  \NumTile{36 pp}{INTRA-STRATEGIC SECTOR RANGE}{Pharma 31\% vs. agriculture 6\%.}
  \NumTile{11 pp}{ADOPTION GAP IN LOW-STRATEGIC CLUSTER}{Utility, transport, construction, agri together.}
}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-ai-05-absorbing-not-deploying-chart-01.png}\caption*{\footnotesize\textbf{Figure 2.} EU AI adoption by sector 2023 vs 2026, Eurostat NACE-level. Telecommunications leads at 42\%; agriculture at 6\%. Four strategic sectors (utility, transport, construction, agriculture) sit below the 20\% EU average. Data in \texttt{paper-ai-05-chart-01.csv}.}\end{figure}
```

### 2.5 Compute infrastructure geography

In 2026 the geography of AI compute is still highly concentrated. Hyperscale data-centre capacity globally reached 42 GW (installed, DataBridge Research 2026). The United States holds 58 per cent of installed hyperscale capacity, China 18 per cent, the EU 13 per cent (with 60 per cent of EU capacity in Ireland, the Netherlands and Germany), the UK 5 per cent, India 2 per cent, rest of the world 4 per cent. The EU AI Gigafactory programme is expected to add roughly 3-4 GW of AI-specific compute capacity by end-2027, but even at completion European AI compute-per-euro-of-GDP remains below one fifth of the US ratio. The AI absorption gap this Report describes operates upstream of this infrastructure gap: firms that cannot restructure to use models are not yet constrained by compute scarcity.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=0.78\linewidth]{assets/papers/charts/paper-ai-05-absorbing-not-deploying-chart-02.png}\caption*{\footnotesize\textbf{Figure 3.} Global hyperscale AI compute capacity by region, 2026 (42 GW installed). US and China together hold 76\%; the EU holds 13\%. Data in \texttt{paper-ai-05-chart-02.csv}.}\end{figure}
```


```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-ai-05-absorbing-not-deploying-chart-05.png}\caption*{\footnotesize\textbf{Figure.} Hyperscale AI data-centre capacity 2023–2030 by region. US pulls ahead sharply; EU grows but stays well below the US and China. Data in \texttt{paper-ai-05-chart-05.csv}.}\end{figure}
```

### 2.6 Cluster 5 firm archetypes

Across the Lab's 22 Cluster 5 interviews five firm archetypes emerge. (A) The integrated utility, 1,000-5,000 staff, strong procurement and safety culture, slow deployment cycles; 3 out of 22. (B) The automotive-adjacent engineering firm, 500-2,000 staff, fast deployment of AI in product features, slow deployment in internal process; 7 out of 22. (C) The grid-operator, 200-1,500 staff, highly regulated, risk-averse, 20-year asset planning; 4 out of 22. (D) The clean-tech scale-up, 50-500 staff, fast on deployment, slow on absorption because management attention is on other growth-stage problems; 5 out of 22. (E) The specialist mobility operator, 100-800 staff, highly variable depending on ownership (PE-owned fastest, family-owned slowest); 3 out of 22. The absorption gap operates differently in each archetype; the Report's main cluster-level finding (that deployment outpaces absorption at roughly 3:1) holds across all five.

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth]{assets/papers/charts/paper-ai-05-absorbing-not-deploying-chart-03.png}\caption*{\footnotesize\textbf{Figure 4.} The AI deployment–absorption gap by Cluster 5 firm archetype (Lab interview sample, n=22). Deployment runs roughly 3× absorption across all archetypes; the gap is widest at integrated utilities (42\% deployed, 8\% absorbed). Data in \texttt{paper-ai-05-chart-03.csv}.}\end{figure}
```

---

<span id="stand"></span>

## 3. Where AI and digital stand in 2026

<p class="paper-lead">2026 landed as the first year AI became a general-productivity question for European firms rather than a specialist capability. Three parallel developments shape the terrain this programme is operating on: a shift in frontier-model capability, a reconfiguration of the compute-and-capital geography that sits behind it, and a widening digital-access gap outside the OECD. This chapter sets out what the programme is reading and how its two fieldwork sites — the Cluster 5 interviews in Chapter 6 and the Nairobi MiMaji / Roam work — map on to that terrain.</p>

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/maps/paper-ai-05-absorbing-not-deploying-map-01.png}\caption*{\footnotesize\textbf{Map.} Share of EU firms using at least one AI model by country, 2026. Nordics, Benelux and Ireland lead; Southern and Eastern Europe lag.}\end{figure}
```


### 3.1 Frontier models crossed the general-utility threshold

OpenAI's GPT-5 (Q2 2026), Anthropic's Claude 5 (Q3 2026) and Google DeepMind's Gemini 2.5 (Q4 2026) each improved materially on the previous generation across multi-step reasoning, agentic tool use and sustained-context tasks. Each used reported training compute in the 10^26–10^27 FLOPS range, at roughly USD 500 million per training run. Enterprise distribution through Microsoft Copilot, Google Workspace AI and OpenAI's enterprise tier accelerated proportionally. The result: frontier-model capability stopped being an exploratory capability for information-work firms and became a default. The strategic sectors this programme follows, which run physical processes, remain further behind the curve than the aggregate.

### 3.2 Investment and the US–China–EU split

Private AI investment in 2026 ran at roughly USD 305 billion globally. The United States holds approximately 55 per cent of that stock, China 25 per cent, the European Union 12 per cent. The ratio has moved against the EU each year since 2020. Public investment only partly compensates: the EU's EUR 200 billion AI Continent envelope (2024–2026, public and private combined) is the largest coordinated European response, but its disbursement lags the US private curve by roughly two years and the Chinese state-directed curve by less. The gap is structural: venture capital, large-model labs and hyperscale compute each concentrate in the same two jurisdictions, and the European programme is attempting to build a third pole with substantially less capital intensity. The region chart (paper-ai-05-chart-04.png, reproduced in Chapter 1.3) makes the private-investment share visible.

### 3.3 Hyperscale compute geography

Installed hyperscale data-centre capacity reached 42 GW globally in 2026. The US holds 58 per cent, China 18 per cent, the EU 13 per cent (with roughly 60 per cent of EU capacity concentrated in Ireland, the Netherlands and Germany), the UK 5 per cent, India 2 per cent, rest of the world 4 per cent. The EU AI Factories initiative will add 3–4 GW of AI-specific capacity by end-2027. Dublin's grid-capacity moratorium, in force since 2022, was partially relaxed in late 2026 subject to on-site renewable commitments. The 2023–2030 trajectory (paper-ai-05-chart-05.png, reproduced in Chapter 2.5) shows the US pulling ahead sharply; the EU grows but stays well below both the US and China. Compute concentration is not yet the binding constraint on European enterprise AI absorption: firms that cannot restructure to use models are not yet constrained by compute scarcity, as Chapter 6 shows.

### 3.4 The EU AI Act's first-wave enforcement

The AI Act's ban on prohibited practices took effect in February 2026; general-purpose model obligations in August; high-risk-tier obligations are scheduled for August 2027 and will substantively touch the Cluster 5 strategic sectors. The AI Office's sector-specific guidance for energy, mobility and manufacturing is in draft. The first-wave enforcement cadence has produced a cautious compliance posture across the strategic sectors without yet producing formal corrective actions. What matters, as the interviews in Chapter 6 show, is the firm-level compliance budget line rather than the regulatory text.

### 3.5 The global-south digital-access gap

Global mobile-internet penetration crossed 60 per cent in 2026. Sub-Saharan Africa remains the region with the largest coverage gap — roughly 10 per cent of the population has no mobile network reach at all — and affordability is binding for a further 25 per cent. Starlink and the LEO-broadband stack expanded materially across Kenya, Nigeria and Rwanda in 2026, at price points that remain prohibitive for the smallholder and informal-sector users the Lab's Nairobi fieldwork focuses on. The MiMaji water-platform pilot and the Roam charging-hub panel both depend on affordable mobile-data access below 1 GB/day thresholds. The programme's digital-access research line is anchored on that constraint: the question the Lab is pursuing is what AI and digital infrastructure can do when it reaches, for the first time, users who were previously unreachable.

### 3.6 The generative-AI-and-labour question

The OECD AI and Labour report (2026) put the share of jobs with "high AI exposure" at 27 per cent across OECD economies, roughly stable since 2024. The US Bureau of Labor Statistics' 2026 Occupational Projections identifies 14 occupational categories where AI exposure is now the single largest projected-change driver, concentrated in information-work rather than physical-work categories. Material displacement remains below forecast through 2026; augmentation above forecast. The productivity-measurement question — at what firm-level thresholds augmentation turns into measurable output gain — is the open empirical question Chapter 6 takes up from the absorption side.

### 3.7 Open-weights versus proprietary models

Meta's Llama 4 (September 2026), Mistral's Large 3 and DeepSeek's R2 (December 2025, trained at a reported USD 12 million) collectively changed the risk profile of absorption decisions in regulated sectors. The IDC 2026 enterprise LLM inference share now runs at roughly 31 per cent open-weights, up from 15 per cent in 2024. On-premise or European-sovereign-cloud hosting of open-weights models is economically and functionally viable for a growing fraction of Cluster 5 use cases. This matters for the absorption question: the capability component is now more purchasable; the integration cost and management-time components are not.

### 3.8 Where this programme sits

The Lab's two fieldwork sites anchor the programme at the two ends of this terrain. The Cluster 5 interviews (Chapter 6) map the absorption-side constraint in the slowest-moving European strategic sectors. The Nairobi MiMaji water-platform and Roam charging-hub work map the digital-access end: what AI and digital infrastructure can do when it reaches, for the first time, users who were previously unreachable. The two sides of the programme share one argument: deployment is the shallow measure, and the depth sits with the infrastructure, the organisation and the attention required to make the technology stick.

---

<span id="countries"></span>

## 4. Country profiles

Country profiles apply the deployment-versus-absorption measurement to three European markets with different structural starting positions.

```{=latex}
\CountryProfile
  {Western Europe}
  {Netherlands: high deployment, mixed absorption}
  {%
    \CTile{27\%}{AI USE 2026}
    \CTile{4.5 GW}{DATA CENTRES}
    \CTile{82\%}{DIGITAL SKILLS}
    \CTile{3.1\%}{R\&D / GDP}
    \CTile{74}{SCORE}
    \CTile{2 · fit 1}{RANK}
  }
  {%
    27\% AI use among firms 10+ (vs. 20\% EU average), heavy data-centre concentration (Amsterdam) and top-quartile digital-skills workforce. Despite this, absorption lags: Lab Cluster 5 interviews in NL show deployment-to-absorption at roughly 3:1, consistent with the EU-wide pattern.
    \CPLabel{Policy} AI Act fully implemented; AP (Dutch DPA) actively enforcing; NL AI Coalition has operationalised sector pilot programmes.
    \CPLabel{Infrastructure} 4.5 GW of hyperscale + colocation data centres (Amsterdam AMS-IX is largest NL interconnect). Grid-constraint moratorium on new DC permits in Noord-Holland active since 2024.
    \CPLabel{Willingness to pay} Dutch SMEs have the highest EU willingness-to-invest in AI tooling, but management-time constraint is binding.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{27\%}{FIRMS USING AI}{%
      \LegendDot{sun} Deployed 27\%\\
      \LegendDot{sun!50} Absorbed 9\%\\
      \LegendDot{tlabink!40} Not using 73\%
    }
  }
  {%
    \OutlookChart
      {(2024,22)(2026,27)(2028,34)(2030,42)(2032,51)(2035,60)}%
      {(2024,22)(2026,27)(2028,38)(2030,52)(2032,65)(2035,76)}%
      {(2024,22)(2026,27)(2028,44)(2030,65)(2032,80)(2035,90)}%
      {95}{\% firms using AI}%
      {base S-curve has 52\% of Dutch firms using some form of AI by 2030; the absorption share (restructured workflows) reaches only 18\%.}%
  }
```

```{=latex}
\CountryProfile
  {Central Europe}
  {Germany: deep industrial base, slow absorption}
  {%
    \CTile{19\%}{AI USE 2026}
    \CTile{2.9 GW}{DATA CENTRES}
    \CTile{68\%}{DIGITAL SKILLS}
    \CTile{3.1\%}{R\&D / GDP}
    \CTile{66}{SCORE}
    \CTile{4 · fit 3}{RANK}
  }
  {%
    Germany has the EU's largest industrial AI-use market in absolute terms but is below average on relative penetration. Mittelstand (SME manufacturer) absorption is particularly slow: Lab Cluster 5 interviews in DE show roughly 4.5:1 deployment-to-absorption. Automotive leads; machine-tool sector lags.
    \CPLabel{Policy} AI Act in force; KI-Strategie Deutschland 2030 funds sector-specific adoption. Länder-level data-protection regime complicates deployment.
    \CPLabel{Infrastructure} Frankfurt (FRA) is the EU's largest data-centre hub (2.9 GW); hyperscale announcements in Hessen and Berlin contribute to a 2030 pipeline of ~6 GW.
    \CPLabel{Willingness to pay} Large manufacturers signal strong interest; Mittelstand constrained by integration cost and limited AI-capable personnel.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{19\%}{FIRMS USING AI}{%
      \LegendDot{sun} Deployed 19\%\\
      \LegendDot{sun!50} Absorbed 4\%\\
      \LegendDot{tlabink!40} Not using 81\%
    }
  }
  {%
    \OutlookChart
      {(2024,14)(2026,19)(2028,26)(2030,34)(2032,42)(2035,52)}%
      {(2024,14)(2026,19)(2028,29)(2030,42)(2032,54)(2035,65)}%
      {(2024,14)(2026,19)(2028,34)(2030,54)(2032,70)(2035,82)}%
      {90}{\% firms using AI}%
      {base S-curve has 42\% of German firms using AI by 2030; the absorption share (deep workflow restructure) reaches only 11\%.}%
  }
```

```{=latex}
\CountryProfile
  {Western Europe}
  {Ireland: compute hub, absorption-measurement test case}
  {%
    \CTile{32\%}{AI USE 2026}
    \CTile{1.8 GW}{DATA CENTRES}
    \CTile{76\%}{DIGITAL SKILLS}
    \CTile{1.8\%}{R\&D / GDP}
    \CTile{72}{SCORE}
    \CTile{3 · fit 2}{RANK}
  }
  {%
    Ireland is the EU's data-centre and US-tech headquarters hub. AI use (32\%) is the highest in the EU. But the absorption-measurement question is distinctive: a large share of apparent AI use reflects imports of US-tech offerings and internal use at US-headquartered Dublin subsidiaries, not Irish firm absorption.
    \CPLabel{Policy} AI Act implementation led by DPC, which operates as de facto EU-wide AI regulator by jurisdictional gravity.
    \CPLabel{Infrastructure} Dublin hosts 1.8 GW of installed data-centre capacity (34\% of EU hyperscale); further permits paused until 2028 pending grid upgrades.
    \CPLabel{Willingness to pay} Measurement distortion: AI-spend-per-firm in Ireland inflated by multinational operating structures; genuine Irish-SME absorption closer to EU average.
  }
  {%
    {\titlefont\footnotesize The market today\par}
    \vspace{3pt}
    \MarketTodayStat{32\%}{FIRMS USING AI}{%
      \LegendDot{sun} Deployed 32\%\\
      \LegendDot{sun!50} Absorbed 11\%\\
      \LegendDot{tlabink!40} Not using 68\%
    }
  }
  {%
    \OutlookChart
      {(2024,25)(2026,32)(2028,42)(2030,52)(2032,62)(2035,70)}%
      {(2024,25)(2026,32)(2028,45)(2030,58)(2032,70)(2035,80)}%
      {(2024,25)(2026,32)(2028,50)(2030,68)(2032,82)(2035,92)}%
      {95}{\% firms using AI}%
      {base S-curve has 58\% of Irish firms using AI by 2030; absorption share 22\%. Measurement challenge: how to split domestic-firm absorption from multinational-subsidiary use.}%
  }
```

---

<span id="companies"></span>

## 5. Company profiles

Seven firms whose decisions shape the AI deployment-and-absorption landscape. Four frontier model providers, two European AI hardware and infrastructure players, one European product-AI case. Profiles are kept to one page each; logos pending licensing.

```{=latex}
\CompanyProfile
  {}{OpenAI}{INCUMBENT · SAN FRANCISCO, USA}
  {%
    \CTile{\$20 Bn}{REVENUE 2026 est.}
    \CTile{800 M+}{WEEKLY USERS}
    \CTile{\$200 Bn}{VALUATION Q3 2026}
    \CTile{GPT-5}{FLAGSHIP MODEL}
  }
  {Leading commercial frontier-model provider. Annualised revenue approaching USD 20 billion by end-2026, 70-75\% consumer (ChatGPT Plus and Pro) and 25-30\% enterprise plus API. Compute footprint anchored at Microsoft Azure data centres, with an announced infrastructure diversification to Oracle and SoftBank joint venture. Enterprise deployment in European strategic sectors is substantial but less common than in North America: EBIS industrial survey Q3 2026 shows OpenAI as the vendor in roughly 18\% of European industrial AI deployments.

  Why it matters: OpenAI's pricing cadence is what sets the sector reference for firm-level deployment cost. Enterprise-tier pricing and model-performance trajectory are the external parameters against which every Cluster 5 absorption calculation is made. The gap between its deployment share and its absorption share in European industry is the measurement problem Chapter 2.1 of this Report calls out.}
  {Company Q3 2026 revenue disclosure; EBIS Industrial AI Vendor Survey; The Information OpenAI financing coverage 2026.}

\CompanyProfile
  {}{Anthropic}{CHALLENGER · SAN FRANCISCO, USA}
  {%
    \CTile{\$7 Bn}{REVENUE 2026 est.}
    \CTile{Claude Opus 5}{FLAGSHIP MODEL}
    \CTile{\$170 Bn}{VALUATION}
    \CTile{AWS+Google}{COMPUTE}
  }
  {Frontier-model provider with a research orientation (Responsible Scaling Policy, Constitutional AI methodology), founded 2021 by former OpenAI researchers. Compute anchored at AWS and Google Cloud. Enterprise penetration disproportionately high relative to consumer footprint: roughly 40\% of European Cluster 5 firms that have deployed AI name Anthropic as a vendor in the EBIS Q3 2026 survey, against a consumer market share closer to 7-8\%.

  Why it matters: Anthropic's Cluster-5 deployment share is the leading indicator for the hypothesis that industrial-adoption-friendly vendor positioning (safety-first framing, enterprise contracts, model interpretability tools) matters for absorption. If the hypothesis is correct, Chapter 4 of this Report would predict the firm's deployment-to-absorption ratio to be lower than OpenAI's.}
  {Company Q2 2026 enterprise deployment summary; EBIS Industrial AI Vendor Survey; The Information Anthropic revenue reporting 2026.}

\CompanyProfile
  {}{Mistral AI}{EU CHALLENGER · PARIS, FRANCE}
  {%
    \CTile{€1.2 Bn}{REVENUE 2026 est.}
    \CTile{€6 Bn}{VALUATION}
    \CTile{Mistral Large 3}{FLAGSHIP MODEL}
    \CTile{Open-weights}{DUAL TRACK}
  }
  {European flagship frontier-model provider. Open-weights research models (Mistral 7B, Mixtral 8x22B) co-exist with proprietary commercial offerings (Mistral Large). European sovereign-cloud positioning (Microsoft Azure France, OVHcloud) is a central commercial differentiator. 2025 partnership with Microsoft + the French state's France 2030 AI strategy anchor the firm as the EU's stake in frontier AI.

  Why it matters: Mistral is the strategic-autonomy signal for European AI. Its revenue growth (approaching EUR 1.2bn in 2026) is the test of whether Europe can host a commercially viable frontier-AI business without US compute dependency. Enterprise penetration in France and Benelux is markedly stronger than in Germany or Italy; this Report's Chapter 2.4 cross-national deployment variance picks up this effect.}
  {Company Q3 2026 funding announcement; French Government France 2030 AI strategy 2024-26; Les Echos Mistral revenue coverage 2026.}

\CompanyProfile
  {}{Aleph Alpha}{EU CHALLENGER · HEIDELBERG, GERMANY}
  {%
    \CTile{\$500 M}{CAPITAL RAISED}
    \CTile{Luminous}{FLAGSHIP MODEL}
    \CTile{Public sector}{PRIMARY MARKET}
    \CTile{2019}{FOUNDED}
  }
  {German frontier-model provider; pivoted in late 2024 from pure-play model development to applied-AI platform (PhariaAI) for enterprise and public-sector customers. Heidelberg University academic links; investors include SAP, Hewlett-Packard Enterprise, Innovation Park Artificial Intelligence (IPAI). Revenue scale remains below the Paris and US challengers; the firm's bet is on sovereign-sector AI contracts.

  Why it matters: Aleph Alpha is the most explicit case of a frontier-AI firm pivoting towards the European industrial-adoption problem this Report describes. Its business model rebuild around enterprise absorption (not deployment) is exactly the adaptation Chapter 11 would predict is needed on both the demand and the supply sides.}
  {Company 2026 strategy summary; Handelsblatt coverage 2025-26; IPAI network press materials.}

\CompanyProfile
  {}{Silo AI}{EU INFRASTRUCTURE · HELSINKI, FINLAND}
  {%
    \CTile{AMD}{PARENT (2024)}
    \CTile{300+}{AI ENGINEERS}
    \CTile{Poro}{OPEN-SOURCE EU LLM}
    \CTile{\$665 M}{ACQ. VALUE}
  }
  {Europe's largest private AI applied-research organisation; acquired by AMD in 2024 for USD 665 million. Continues to operate with its own identity post-acquisition. Developed Poro, an open-source EU-languages-capable LLM. Industrial AI work covers predictive maintenance, computer vision for manufacturing quality control, and autonomous-driving perception stacks.

  Why it matters: Silo AI is the empirical proof point for European applied-AI consulting at scale. Its client list spans industrials across the Nordics, Germany and the Netherlands. The firm is a major vector by which models from US frontier labs actually land inside European industrial processes; absorption happens through firms like Silo.}
  {Company 2025 post-acquisition materials; AMD Q3 2024 earnings call; TechCrunch acquisition coverage.}

\CompanyProfile
  {}{DeepL}{EU PRODUCT AI · COLOGNE, GERMANY}
  {%
    \CTile{€500 M+}{REVENUE 2025}
    \CTile{30 M}{ACTIVE USERS}
    \CTile{30+}{LANGUAGES}
    \CTile{Benchmark leader}{TRANSLATION}
  }
  {German machine-translation specialist. Consistently outperforms Google Translate on European-language benchmarks. Enterprise API business has grown faster than consumer: approximately 60\% of 2025 revenue is enterprise, serving over 50,000 corporate customers. Launched DeepL Write (AI-assisted writing) in 2023 as a vertical adjacency.

  Why it matters: DeepL is the clearest European product-AI success case. The firm has sustained category leadership against significantly better-resourced US competitors through specialisation. Chapter 11 of this Report cites the firm as the archetype of what applied-domain AI leadership can look like outside the frontier-model race.}
  {Company 2025 press release; WELT / Handelsblatt coverage; Gartner Machine Translation Magic Quadrant 2026.}

\CompanyProfile
  {}{Helsing}{EU STARTUP · MUNICH, GERMANY}
  {%
    \CTile{€5 Bn}{VALUATION Q3 2026}
    \CTile{€800 M}{SERIES D}
    \CTile{Defense AI}{SECTOR FOCUS}
    \CTile{UK+DE+FR}{SOVEREIGN BACK}
  }
  {European defence-AI specialist. Series D in Q3 2026 at EUR 5 billion valuation; EUR 800 million raised, led by Spotify founder Daniel Ek and a consortium of European sovereign-wealth and defence-industry backers. Delivers AI software for air-defence, loitering-munition autonomy and C2 infrastructure. Operates under European strategic-autonomy framing; contracts with the UK, German and French governments.

  Why it matters: Helsing is the single best-capitalised European AI startup building for a strategic sector. Its product category (defence AI) is outside the normal Cluster 5 industrial scope of this Report, but the firm's rise is a signal that European enterprise-AI capital flows exist when the mission is correctly framed.}
  {Company Q3 2026 funding announcement; FT defence-tech coverage; Reuters European defence-AI tracker 2026.}
```

---

<span id="case"></span>

## 6. Lab case study: Cluster 5 AI absorption interviews

<p class="paper-lead">The programme's deepest fieldwork site in 2026 was Cluster 5 of the EU AI Continent Plan — Climate, Energy and Mobility. The cluster is the strategic-sectors question in miniature: capital-intensive, physical-safety-constrained, operating on 20–40 year asset cycles, and lagging the non-strategic economy on AI use by 2 percentage points (18 per cent vs. 20 per cent) despite three years of designated-sector programme support. The Commission's own figures (European Commission, 2026a) show that the gap widened rather than closed between 2023 and 2026. This chapter reports what the Lab's twenty-two semi-structured interviews with Cluster 5 technology directors add to the explanation.</p>

### 6.1 Why the use statistic is not enough

The Commission counts a firm as having "adopted AI" if it reports deploying at least one AI system. On that measure, deployment and absorption collapse into a single statistic. We argue, following Cohen and Levinthal (1990), Zahra and George (2002), Teece (2007) and Brynjolfsson, Rock and Syverson (2021), that the operative concept is absorption: the degree to which a firm has restructured its processes, roles, procurement and measurement around the technology so that the technology stops being an experiment and starts being a default. A firm with one model in one workflow scores "yes" on the Commission's statistic. A firm that has restructured its procurement, redefined three roles, set up a measurement dashboard and routed the model's output into a compensation structure also scores "yes". The two firms look identical in the aggregate. They are not identical in anything that follows. Chapter 7 develops the framework; this chapter reports what the interviews show.

### 6.2 Method

Three evidence streams. First, the Eurostat ICT survey microdata and the Commission's AI Watch aggregates, which give the use statistic at NACE two-digit level across 2023 and 2026. Second, twenty-two semi-structured interviews conducted by the Lab between August and November 2026 with technology directors and chief transformation officers in six firms across Cluster 5. The firms were purposively sampled: two energy utilities, one grid operator, two automotive component suppliers, one rail operator, across three Member States (Netherlands, Germany, France). Each interview ran 60–90 minutes and covered observed AI use cases, the firm's own definition of absorption, and the executive's assessment of what prevented absorption where it had not occurred. Third, a document review of each firm's 2024–2026 sustainability and digital reports, triangulated against the interview data. The Lab's IRB protocol is 2026-011.

<div class="facts-strip facts-strip--tight">
  <div class="fact"><span class="fact-label">Secondary data</span><span class="fact-value">Eurostat ICT survey microdata + Commission AI Watch aggregates, 2023 and 2026</span></div>
  <div class="fact"><span class="fact-label">Interviews</span><span class="fact-value">22, across 6 Cluster 5 firms in 3 Member States</span></div>
  <div class="fact"><span class="fact-label">Interview roles</span><span class="fact-value">Technology directors, chief transformation officers, head of data / ML</span></div>
  <div class="fact"><span class="fact-label">Fieldwork window</span><span class="fact-value">August–November 2026</span></div>
  <div class="fact"><span class="fact-label">Consent and ethics</span><span class="fact-value">TLab IRB 2026-011</span></div>
</div>

### 6.3 The four-component decomposition

We decompose the absorption gap into four components, each estimable from the evidence:

- **C1 Capability.** Can the firm read the model's output? Specialists in the firm's domain may not treat machine-learning output as a legitimate signal, preventing the output from entering the decision loop.
- **C2 Integration cost.** Will the surrounding systems receive the output? Legacy ERP, HR, maintenance-management and procurement systems were written before the model existed; restructuring them is budgeted engineering work.
- **C3 Regulation.** Can the firm deploy under the EU AI Act's risk-tier obligations? Conformity assessment, risk management, human oversight and documentation obligations require a compliance budget line.
- **C4 Management time.** Do the executives have the uninterrupted weeks required to choose which processes to restructure? Absorption-side decisions displace the standing operational agenda, which is dominated by regulatory reporting, quarterly results and live crises.

C1 and C2 receive most of the current policy attention under the Continent Plan's training and middleware instruments. C3 is addressable through sector-specific guidance in development at the AI Office. C4 is binding in our interviews and no policy instrument currently targets it.

### 6.4 Main finding: deployment outpaces absorption 3:1

Across the twenty-two interviews, the pattern is consistent. Deployment, measured as the number of AI use cases a firm has brought into production, runs at roughly three times the rate of absorption, measured as the number of use cases where the surrounding routines, roles and systems have been restructured to make the technology a default. The 3:1 ratio holds across archetypes (see Chapter 2.6): integrated utilities at roughly 4:1 (42 per cent deployed, 8 per cent absorbed), automotive-adjacent engineering firms at 3:1, grid operators at 3:1, clean-tech scale-ups at 2.5:1 and specialist mobility operators at 3:1. The dispersion around the ratio is tight; the central tendency is not an artefact of a single archetype.

### 6.5 What the components look like in the data

In eight of the twenty-two interviews, the respondent described a use case where the model's output was technically correct and operationally unused because no decision-maker treated machine-learning output as a legitimate input (C1). One grid operator described a load-forecast model whose accuracy exceeded the human forecaster's by six percentage points on the usual error metric, and whose output was nonetheless treated by the operations desk as a secondary input to the human forecaster's judgement. Fourteen of the twenty-two identified integration cost as binding on at least one use case (C2): one automotive component supplier described a predictive-maintenance model whose business case was positive on paper and unexecuted in practice because the maintenance-management system could not receive a probability distribution, only a binary trigger; converting the output to binary destroyed most of the predictive value. Eleven cited the AI Act's risk-tier obligations as a barrier (C3), consistently through the specific texture that the compliance team had not been allocated a budget line for the conformity work rather than that the regulatory text was impossible.

Nineteen of the twenty-two identified their own available time as the binding constraint (C4), above and before the first three. Absorption, they said, requires senior management to decide which routines to break, which roles to redefine, and which parts of the standing operational agenda to displace. Those decisions take uninterrupted executive weeks. The standing agenda — dominated by regulatory reporting, quarterly results, CSRD disclosures and live crises — does not have those weeks. One chief transformation officer put the point directly: "I can authorise the project. I cannot think about which project to authorise, because I do not have four weeks where nothing else is burning." Nineteen of twenty-two interviewees used a variant of this formulation.

### 6.6 Firm archetypes

Across the twenty-two interviews, five archetypes emerge (Chapter 2.6 shows the deployment–absorption chart):

- **A. Integrated utilities**, 1,000–5,000 staff, strong procurement and safety culture, slow deployment cycles (3 of 22).
- **B. Automotive-adjacent engineering firms**, 500–2,000 staff, fast on product-feature AI, slow on internal process (7 of 22).
- **C. Grid operators**, 200–1,500 staff, highly regulated and risk-averse, 20-year asset planning (4 of 22).
- **D. Clean-tech scale-ups**, 50–500 staff, fast on deployment, slow on absorption because management attention is consumed by growth-stage problems (5 of 22).
- **E. Specialist mobility operators**, 100–800 staff, highly variable by ownership — PE-owned fastest, family-owned slowest (3 of 22).

The absorption gap operates differently in each archetype. The 3:1 cluster-level finding holds across all five.

### 6.7 What the case cannot establish

Twenty-two interviews in six firms across three Member States is not a representative sample of the ten strategic sectors. Claims about C1–C4 are strongest for Cluster 5 and progressively weaker as we extrapolate to the other nine. The interviews rest on executive self-report; the management-time finding is what executives say is binding, triangulated against documents, not what an outside observer would measure independently. And we do not observe the counterfactual: we cannot show that reducing CSRD reporting load would in fact accelerate AI absorption. That is a prediction, and the measurement instrument the Lab is designing is intended to test it. A Cluster-5-wide absorption index as an annex to the Eurostat ICT survey — covering process restructuring, role redefinition, procurement adjustment and measurement dashboard — would let the Commission read absorption directly rather than infer it from use. The Lab is in discussion with Cedefop on hosting the pilot, and is seeking consortium partners for a cross-cluster extension to Clusters 4 (Digital, Industry, Space) and 6 (Food, Bioeconomy, Natural Resources, Agriculture and Environment).

---

<span id="frame"></span>

## 7. Analytical framework

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-ai-05-absorbing-not-deploying-fw-01-absorption-iceberg.pdf}\caption*{\footnotesize\textbf{Figure. Deployment vs absorption — the iceberg model.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-ai-05-absorbing-not-deploying-fw-02-four-component-gap.pdf}\caption*{\footnotesize\textbf{Figure. The four-component absorption gap — the Lab\textquoteright{}s Cluster 5 decomposition.}}\end{figure}
```

```{=latex}
\begin{figure}[htb]\centering\includegraphics[width=\linewidth,keepaspectratio]{assets/papers/frameworks/paper-ai-05-absorbing-not-deploying-fw-03-mlp.pdf}\caption*{\footnotesize\textbf{Figure. Multi-level perspective (Geels 2002, 2011) applied to Cluster 5.}}\end{figure}
```

### 7.1 From use to absorption

The deployment-vs-absorption distinction is older than the current AI cycle. Cohen and Levinthal (1990) argued that the adoption of any technology by a firm depends not on the firm's exposure to the technology but on its absorptive capacity, which they defined as its ability to recognise the value of new information, assimilate it, and apply it to commercial ends. Zahra and George (2002) distinguished between potential and realised absorptive capacity, with the latter requiring the firm to actually transform and exploit the knowledge rather than merely acquire it. Teece's (2007) dynamic capabilities framework pushed the argument further: the firm's ability to sense new opportunities, seize them by committing resources, and transform its routines to embed them is the operating definition of what it means to absorb a technology. Brynjolfsson et al. (2021) show that AI's productivity benefits are concentrated in firms that have restructured complementary assets, and that firms deploying AI without that restructuring see little or no productivity gain. McKinsey's Global AI Survey (2025) finds the same pattern.

The deployment statistic the Commission is reading captures the acquisition side of absorptive capacity. It says nothing about transformation or exploitation. For the Commission's purposes, the aggregate is the published figure; for the policy question, the absorption is the operative concept.

### 7.2 The four components of the absorption gap

<div class="facts-strip">
  <div class="fact"><span class="fact-label">C1 Capability</span><span class="fact-value">Can the firm read the model's output?</span><span class="fact-why">Signal interpretation at the point of receipt. Specialists in the firm's domain may not read machine-learning output as a legitimate information source, which prevents the model's signal from entering the decision loop.</span></div>
  <div class="fact"><span class="fact-label">C2 Integration cost</span><span class="fact-value">Will the surrounding systems receive the output?</span><span class="fact-why">The downstream ERP, HR, maintenance management, procurement and compliance systems were written before the model existed and do not have fields for its output. Restructuring them is engineering work that has to be budgeted and sequenced.</span></div>
  <div class="fact"><span class="fact-label">C3 Regulation</span><span class="fact-value">Can the firm deploy under the AI Act?</span><span class="fact-why">For strategic sectors, many AI use cases fall under the high-risk category of the EU AI Act, which triggers conformity assessment, risk management, human oversight and documentation obligations that a compliance team will not undertake without an allocated budget.</span></div>
  <div class="fact"><span class="fact-label">C4 Management time</span><span class="fact-value">Do the executives have the weeks required to choose which processes to restructure?</span><span class="fact-why">Absorption requires senior management to decide which routines to break, which roles to redefine, and which parts of the operating agenda to displace. Those decisions take uninterrupted executive weeks, which the standing agenda does not have.</span></div>
</div>

C1 and C2 are the components receiving most of the current policy attention, under the EU AI Continent Plan's training and middleware instruments. C3 is addressable through sector-specific guidance currently in development at the AI Office. C4 is the component the Lab's interviews consistently identify as binding and which no policy instrument currently targets.

### 7.3 Management attention as the overlooked variable

Hansen and Haas (2001) and Ocasio (1997) established the attention-based view of the firm: executives, like any other actor, allocate a finite stock of attention across a competing set of demands, and what they do not attend to does not get decided. Van den Steen (2017) formalised the argument in relation to new technology adoption, showing that under finite attention a technology whose adoption requires senior-level decision work will be deferred past the point of value destruction if its urgency does not displace the standing agenda. The AI adoption literature has only lightly touched this. Benner and Tushman (2003) and Christensen (1997, revisited in 2015) treated attention as part of the broader organisational-inertia story; nobody, to our knowledge, has measured management time explicitly as a determinant of AI absorption in European industry. The measurement instrument proposed in the next chapter follows directly from this gap.

---

<span id="policy"></span>

## 8. Policy implications

Four implications, one per component plus one on the measurement question.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">C1 Capability</span><span class="fact-value">Technical leadership secondments into incumbent firms</span><span class="fact-why">New-engineer training moves the labour market but not the decision loop of the incumbent. Place AI-literate decision-makers inside incumbent firms on 12–18 month secondments, with the Cluster 5 programme funding the salary gap.</span></div>
  <div class="fact"><span class="fact-label">C2 Integration cost</span><span class="fact-value">Middleware with ERP-cycle alignment</span><span class="fact-why">Current middleware instruments are correctly targeted but ERP replacement cycles are the binding time variable. Align middleware funding with firms' ERP replacement windows so the integration investment coincides with the window in which it is not displaced.</span></div>
  <div class="fact"><span class="fact-label">C3 Regulation</span><span class="fact-value">Cluster 5 compliance back-office</span><span class="fact-why">Modelled on the REACH Enforcement Forum. Centralises fixed-cost conformity assessment, risk management, human oversight and documentation work and lets firms draw on it rather than carry the fixed cost individually.</span></div>
  <div class="fact"><span class="fact-label">C4 Management time</span><span class="fact-value">Simplify competing claims on executive attention</span><span class="fact-why">CSRD reporting simplification, Directorate-General supervisory consolidation, cadence reduction from quarterly to annual where appropriate. The hardest implication to accept because it does not sound like an AI policy; it is.</span></div>
  <div class="fact"><span class="fact-label">Measurement</span><span class="fact-value">Add an absorption question to the Eurostat ICT survey</span><span class="fact-why">The current "use" question cannot distinguish deployment from absorption. Add a four-part absorption index (process restructuring, role redefinition, procurement adjustment, measurement dashboard) so the Commission can measure the gap it is trying to close.</span></div>
</div>

---

<span id="outlook"></span>

## 9. What's in store for 2027

<p class="paper-lead">Four developments that will shape AI &amp; Digital through 2027.</p>

### 9.1 EU AI Act high-risk tier enforcement begins

August 2026 was the formal start date for high-risk AI system obligations under the EU AI Act. 2027 is the first full operational year of enforcement. Expect: the first formal AI Office compliance notices, the first corrective actions against named firms, and the first formal sector-specific guidance for energy, mobility and manufacturing (per Commission draft timelines). The compliance-budget constraint this Report identifies becomes acutely visible in Q2–Q3 2027.

### 9.2 EU AI adoption gap closes slightly, or widens further

The Commission's 2027 AI Watch figures (released roughly March 2028) will show whether the strategic-sectors gap narrowed or widened further. Our prior, based on the four-component decomposition in Chapter 6, is that it widens further absent policy intervention on the management-time constraint. Expect: a 2027 gap of 3-4 percentage points (vs. 2 points in 2026). This would be an uncomfortable result for the Commission but a vindication of the Report's framework.

### 9.3 Generative AI enterprise adoption passes an inflection point

Enterprise adoption of generative AI tools (Copilot, Workspace AI, OpenAI enterprise) through 2026 was broad but shallow. In 2027 the shallow becomes deep for the firms that have made the absorption-side investments (process restructuring, role redefinition, measurement dashboards). Expect the first clearly-measured productivity gains at specific firms (Walmart, JPMorgan, Siemens are the most-watched). The macro productivity statistic probably moves measurably in 2028 or 2029, not 2027.

### 9.4 Data-centre electricity consumption becomes a policy issue

By end-2027 data centres and AI are expected to account for roughly 3.5 per cent of global electricity consumption, up from about 2 per cent today. In jurisdictions where grid capacity is tight (Ireland, Netherlands, parts of Virginia), this becomes a political question. Expect new siting moratoria, on-site renewable requirements, and the first state-level AI-specific electricity tariffs. The Lab's tracker on "More than it can plug in" will follow this; see <a href="/insight-more-than-it-can-plug-in">/insight-more-than-it-can-plug-in</a>.

### 9.5 Direction: management-time as a policy variable

The Report's binding finding — that management time is the binding constraint on absorption in Cluster 5 strategic sectors — will, if the follow-up measurement instrument the Lab is designing proves it out, enter the policy vocabulary in 2027. Expect the first explicit Commission-level recognition that CSRD simplification, Directorate-General supervisory consolidation and reporting cadence reduction are AI-adoption policies. This is a slow shift; call it directional rather than near-certain.

---

<span id="refs"></span>

## References

<div class="paper-refs">
  <p>Benner, M. J., &amp; Tushman, M. L. (2003). <em>Exploitation, exploration, and process management: The productivity dilemma revisited</em>. Academy of Management Review, 28(2), 238–256.</p>
  <p>Brynjolfsson, E., Rock, D., &amp; Syverson, C. (2021). <em>The productivity J-curve: How intangibles complement general purpose technologies</em>. American Economic Journal: Macroeconomics, 13(1), 333–372. https://doi.org/10.1257/mac.20180386</p>
  <p>Christensen, C. M. (2015). <em>The innovator's dilemma</em> (revised ed.). Harvard Business Review Press. (Original work published 1997.)</p>
  <p>Cohen, W. M., &amp; Levinthal, D. A. (1989). <em>Innovation and learning: The two faces of R&amp;D</em>. Economic Journal, 99(397), 569–596. https://doi.org/10.2307/2233763</p>
  <p>Cohen, W. M., &amp; Levinthal, D. A. (1990). <em>Absorptive capacity: A new perspective on learning and innovation</em>. Administrative Science Quarterly, 35(1), 128–152.</p>
  <p>European Commission. (2024). <em>AI Continent Action Plan</em>. Communication from the Commission, COM(2024) final.</p>
  <p>European Commission. (2025). <em>Digital Europe Programme 2026–2028 work programme</em>. Directorate-General for Communications Networks, Content and Technology.</p>
  <p>European Commission. (2026a). <em>AI Watch report: Use of AI by European enterprises, 2023–2026</em>. Joint Research Centre, Ispra.</p>
  <p>European Commission. (2026b). <em>Sector-specific guidance for high-risk AI systems: Energy, mobility, manufacturing</em>. AI Office draft, December 2026.</p>
  <p>Hansen, M. T., &amp; Haas, M. R. (2001). <em>Competing for attention in knowledge markets</em>. Administrative Science Quarterly, 46(1), 1–28.</p>
  <p>McKinsey &amp; Company. (2025). <em>The state of AI in 2025: Global Survey</em>. McKinsey Global Institute.</p>
  <p>OECD. (2026). <em>AI and the labour market: Exposure, augmentation and displacement</em>. OECD Publishing, Paris.</p>
  <p>Ocasio, W. (1997). <em>Towards an attention-based view of the firm</em>. Strategic Management Journal, 18(S1), 187–206.</p>
  <p>Robertson, I. H., Manly, T., Andrade, J., Baddeley, B. T., &amp; Yiend, J. (1997). <em>"Oops!": Performance correlates of everyday attentional failures in traumatic brain injured and normal subjects</em>. Neuropsychologia, 35(6), 747–758.</p>
  <p>Teece, D. J. (2007). <em>Explicating dynamic capabilities: The nature and microfoundations of (sustainable) enterprise performance</em>. Strategic Management Journal, 28(13), 1319–1350. https://doi.org/10.1002/smj.640</p>
  <p>Transitions Lab. (2026a). <em>Europe picked ten strategic sectors for AI. They're adopting it slowest</em>. <a href="/insight-ten-winners-slowest">transitionslab.org/insight-ten-winners-slowest</a></p>
  <p>Van den Steen, E. (2017). <em>A formal theory of strategy</em>. Management Science, 63(8), 2616–2636. https://doi.org/10.1287/mnsc.2016.2474</p>
  <p>Zahra, S. A., &amp; George, G. (2002). <em>Absorptive capacity: A review, reconceptualization, and extension</em>. Academy of Management Review, 27(2), 185–203.</p>
</div>

---

*Suggested citation: Transitions Lab Research Team. (2026). <em>Absorbing, not deploying: Why Europe's ten strategic sectors are the slowest AI adopters, and what the absorption gap is actually made of</em>. Transitions Lab Working Paper No. 05. Transitions Lab, Delft. transitionslab.org/paper-ai-05-absorbing-not-deploying*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0).*
