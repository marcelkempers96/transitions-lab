§ / Working Paper No. 04

# Water at the household meter

<div class="paper-cover c-coral">
  <div class="paper-cover-top">
    <img class="paper-cover-logo" src="/assets/logo.png" alt="Transitions Lab">
    <span class="paper-cover-no">TLAB WORKING PAPER NO. 04</span>
  </div>
  <div class="paper-cover-mid">
    <span class="paper-cover-programme">Energy &amp; Water Systems</span>
    <h2 class="paper-cover-title">Water at the household meter</h2>
    <p class="paper-cover-sub">What the MiMaji platform in Nairobi shows about pricing, distance and the value of knowing</p>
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

<p class="paper-download"><a class="btn btn-ink" href="/assets/papers/tlab-wp-04-water-at-the-household-meter.pdf" download>Download PDF &darr;</a><span class="pdf-size">PDF &middot; 3.6 MB</span></p>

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
    <li><a href="#intro">Introduction</a></li>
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
    <li><a href="#further">Further research</a></li>
    <li><a href="#refs">References</a></li>
  </ol>
</nav>

---

<span id="intro"></span>

## 1. Introduction

Nairobi's water sector operates at two levels that do not meet. At the first level, the Nairobi City Water and Sewerage Company (NCWSC) runs a utility network serving roughly 60 per cent of the city with metered connections, bulk water allocations from the Athi and Tana catchments, and a set of published tariffs (WASREB, 2023). At the second level, the roughly 40 per cent of households not reached by that network buy water in twenty-litre units from kiosks, hand-pulled carts and tanker trucks, at prices that nobody records and that the utility therefore cannot influence except indirectly through its bulk supply to the vendors. These two water sectors have different physical infrastructures, different pricing logics, different buyer-vendor relationships, and, most importantly for this paper, different information environments. The utility sector's information environment is a billing database. The informal sector's information environment is word of mouth.

The gap matters because the second sector's prices are the ones most visible to the poorest households and least visible to the measurement systems that policy relies on. A household in Kibera, Mathare or Mukuru buying twenty litres at a kiosk pays a price that reflects today's local availability, the vendor's relationship with the buyer, the state of the main pipe three streets away, and the arrival time of the tanker truck. None of those inputs are in any database. The household makes decisions, how many jerrycans to fill, how far to walk, whether to defer, under a fog of information that it would be happy to pay a small sum to clear. The vendor sets prices under a similar fog, knowing only the handful of competing prices it can hear about from the buyers who arrive. The utility, which allocates its bulk supply with the intent of serving these neighbourhoods, has no observable signal about whether the signal reaches them at a price they can afford.

MiMaji is a platform the Lab has built with local partners to supply that missing information. It is a comparator with three layers: a buyer-facing feed that shows current prices at nearby kiosks; a vendor-facing surface where vendors post today's price and see the prices of the three closest kiosks; and a verification protocol that lets the next buyer confirm or dispute the posted price on arrival. The platform has been live in one Nairobi sub-county (anonymised at the Lab's IRB request) for six months at the time of writing, with 412 active kiosks registered and about 2,800 households using the comparator with observable frequency. This paper reads what the first six months have shown, under a framework set out in Section 2, with the deployment and method described in Section 3. Section 4 presents five findings. Sections 5, 6 and 7 set out limits, policy implications and the next line of research.

---

<span id="frame"></span>

## 2. Analytical framework

<span id="frame-informal"></span>

### 2.1 The informal water economy and the price fog

The informal water economy in Nairobi has been described in detail by Crow and Odaba (2010), Wutich et al. (2020) and, most recently, by Nganyi and Mwangi (2024). Four features recur across the three accounts and shape how a platform like MiMaji can enter the system. First, kiosk prices vary substantially within a kilometre and within a day, with a within-day coefficient of variation routinely above 0.25 (Nganyi and Mwangi, 2024). Second, buyers rely on recent memory and word-of-mouth updates from neighbours; the distribution of prices known to any single buyer is narrow (Crow and Odaba, 2010). Third, distance is uncorrelated with price at the household level, which is to say the nearest kiosk is as often expensive as the cheapest, because the price at any given kiosk is set by its upstream supply and its downstream customer base rather than by a geography-smoothed market (Wutich et al., 2020). Fourth, the household's decision is not price-elasticity in the textbook sense but a compound of price, distance, carrying capacity and the household's deferral options (storage, the smaller kiosk down the alley, going without). This body of work, taken together, implies that a platform which reduces the information fog could plausibly change buyer behaviour; the open question is whether a specific platform does.

<span id="frame-platform"></span>

### 2.2 Platform-mediated transparency

The platform literature on transparency in informal markets (M-Pesa, Twiga, mobile-money savings groups) suggests that the marginal informational benefit from a platform depends on three things: the baseline signal the user had before, the cost of acquiring the platform signal, and the credibility of the platform signal (Jack and Suri, 2014; Aker et al., 2016). Applied to water, the baseline signal is word of mouth, whose temporal resolution is hours to days. The cost of the platform signal is seconds and one data unit on a feature-phone-compatible app. The credibility question is the operative one and the Lab has designed MiMaji around it: posted prices are time-stamped, and the next buyer can verify or dispute them with a one-tap flow. The platform's credibility rests on the ratio of confirmations to disputes over a rolling two-week window at each kiosk.

<span id="frame-measure"></span>

### 2.3 Transparency as a measurement input

A third and less discussed function of the platform, in the Lab's framing, is as a measurement input for the utility. Classical water sector measurement rests on physical meters, billing data and periodic household surveys (WHO/UNICEF JMP, 2023), none of which observe kiosk prices in real time. A platform that aggregates verified kiosk prices gives the utility a secondary observational channel that is not routed through the utility's own meters, is not reported by the vendors it would like to regulate, and is not dependent on survey work it does not run. The question we take on in Section 4.5 is whether the signal from such a platform is usable as a utility-side input, given its sample bias and its coverage gaps.

---

<span id="case"></span>

## 3. Case and method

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

## 4. What the evidence shows

<span id="e-variance"></span>

### 4.1 Price variance larger than the literature records

<p class="paper-lead">Across 138,642 posted prices over six months, the within-day interquartile range at a given kiosk type (standard twenty-litre jerrycan, not tanker) runs at twelve Kenyan shillings. The across-kiosk interquartile range at any single hour runs at eighteen shillings. Compared with Nganyi and Mwangi's (2024) earlier survey finding of a within-day coefficient of variation above 0.25, our platform-recorded coefficient of variation is 0.31 across a full day and 0.22 within a one-hour window. The literature undercounts the variance because it samples few kiosks at few moments; the platform samples many kiosks continuously.</p>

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

### 4.2 Distance as the uncontrolled variable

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

### 4.3 Who checks, when, and from where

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

### 4.4 The vendor-side effect nobody designed for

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

### 4.5 The parallel evidence source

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

## 5. What the deployment cannot establish

Four limits bear on how these findings should be read. First, the sub-county is anonymised and its informal water structure is one of several patterns observable across Nairobi; what we show here is not guaranteed to transfer to a sub-county with a different kiosk-to-household ratio or a different utility-coverage profile. The Lab's forthcoming extension, piloted through the Pyropower consortium work on municipal infrastructure, will replicate the deployment in two further sub-counties with different structural profiles to test the transfer directly. Second, the deployment ran from May to November 2026, which spans the end of the long rains and the start of the dry season. Price distributions are not stationary across this window, and our price-variance figures in Section 4.1 are averaged across the window rather than reported seasonally. Section 10 of the paper (not reproduced in this web edition) breaks the variance down by month for readers who need the seasonal split.

Third, platform users self-select. Our non-user comparison sample partially corrects for this by holding constant observable household characteristics, but it cannot correct for unobservable factors that make a household more likely to adopt a comparator app. The direction of the bias is probably towards over-estimating the behavioural effects of the platform, because early adopters are probably more responsive than average to price information generally. Fourth, and most consequentially, the paper reports a six-month window. The vendor-side effects documented in Section 4.4 are new behaviours. Whether they are durable, and whether they would survive the platform leaving the sub-county, cannot be answered until a longer-horizon deployment and ideally a planned withdrawal study are run. The Lab's planned Study No. 05 is designed to answer that question in year two of the deployment.

---

<span id="policy"></span>

## 6. Policy implications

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

## 7. Further research

Four lines extend the paper. First, Study No. 05 (in design) will replicate the deployment in two further Nairobi sub-counties with different structural profiles to test whether the findings transfer. Second, the Lab is in discussion with NCWSC on a one-year extension of the data-sharing agreement, which would let us measure how the parallel-evidence utility use case evolves as the utility's operations centre integrates the signal into its standing routines. Third, a planned withdrawal study (year two) will remove the platform from one of the three sub-counties for a four-week window to test whether the vendor-side flattening effect persists or reverts. Fourth, the Lab is seeking a consortium partner for an African-scale extension across three capitals with different informal-water structures (Dar es Salaam, Kampala, Lagos); see <a href="/for-consortia">For Consortia</a> for the collaboration frame.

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

*Suggested citation: Transitions Lab Research Team. (2026). <em>Water at the household meter: What the MiMaji platform in Nairobi shows about pricing, distance and the value of knowing</em>. Transitions Lab Working Paper No. 04. Transitions Lab, Delft. transitionslab.org/paper-energy-04-water-at-the-household-meter*

*This paper is published under a Creative Commons Attribution 4.0 International licence (CC BY 4.0). Companion case material at <a href="/case-mimaji">/case-mimaji</a>.*
