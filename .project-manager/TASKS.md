# TASKS — utilityexplained AdSense Restoration

## T-001: Deepen /blog/ccf-calculator/ (thin-ish ~1,100w)
- Status: Done (2026-11-27, commit ccbdb6e5, live-verified)
- Priority: High
- Milestone: M-001
- Related ACs: AC-002
- Objective: bring article to ≥1,500 words with calculator-adjacent decision content (grounded in existing claims/sources)
- Definition of done: built, gates pass, live word count ≥1,500, updated: advanced
- Verification: gate sweep + live check
- Evidence: body prose 977 → 1,912 words (article-content div only; live words_main 2,586). Added: "Where Each Input Lives on Your Bill" (5-input table), "Compare Two Bills the Right Way" (10 CCF/31 d vs 8 CCF/28 d: 25% raw → 13% per-person-day; 640 gal calendar / 855 real), "What your effective rate tells you" (blended-rate position = Tier-2 usage share, 6/14 = 43%), 2 FAQs. Worked numbers cross-checked against the live calculator headlessly (80 / 84 gal/person/day). Arithmetic machine-verified. `updated: 2026-11-27`.

## T-002: Deepen /blog/how-utility-rates-fees-usage-work-together/
- Status: Done (2026-11-27, commit ccbdb6e5, live-verified)
- Priority: High
- Milestone: M-001
- Related ACs: AC-002
- Objective: same as T-001
- Definition of done: same as T-001
- Evidence: body prose 1,035 → 1,769 words (live words_main 2,409). Structural fix shipped in the same commit: the page was a Next.js-era raw-HTML body whose 4 inline images were `<ContentImage>` JSX remnants rendered as unknown elements — invisible to every visitor since migration (live: 4 `contentimage` tags → 0). Converted body to markdown (23 H3s now enter the TOC), images → `{{< visual >}}` with 4 regenerated house-style plates (nano-banana-2-1, vision-QA PASS, 1536×1024 q72, 32–55 KB). Added: "One number that combines the layers" (all-in rate), "The same usage on three rate shapes" (worked table $160/$164/$176 + $40 fixed), "Why a 20% usage cut never trims 20% off the total" ($200 → $168 = −16%), "The billing-period multiplier" (32/30 d = +6.7%), 1 FAQ, `image_alt`. 21 arithmetic checks pass. `updated: 2026-11-27`.

## T-003: Zero-traffic pages decision (furnace-tune-up-cost-schedule, do-programmable-thermostats, ductless-mini-split)
- Status: **CLOSED 2027-01-01 — not an issue.** Last30 (Dec 2–Jan 1, Rybbit pathname pull, limit 200): furnace-tune-up-cost-schedule 10 sess @32s, do-programmable-thermostats 8 @2s, ductless-mini-split-vs-central-air 7 @0s. The "if still 0" condition fails; no inlinks added.
- Priority: Medium
- Milestone: M-001
- Related ACs: AC-002
- Objective: check current Rybbit traffic; if still 0, add 2-3 contextual inbound links from high-traffic siblings (already linked from 1 sibling each); document action
- Notes: links already exist (verified 2026-11-07); do-programmable got FAQs today; recheck traffic before acting

## T-004: Health-check script + first artifact
- Status: Done (artifacts 2026-11-18, 11-27, 12-19, 12-30; weekly cadence running — status was stale at Backlog)
- Priority: High
- Milestone: M-003
- Related ACs: AC-004
- Objective: adsense-audit/health_check.py — sitemap count, sampled 301 integrity, homepage/pillar 200s, Rybbit 7-day sessions; writes dated JSON artifact
- Definition of done: first artifact in adsense-audit/data/health/
- Notes: weekly cadence; cron local-only — artifacts in repo. 2026-12-30 run: ATTENTION (sitemap 182 vs crawled 179 — the Dec-25 articles had never been live-crawled) → full crawl.py run closed it → HEALTHY 182/182, non-200: 0, FAQ quoted: 0.

## T-005: Record Associates revenue baseline
- Status: Backlog
- Priority: Medium
- Milestone: M-006
- Related ACs: AC-008
- Objective: capture Amazon Associates earnings as of project start (dashboard access needed — ask Edgar or use last reported figure)
- Blockers: Associates dashboard access method

## T-006: Curation wave 2
- Status: Done (2026-11-18, commit 9fb464a2)
- Priority: Medium
- Milestone: M-002
- Related ACs: AC-003
- Objective: second improvement wave (candidates from GROWTH_LOG backlog: top-traffic pages FAQ/answer-first polish, internal-link gaps)
- Definition of done: shipped + gates green + updated dates advanced
- Evidence: 6 worst-engagement top-traffic pages (Rybbit 30d selection); gates green; determinism check vs HEAD; live-verified cache-busted

## T-007: Go/no-go final verification report
- Status: Drafted 2026-11-18 (FINAL-GO-NOGO.md; GO, date-gated ≥Nov 21) — finalize on submission day
- Priority: High
- Milestone: M-004
- Related ACs: AC-005
- Objective: full 174-page sweep + all ACs evidence + GO/NO-GO recommendation to Edgar
- Evidence: 2026-11-18 full crawl all-green; AC-001..004 checked in contract

## T-008: FAQPage JSON-LD double-quotes every question name and answer (site-wide, 150 pages)
- Status: **DONE 2026-12-19 (commit 98b26c72, deployed via CI run 50513477096, live-verified)**
- Priority: Medium
- Milestone: post-submission hygiene
- Objective: decide whether to fix — `themes/adsense-base/layouts/partials/faq-schema-render.html` emits `"name": {{ $faq.q | jsonify }}`, and the live output was `"name":"\"How many gallons is one CCF?\""` — the JSON string's CONTENT carried literal quote characters (same for `acceptedAnswer.text`). Valid JSON, parsed, but Google saw questions wrapped in quote marks on every FAQ page. Pre-existing (present in the Nov-7 baseline build and in untouched articles); NOT introduced by T-001/T-002.
- Root cause: html/template JS-context escaping — `jsonify` returns a plain string, and a bare `{{ }}` inside `<script>` is emitted as an escaped JS string value, so the already-quoted JSON string got quoted again. Same lesson `head.schema.html:171` already documents (`jsonify | safeJS`).
- Fix: `| safeJS` on both `name` and `acceptedAnswer.text` in the partial. Identity diff HEAD vs fixed build: 1,919 files each, exactly 150 changed (all FAQPage pages), 0 files changed outside ld+json blocks.
- Gate (written first, watched fail): `scripts/check_rendered_output.py` parses every ld+json block, walks FAQPage nodes incl. `@graph`, fails on any name/text wrapped in literal quotes AND on any unparseable block. RED on HEAD build: 1,220 defects / 150 pages, 0 unparseable. GREEN on fixed build. Runs in CI ("Verify rendered output") and `npm run verify`. Live side: `adsense-audit/crawl.py` gained a per-page `faq_quoted` field + sweep summary line.
- Verification (live, 2026-12-19 after deploy): full crawl 179/179 — `FAQPage quote-wrapped strings: 0 across 0 page(s)`; 150 FAQPage pages; 610 entities; 0 invalid JSON-LD; origin last-modified = deploy time; cache-busted fetches of 6 pages clean.
- Residual (not fixed, logged as T-010/T-011): the search index has the same double-encoding; 6 of 610 FAQ answers start with a space.

## T-009: GSC duplicate-canonical validation — monitor the drain (no site action)
- Status: Monitoring (opened 2026-11-27 from Edgar's "Excluded by noindex" paste)
- Priority: Low
- Milestone: M-005 (post-submission monitoring)
- Objective: track the Validate-fix queue Edgar started on the "Duplicate, Google chose different canonical than user" report to zero, and confirm every reclassification is an expected terminal state
- Evidence (2026-11-27): 10 supplied examples triaged — 9 tag URLs now "Excluded by noindex" (designed; canonical suppressed since 7b0b92c0; live: `noindex, follow`, no canonical; slash-less forms 301), 1 retired blog slug (why-is-my-electricity-bill-so-high-in-winter → 301 to the indexable pillar; stale noindex from the pre-Nov-18 alias stub, will reclassify as "Page with redirect"). Full retired-slug probe 61/61 → 301, 38/38 destinations 200. "316 pending" = validation queue awaiting recrawl. Artifact: `adsense-audit/data/health/2026-11-27-gsc-triage.json`
- Rules: do NOT re-validate or resubmit (no effect); do NOT re-enable tag indexing mid-validation (D-005 — would recreate the cluster). Close when GSC shows the duplicate report passed validation. Spot-check: weekly health run.
- Unexpected states to escalate: any money/article URL under "Excluded by noindex" that is NOT a retired slug; any retired slug returning 200 or 404; "Duplicate" rows growing rather than shrinking over two weekly checks

## T-010: Search index double-encodes every title/description (same root cause as T-008)
- Status: **DONE 2026-12-31 (commit 589c2928, CI 52896405563, live-verified)**
- Priority: Low (search page has negligible traffic; not a ranking surface) — **upgraded in practice: the `url` field was also quote-wrapped, so search-result hrefs were literal `"quoted"` paths = broken links, not a cosmetic issue**
- Objective: `layouts/_default/search.html:54` emits `{"title":{{ .Title | jsonify }},...}` inside a `<script>` — identical html/template JS-context double-encoding. Built output: `{"title":"\"Furnace Won't Turn On?...\"","desc":"\"..."` on every index entry, so the client-side search index stores literal quote marks around each title/description.
- Fix: each entry now emitted as ONE `dict | jsonify | safeJS` value (house head.schema.html pattern). Gate: `check_rendered_output.py search_index_defects()` — RED on HEAD build (608 defects = 152 entries × 4 fields, incl. url), GREEN after. Identity diff HEAD→fix: exactly 1 of 1,960 files (search/index.html). Live: 152 entries, 0 quoted fields.
- Evidence: build identity diff + live check 2026-12-31 (origin last-modified 03:47 GMT, x-hcdn-cache-status DYNAMIC): /search/ 152 entries, 0 quoted fields.

## T-011: 6 FAQ answers start with a leading space in FAQPage JSON-LD
- Status: **DONE 2026-12-31 (commit 401a0431, same CI run, live-verified)**
- Priority: Low (cosmetic; Google normalizes whitespace)
- Objective: `faq.html` stores `.Inner | markdownify | plainify` — for 6 of 610 answers the plainified text begins with a space. Fix would be `strings.TrimSpace` around the stored value; verify the rendered HTML answer is byte-identical (only the stored copy changes).
- Fix applied as the class fix: `| plainify | strings.TrimSpace` on the stored value. Found the SAME defect at the other end on 2 more pages (trailing space / trailing `\n` on 3 answers: liheap ×2, gas-bill-too-high ×1). Total 9 strings across 3 pages. Identity diff: rendered HTML outside ld+json byte-identical on all 3; live utility-bills-costs-explained: 0 answers with stray whitespace.

## T-012: Re-verify 8 price bands expiring 2026-01-13 (checked 2026-10-30; 75-day auto-expiry)
- Status: **6 of 8 DONE 2026-12-31 (commit af1136ee, CI 52899340913, live-verified); 2 remain open → T-012a / T-012b**
- Priority: High (silent conversion loss on money boxes, incl. the best-clicking product Vue 3 kit)
- Objective: `data/product_prices.yaml` bands for B0C79PNK84 (Vue 3 kit), B08DX6MP8X (Flume 2), B0D5BBYRJM (Nest), B08LN3C7WK (KP115), B0DKGBP38V (Tapo P110M), B0DKZCJYXP (Filtrete), B0HCTNV3BC (flush kit), B0DQLFC3Q6 (Govee 5-pack) all hit 75 days on 2027-01-13 and silently stop rendering.
- Resolved 2026-12-31: desktop `/dp/` still bot-walled (1 probe, 3,781 B page); **the mobile renderer `/gp/aw/d/` with a mobile UA got through for 7 of 8** — prices read from the BUY BOX (active offer row / "New Condition Price"), never from the first `a-offscreen` (those are ad/other-offer rows). Refreshed to `checked: 2026-12-31`, band unchanged: Vue 3 $199.99 (In Stock, ATC); KP115 $14.19 (Only 1 left — caveat stands); Filtrete $53.99; flush kit $59.99; Govee $69.99. **Nest band moved $250–290 → $225–280** ($229.99 new at −18% off $279.99 list; band widened to cover sale + list; prose checked — thermostat comparison lists Nest at "~$220", the "$250 thermostat" is the ecobee column — no prose change). Built: 44 pages changed, product-band spans ONLY (44/44 strip-and-compare); `check_price_bands`: fresh 12 / due-soon 2 / dark 0. Live 04:11 GMT: Nest box reads "$225–280 (our check, Dec 2026)". Raw reads: `adsense-audit/data/price-recheck-2026-12-31.json`.
- Blocker history: Amazon `/dp/` throttled from this IP — 7 of 8 bot-page on 12/30 evening (IP hot from the ARG session). Per standing rule: did NOT loop; no snippet-sourced prices.

## T-012a: Flume 2 (B08DX6MP8X) — RESOLVED 2026-12-31: superseded generation, all 9 pages swapped to Flume 2X (commit b4c6e386, CI 52900654353, live-verified)
- Recheck result: desktop `/dp/` still bot-walled; mobile re-read shows Flume 2 "Currently unavailable" with NO active offer row / no add-to-cart form / no other sellers. The three prices on that page ($269 / $199.87 / $538) were carousel items for OTHER products (Flume F2X, AIWSH shutoff valve, Bluebot) — not offers.
- Vendor read (flumewater.com): current product is the **Flume 2X** at $269, Add to Cart; FAQ "Flume 2X builds on Flume 2 with three upgrades (reinforced parylene coating, upgraded Wi-Fi, up to 5 years on two AA packs)". → Flume 2 is the superseded generation, not a rotation.
- Successor verified at the buy box: **B0FLF5Y2K6 $269.00, In Stock, add-to-cart form, 4.5★** (Amazon mobile) + $269 (vendor). Box copy claims (strap-on, no plumbing, flow + leak alerts, check meter compatibility) hold for the 2X per the vendor.
- Shipped: 10 shortcodes on 9 pages → 2X (2 cart-add boxes now ASIN.1=B0FLF5Y2K6); 2 incidental prose renames; point-sensor tier cell ≈$200 → ≈$269 (2X) + citation kept as dated history with supersession appended; dated editor's note (vendor-verified facts only) on point-sensor + flume-vs-flo. Data: product_prices +B0FLF5Y2K6 ($255–280), B08DX6MP8X marked SUPERSEDED/unused (expires 01-13); product_images 2X → existing model-agnostic illustrative image.
- Verified: identity diff = exactly 9 articles + 31 listing/tag pages; anchor counts unchanged per page; only old-ASIN URL left in the tree = the 1 tagged historical citation; 0 untagged/nested/%!s; bands fresh 13 / due-soon 2 / dark 0; live 04:21 GMT (cart hrefs, rail pick, notes, band). **Near-miss recorded (GROWTH_LOG Entry 35): a variable-reuse bug wrote an ARTICLE into product_prices.yaml during the first write pass — build stayed green, 150 pages lost bands; caught only by `check_price_bands → 0 entries` before commit; restored from HEAD and re-applied.**
- Follow-up → T-018.

## T-018: Refresh the two Flume comparison pages against Flume 2X specs
- Status: **DONE 2027-01-01 (commit 11e8248b, CI 53177370695 green, live-verified)** — see GROWTH_LOG Entry 36
- Objective: `point-sensor-vs-whole-home-water-leak-when-to-upgrade` and `flume-vs-moen-flo-vs-phyn-water-monitors` carry Flume-2-era manufacturer claims — "~95% of residential meters" compatibility, "15 minutes" install, the QA's "(~$200–270)" price — now under a dated editor's note rather than silently transferred. Read the 2X listing + vendor compatibility page once; update the rows/QA to 2X figures where the vendor states them, and keep the note otherwise. Also reconcile the `flume-vs-moen-flo` comparison table header ("Flume 2") once the specs are re-verified.
- Resolved 2027-01-01: vendor reads — flumewater.com/product (2X $269; self-install "under 10 minutes"; "about 95% of residential water meters in the United States"; no monthly fee/subscription direct or via Amazon, partner programs may differ; up to 5 years on two AA packs) + help.flumewater.com 1618594 (incompatible-meter list). Both pages now carry 2X figures where the vendor states them (QA, table headers, install ≈10 min, price $269, FAQ), the incompatible-meter list as a new source [6] on point-sensor, and editor's notes re-dated Jan 1, 2027 stating which figures were re-read vs. which analysis predates the 2X. **Defect fixed en route:** flume-vs-moen-flo claimed "Flume now sells a subscription tier… check plan terms" — contradicted by the vendor FAQ ("No… pay no monthly fees"); replaced with the vendor's statement. The ~95% compatibility claim HOLDS for the current product (vendor states it for Flume generally; Amazon 2X listing says "over 95% of home meters") — kept, attributed.

## T-012b: Tapo P110M 2-pack (B0DKGBP38V) — DONE 2027-01-01 (commit 01f18199, CI 53182471572, live-verified)
- Status: **DONE** — the mobile lane answered on the 2027-01-01 evening probe (18:40 PT; the morning probe was throttled): $19.99 price-to-pay at −17% (list ~$24.09), addToCart widget + FREE delivery block present, no out-of-stock element → band `$12–22 → $19–25`, checked 2027-01-01, 6 pages. Lane re-throttled 6 reads into the T-019 batch (stopped, not looped).
- Lesson: Amazon's mobile page now renders the "apex/reinvent" buy box — no `#availability`, no active-row marker; the price sits in the `data-pricetopay-savings-label` label (or split `a-price-whole`/`a-price-fraction` spans) and the ATC widget is keyed by ASIN. The old reader called all six in-stock products "NO BUYBOX / UNAVAILABLE" — a parser miss is not a verdict (same rule as the 3.7 KB bot page). `amazon_dp_check.py` + `amazon_mobile_batch.py` fixed and verified on the cached bodies.

## T-013: Three pages lost 100% of traffic in 30d — ranking loss, not a site defect (needs GSC positions)
- Status: Blocked — needs owner GSC export (opened 2026-12-31)
- Priority: Medium (≈224 sessions/mo evaporated: how-sewer-charges-work-on-your-water-bill 124→0, why-did-my-water-bill-suddenly-increase 71→0, level-1-ev-charging-cost 29→0; prior window Oct-30–Nov-29 → Nov-30–Dec-30)
- Verified NOT a site defect: live 200, self-canonical, no noindex, in sitemap + llms.txt + inventory, full crawl clean.
- Next action: owner exports GSC Performance for these 3 URLs (clicks/impressions/position, last 90d) → if positions collapsed after the 11/18 canonical/noindex change, inspect query-level; otherwise accept as Bing/DDG reclassification. Do NOT rewrite before the GSC read.

## T-014: Govee leak-detector alarm loudness drifts across pages (100 dB vs 105 dB)
- Status: **DONE 2027-01-01 (commit 11e8248b, live-verified)** — premise corrected: B0DQLFC3Q6 is the GoveeLife Water Leak Detector **1s** (model H5044 gateway + H5059 sensors), NOT the H5054. Vendor's own product JSON (store.govee.com/products/smart-water-leak-detector.js): "105dB customizable alarm", IP67, 5-year battery, Gateway+5 $59.99 direct. The 105 dB pages were right; the two "100dB" boxes (how-to-keep-pipes-from-freezing, how-much-does-dripping-faucet-add-to-water-bill) were the drift → fixed. Built tree: 0 × "100 dB".
- Priority: Low (factual consistency)
- Objective: `how-much-does-dripping-faucet-add-to-water-bill.md` + `how-to-keep-pipes-from-freezing.md` say 100dB; `water-meter-leak-indicator-explained.md`, `why-did-my-water-bill-suddenly-increase.md`, `how-sewer-charges-work-on-your-water-bill.md`, `44-how-to-lower-water-bill.md` say 105 dB "(Govee spec)". Read the GoveeLife H5054 (B0DQLFC3Q6) spec page once and reconcile all six to the vendor figure; the two boxes added 2026-12-31 deliberately state no dB.

## T-015: Read B09BQNYMMM (Kill A Watt replacement) conversion in the January Associates export
- Status: Deferred to January export (opened 2026-12-31)
- Objective: the 12/25 swap replaced P4400 (63 clicks / 0 orders) with the $12.49 "Overall Pick" meter; 6 clicks in its first 5 days. Before propagating the swap to more pages, confirm direct/indirect orders on B09BQNYMMM in the Linked-Product export. Kill A Watt search links elsewhere remain until then.

## T-016: Visual QA of the two new in-feed slots (mobile)
- Status: **DONE 2027-01-01 — resolved with the new Playwright lane** (Clawbrowser removed this session). Live, 390×844: both pages render one `.infeed-slot` in-flow inside `.article-content` directly after a `<p>`, not inside any anchor, 326px wide (water-main-break → Flume 2X; read-a-water-meter → Govee 5-pack); desktop hides the slots and shows the rail (one surface per breakpoint holds). Screenshots: scratch `ue-0101/shots/*-slot-mobile.png`.
- Original objective: confirm the mobile in-feed slot on `/blog/water-main-break-who-pays-what-to-do/` and `/blog/how-to-read-a-water-meter/` renders in-flow at 390px.

## T-017: 14-day readout — answer-first rewrite on 4 winter buyer pages (deployed 2026-12-31)
- Status: Scheduled — read on **2027-01-14** (commit 20d5766f; CI 52897851933 green on rerun; live-verified)
- Pages: `electric-blanket-vs-space-heater-cost` (213 pv/30d @ 9.6s), `best-outdoor-faucet-covers` (90 @ 13.6s), `heat-pump-vs-gas-furnace-savings` (85 @ 16.4s, was 73s on 21 pv), `gadgets-that-lower-utility-bills` (67 @ 13.3s). Diagnosis: traffic 2.5–4.5× via Google's winter wave; the NEW traffic is the low-dwell traffic (water pages on the identical template held 72→96s) → not a template/hero problem; the QAs were (two non-answers, two 200-word walls with 4 exits). `christmas-lights-electricity-cost` deliberately deferred — season over, re-check Nov 2027.
- Change: real answer-first QAs from each page's own cited numbers; money link inside the QA; heat-pump got a jump-row (16 H2s, 0 before); informational links on electric-blanket/outdoor-faucet relocated to a new `## Related Reading` (distinct targets unchanged). Also fixed a 12/25-swap leftover: gadgets prose named "Kill A Watt P4400 … 0.2% accuracy" above a box that is the Emporia plug.
- Method (equal windows hugging deploy, NOT rolling 30d): pre = 2026-12-17→12-30, post = 2026-12-31→2027-01-13. Pull `metric?parameter=pathname` for both windows (dwell, bounce, pv) and `/events/outbound` for the four ASINs (B08K3KHS4D, B0D6XQX1BM, B0D5BBYRJM, B0CLVV7X7Y — lastClicked + counts; baseline: 9 / 4 / 9+9 cart / 0 all-time).
- **KPI = affiliate clicks and pages/session from these pages, NOT raw dwell.** A 10-second reader who now ends on a decision is the goal; dwell may stay low by design. Read any change minus the site trend (last7 +41% WoW as of 12/30; January heating traffic will decay seasonally, so compare pv-corrected click rates, not raw counts).

## T-019: 41 bandless product boxes — product-box ASINs with no `product_prices.yaml` entry (opened 2027-01-01)
- Status: **In progress — 5 of 41 banded 2027-01-01** (commit 01f18199, live-verified): B0FMS2WC9X Thermal Master P1 `$115–130` ($116.10 −10%, list $129; page prose "$116" holds), B07KK81KGJ MAXTID `$9–12` ($9.99 −17%, list $11.99; "ten-dollar fix" holds), B08K3KHS4D Westinghouse queen `$110–120` ($114.99, single read), B000BPCWQY Frost King `$30–35` ($32.54; page says "$33"), B07GJXRZ1V WAYNE ESP25n `$270–350` ($269.99 −22%, list $347.99 — **the page's Quick Answer said "~$350" → corrected to "~$270–350 (list $347.99; $269.99 at our January 2027 check)", `updated` 2027-01-01**). 36 remain bandless; the lane re-throttled after 6 reads. Next at a fresh session opening, in click order: B0F32NMLD8 (Vellure, 10 cart), B0C4G7QVZT (8), B0D6XQX1BM (6), B01LXFFKP4 (5), then B0DT9MC2Z9 / B00C03D01Q (multi-page boxes).
- Priority: Medium (conversion transparency on clicked products; the box and link work, only the price band is missing)
- Finding: 55 distinct ASINs are used in `{{< product-box >}}` shortcodes; only 14 have a registry entry, so 41 render bandless. Ranked by all-time outbound clicks (Rybbit `/events/outbound`, 2027-01-01): B0FMS2WC9X thermal camera 17 (best-thermal-camera, 118 pv @73s), B07KK81KGJ MAXTID under-door 11 + B0F32NMLD8 Vellure sweep 10 cart (best-door-draft-stoppers, 154 pv), B08K3KHS4D electric blanket 10, B0C4G7QVZT 8, B0D6XQX1BM 6, B000BPCWQY 6, B01LXFFKP4 5, B07GJXRZ1V 4, B0DT9MC2Z9 (4 pages, thermostat), B00C03D01Q Moen Flo (4 pages), B0CLVV7X7Y 3, B07HM9S6ZR 3, B0C619YRRM 3, then the 1-click / 0-click tail.
- Method: `scripts/amazon_mobile_batch.py <ASIN…>` (probe first, stop on throttle), read the BUY BOX, then add `band`/`checked`/`source` entries in ONE count-asserted write (see the Entry 35 near-miss rule); `check_price_bands` must report fresh = 19 + N, due-soon 1 (the superseded Flume 2 entry, unused), dark 0. **Parse the YAML in the same script as the write** — on 2027-01-01 a `38"` inside a double-quoted `source:` string broke the file (the build failed loudly on it; fixed before anything shipped).

## T-020: 13 pages suppress the hero but carry no inline figure — they render imageless (opened 2027-01-01)
- Status: Backlog — needs the image lane (owner-gated generation); NOT a flag flip
- Priority: Low–Medium (house bar is 3–7 images per article; these have zero in the body, OG/card thumbnail still works via frontmatter `image:`)
- Finding: `hero_below_answer: true` means "suppress the front-matter hero because the body carries its own inline figure" (template comment). 13 pages have the flag but no `{{< visual >}}`/`<img>` in the body: 24-delivery-charge-vs-supply-charge, 16-budget-billing-level-pay, how-to-read-gas-meter, complete-guide-understanding-utility-bill, 17-what-is-customer-charge (60 pv @25s — the only one with real traffic), water-meter-leak-indicator-explained, 22-minimum-bill, 14-estimated-utility-bill, 20-utility-bill-proration, how-to-lower-electric-bill-without-solar, 09-apartment-utilities-cost, water-service-charge-explained, why-did-my-utility-bill-go-up-this-month. (The other 25 flagged pages do carry inline figures.)
- Options, in order: (a) commission one on-intent plate per page at the decision point (image lane), keep the flag; (b) do nothing until the T-021 visual audit proves the imageless page hurts. Do not remove the flag blind — that re-inserts a full-width eager hero between the TOC and the body on pages the 11/18 wave deliberately calmed.

## T-021: Visual audit of the top real-reader pages — DONE 2027-01-01 (Playwright lane; Clawbrowser removed)
- Status: **DONE** — measured live at 390×844 and 1280×800 on the 10 pages (scratch `ue-0101/t021-audit.json`, screenshots in `ue-0101/shots/`). Findings:
  - **Mobile fold:** the `.qa-box` starts at y ≈ 533–620 of 844 on every page (never fully above the fold; ~4 lines visible), because the header spends ~510–600px before it: breadcrumbs + a **duplicate title crumb** (~40px) + H1 + **three lines of meta chips** (~100px) + the **frontmatter description rendered as a text-lg paragraph (~120px) that restates the Quick Answer**. On first visit the AdSense consent banner covers the bottom ~130px of the fold. Desktop (1280×800): QA starts at 346–386, fully above the fold on only 2 of 10 pages.
  - **Answer-first defects found and FIXED (c72600fa, CI 53180719152, live-verified):** `sudden-spike` (#5 page) never produced `#quick-answer` (heading was `## Quick Answer: Why Did…`) → no box, answer not first; `heat-pump-running-all-day-in-winter`'s `## Quick Answer` held only a legacy in-body TOC list; `afue-vs-seer-vs-hspf-vs-cop` had an unpromoted first block + a stray `## Quick Answer`; `water-service-charge-explained` used `## The quick answer`; `lower-bill-guide`'s box swallowed images/jump-row/intro = 3,231px (now 1,640px). `qa-promote.html` lookup now tolerates `id^=quick-answer`. Lesson: a static grep for `id=quick-answer` matches the longer generated ids — verify `.qa-box` in the live DOM.
  - **CTA contrast:** 15 product/in-feed buttons checked, 0 invisible / 0 low-contrast (dark text on amber) — the invisible-CTA class is not present on UE.
  - **In-feed slots:** see T-016 (resolved).
- Follow-up → **T-023** (above-the-fold design on mobile).
- Original scope: screenshot + DOM at 390px and 1280px on neighbor-stealing (403 pv), water-meter-box (254), gas-bill-too-high (236), who-responsible (226), sudden-spike (211), pilot-light (191), lower-bill-guide (185), door-draft-stoppers (154).

## T-023: Above-the-fold on mobile — DONE 2027-01-01 (commit 3ba72e6c, CI 53183603837, live-verified identical to local)
- Status: **DONE** — description paragraph + author chip + duplicate title crumb (and the separator before it) hidden below 640px via `site-overrides.css` (`@media (max-width:639.98px)`) + two hook classes in `single.html` (`article-desc`, `article-meta-author`). The compiled `tailwind.css` is static and has no `sm:block`, so the override stylesheet is the lane; desktop untouched. **Measured on the 10 audited pages: QA top 533–620 → 327–392px @390 (−206 to −256px); the whole bold answer is above the fold; desktop QA top identical (346/386) with desc/author/crumb still visible; 0 horizontal overflow; breadcrumb reads "Home › Blog" with no dangling chevron.** Live at the origin (18:52:53 GMT): 327 / 392 / 355 on gas-bill, pilot-light, neighbor-stealing. Identity diff over 1,414 HTML files: 789 unchanged, 462 css-link-only (fingerprint + integrity), 163 link + 2 hook classes, 0 other. Screenshots: scratch `ue-0101/shots/t023b-*`. Readout → **T-024**.
- Priority: Medium–High (every real-reader page; the owner's "ultimate-UX on #1 pages" bar)
- Finding (T-021): on 390px the reader scrolls past breadcrumbs, a duplicate title crumb, a 3-line meta row ("Researched by the Utility Explained <Desk>" + dates + "N min read · N sources cited"), and the meta description (text-lg) before reaching the answer.
- Candidate shipped (all three): (a) description hidden below 640px; (b) author chip hidden (the byline at the article's end names the desk); (c) title crumb dropped. Meta row is now 2 lines (date · reviewed / min read · sources).

## T-024: 14-day readout — mobile above-the-fold (T-023, deployed 2027-01-01 18:52 GMT)
- Status: Scheduled — read on **2027-01-15** (one day after T-017; pull both in one Rybbit session)
- Method (equal windows hugging the deploy, NOT rolling 30d): pre = 2026-12-18 → 12-31, post = 2027-01-02 → 01-15. `metric?parameter=pathname` for the 10 audited pages (pv, dwell, bounce) + `/events/outbound` for the ASINs they carry (Tapo P110M, KP115, Flume 2X, Govee 5-pack, MAXTID, Thermal Master); if the pull exposes a device/browser dimension, read mobile-only — the change only exists below 640px.
- **KPI = pv-corrected affiliate clicks and pages/session, NOT raw dwell** (same rule as T-017). Expectation: a few more readers reach the money link; dwell may fall slightly by design (the answer is reached ~250px sooner). Compare minus the site trend; January heating traffic decays seasonally. Revert = delete one media block in `site-overrides.css`.

## T-022: Title lengths on top pages — 61–81 chars (opened 2027-01-01)
- Status: Deferred — CTR experiment after the T-017 readout (2027-01-14); one title variable per page per test window
- Priority: Low
- Finding: 17 of the top 40 pages have `<title>` > 60 chars (Google truncates ~600px): water-bill-leak-adjustment 81, water-meter-box-full-of-water 78, pilot-light 77, kill-a-watt-alternatives 76, smart-plug-monitoring / door-draft-stoppers 74, where-to-place-leak-sensors 73, thermal-camera 71, water-main-break 69, sense-discontinued 68, electric-blanket 67, outdoor-faucet 66, flume-vs 65, best-home-energy-monitor 64, reconnection-fee 63, who-responsible 62. OG/Twitter titles match the house pattern (no suffix) — not a defect. Trimming is a CTR test, not a fix: pick 3 pages, shorten to ≤60 keeping the head term, read against the T-017 window.

## T-025: Summer pages that had no path to a product — DONE 2027-01-01 (commit bd74a14a, CI 53189417140, live-verified 19:40:51 GMT)
- Status: **DONE** — the four existing cooling/summer pages carried no product path while their winter twins convert: `ductless-mini-split-vs-central-air` (purchase-decision comparison, one inline link) → Vue 3 box after the inline link; `ac-running-but-not-cooling` (0/0) → Govee 5-pack in the condensate section + Vue 3 in "If the bill spiked too"; `ac-short-cycling-causes-fixes` (0/0) → Vue 3 after "Record the Pattern" (the monitor keeps the cycle log a tech would ask for by hand); `why-is-my-water-bill-higher-in-summer` (0/0) → Flume 2X in the hidden-leak section. Registry-verified products only; boxes render with bands ($60–75, $190–210 ×3, $255–280) and disclosures; identity diff: 4 pages + listing/tag propagation + 4 pages whose related card shows ac-running's read time 11 → 12 (box text counts). No `updated` bump (placement, not a re-verify).
- Readout: with T-024 on 2027-01-15 — outbound clicks on B0C79PNK84 / B0DQLFC3Q6 / B0FLF5Y2K6 from these four pages (they are near-zero-traffic until May; expect nothing before the season).

## T-026: Summer-cooling cluster — the missing twins of pages that already rank in winter (opened 2027-01-01)
- Status: **Batch 2 LIVE 2027-01-02 (commit a8437183, CI 53225586933 green, live-verified 00:52 GMT): six pages — ac-wont-turn-on, ac-trips-breaker, attic-fan-vs-whole-house-fan, ceiling-fan-and-ac, ac-tune-up-cost, refrigerant-cost-2027 — 12 plates, 4 asserted charts, hub +6, 8 inbounds (built-tree in-links 9–25 per page), llms 162, inventory 192. FLAGGED 69 (+1): refrigerant-cost-2027 cites the AIM schedule's 2029/2033/2036 steps — documented true positive of the future_claim heuristic, not changed.** Batch 1 LIVE 2027-01-01 (commit 678be96d, CI 53200982798 green, live-verified 21:17 GMT): four pages, 8 plates (Qwen-Image-2512 on the jitori B60, lightning-8), 4 verified-data charts, hub + 4 in-content inbounds, llms.txt 153 → 157, inventory 182 → 186.** First gate sweep + Rybbit read pending (they will not see real traffic until May). Four pages written from primary sources retrieved 2027-01-01 (EIA RECS 2020 + Table 5.3 Oct 2026 + EIA FAQ, ENERGY STAR 2009 guide + v4.0 spec + heating/cooling page, DOE 2022 guide + archived thermostat page, 10 CFR 430 App M1, EPA mold guide, IRMI HO-3 analysis), arithmetic machine-verified, 1,656–1,991 words each, answer-first with the money link in the QA, registry products only (Nest, Vue 3 ×2, KP115, Govee), FAQ + Related Reading + numbered Sources. `scripts/charts.py` (new house generator) renders four verified-data charts (vision-QA'd over three iterations). Titles ≤ 60 chars.
- Lane state 2027-01-01 (resolved): the B60 link had to be re-plugged at the PC end (powered-on enclosure was electrically absent — `boltctl` disconnected, nothing on `lsusb`; no rescan/reboot helps), and the fan guard was dead after every boot because of a systemd ordering deadlock (`After=multi-user.target` on the four helper units vs. `comfyui-b60`'s ExecStartPost `systemctl restart`) — fixed by removing that line from the unit files (backups `*.service.bak-20270101`); details in rakazo-ops. Plates: 8 renders; 3 first passes were off-style (room/house scenes) and were re-rendered object-only on plain cream.
- To publish: 5 plates (4 heroes + 1 illustration; the two diagrams can be charts.py renders) → flip `draft: false` → wiring (hub link in `heating-cooling-explained.md`, ≥2 in-content inbounds from the winter twins, `gen_llms_txt.py`, inventory.json ×4) → build/verify → push → live 200 + JSON-LD parse. Target: live before May
- Priority: High (inventory: 34 heating/winter pages vs 7 cooling/summer; the Dec winter wave produced +45% sessions 5,534 → 8,002; must be live before May)
- Gap list (verified against the 152-page inventory): `what-temperature-thermostat-summer` (twin of `what-temperature-thermostat-winter`), `why-is-my-electric-bill-so-high-in-summer` (twin of `…-in-january`), `how-much-does-it-cost-to-run-central-ac` (twin of `how-much-does-it-cost-to-run-a-furnace`, 72 pv @67s), `why-is-my-ac-leaking-water` (twin of the condensate section inside ac-running), then batch 2: ac-wont-turn-on (twin of furnace-wont-turn-on), ac-trips-breaker (twin of space-heater-keeps-tripping-breaker), attic-fan-vs-whole-house-fan, ceiling-fan-and-ac-savings, ac-tune-up-cost-spring, refrigerant-cost-2027.
- Method (house research-first): every number from a primary source fetched this month (DOE / ENERGY STAR / EIA / extension services); arithmetic machine-verified; answer-first QA with the money link inside; FAQ + Sources; products only from `product_prices.yaml` (Vue 3 for central AC/heat-pump circuits, KP115/P110M for 120V units, Govee for condensate, Nest for thermostat); 3 images per page (hero OG + 2 inline: one chart from real data, one plate); wiring = hub link (`heating-cooling-explained.md`), ≥2 in-content inbounds from ranking pages (the winter twins), `gen_llms_txt.py`, inventory.json entries, sitemap/inventory key-set equality.
- Verify: build green, `npm run verify`, FAQPage schema clean, images resolve, 390px no overflow, live 200 + JSON-LD parse after deploy.

## T-027: State series — 45 missing "average utility bills in <state>" pages + the two "2026" titles → 2027 (opened 2027-01-01)
- Status: Backlog — after T-026 batch 1; needs a fresh EIA pull (EIA residential price + consumption by state, latest 12 months) and a data-grounded page template (≥1,500 words each, state utility names, rate structures, no thin pages)
- Priority: Medium–High (by-state hub: 107 pv @25s with 0 monetization; `best-home-energy-monitor-2026` 115 pv carries a year in its title)

## T-028: Calculators — one tool exists; the CCF calculator is the best-engaged page on the site (103 pv @95s) (opened 2027-01-01)
- Status: Backlog — candidates in order: water-leak cost, dripping faucet, space-heater cost, thermostat setback savings, therms→dollars, standby power; static Hugo pages with JS + arithmetic test cases, linked from the matching guides
- Priority: Medium (links, dwell, return visits)

## T-029: `does-closing-vents-save-money` is 1,183 words (below the ≥1,500 definition of done) and unmonetized (opened 2027-01-01)
- Status: Backlog — expand with verified sources (DOE/extension: static pressure, duct leakage, compressor stress); link to the mini-split and duct-leak pages; no product fits (no box)

## Completed (this project)
- 2026-11-07: full audit + 4 remediation waves + review pass + literal-heading fix (commits 8cf33631..2156ef42) — evidence: adsense-audit/, session verification reports
- 2026-12-19: T-008 FAQPage JSON-LD quote-wrap fix + CI gate + live-sweep field (commit 98b26c72) — evidence: live crawl 179/179, faq_quoted 0 across 150 FAQPage pages; health artifact 2026-12-19.json HEALTHY
- 2026-12-31: T-010 search-index double-encoding fix + gate (589c2928), T-011 FAQ answer TrimSpace (401a0431), water-cluster monetization (d83b4eb9: water-main-break 0→4 anchors, how-to-read-a-water-meter 1→5) — evidence: CI 52896405563 success; live 4-page verification ALL PASS; full crawl 182/182 non-200: 0; health 2026-12-30.json HEALTHY
- 2026-12-31 (PM): answer-first rewrite on 4 winter buyer pages + heat-pump jump-row + P4400/Emporia prose fix (20d5766f) — evidence: CI 52897851933 (gates green, Setup-SSH transient → rerun success); live 4-page verification ALL PASS; audit 71→71. Readout T-017 on 2027-01-14.
- 2026-12-31 (PM): price bands — 6 of 8 expiring bands re-verified from live Amazon reads via the mobile renderer (af1136ee); Nest $250–290→$225–280 — evidence: 44 pages, band spans only; fresh 12 / due-soon 2; CI 52899340913; live 4-page band check ALL PASS. Open: T-012a Flume (no buy box on mobile render, desktop recheck owed, 9 pages/2 cart-add links), T-012b Tapo (retry).
- 2026-12-31 (PM): Flume recheck → Flume 2 is the SUPERSEDED generation (vendor FAQ + no offers on Amazon); 9 pages swapped to Flume 2X B0FLF5Y2K6 $269 (b4c6e386, CI 52900654353) — evidence: identity diff 9 articles + 31 lists; anchor counts unchanged; only the tagged historical citation still names B08DX6MP8X; bands 13/2/0; live cart/rail/note/band checks. Open: T-018 refresh the two comparison pages against 2X specs.
- 2027-01-01 (autonomous pass): T-018 Flume 2X refresh on both comparison pages incl. the false "subscription tier" claim removed (vendor FAQ: no monthly fee); T-014 100dB → 105 dB on 2 boxes (model identity corrected: B0DQLFC3Q6 = H5044+H5059, not H5054); T-003 closed as not-an-issue (10/8/7 sess last30) — commit 11e8248b, CI 53177370695 green, live-verified (origin 18:02:13 GMT). Image weight pass: 30 WebPs >250 KB re-encoded 11.1 MB → 3.8 MB, vision-QA clean — commit bafe10aa, same CI run, live byte counts match. Evidence: GROWTH_LOG Entry 36. Opened: T-019 (41 bandless boxes), T-020 (13 imageless flagged pages), T-021 (visual audit, blocked on Clawbrowser traffic), T-022 (title lengths, deferred).
- 2027-01-01 (PM, browser lane replaced): Clawbrowser removed (plugin, MCP server, skill, 1.4 GB runtime archived at ~/archive/clawbrowser-removed-2027-01-01); Playwright MCP installed in Hermes (32 tools) + ~/hermes-tools/browser-venv (py3.12: playwright 1.61, camoucat 0.5.13). T-021 audit + T-016 slot QA run live → answer-first defects on 5 pages fixed (c72600fa, CI 53180719152 green, live-verified identical to local). Opened T-023 (mobile above-the-fold design).
- 2027-01-01 (autonomous pass 2): Amazon lane open for one batch — T-012b Tapo closed ($19–25, 6 pages) + 5 of T-019's bandless boxes banded with the WAYNE money line corrected (01f18199, CI 53182471572, live-verified); reader fixed for the apex layout. Full-site answer-box sweep: 152/152 promote a box, 144 clean, 8 carry an illustration after the answer (acceptable). T-023 shipped (3ba72e6c, CI 53183603837, live-verified): mobile QA top 533–620 → 327–392px, desktop unchanged. Opened T-024 (readout 2027-01-15). Evidence: GROWTH_LOG Entry 38.

## T-030: AdSense setup audit — one owner-gated gap, one content gate (opened 2027-01-02)
- Verified correct (live): `ads.txt` = `google.com, pub-5566942094411042, DIRECT, f08c47fec0942fa0` (200, text/plain) and the head loader carries the same pub ID; robots.txt open with the sitemap; www→apex and http→https 301s; privacy policy carries the AdSense-required disclosures (Google/DoubleClick cookies, Ads Settings opt-out, third-party vendors) plus CCPA/GDPR/affiliate/Amazon; footer exposes About, Contact, Privacy, Terms, Affiliate Disclosure, Editorial Policy; Consent Mode v2 defaults are `denied` before any Google tag loads and a prior granted choice is restored; the AdSense crawler UA gets 200 from the Hostinger edge (a *claimed* Googlebot UA from a non-Google IP gets the edge's 403 — verified-bot protection, consistent with growing Google traffic); `google-adsense-account` meta tag added sitewide (68 bytes, the only change in the build).
- Inventory split by policy: 54 of 162 articles carry the AdSense loader (33%); 108 carry affiliate placements and no ads; every article has one or the other.
- **Gap 1 (owner-gated): no Google-certified CMP for EEA/UK.** The self-hosted banner drives Consent Mode but is not on Google's CMP list; Google requires a certified CMP to serve ads to EEA/UK users, so those visitors get no ads. Fix is in the AdSense account: Privacy & messaging → create a GDPR message (Google's own certified CMP, rendered by the AdSense tag) — then gate the self-hosted banner so EEA users don't see two.
- **Gap 2 (content gate): 67 published pages have quantitative claims but no visible sources** (`content_quality_audit` `missing_sources`), including the top-10 traffic pages `water-bill-too-high` (2,448 w) and `gas-bill-too-high` (4,571 w); 9 more have front-matter sources with no URLs in the body. Not a Google requirement, but it is this site's own readiness rule before re-review.
- Unverified today: real Googlebot fetch (PageSpeed API quota exhausted; PSI/google-side check due next session), AdSense account status (owner: Policy → site status, re-review requested 11/27).
- Next: owner creates the GDPR message in AdSense (5 min) → I gate the banner; then sources for the 67, ordered by Rybbit traffic.

## T-031: Keyword-gap batch 3 — the unsaturated regulatory/program space (opened 2027-01-02)
- Research: `.project-manager/KEYWORD-GAPS-2027-01-02.md` (method, tiers, regulatory calendar) + `data/keywords-2027-01-02/` (6,058 two-engine autocomplete suggestions; 58 SERP-scored queries; 25 dated regulatory changes with primary sources).
- Finding: 18 of 58 candidates UNSATURATED (≤1 big brand, ≤1 exact-title guide), and nearly all are regulatory/program queries where only gov/utility/UK pages rank. Demand: 379 corroborated credit/rebate suggestions, 313 rate/TOU, 258 renter/apartment, 235 water/sewer, 200 assistance, 149 smart-meter.
- Tier 1 (build in this order): (1) `home-energy-tax-credits-2027` hub + 3 children — 25C/25D ended 12/31/2025, ENERGY STAR's page still reads as live; (2) `smart-meters-explained` + `smart-meter-opt-out-fees-by-state`; (3) `time-of-use-opt-out-by-state`; (4) `lead-service-line-letter-explained` (LCRI 11/1/2027); (5) `water-bill-increase-2027`, `stormwater-fee-explained`, `lihwap-ended-water-bill-help`; (6) `rubs-utility-billing-rules-by-state`, `average-utility-bill-1-bedroom-apartment`; (7) `utility-discount-programs-stacked`, `california-pipp-ending-amp`; (8) `california-flat-charge-electric-bill`; (9) `is-my-electric-meter-faulty`; (10) update `winter-heating-bill-forecast-2026-2027` with the gas-adjustor lag (EIA 12/2026).
- Tier 2 (commercial, sharper angle): water heater cost 40/50 gal, HPWH vs gas, furnace cost + 2028 rule, insulation $/sq ft, smart thermostat install cost, sump pump crawl-space cost, sump vs ejector, breaker replacement cost, heat pump vs mini split, central air vs window AC, community solar for renters, propane price lock, 2,000 kWh normal, what uses the most electricity, sewer bill by state, internet bill.
- Do not build (saturated): AC install cost, HPWH vs tankless, rebate trackers, CA battery rebate, ConnectedSolutions/VPP pay, EV rate comparison, kWh-by-state clones, home warranty HVAC, EV calculator, propane trackers, AC vs air cooler.
- pSEO candidates: smart-meter opt-out <utility>, TOU opt-out <state>, RUBS <state>, stormwater <city>, 1-bedroom bill <city>, lead line <city>.
- Method rule for this batch: same as summer — research first, every number dated and sourced (re-verify the regulatory items at build), plates on the B60, gates before push.
- Status: **Batch 3a COMMITTED 2027-01-02 (local commit on main, ahead of origin — push held by the unattended-turn guard):** `home-energy-tax-credits-2027` (hub, 3,686 w) + `heat-pump-water-heater-tax-credit`, `ev-charger-tax-credit`, `whole-house-fan-tax-credit`; 36/36 load-bearing sources re-fetched and phrase-checked at source (bodies in scratch `sources-b3a/`); 7 plates + 1 asserted chart (3 QA rounds on the chart; 4 plates re-rendered for the zero-numeral rule); 6 contextual inbounds; llms 166, inventory 196, sitemap 196; FLAGGED 71 (+2 `future_claim` true positives: dated 2026–27 statuses). Shipped with it: the draft-sealing page presented the 25C credit as live (DOE-page trap) → fixed and re-sourced to the statute; two batch-2 pages linked a filename slug (404) → fixed; mobile tables get a right-edge scroll hint (class fix — the state-bills page clips the same way). Owner's mandate re-attached 2027-01-02 → batch 3 proceeds autonomously; remote writes still held for the owner's go.
- Next: batch 3b (smart meters ×2, TOU opt-out — fact sheet verified by agent, re-fetch pending), 3c (lead-line letter, water 2027, stormwater, LIHWAP), 3d (RUBS by state, discount stacking, CA flat charge/PIPP, meter faulty), then Tier 2.
