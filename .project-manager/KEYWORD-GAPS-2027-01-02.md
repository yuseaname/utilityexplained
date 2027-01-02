# Keyword research & gap analysis — utilityexplained.com (2027-01-02)

**Question asked:** what are people searching for that isn't saturated yet, and where are the gaps in the site?

**Headline:** 20 pages worth building, in 8 clusters. The unsaturated space is almost entirely *regulatory and program* queries: the only results are government/utility FAQ pages, UK pages, or legacy pages that read as if an expired credit is still live. No consumer brand ranks for any of them. Several are tied to changes dated 2026–2027, so the window is now. A second tier of cost/comparison pages is winnable with a sharper angle. Ten cost/comparison queries are saturated and should not be built.

## Method (so the numbers can be trusted)

| Step | What | Count |
|---|---|---|
| 1 | Autocomplete harvest: 50 seeds × 20 modifiers × a–z, on Google, Bing and DuckDuckGo (US locale) | **26,134 unique suggestions**, 6,058 corroborated by ≥2 engines |
| 2 | Coverage subtraction: every existing slug/title/keyword (185 pages) | 15,409 on-domain suggestions with no covering page |
| 3 | Demand mining: Reddit (r/AskElectricians, r/personalfinance — the Pullpush service failed on 6 of 8 queries; 100 posts captured), plus a regulatory scan of 2025–2027 rules/programs with primary sources | 21 dated changes; top Reddit thread 249 score / 457 comments |
| 4 | Competition scoring: 58 candidate queries, 8 organic results each, classified by big-brand count, forum count, gov/utility count, exact-title matches, freshness | 18 UNSATURATED, 27 MODERATE, 13 SATURATED |

Scoring rule: **UNSATURATED** = ≤1 big consumer brand and ≤1 exact-title guide in the top 8. Caveat: the search backend under-represents Reddit/YouTube relative to Google (keyless tier; the `ddgs` package was missing), so treat verdicts as directional. A direct calibration on DuckDuckGo matched the agent verdicts on all five queries checked.

## Tier 1 — build now (unsaturated + demand + a 2026–27 hook)

| # | Gap (query in a homeowner's words) | Demand evidence | Competition (top 8) | Why now | Proposed page |
|---|---|---|---|---|---|
| 1 | "Is there still a federal tax credit for a heat pump / AC / water heater / solar / EV charger in 2027?" | 379 corroborated credit/rebate suggestions; searchers still hunt by year (2025 ×16, 2026 ×12, 2024 ×6) | Water-heater credit, EV charger credit, whole-house-fan credit = UNSATURATED (gov pages only); heat-pump/AC/solar = MODERATE (IRS owns it; 2–4 small guides already say "ended") | 25C/25D **ended 12/31/2025** (P.L. 119-21); 30C expired 6/30/2026. ENERGY STAR's page still reads as if the credit is live | **Hub:** `home-energy-tax-credits-2027` (what ended, what replaced it, state/utility rebate stacking, pending bills) + children: water heater, EV charger, whole-house fan. Affiliate: HPWH, smart thermostats |
| 2 | "Smart meter vs normal meter" / "Can I refuse a smart meter, what's the opt-out fee?" | 149 corroborated smart-meter suggestions | vs-normal = UNSATURATED (SERP is all UK/AU); opt-out by state = MODERATE but the existing surveys are 2024-dated | MA rollouts through 2027 ($34/mo Eversource, $26 National Grid), LG&E KY $20 (Jan 2026), RI $20 | `smart-meters-explained` (US) + `smart-meter-opt-out-fees-by-state` |
| 3 | "My rate switched to time-of-use — what are the peak hours now, can I opt out?" | 313 rate/TOU suggestions | UNSATURATED: 8/8 utility/PUC pages, no national guide | Xcel CO default TOU (Nov 2025), Dominion SC from 7/1/2026 **counts weekends on-peak** — barely covered | `time-of-use-opt-out-by-state` |
| 4 | "I got a letter saying my service line is lead or 'unknown' — what do I do, who pays?" | Regulatory; notices landing now | UNSATURATED: 8/8 water-utility FAQs | LCRI compliance date **Nov 1, 2027**; replacement crews follow; $3k–$9k private-side cost varies by utility | `lead-service-line-letter-explained` |
| 5 | "Why did my water bill go up in 2027?" / "What is this stormwater fee?" / "Is LIHWAP still available?" | 235 water/sewer suggestions | All three UNSATURATED (utility rate notices; municipal stormwater pages; gov pages say "no funding" but not "now what") | PFAS/lead-driven hikes (Cincinnati +9.5%/yr, Brooklyn Park sewer +21%); stormwater fees rolling out (Kerrville 1/1/2027, Savannah, Burleson); **LIHWAP unfunded** while stale 2021–23 "it's here" pages still rank | `water-bill-increase-2027`, `stormwater-fee-explained`, `lihwap-ended-water-bill-help` |
| 6 | "Can my landlord charge me for utilities without a separate meter?" / "Average bill for a 1-bedroom apartment" | 258 apartment/renter suggestions; r/Renters | RUBS = MODERATE (SERP skewed to the new CT law); 1-bedroom average = MODERATE with **zero brands** and a $92–$245 spread across niche calculators | CT ban (10/1/2026), CO RUBS law (2026; metering for new buildings 7/1/2027), Alameda ordinance | `rubs-utility-billing-rules-by-state`, `average-utility-bill-1-bedroom-apartment` (EIA RECS + Census AHS, electric-heat vs gas-heat) |
| 7 | "Can I get CARE or FERA if I live alone?" / "LIHEAP vs CARE" / "My PIPP cap is ending" | 200 assistance suggestions | All UNSATURATED (CPUC/utility pages only) | FERA opened to 1–2 person households (2025); **CA PIPP sunsets 2/1/2027** with an 18-month glide path; AMP made permanent (D.26-11-037) | `utility-discount-programs-stacked` (national) + `california-pipp-ending-amp` |
| 8 | "Why is there a $24 flat charge on my PG&E/SCE/SDG&E bill?" | Regulatory | UNSATURATED (utility/regulator explainers only) | Income-graduated fixed charge live on all big-CA IOUs since 3/1/2026 | `california-flat-charge-electric-bill` |
| 9 | "Is my electric meter faulty? How do I test it?" | Reddit: top thread "My power bill is outrageous and my electrician says nothing is pulling enough amps" (249 score, 457 comments); "read my meter"; 2,000 kWh/month posts | UNSATURATED (all UK) | Evergreen; pairs with existing spike/meter pages | `is-my-electric-meter-faulty` |
| 10 | "Why hasn't my gas bill gone down?" (US) | Regulatory + Reddit bill complaints | MODERATE (half the SERP is UK price-cap pages) | EIA STEO 12/2026: residential gas $14.06/Mcf this winter (−4%) while Henry Hub is −33% — the adjustor lag explains the gap | Update `winter-heating-bill-forecast-2026-2027` + a gas-adjustor section, not a new page |

## Tier 2 — winnable with a sharper angle (commercial intent)

| Query | Competition | The angle that wins | Fit |
|---|---|---|---|
| Water heater cost 40/50 gallon installed | MODERATE: Fixr buried at #7, top 6 are small sites | Real posted prices by fuel type (gas/electric/HPWH) + the DOE 2029 standard + utility rebate hook | Affiliate |
| Heat pump water heater vs gas | MODERATE: no Angi/Fixr; ENERGY STAR isn't a comparison | 50-state annual cost at 2027 rates + remaining rebates | Affiliate |
| Furnace cost / condensing furnace 2028 | MODERATE: everyone re-cites Angi | Independent data + what the Dec 2028 95% AFUE rule does to non-condensing sell-through | Affiliate |
| Insulation cost per square foot | MODERATE: nobody has "per square foot" in the title | Exact-title page with R-value-by-type table | Affiliate |
| Smart thermostat installation cost | MODERATE: Fixr #1 is Jan 2025 | C-wire reality + 2027 utility rebates | Affiliate (Nest/Ecobee — registry has Nest) |
| Sump pump cost for crawl space | UNSATURATED-leaning (Fixr at #7, generic) | Separate pump-only / pump+drain / encapsulation scopes | Affiliate (sump battery backup exists) |
| Sump pump vs sewage ejector pump | MODERATE: 8 exact titles but 5 are local plumbers | "How to tell which you have" + code + cost | — |
| Electrician cost to replace a breaker | MODERATE: small contractors; Reddit "did I get scammed, $800" | Price by breaker type + state; the $20 part / $150+ labor explainer; panel-upsell red flags | — |
| Heat pump vs mini split | MODERATE | 2027 installed cost per zone, cold-climate heating cost | Affiliate |
| Central air vs window AC cost | MODERATE | Break-even calc (rooms × years × rate), renter vs owner | Affiliate (window units) |
| Community solar for renters | MODERATE | Renter pitfalls: landlord permission, moving mid-contract, dual billing, state map (NM program 9/2026) | — |
| Propane price lock / pre-buy worth it | MODERATE | 10-winter backtest by region | — |
| Is 2,000 kWh a month normal? | MODERATE: no title targets the number | ~95th percentile; a load checklist that sums to 2,000 | — |
| What uses the most electricity in my house | MODERATE: EIA's data is 2015/2020 | 2026 kWh and dollars at 18.1¢, EV/pool/heat-pump adjustments | — |
| Average sewer bill by state | MODERATE: Angi's #1 is "why is it high" | Dedicated 2026 state table ($14–$135 range shows the gap) | — |
| Average internet bill | MODERATE: sites disagree ($60–$98) | Reconcile BLS vs FCC vs list price | — |

## Saturated — do not build

AC install cost (Fixr×2, HomeAdvisor, Angi, This Old House, Today's Homeowner) · HPWH vs tankless (manufacturers + Angi) · home-energy-rebate trackers (five fresh 50-state trackers) · CA home battery rebate · ConnectedSolutions rates · VPP pay comparisons · best EV charging rate · kWh cost by state (7 programmatic clones) · home warranty for HVAC (Forbes, NerdWallet, CR) · EV vs gas calculators · propane price trackers · AC vs air cooler (Bob Vila, Lowes).

## Programmatic (pSEO) opportunities — rule-driven, one template per series

- `smart-meter-opt-out-fee-<state/utility>` — tariff-sourced fees (one-time, monthly, low-income waiver)
- `time-of-use-opt-out-<state>` — allowed / not allowed, lockout rules, deadlines
- `rub-billing-rules-<state>` — RUBS/submeter legality, markup caps, disclosure rules
- `stormwater-fee-<city>` — $/ERU tiers, credits available
- `average-electric-bill-<city>-1-bedroom` — EIA + utility tariff (extends the existing state series, T-027)
- `lead-service-line-<city>` — ownership split, replacement programs, loans

Each row is a claim → every cell sourced; same house rule as the state series.

## Regulatory calendar driving fresh queries (verified against primary sources by the research agent; re-verify at page build)

| Date | Change | Source |
|---|---|---|
| 2025-12-31 | 25C/25D federal credits ended (P.L. 119-21) | irs.gov newsroom FAQ 2025-08-21; Form 5695 (2026) |
| 2026-05-21 / 07-27 | EPA removed the install deadline for pre-2025 R-410A stock | epa.gov/hfcs/regulatory-actions-technology-transitions |
| 2026-05-29 | DOE PN 26-2: HOMES/HEEHR rebates electric-to-electric only | energy.gov/documents/program-notice-26-2 |
| 2026-06-04 (eff. 10-01) | CT: heat/utility surcharges and unmetered charges unenforceable | cga.ct.gov PA 26-113 |
| 2026-07-01 | FCC paused Lifeline voice phase-out to 12/1/2027 | docs.fcc.gov DA-26-651A1 |
| 2026-07-01 | Dominion SC TOU periods start; weekends count as on-peak | dominionenergy.com time-of-use |
| 2026-11-19 | CA: AMP permanent; PIPP ends 2/1/2027 with glide path | CPUC D.26-11-037 |
| 2026-12-30 (2025) | CA SGIP closed to general applicants | CPUC D.25-12-003 |
| 2027-01-01 | Stormwater fees: Kerrville TX; water/sewer hikes Cincinnati, Brooklyn Park, Harrisburg | kerrvilletx.gov; cincinnati-oh.gov memo 2026-11-01 |
| 2027-02-01 | CA PIPP sunset | CPUC D.26-11-037 |
| 2027-04-26 | PFAS: compliance monitoring and CCR reporting begin | epa.gov/sdwa PFAS |
| 2027-07-01 | CO: new buildings must be metered/submetered | leg.colorado.gov HB26-1013 |
| 2027-11-01 | LCRI baseline inventory; lead service line replacement begins | epa.gov LCRI fact sheet 2024-10 |
| 2028-12-18 | 95% AFUE gas furnace standard (under remand) | reginfo.gov RIN 1904-AF71; 91 FR 22477 |
| 2029-05-06 | Consumer water heater standard (HPWH-level UEF) | FR 2024-05-06 |

## Data files

- `data/keywords-2027-01-02/autocomplete-corroborated.json` — 6,058 suggestions seen on ≥2 engines (query → engines)
- `data/keywords-2027-01-02/serp-scores-2027-01-02.json` — the 58 scored queries with verdicts and the agents' competition rows
- `data/keywords-2027-01-02/regulatory-changes-2027-01-02.json` — the 21 dated changes with sources

## Recommendation

Batch 3 = Tier 1, in this order: tax-credit hub (highest demand, stale incumbents, strong affiliate fit) → smart meter + TOU opt-out (one research pass, two pages) → water 2027 cluster (three pages, one research pass) → renters (two pages) → assistance stacking (two pages) → lead-line letter, CA flat charge, meter-faulty (singles). Same method as the summer batches: research first, every number sourced, plates on the B60, gates before push.
