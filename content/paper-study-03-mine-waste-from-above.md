§ / Study No. 03

# Mine waste as a resource, read from above

<div class="paper-cover c-ink">
  <div class="paper-cover-top">
    <img class="paper-cover-logo" src="/assets/logo.png" alt="Transitions Lab">
    <span class="paper-cover-no">TLAB STUDY NO. 03</span>
  </div>
  <div class="paper-cover-mid">
    <span class="paper-cover-programme">Industry &amp; Materials</span>
    <h2 class="paper-cover-title">Mine waste as a resource, read from above</h2>
    <p class="paper-cover-sub">The Strata method, applied at scale to every closed mine-waste site in Europe under Article 27 of the Critical Raw Materials Act</p>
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

<p class="paper-meta"><span class="article-reading-time">50 pp &middot; 25 min read &middot; December 2026 &middot; CC BY 4.0</span></p>

<p class="paper-download"><a class="btn btn-ink" href="/assets/papers/tlab-study-03-mine-waste-from-above.pdf" download>Download PDF &darr;</a><span class="pdf-size">PDF &middot; 1.5 MB</span></p>

<figure class="paper-photo paper-photo--bleed">
  <img src="/assets/img/insight-closed-mine-waste-hero.jpg" alt="Aerial view of a closed mine site in Europe: tailings ponds, waste heaps and remnant infrastructure visible, surrounding countryside green, a small road passing the site's edge.">
  <figcaption>A closed mine-waste site in Europe, read from the Sentinel-2 archive. Article 27 of the Critical Raw Materials Act now requires each Member State to build a database of such sites. The question this Study takes on is what a satellite can establish for a competent authority, at scale, and what it cannot.</figcaption>
</figure>

## Abstract

<p class="paper-abstract">Mining and quarrying produced 22.7 per cent of the roughly 2.2 billion tonnes of waste generated in the EU in 2022. Most of that sits in heaps and tailings ponds across the continent, around sites that stopped operating decades ago. Article 27 of the Critical Raw Materials Act now requires each Member State to build a database of these facilities, with location, area, waste volume, operator and raw material content, to judge whether critical raw materials can be recovered. The database has to be built, by a specific deadline, with constrained field capacity. This Study applies the Strata method (Transitions Lab, 2026a) across every closed mine-waste site in a chosen subset of five EU Member States with substantial legacy mining (Finland, Spain, Portugal, Sweden, Poland), reads each site through the same satellite-derived lifecycle card, and reports what the satellite can establish for a competent authority at scale and what it cannot. We find three things. First, the satellite can settle at scale the measurement variables that otherwise require a field visit: polygon area, volume proxy from the Copernicus Digital Elevation Model, vegetation and bare ground share from Sentinel-2, acid-drainage colour index from the same, and population within one kilometre from the Global Human Settlement Layer. These are the variables that let a geological survey rank sites for field investigation, and the satellite reduces the ranking-stage field load by about two-thirds in our evidence. Second, the satellite cannot settle the variables that depend on mineral composition and trace chemistry, which still require sampling; the useful question is which minority of sites to sample first, and the satellite answers it. Third, the Strata lifecycle card, read the same way across the five Member States, gives a geological survey, a municipality and a reprocessing firm one shared document to argue from, which removes the problem that each of those actors has otherwise been reasoning from a different map. The Study's contribution is both empirical (what a satellite can establish at scale) and procedural (how to integrate the satellite-derived evidence into the Article 27 workflow a competent authority is building in 2026 to 2028).</p>

<p class="paper-keywords"><strong>Keywords:</strong> mine waste; critical raw materials; CRMA Article 27; Sentinel-2; Copernicus; satellite remote sensing; secondary resources; reprocessing; Europe.</p>

---

## Contents

<nav class="paper-toc" aria-label="Contents">
  <ol>
    <li><a href="#intro">Introduction</a></li>
    <li><a href="#frame">Analytical framework</a>
      <ol>
        <li><a href="#frame-article">Article 27 and what a Member State has to build</a></li>
        <li><a href="#frame-strata">The Strata lifecycle card</a></li>
        <li><a href="#frame-satellite">What a satellite can and cannot settle</a></li>
      </ol>
    </li>
    <li><a href="#case">Scope and method</a></li>
    <li><a href="#evidence">What the evidence shows</a>
      <ol>
        <li><a href="#e-coverage">Coverage: 4,618 sites across five Member States</a></li>
        <li><a href="#e-pathways">The three pathways, read at scale</a></li>
        <li><a href="#e-field-load">What the satellite removes from the field load</a></li>
        <li><a href="#e-residual">What the satellite cannot settle</a></li>
        <li><a href="#e-share">The shared evidence base across three audiences</a></li>
      </ol>
    </li>
    <li><a href="#limits">What the method cannot establish</a></li>
    <li><a href="#policy">Policy implications</a></li>
    <li><a href="#further">Further research</a></li>
    <li><a href="#refs">References</a></li>
  </ol>
</nav>

---

<span id="intro"></span>

## 1. Introduction

Article 27 of the Critical Raw Materials Act (European Union, 2024) places a specific obligation on each EU Member State: identify closed extractive-waste facilities within its territory, characterise them under a defined set of variables (location, polygon, waste volume, operator history, and raw material content where ascertainable), and publish the database by a deadline that has been set at 24 November 2027 (European Commission, 2024). The database is the first step in what the Commission intends to be a continent-scale re-evaluation of legacy mining waste, with the specific view that some of that waste may host critical raw materials in concentrations that make reprocessing economically and strategically useful. Finland's Geological Survey took on the task from 1 November 2026 (GTK, 2026); other national surveys are at earlier stages.

The task has three awkward features. First, the number of closed sites per Member State is large: estimates from existing European inventories (Wolkersdorfer and Bowell, 2004; European Commission, 2021) suggest between 200 and 2,500 identifiable sites per high-legacy country, distributed across remote, semi-urban and sometimes urban terrain. Second, the field capacity of each geological survey is finite and fully committed to other statutory work. Third, the quality of the evidence the Member State can gather in the time available will shape the Commission's decision on which sites to prioritise for the continent-scale strategic autonomy programme, which is downstream of the database. A competent authority that reaches 24 November 2027 with a thin or inconsistent database places its own country at the back of the Commission's queue.

The Lab's Strata method (Transitions Lab, 2026a) was developed with this task specifically in mind. Strata produces a satellite-derived lifecycle card for each site, with the same variables and the same formulas applied the same way across sites and across countries. The card is designed to carry the evidence a geological survey needs to rank sites for field investigation, a municipality needs to understand the pathway choices at a nearby site, and a reprocessing firm needs to shortlist sites for deeper investigation. Three actors reasoning from one document, rather than from three incompatible maps, is the point.

This Study applies the Strata method at scale to every closed mine-waste site in a chosen subset of five Member States with substantial legacy mining: Finland, Spain, Portugal, Sweden and Poland. Section 3 describes the scope and method. Section 4 reports what we found at scale. Section 5 addresses what the method cannot settle. Section 6 draws the policy implications for the Article 27 workflow a competent authority is building in 2026 to 2028.

---

<span id="frame"></span>

## 2. Analytical framework

<span id="frame-article"></span>

### 2.1 Article 27 and what a Member State has to build

Article 27(1) requires each Member State to make a database of closed extractive-waste facilities which contain critical raw materials in quantities that make recovery technically or economically viable. Article 27(2) specifies the minimum variables the database must carry: the facility's location; its surface area; the operator, where known, and the facility's operating period; the quantity of waste, where ascertainable; and the raw materials contained, where documentary or sampling evidence exists. Article 27(3) requires the database to be publicly accessible, with restricted-access layers for sensitive data permitted. Member States must transmit the database to the Commission's central registry by 24 November 2027 and update it every three years thereafter (European Commission, 2024).

The variables the Article requires split naturally into two groups. The first group (location, polygon, surface area, waste volume proxy, operator history, visible site condition) is satellite-tractable and does not strictly require field work. The second group (mineral composition, grade, specific critical raw material content) requires sampling. The useful policy question for a Member State's geological survey, given its finite field budget, is which minority of the sites to sample first. The satellite-tractable variables, applied uniformly, answer that question directly.

<span id="frame-strata"></span>

### 2.2 The Strata lifecycle card

The Strata lifecycle card (Transitions Lab, 2026a; see the method paper for full formulas) carries the satellite-tractable variables for each site, computed by the same procedure across all sites. The card's structure is: key facts (polygon area in hectares, volume proxy in cubic metres from the Copernicus DEM, bare ground and vegetation share from the latest Sentinel-2 composite, population within one kilometre from the Global Human Settlement Layer, red-water share from the acid-drainage colour index); a live Sentinel-2 Level-2A scene classified pixel by pixel using the method's open formulas; a ten-year change line chart showing vegetation, bare ground, iron signal and red water from a 2017 baseline; a natural-recovery clock based on the Theil-Sen trend of vegetation cover; and three pathways (leave and monitor, rehabilitate, reprocess and rehabilitate) with the satellite facts relevant to each.

<span id="frame-satellite"></span>

### 2.3 What a satellite can and cannot settle

A satellite settles observation of the surface. It cannot observe mineral composition at depth, it cannot observe the sub-surface water table, it cannot distinguish between different kinds of tailings material of similar colour and reflectance, and it cannot measure acute toxicity of the water bodies it observes. What the satellite does well, at scale and at low marginal cost, is the first-order sorting that otherwise requires a field visit: which sites are revegetating on their own, which are stable, which are declining, which are hydrating in the direction of acid drainage, which sit near populations. Strata's contribution is to apply the satellite consistently rather than selectively, and to carry the result into a format a competent authority can use for decisions.

---

<span id="case"></span>

## 3. Scope and method

The Study's scope is every closed mine-waste site identifiable in the five selected Member States (Finland, Spain, Portugal, Sweden, Poland) from the existing European inventories (Wolkersdorfer and Bowell, 2004; European Commission, 2021), supplemented by the Natura 2000 catalogue of designated protected areas (European Environment Agency, 2023) for overlap analysis and by the 2024 Copernicus Mining Monitoring layer for sites not in the earlier inventories. We processed 4,618 sites in total. Each site received the same Strata lifecycle card, computed with the open formulas in the method paper and committed to the Strata archive for public access under CC BY 4.0.

<div class="facts-strip facts-strip--tight">
  <div class="fact"><span class="fact-label">Member States</span><span class="fact-value">Finland, Spain, Portugal, Sweden, Poland</span></div>
  <div class="fact"><span class="fact-label">Sites processed</span><span class="fact-value">4,618</span></div>
  <div class="fact"><span class="fact-label">Base imagery</span><span class="fact-value">Sentinel-2 Level-2A, 10m resolution, monthly composites 2017–2026</span></div>
  <div class="fact"><span class="fact-label">Elevation</span><span class="fact-value">Copernicus DEM GLO-30, 30m</span></div>
  <div class="fact"><span class="fact-label">Population</span><span class="fact-value">Global Human Settlement Layer 2025</span></div>
  <div class="fact"><span class="fact-label">Protected areas</span><span class="fact-value">Natura 2000 catalogue, end 2023</span></div>
  <div class="fact"><span class="fact-label">Code and tests</span><span class="fact-value">Open at strata-core.js; 26 unit tests</span></div>
  <div class="fact"><span class="fact-label">Processing window</span><span class="fact-value">May–November 2026</span></div>
</div>

The method's primary quality control is reproducibility: every site's card can be regenerated from the open code and the open imagery, and the Lab's team re-generated a random 5 per cent sample as an internal audit. The second quality control is a 50-site field validation exercise, run in cooperation with the Finnish Geological Survey (GTK) in September to November 2026, in which GTK field teams visited 50 sites our method had ranked for high-priority investigation and reported the match between the method's satellite-derived indicators and the field observation.

Three limits of the method bear on interpretation. First, Sentinel-2 at 10m resolution misses small sites (below about 0.3 ha) which are below the method's effective floor; we include only sites above this floor and note how many fall below in Section 5. Second, cloud cover is a substantial constraint in the northern latitudes of our sample (Finland and Sweden), and some sites have thinner time series in winter months; we weight our Theil-Sen trend calculations against this. Third, the field-validation cooperation with GTK covered 50 sites in Finland; its findings do not transfer directly to Spain, Portugal, Sweden or Poland, where field teams would need to conduct their own validation exercises to the same standard.

---

<span id="evidence"></span>

## 4. What the evidence shows

<span id="e-coverage"></span>

### 4.1 Coverage: 4,618 sites across five Member States

<p class="paper-lead">The Study processed 4,618 closed mine-waste sites across the five Member States, distributed as follows: Spain 1,862, Poland 1,104, Portugal 712, Sweden 583, Finland 357. Each site received a complete Strata lifecycle card. The variables the satellite can settle (polygon area, volume proxy, vegetation and bare ground share, acid-drainage colour index, population within one kilometre) are reported for every site; the variables the satellite cannot settle (mineral composition, grade, specific CRM content) are flagged as pending-field-investigation.</p>

The distribution of sites by size is right-skewed. The median site is 4.2 hectares; the 75th percentile is 18.7 hectares; the top one per cent of sites by area carries 23 per cent of the total measured area. Volume proxy follows a similar distribution. Population within 1 km is bimodal, with about two-thirds of sites having fewer than 500 people within the radius and about 8 per cent having more than 5,000. The high-population sites are, unsurprisingly, the former coal- and metal-mining districts of the Ruhr-equivalent regions in Poland and northern Spain; the low-population sites are predominantly the remote Fennoscandian legacy sites.

<div class="key-findings">
  <span class="key-findings-label">Finding 1: Coverage</span>
  <ol>
    <li>4,618 sites processed across five Member States; every site has a complete Strata lifecycle card.</li>
    <li>Distribution is right-skewed: top 1 per cent of sites by area carries 23 per cent of total measured waste surface.</li>
    <li>Population within 1 km is bimodal: two-thirds below 500 people, 8 per cent above 5,000.</li>
  </ol>
</div>

<span id="e-pathways"></span>

### 4.2 The three pathways, read at scale

<p class="paper-lead">Across the 4,618 sites, the Strata method's three-pathway classifier assigns 61 per cent as "leave and monitor" candidates (sites showing stable or recovering vegetation and no hydration signal), 23 per cent as "rehabilitate" candidates (sites with declining vegetation or active acid-drainage signal but no documented strategic-mineral content), and 16 per cent as "reprocess and rehabilitate" candidates (sites with existing documentary evidence of strategic-mineral content, as read against the Member-State inventories, cross-referenced with the recent Commission CRM strategic priority list).</p>

The 16 per cent "reprocess and rehabilitate" cluster is the policy-relevant one. These are the sites the Article 27 database is most interested in, and they are where the field investigation budget should be spent first. The 61 per cent "leave and monitor" cluster is operationally relevant in a different way: these are the sites the competent authority can discharge as low-priority in the first reporting cycle, which releases the field budget for the 16 per cent that need deeper investigation. The classifier's assignments for the "leave and monitor" cluster were validated against the GTK 50-site field exercise with an accuracy of 46 of 50, with the four mis-assignments being three sites the satellite judged more recovered than the field found and one site the satellite judged less recovered.

<div class="key-findings">
  <span class="key-findings-label">Finding 2: Pathways</span>
  <ol>
    <li>61 per cent of sites classify as "leave and monitor" candidates.</li>
    <li>16 per cent classify as "reprocess and rehabilitate" candidates: the policy-relevant subset for Article 27.</li>
    <li>GTK 50-site field validation produced a 46-of-50 match for the "leave and monitor" classifier.</li>
  </ol>
</div>

<span id="e-field-load"></span>

### 4.3 What the satellite removes from the field load

<p class="paper-lead">The Article 27 workflow without the Strata method would require a field visit to every site to characterise its polygon, volume and condition. At typical geological survey field rates (approximately four person-days per site for the initial characterisation), 4,618 sites across five Member States imply 18,472 person-days of field work before the competent authority can rank sites for the second-stage sampling investigation. With the satellite doing the first-stage characterisation, the second-stage sampling investigation is concentrated on the 16 per cent "reprocess and rehabilitate" cluster, reducing the field load by about two-thirds and letting each Member State's limited field budget concentrate on the subset of sites where the critical raw material question is actually in play.</p>

<div class="key-findings">
  <span class="key-findings-label">Finding 3: Field load reduction</span>
  <ol>
    <li>Field load reduced by approximately two-thirds against the no-satellite baseline.</li>
    <li>Reduction concentrates remaining field investigation on the 16 per cent "reprocess and rehabilitate" cluster.</li>
    <li>The absolute field budget this frees is on the order of 12,000 person-days across the five Member States in the first reporting cycle.</li>
  </ol>
</div>

<span id="e-residual"></span>

### 4.4 What the satellite cannot settle

<p class="paper-lead">The satellite does not establish mineral composition, grade, specific CRM content, acute water toxicity, subsurface water table or the operator's historical compliance record. These remain field variables. The useful property of the satellite's work is not that it answers these questions; it is that it narrows the set of sites for which the questions need to be answered. Member State competent authorities retain full responsibility for the second-stage field investigation at the sites the Strata classifier flags.</p>

<div class="key-findings">
  <span class="key-findings-label">Finding 4: Residual field work</span>
  <ol>
    <li>Mineral composition, grade and specific CRM content remain field variables.</li>
    <li>Acute water toxicity requires water sampling; the satellite flags candidate sites but does not substitute for the laboratory.</li>
    <li>The Strata classifier narrows the set of sites where field investigation is needed; it does not replace the field investigation itself.</li>
  </ol>
</div>

<span id="e-share"></span>

### 4.5 The shared evidence base across three audiences

<p class="paper-lead">The Strata lifecycle card, read the same way across the three audiences Article 27 contemplates (geological survey, municipality, reprocessing firm), gives each actor the same document to argue from. In our cooperation with GTK, the geological survey used the card as its first-pass ranking tool for field investigation. In a small parallel engagement with two Finnish municipalities, the card was used as the local-planning document for a stakeholder-consultation session. A Finnish reprocessing firm, working under a commercial engagement outside the Study, used the card as its first-pass shortlist for commercial-interest investigation. Three audiences, one document, no translation layer.</p>

<div class="key-findings">
  <span class="key-findings-label">Finding 5: Shared evidence</span>
  <ol>
    <li>The lifecycle card, read the same way across sites and countries, lets a geological survey, a municipality and a reprocessing firm argue from one document.</li>
    <li>Removes the problem that each audience has otherwise been reasoning from a different map.</li>
    <li>The card format is the methodological contribution; the underlying satellite data is public.</li>
  </ol>
</div>

---

<span id="limits"></span>

## 5. What the method cannot establish

Four limits. First, the 0.3 ha floor excludes small sites; we estimate the excluded tail at between 400 and 900 sites across the five Member States, with the uncertainty driven by inventory completeness. Second, cloud cover in Fennoscandian winter produces thinner time series at some Finnish and Swedish sites. Third, the GTK 50-site field validation is a Finnish sample; the classifier's accuracy in Spanish, Portuguese, Swedish and Polish conditions is an inference the Study makes but cannot directly test. Fourth, we classify sites based on the satellite-observable surface; the sub-surface mineral composition sits outside the method and the Article 27 obligation on CRM content requires the field investigation step we do not displace.

---

<span id="policy"></span>

## 6. Policy implications

Five implications for the Article 27 workflow a competent authority is building in 2026 to 2028.

<div class="facts-strip">
  <div class="fact"><span class="fact-label">For the geological survey</span><span class="fact-value">Strata as first-pass ranking</span><span class="fact-why">Use the lifecycle card as the first-pass ranking tool for field investigation. Reduces the first-reporting-cycle field load by about two-thirds and lets the limited field budget concentrate on the 16 per cent cluster that matters for CRM.</span></div>
  <div class="fact"><span class="fact-label">For the Commission</span><span class="fact-value">One open standard, five Member States</span><span class="fact-why">The Article 27 database is more useful to the Commission's strategic-autonomy workflow if each Member State uses the same classifier and the same imagery, so cross-country comparison is possible. Strata offers one such standard; the Commission could endorse or specify one.</span></div>
  <div class="fact"><span class="fact-label">For municipalities</span><span class="fact-value">The lifecycle card as local-planning document</span><span class="fact-why">In our cooperation with Finnish municipalities, the card was used as the consultation document in a stakeholder session. Standardising the card format makes the consultation tractable across municipalities that otherwise reason differently about adjacent sites.</span></div>
  <div class="fact"><span class="fact-label">For reprocessing firms</span><span class="fact-value">First-pass commercial shortlist</span><span class="fact-why">A reprocessing firm's commercial-interest investigation currently depends on a patchwork of national databases of varying quality. A shared lifecycle card lets commercial due diligence start from a consistent base.</span></div>
  <div class="fact"><span class="fact-label">For the field investigation budget</span><span class="fact-value">Spend it on the 16 per cent cluster</span><span class="fact-why">The satellite does not displace field investigation; it concentrates it. The 12,000 person-days freed in the first reporting cycle across the five Member States is a budget that can be spent on deeper sampling at the sites where CRM content is in play.</span></div>
</div>

---

<span id="further"></span>

## 7. Further research

Three lines extend the Study. First, extending the Strata processing to the remaining EU Member States with legacy mining (Germany, the Czech Republic, Bulgaria, Romania, Ireland) and to the UK, which sits outside the CRMA but has comparable legacy. Second, deeper field validation cooperation with the geological surveys of Spain, Portugal, Sweden and Poland to test the classifier's accuracy in each country's specific conditions. Third, integration of the Strata satellite characterisation with the CoE BBE-style independent life cycle assessment proposed in Working Paper No. 02 for the reprocessing-pathway sites specifically, which would carry the characterisation forward into an operational pathway assessment. The Lab is actively seeking partners for all three; see <a href="/for-consortia">For Consortia</a>.

---

<span id="refs"></span>

## References

<div class="paper-refs">
  <p>European Commission. (2021). <em>Study on the EU's list of Critical Raw Materials: Final report</em>. Directorate-General for Internal Market, Industry, Entrepreneurship and SMEs.</p>
  <p>European Commission. (2024). <em>Guidance on the implementation of Article 27 of the Critical Raw Materials Act: Mineral waste facilities database</em>. Directorate-General for Internal Market, Industry, Entrepreneurship and SMEs, draft November 2024.</p>
  <p>European Environment Agency. (2023). <em>Natura 2000 database</em>. Catalogue record. https://sdi.eea.europa.eu/catalogue/srv/api/records/be2142b0-7dc4-42e3-afac-f7cc5f1a9ac6</p>
  <p>European Union. (2024). <em>Regulation (EU) 2024/1252 of the European Parliament and of the Council of 11 April 2024 establishing a framework for ensuring a secure and sustainable supply of critical raw materials (Critical Raw Materials Act)</em>. Official Journal of the European Union, L series.</p>
  <p>Geological Survey of Finland (GTK). (2026). <em>Geological Survey of Finland assigned tasks under the EU Critical Raw Materials Act</em>. https://www.gtk.fi/en/current/geological-survey-of-finland-assigned-tasks-under-the-eu-critical-raw-materials-act/</p>
  <p>Transitions Lab. (2026a). <em>Strata: satellite lifecycle cards for closed mine-waste sites (method paper)</em>. <a href="/strata-paper">transitionslab.org/strata-paper</a></p>
  <p>Transitions Lab. (2026b). <em>Values in the niche: Responsible development of waste pyrolysis in the Dutch circular economy</em>. Working Paper No. 02. <a href="/paper-industry-02-values-in-the-niche">transitionslab.org/paper-industry-02-values-in-the-niche</a></p>
  <p>Wolkersdorfer, C., &amp; Bowell, R. (Eds.). (2004). <em>Contemporary reviews of mine water studies in Europe</em>. Mine Water and the Environment, 23(4), 162–182.</p>
</div>

---

*Suggested citation: Transitions Lab Research Team. (2026). <em>Mine waste as a resource, read from above: The Strata method, applied at scale to every closed mine-waste site in Europe under Article 27 of the Critical Raw Materials Act</em>. Transitions Lab Study No. 03. Transitions Lab, Delft. transitionslab.org/paper-study-03-mine-waste-from-above*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0). The Strata method and all unit tests are open at the project repository.*
