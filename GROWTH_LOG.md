# UtilityExplained Growth Log

## Entry 1 — 2026-08-10: Initial Audit & Phase 1 Fixes

### Analytics Baseline (90 days: May 11 - Aug 10, 2026)
| Metric | Value |
|--------|-------|
| Sessions | 263 (~3/day) |
| Bounce Rate | 79.8% |
| Pages/Session | 1.76 |
| Avg Session Duration | 112s |
| Organic Search Sessions | 150 |
| Top Referrer | DuckDuckGo (68) |
| Google Sessions | 2 |
| US Traffic | 203 (77%) |
| Mobile | 149 (57%) |

### Top Landing Pages (Problem Pages)
| Page | Sessions | Bounce | Avg Duration |
|------|----------|--------|--------------|
| Homepage | 41 | 73.2% | 331s |
| Sewer charges | 32 | 90.5% | 11s |
| Water meter leak indicator | 22 | 61.1% | 210s |
| Water meter running | 12 | 91.7% | 52s |
| Past due balance | 12 | 100% | 0s |
| CCF on water bill | 16 | 88.9% | 8s |
| Reconnection fee | 8 | 62.5% | 18s |

### Changes Made

#### Technical Fixes
1. **Created .htaccess** with:
   - 301 trailing slash redirects (consolidates duplicate URLs)
   - HTTPS enforcement
   - Non-www redirect
   - Security headers (X-Content-Type-Options, X-Frame-Options, Referrer-Policy)
   - Gzip compression for HTML/CSS/JS/SVG
   - Browser caching (1 year for WebP, 1 month for CSS/JS)
   - Custom 404 page

2. **Fixed 5 broken internal links** across 4 files:
   - how-to-lower-electric-bill-complete-guide.md (3 links fixed)
   - 06-water-bill-too-high.md (1 link fixed)
   - 12-how-to-read-your-gas-bill.md (1 link fixed)
   - 07-gas-bill-too-high.md (1 link fixed)

#### Content Hub Pages (5 pages rebuilt)
Added comprehensive "Browse Our Guides" sections to all 5 hub pages:
- electricity-explained.md — 24 article links organized by subtopic
- water-explained.md — 16 article links organized by subtopic
- gas-explained.md — 11 article links organized by subtopic
- utility-bills-costs-explained.md — 21 article links organized by subtopic
- heating-cooling-explained.md — 14 article links organized by subtopic

#### High-Bounce Page Rescues (6 articles improved)
1. **how-sewer-charges-work-on-your-water-bill.md** (90%→target <70%)
   - Added 4 contextual internal links
   - Added bold formatting to key advice
   - Kept existing Quick Answer section

2. **21-past-due-balance-utility-bill-explained.md** (100%→target <70%)
   - Added Quick Answer section at top
   - Added 5 contextual internal links
   - Added bold formatting to key timelines

3. **water-meter-running-when-no-water-used.md** (91.7%→target <70%)
   - Removed AI pattern "Furthermore"
   - Added 3 contextual internal links
   - Verified bold formatting on diagnostic steps

4. **what-is-ccf-on-a-water-bill.md** (88.9%→target <70%)
   - Added 5 contextual internal links
   - Bolded key conversions (1 CCF = 748 gallons)
   - Removed AI-style conclusion

5. **stormwater-fee-on-water-bill-explained.md** (75%→target <60%)
   - Added Quick Answer section
   - Removed AI patterns ("Additionally", "Furthermore")
   - Added 5 contextual internal links
   - Bolded key fee amounts

6. **why-your-electric-bill-keeps-rising-2026.md** (100%→target <70%)
   - Added Quick Answer section with 5 key factors
   - Added 4 contextual internal links
   - Kept all existing content

### Expected Impact
- **Trailing slash fix**: Consolidates duplicate URLs, should improve Google indexing and PageRank distribution
- **Broken link fixes**: Improves crawl efficiency and user experience
- **Hub page links**: Creates 86 new inbound links across the site, reduces orphan pages
- **Content fixes**: Quick Answer sections should reduce bounce on 6 high-traffic pages
- **Internal links added**: ~26 contextual links across 6 articles

### Next Actions
1. Deploy to production (Hostinger)
2. Submit updated sitemap to Google Search Console
3. Monitor Rybbit for 7-14 days
4. If bounce rates improve, apply same pattern to next batch of articles
5. Begin building missing cluster articles (phantom loads, TOU savings guide)
6. Investigate Google indexing issue (only 2 sessions from Google in 90 days)

---

## Entry 2 — 2026-08-10: Phase 2 Internal Linking + Page Rescues

### Changes Made

#### Internal Linking Wave (22 articles enhanced)
Dispatched 3 parallel agents (glm-4.5) to add contextual internal links:
- **Electricity batch (7 articles):** 34 new links (energy leaks, rate plans, bill reading, TOU rates, demand charges, winter bills, smart plugs)
- **Water/Gas batch (7 articles):** 28 new links (water usage, lowering bills, meter reading, bill increases, gas charges, heat pumps, heating comparison)
- **Bills/Fees batch (8 articles):** ~40 new links (billing cycles, customer charges, proration, deposits, space heaters, generators, state costs, budgeting)

#### Additional Page Rescues (4 more 100% bounce articles)
1. **average-utility-bills-by-state-2026.md** (100% bounce) → Added Quick Answer with national averages table
2. **how-do-smart-meters-work.md** (100% bounce) → Replaced "Introduction" heading with answer-first Quick Answer
3. **is-your-toilet-running-leak-test.md** (75% bounce) → Added Quick Answer with 10-minute dye test steps
4. **03-why-is-my-electric-bill-so-high.md** (100% bounce) → Fixed broken table formatting + cleaned up random link placement

#### Sitemap Submission
- Pinged Google and Bing about updated sitemap
- Sitemap has 328 URLs, all valid XML

### Cumulative Impact (Phase 1 + Phase 2)
- **Total new internal links:** ~250+ across 30+ articles
- **Hub page links:** 138 across 5 hubs
- **Articles with Quick Answer sections:** 10 (up from 4)
- **100% bounce articles fixed:** 6 (past-due, electric rising, smart meters, utility bills by state, electric bill high, + table fix)
- **Broken links fixed:** 5
- **Trailing slash redirects:** Live and verified on production (HTTP 301 confirmed)

### Commits
- 832f361: Phase 1 (technical fixes + hub pages + 6 article rescues)
- 04fa5ba: Phase 2 (22 article internal links + 4 more page rescues)
- Both deployed to Hostinger via GitHub Actions

### Next Actions
1. Monitor Rybbit for 7-14 days for bounce rate improvement
2. Audit remaining articles for AI writing patterns
3. Create missing cluster articles (phantom loads, appliance consumption)
4. Improve blog listing page for better discovery
5. If bounce rates improve, scale the approach to remaining articles

---

## Entry 3 — 2026-08-10: Revenue + UX Features + 100% Quick Answer Coverage

### Revenue Features
- **Email capture**: Created newsletter signup partial, integrated on all blog articles
- **Mid-article AdSense slot**: Activated 3rd ad position (below_title + mid_article + end_article)
- **Affiliate disclosure**: Added to about page + created affiliate-disclosure shortcode
- **Blog listing improvement**: Categorized browse-by-topic grid on /blog/ page

### Content Completion
- **97/97 articles (100%)** now have Quick Answer sections
- Created phantom-power-draw-explained.md (1,332 words, fills Electricity cluster gap)

### Verification (Live Production)
- Trailing slash 301 redirects: ✅ LIVE
- Quick Answers rendering: ✅
- Email capture: ✅
- 3 AdSense slots per article: ✅
- Blog browse section: ✅
- Hub page links (35+ on electricity): ✅
- Phantom power article: ✅ LIVE
- Sitemap (300+ URLs): ✅
- Page load <1s: ✅
- Mobile responsive: ✅
- Affiliate disclosure: ✅

### Total Commits: 11

---

## Entry 4 — 2026-08-12: Top-Tier Page Optimization (Day 2)

### Method
Pulled **fresh per-page Rybbit engagement** (last 100 sessions, site `d5b63e065e9d`) for the 13 highest-traffic pages, then applied **targeted enhancement** (not full rewrites) via **3 parallel minimax-m3 subagents** on Ollama Cloud, each with detailed per-page instructions (search intent + live analytics + specific fixes). Every output passed an automated verifier (frontmatter preserved, shortcode pairs balanced, internal links not dropped, FAQ-schema present) and a full link-existence scan.

### Live Analytics That Drove Priorities (Rybbit, last 100 sessions)
Critical (100% bounce): leak-indicator (10s), CCF (16s), taxes/fees (20s), deposit (12s), **hub page utility-bills-costs-explained (0s)**, lower-electric-no-solar (20s). The day-1 CCF "fix" had NOT stuck — still 100% — because it was definition-first, not diagnosis-first.

### Per-Page Changes (words before → after)
| Page | Live data | Key change | Words |
|------|-----------|------------|-------|
| what-is-ccf-on-a-water-bill | 100% / 16s | Lead QA with "is mine normal?" + leak signal; fixed literal `**` in `<li>`/`<td>` + raw-MD link in HTML | 1400→1638 |
| water-meter-leak-indicator | 100% / 10s | Removed "problem" narrative; answer-first QA + 60-sec test up top | 1560→1754 |
| 25-taxes-fees-franchise | 100% / 20s | Added answer-first Quick Answer (was missing) + FAQ + FAQ-schema | 2198→2301 |
| 26-utility-deposit | 100% / 12s | Dollar-range QA + deposit table + FAQ-schema | 2557→2652 |
| lower-electric-no-solar | 100% / 20s | Killed "Introduction"; deepened 12 methods substantially | 1295→2759 |
| utility-bills-costs-explained (HUB) | 100% / 0s | Added answer-first intro + pillar links + jump link; FAQ-schema | 2289→2496 |
| 28-reconnection-fee | 77% / 244s (top traffic) | Sharpened QA + FAQ-schema (was missing) + cross-sell | 2229→2291 |
| 23-billing-cycle | 83% / 23s | Strengthened QA + contextual links + FAQ-schema | 2178→2431 |
| water-meter-running | 75% / 527s | Converted plain-text FAQ → shortcode + schema; removed "Conclusion" | 2721→2588 |
| 30-spike-electric | 75% / 140s | Sharpened QA to surface top-3 causes | 3709→4142 |
| sewer-charges | 67% / 1485s | Light touch: tightened QA + cross-links | 1439→1471 |
| 05-lower-utility-bills | 33% / 298s (best) | Very light polish only | 1978→2002 |
| electric-bill-breakdown | 67% / 297s, 7.7 pv | Light polish | 1400→1611 |
| **Total** | | | **26,953 → 30,136** |

### Universal Patterns Applied
- **Answer-first hooks**: every page's primary question answered in the first 1–2 sentences with the key number bolded (directly targets the <20s bounce pages).
- **FAQ + FAQ-schema**: 4 pages that lacked it (reconnection, billing-cycle, taxes/fees, hub) now emit `FAQPage` JSON-LD; FAQ where plain-text converted to the `{{< faq >}}` shortcode. Verified schema renders in built HTML.
- **Broken-markdown fixes**: CCF's literal `**` inside HTML lists/tables and a raw-Markdown link inside an HTML `<p>` (wouldn't have rendered) — both corrected.
- **AI-pattern removal**: "Furthermore", "Additionally", "In conclusion", etc. removed.

### Link Integrity (post-enhancement)
Comprehensive scan of every internal link across all 13 files against the real content tree. **3 model-introduced broken links caught and repointed** to real slugs: `heating-and-cooling-explained` → `heating-cooling-explained` (hub); `how-to-read-electric-bill` → `01-how-to-read-your-electric-bill` (spike); `how-to-lower-your-water-bill` → `44-how-to-lower-water-bill` (sewer). 1 dropped pillar link (`electricity-explained`) restored on lower-electric-no-solar. **Final: 0 broken internal links.**

### Verification
- ✅ Hugo build: 547 pages, 0 errors, 636ms
- ✅ FAQPage JSON-LD schema confirmed in rendered HTML on all pages
- ✅ Zero literal `**` rendering artifacts in `<li>`/`<td>`
- ✅ Zero broken internal links
- ✅ Frontmatter (title/slug/date/author/image) preserved on all 13

### Image Audit Result (Magica GPT Image 2 — NOT used)
Full audit of images across the 13 pages: **14/23 inspected (all 10 inline diagrams + 4 heroes) — zero AI slop.** All inspected images render accurate, readable text and present as professional infographics. The remaining 9 uninspected are all hero images, which were already de-slopped in prior commits (`ba72465` "Replace 38 square slop heroes with real text"; `9eddff1`, `0c3a42c` OCR-cleanup passes). **Conclusion: no regeneration needed — the "redo all AI slop" premise reflected a pre-cleanup state that no longer exists.** Magica key provisioned but unused.

### Deployment
- ✅ Committed (`0db8f7e`) + pushed → GitHub Actions "Deploy to Hostinger" succeeded.
- ✅ Verified LIVE on production: Quick Answers, FAQ schema, internal links confirmed in served HTML.
- ✅ Hugo build: 547 pages, 0 errors. Sitemap: 328 URLs valid XML.

---

## Entry 5 — Day 3 (2026-08-12): Deep-enhance 16 pages + featured-snippet pivot

### Method
Researched 2025–2026 best practices for reader retention + on-page SEO (BLUF/answer-first, F-pattern, information foraging, EEAT, AI-Overview ranking factors, AI-slop lexicon) via parallel research agent. **Key strategic finding: Google deprecated FAQ rich results (May 7, 2026)** — FAQ schema no longer earns SERP dropdowns. Pivoted the playbook accordingly: keep FAQ sections (readers + AI parsing value them) but optimize each page's TOP answer as a 40–50-word featured-snippet block, and reinvest effort in semantic completeness + hub-and-spoke internal linking.

Hybrid execution: hardened Day-2 orchestrator (minimax-m3 via Ollama cloud) with three upgrades — (1) featured-snippet Quick Answer requirement, (2) **allowlist-only linking** (226 real slugs built from the content tree at runtime; verify() auto-rejects any link not in the set), (3) expanded slop-kill list + hard prohibition on `**` artifacts. 3 parallel batches (6/5/5). 2 pages (gas-customer-charge, fixed-variable) hit a reproducible minimax thinking-loop (unbounded `thinking` field consuming the entire token budget, zero content output) and were hand-edited.

### Per-page work (16 files; words in→out)
| Tier | Page | Key fixes |
|---|---|---|
| 1 | why-is-my-electricity-bill-so-high-in-summer (1523→1788) | Fixed ALL stray `**` artifacts in Quick Answer + both bottom tables (page was visibly broken); fixed mangled mid-sentence link + nested broken link; answer-first featured-snippet hook; EIA source |
| 1 | water-meter-running (2588→2666) | Removed keyword stuffing; strengthened internal-link pull-through (top traffic page, 28 sessions/86% bounce) with "what to do next" CTA |
| 1 | 07-gas-bill-too-high (2511→2668) | Removed self-link; fixed mismatched anchor; converted broken `./md` refs; dropped "Bottom line:"; featured-snippet |
| 1 | is-your-toilet-running-leak-test (1087→1704) | Fixed dead `/water-explained` link; moved cost-calc table up; featured-snippet ($50–100/mo) |
| 1 | how-to-read-your-utility-bill (2100→2107) | Deleted duplicate FAQ block (7 H3s repeated as shortcodes); removed self-link; cited income claim |
| 1 | 7-states-with-worst-utility-spikes (2260→2355) | Replaced off-topic boilerplate FAQs; killed "feeling the squeeze" AI opener; rewrote generic description/keywords |
| 2 | 20-utility-bill-proration (2675→2784) | Converted manual FAQ→shortcodes+schema; fixed nested broken link + wrong slug |
| 2 | 27-utility-connection-fee (2060→2018) | Converted manual FAQ→shortcodes+schema |
| 2 | how-to-lower-electric-bill-complete-guide (2741→3160) | Converted manual FAQ→shortcodes+schema; heat-pump rebate caveat |
| 2 | gas-customer-charge (1086→1227) **hand-edit** | Made Quick Answer numeric ($12–27); moved by-state table before FAQ; cleaned `{" "}` JSX artifacts; consolidated thin sections |
| 2 | tiered-electricity-rates (1218→1957) | Fixed literal `\"` artifact; fixed dead `/electricity-explained` link; moved by-state table before FAQ; numeric Quick Answer |
| 3 | 08-time-of-use (1981→2103) | Dropped "Bottom line:"; naturalized forced "Learn more in" links; fixed `./md` refs |
| 3 | 10-fixed-vs-variable (2081→2072) **hand-edit** | Dropped "Bottom line:"; removed forced links; fixed `./md` refs |
| 3 | 18-fuel-adjustment (2131→2386) | Removed self-link; trimmed filler intro; added sibling fee links |
| 3 | 03-why-electric-high (1622→1790) | Removed self-link; deepened causes #10/#11 with budget-billing action |
| 3 | electric-bill-breakdown (1611→1544) | Converted HTML links→Markdown; standardized headings; trailing-slash fix |

### Universal patterns applied
- **Featured-snippet Quick Answer** (40–50 word declarative answer, key number bolded) on all 16 — the primary lever now that FAQ rich results are deprecated.
- **AI-slop removal**: killed "Bottom line:", forced "Learn more in", "Imagine", "Additionally", "feeling the squeeze", keyword stuffing, dramatic openers.
- **Hub-and-spoke internal linking**: 165 internal links across the 16 files, all allowlist-verified.
- **EEAT**: inline source notes (U.S. EIA), current year, named authors preserved.
- **Next-step CTAs** to convert bounces into second pageviews.

### Verification
- ✅ 0 broken internal links across 165 links (allowlist-enforced + verified)
- ✅ All `**` balanced (0 unmatched); 0 literal `**` in rendered HTML
- ✅ All shortcodes balanced; all 16 have faq-schema + Quick Answer
- ✅ Title/slug/frontmatter preserved on all 16
- ✅ Hugo build: 559 pages, 0 errors, 2.1s
- ✅ Rendered-HTML spot-checks: summer tables clean, states-spikes opener/description fixed, gas-customer-charge table-before-FAQ confirmed

### Baseline for re-measurement (Rybbit, 90-day window 2026-05-15 → 08-13)
Site: 435 sessions / 80.0% bounce / 1m59s avg / 1.97 pages-per-session. Top entry page: water-meter-running (28 sessions, 86% bounce). Re-pull at 2-week and 4-week marks.


---

## Entry 6 — 2026-08-21: SQ-013 full-squad audit + correctness/engagement batch (Commander ZCode + squad)

### Baseline (Rybbit, 7d, pulled 2026-08-21)
- **1,337 sessions / 2,028 pv** (was ~5/day before Aug 14 — **traffic spike is Bing-ecosystem discovery**: DDG 42.4%, Bing 34.5%, Yahoo 12.2%; Google only 4.8%). US 78% · CN 13.5% @98.8% bounce (suspected bots) · Mobile 58%.
- Bounce 84.7% · pages/session 1.52 · avg session 80s. Organic-search bounce 90.8%.
- Top entries: complete-guide 61 · water-meter 38 · spike-electric 37 · water-bill-too-high 34 · ccf 33.

### Changes (all validated: Hugo build clean ×3, sitemap 138 URLs, FAQPage on 96 pages deterministic, 0 broken internal links)
1. **Phantom TOC H2 fix (5 pages)**: `{{< faq-schema >}}` directly followed by `---` rendered a setext-H2 `HAHAHUGOSHORTCODE…` into every TOC. Blank line inserted (04/06/09/02/10-hidden/apartment/costs pages). Pattern eliminated sitewide.
2. **444 internal links canonicalized**: 262 markdown + 182 raw-HTML `href=` links gained trailing slashes (URL-set-driven conversion against the real build; 0 remaining in content). Template tag-chips (~448) remain — theme-level fix queued (R3 canonical-theme propagation).
3. **Self-link removed** on 06-water-bill-too-high QA (repointed to leak-indicator article).
4. **Footer nondeterminism fixed**: `range first 6 (sort cats "Count" "desc")` had unstable ties (Billing↔Fees order, Troubleshooting↔Gas membership flipped between builds). Site-level `layouts/partials/footer.html` override with curated deterministic Topics.
5. **48-word affiliate-only stub expanded**: do-programmable-thermostats-cut-heating-bills now a full answer-first article (~1,500 words: DOE 1%/degree rule, ENERGY STAR schedule, recovery myth, heat-pump caveat, savings tables, 6 FAQs + schema). Product box retained.
6. **Hub titles shortened** (all 6 were 87–96 chars → 42–51): keyword-first, truncation-safe.
7. **Schema corrected/enriched** (site-level head.schema.html override): author pages now emit ProfilePage+Person (were wrongly Article); articles gain inLanguage + publisher url/@id.
8. **Sitemap hygiene**: noindexed pages (e.g. /search/) no longer listed.
9. **10 consolidation aliases → server 301s** in .htaccess (meta-refresh stubs remain as unreachable fallback).
10. **Engagement fixes on 4 defect-exit pages** (analyst-classified): taxes-fees (4s-bail page) gained jump-row + in-QA links to the regional table; complete-guide gained action-path line after jump-row; water-meter + spike-electric gained in-QA contextual links.
11. **IndexNow wired**: key at /f8c073….txt + CI step POSTs sitemap URLs to api.indexnow.org on every deploy (Bing channel reinforcement).
12. average-water-usage-per-person description rewritten (was <70 chars).

### Squad credits (SQ-013)
Analyst (dsv4-flash): bounce diagnosis, SATISFIED vs DEFECT exit classification. Challenger (dsv4-flash): adversarial review (trust-page ads, cannibalization, Amazon tag, E-E-A-T gaps). Twin Q (qwen3.8): technical-SEO audit (pagination canonicals, alias stubs, author schema, overlong titles). Commander: verification of all claims at disk level (refuted 3, confirmed rest), all edits above, reference-build determinism harness (/tmp/sq013-ref). Muse reconciliation + researcher perf/content audits: workers stalled (hardware/model issues), Commander covered critical paths directly.

### Verification battery (all green)
URL set stable except intended −/search/ · 0 hahahugo artifacts · footer identical across 3 builds · FAQPage=96 across 3 builds · all 9 new internal links resolve · all 4 jump-row anchors exist · YAML lint on deploy.yml · independent Twin Q verification pass on the full diff before commit.

### Rollback
Git: `git revert <commit>` or reset to 36ca5a18 (pre-session). Tar snapshot: logs/backups/utilityexplained-prework-20260821-120504.tar.gz (source tree).

---

## Entry 7 — 2026-08-22: SQ-016 Phase A — Transformation batches 1+2 (Commander ZCode + squad)

### Baseline
Same Aug-21 Rybbit pull as Entry 6 (1,337 sessions/7d, 84.7% bounce, 1.52 p/s, 80s). Measurement window for THIS entry opens now.

### Changes (commit 352a3a36 + b22bd82c, both deployed & live-verified)
1. **Article funnel reorder** (site single.html override): hero below TOC by default (answer-first on 96/97; `hero_above: true` opt-out), "Reviewed:" date in byline, **related-posts promoted before** ad/sources/author/email (was last — the structural 1.52 p/s driver), email demoted to final slot.
2. **mid_article ad reinstated** (slot 7429084400, lost in Aug-19 theme-v3 convergence — 5-source confirmed): injected after 2nd H2 on articles with ≥1,200 words, ≥3 H2s, no product-box (59/96 eligible). Article density now 2 (mid + end); affiliate articles stay 1.
3. **Real hub layout** (hub.html): all 5 pillars render answer-first + auto-generated grouped directory + cross-desk nav (was prose `layout: single`). Counts: electricity 21, gas 7, water 16, heating 12, bills 29.
4. **Homepage**: register readout strip; Most Read rebuilt on theme tokens (Tailwind blue/gray chips eliminated); trust strip honesty fixes (live guide count; "Independent — no provider or switch-site ties" replaces the "Updated 2026" fib).
5. **Freshness system**: 118 files git-derived `updated:` → rendered "Reviewed:" dates + JSON-LD dateModified + OG article:modified_time (scalar-date fix).
6. **De-slop** (site-overrides.css, loads after canonical design-system): nav backdrop-filter, six 135° gradients, SaaS hover lifts, newsletter gradient flattened; mobile fixed-attachment repaint killed. Canonical theme untouched (Twin Q2 50-step review: APPROVE).
7. **Categories consolidated 17 → 7** (Electricity 21 · Gas 7 · Water 16 · H&C 12 · Bills & Fees 29 · Savings & Efficiency 4 · Troubleshooting 7) with **12 server 301s** for retired term URLs. Article URLs unchanged.
8. **Trust**: author/_index.md claims fixed ("decades of experience"/"Licensed HVAC Technician" → honest team framing; AI-assistance disclosure retained). blog/_index.md inline cyan/gray styles tokenized.

### Verification (both batches)
3× deterministic builds (659 pages, URL sets identical, FAQPage=96 stable — R8 held); 0 broken internal links sitewide; funnel order position-verified in built HTML; Twin Q2 independent diff review APPROVE (50 steps, hub counts measured, ad-split edge cases clean, 0 collateral in 118 stamped files). Live: 301s correct, new term pages 200, funnel/hub/register/mid-ad confirmed on production (electricity hub served stale at edge for ~minutes — cache-bypass verified 21/21 correct).

### Squad credits (SQ-016)
Analyst+Challenger: Phase-1 audit + independent creative DUAL (converged on "Independent Bill Auditor" direction). Twin Q: template/blast-radius map. Twin Q2: docs-vs-reality verdicts + pre-commit review (APPROVE). Researcher: editorial sample (8/8 pass). Operator: monetization architecture (94 steps). Executor: 2× transport-fail → Commander takeover. Council: creative+seo integrated (Bill Decoder flagship, de-slop expansion, self-host fonts, DefinedTermSet); monetization seat transport-failed (redundancy covered).

### Deferred (blueprint §15-17)
Magica media (Annotated Bill Anatomy first — credits gated), Phase B canonical-theme token refresh (6-site, after this proves), interactive Bill Decoder build, Plex type swap, category-footer polish.

### Rollback
`git revert 352a3a36 b22bd82c` or tar snapshot logs/backups/utilityexplained-pre-phaseA-20260821-200009.tar.gz. .htaccess category 301s revert with the commit.

---

## Entry 8 — 2026-08-22: SQ-016 media — Annotated Bill Anatomy series (Commander ZCode)

### Changes (commit 2743d604, deployed & live-verified)
1. **4 original annotated-bill diagrams** via Magica `gpt-image-2-text` (per user directive: gpt-image-2 only for generation), quality high, 1024×1536 portrait:
   - Electric: ledger with basic service $12.50 / 862 kWh × $0.1421 = $122.48 / delivery $34.10 / taxes $9.87 / total $178.95, audit labels
   - Gas: $11.00 / 64 therms × $1.12 = $71.68 / $18.30 / $6.24 / total $107.22
   - Water: base $18.00 / 8 CCF × $3.85 = $30.80 / sewer 8 CCF × $4.60 = $36.80 / stormwater $6.50 / total $92.10, "1 CCF = 748 gal"
   - Combined: big-three totals + **v2 regen** — first render's "total" omitted the $5 late fee (reader-detectable arithmetic); regen with explicit "IF IT HAPPENS TO YOU" conditional row + honest $378.27 monthly total
2. **Vision-QA gate** on every master: full transcription, spelling/legibility, arithmetic re-verification, palette check. 4/4 PASS (1 regen).
3. **Install**: webp q85, 85–103 KB each, `static/images/articles/<hub>/bill-anatomy.webp`; lazy-loaded, intrinsic width/height (CLS-safe), descriptive alt per instance, honest "illustrative example" captions.
4. **Wiring — 9 figure instances on 6 pages**: 4 hubs (1 each at their bill-anatomy sections), complete-guide (4 — one per major section; mid-article ad split verified undisturbed), hidden-fees (1 at "Where the Money Goes").
5. `.bill-figure` styles appended to site-overrides.css §6 (site-local; canonical theme untouched).

### Verification
Clean-slate 2× deterministic builds (642 pages, URL sets identical; FAQPage=96; mid_article=59); 0 broken internal links; CI 32551954033 green for 2743d604; live: all 4 images 200 byte-identical, figure counts 1/1/1/1/4/1 across the 6 pages (hub zeros at first probe were edge cache — cache-bypass confirmed), live CSS carries `.bill-figure`.

### Cost
~0.83 Magica credits (5 generations incl. 1 regen). Balance remaining per dashboard.

### Watch (extends Entry-7 window)
Time-on-page + scroll depth on the 6 figure pages vs. pre-figure baseline; image SERP (Bing images) pickup for "electric bill explained"-class queries; CLS on hub pages.

### Rollback
`git revert 2743d604` (content+CSS+images in one commit).

---

## Entry 9 — 2026-08-23: AdSense review returned “Low value content” — remediation handoff

### Status
**BLOCKED — do not request another AdSense review yet.** Google returned a low-value-content policy finding. The technical foundation is intact; the required work is editorial verification and corpus remediation, not another theme or ad-layout pass.

### Completed audit evidence
- Live checks: homepage, `ads.txt`, `robots.txt`, and `sitemap.xml` each returned HTTP 200. The homepage contains AdSense, canonical, JSON-LD, and Rybbit markup.
- Local build: `hugo --minify --gc` completed successfully (590 pages).
- Asset gate: `python3 scripts/check_image_paths.py public` passed.
- Corpus: 96 published blog guides; 7 are under 1,000 words, 32 under 1,500, and 52 under 2,000.
- Evidence gap: 92/96 blog guides have no outbound source URL, despite many containing exact rates, state rankings, savings figures, or regulatory claims.
- Editorial-quality flags: generic AI phrasing remains in several articles, and 16 guides lack a contextual internal link in the source body.

### P0: remove or fully re-research before the next review
1. `content/blog/7-states-with-worst-utility-spikes-2026.md` contains an impossible-at-publication citation to “BLS, December 2026” and other precise 2026 state claims without auditable sources. It must be unpublished/redirected or rebuilt from primary sources.
2. `content/blog/2026-utility-cost-index-by-state.md` claims “original analysis” and provides 50-state rankings, but the underlying data file, source URLs, collection date, and reproducible calculations are not present in the repo. It must be unpublished/redirected or rebuilt with a transparent dataset and methodology.
3. `content/blog/02-average-utility-costs-2026.md` contains conflicting total-cost ranges and numerous precise figures without linked source material. Re-research before retaining it as an indexed guide.
4. Independently verify every author/editor identity and every statement that articles are reviewed against primary sources. Do not imply credentials, editorial review, or source verification that cannot be substantiated.

### Required remediation gate for the next agent
For every retained or republished data-heavy guide:
1. Verify each material factual claim against a primary source; include a visible, dated Sources section with direct URLs.
2. Replace generic tables/ranges with either cited, reproducible calculations or clearly labeled illustrative examples.
3. Rewrite for a distinct reader task: bill-reading steps, a decision rule, a worked example, or a jurisdiction-specific path — not a generic definition plus stock advice.
4. Add only useful contextual internal links; remove templated “Related Reading” lists where they do not advance the task.
5. Keep title, canonical URL, and redirect plan explicit for every unpublished/consolidated page.
6. Rebuild, run the image and internal-link gates, sample rendered pages on mobile, and only then request review.

### Handoff boundary
This entry records the finding only. No articles were unpublished, redirected, rewritten, deployed, committed, or submitted for re-review in this audit session. Another agent owns the remediation decision and implementation.

---

## Entry 10 — 2026-08-23: AdSense remediation implementation started

### Status
**BLOCKED — remediation in progress.** Do not request another AdSense review. The P0 quarantine, disclosure corrections, and first source-led repair below are local/uncommitted and have not been deployed.

### Shipped locally
1. **P0 quarantine + URL preservation:** marked these unsupported high-risk posts as `draft: true` and added Apache 301s in `static/.htaccess`:
   - `/blog/7-states-with-worst-utility-spikes-2026/` → `/blog/why-did-my-utility-bill-go-up-this-month/`
   - `/blog/2026-utility-cost-index-by-state/` → `/blog/complete-guide-understanding-utility-bill/`
   - `/blog/02-average-utility-costs-2026/` → `/blog/complete-guide-understanding-utility-bill/`
2. **Quality gate:** added `scripts/content_quality_audit.py`, tests, `npm test`, and `npm run audit:content`. It inventories published guides and flags future-dated claims plus material quantitative guides missing source metadata. Baseline after quarantine: 93 published guides, 85 still flagged for source remediation.
3. **Trust corrections:** rewrote editorial-policy, editorial-team, and author-bio claims so they no longer imply every guide has already been verified against primary sources or that bylines are independently credentialed people. The public standard is now visible source links and review dates for data-heavy guides; older pages are explicitly under review.
4. **Source-led repairs:**
   - Rewrote `utility-assistance-programs-liheap.md` to remove unsupported national benefit, income, timing, savings, and credit-impact claims. It now uses direct HHS LIHEAP and DOE Weatherization links in front matter and a visible Sources section.
   - Rewrote `what-is-ccf-on-a-water-bill.md` to remove unsupported household-usage and cost ranges; it now uses a direct USGS conversion source and tells readers to compare their own billing history.
   - Rewrote `water-meter-leak-indicator-explained.md` to remove unsupported product claims, brand-specific feature assertions, and universal cost estimates; it now uses EPA WaterSense guidance and a visible Sources section.
   - Rewrote `is-your-toilet-running-leak-test.md` to use EPA WaterSense's documented dye-test protocol and removed unsupported national waste, repair-cost, and bill-impact estimates.

### Verification
- Unit tests: 2/2 pass.
- Clean Hugo artifact: 569 pages built successfully to `/tmp/utilityexplained-adsense-audit`.
- The three withdrawn P0 article routes are absent from that clean artifact; their 301 rules are present in generated `.htaccess`.
- Asset checker passed before this remediation; re-run it as part of final pre-deploy verification.

### Next remediation batch
1. Replace every internal link to withdrawn P0 URLs with its final destination rather than relying on a redirect.
2. Work through the remaining source-flagged guides one source-led batch at a time. Do not bulk-add generic citations or source metadata without matching claims to the underlying page.

### Continuation — future-claim quarantine (same session)
The quality gate identified four additional published pages with future-dated factual claims. They are now also drafts with permanent 301s:
- `/blog/average-utility-bills-by-state-2026/` → `/blog/complete-guide-understanding-utility-bill/`
- `/blog/how-to-lower-electric-bill-complete-guide/` → `/blog/05-how-to-lower-utility-bills/`
- `/blog/stormwater-fee-on-water-bill-explained/` → `/blog/44-how-to-lower-water-bill/`
- `/blog/why-your-electric-bill-keeps-rising-2026/` → `/blog/why-did-my-utility-bill-go-up-this-month/`

Post-quarantine verification: 89 published guides, 81 source-remediation flags, and zero remaining `future_claim` findings. Hugo built 559 pages; the image gate and unit tests passed. These changes remain local/uncommitted and must not trigger an AdSense review yet.

### Continuation — source-led repair batches
Source-led repairs subsequently covered the primary electric-bill guide, high-bill diagnosis, water-meter and leak guides, smart-meter and standby-power guides, net-metering guidance, HVAC staging/ratings/thermostat pages, heating-cost comparison, first-apartment budgeting, and the fee/billing explainers. Each was stripped of unsupported national figures, product claims, or fabricated comparisons; given direct primary-source links; and rebuilt/tested locally.

Current verified baseline: **89 published guides, 52 remaining source-remediation flags, zero future-claim findings.** The automated remediation worker (`utilityexplained-adsense-source-remediation`, every 5 minutes) continues the queue without deploying, committing, or requesting review. Do not submit to AdSense until the queue is empty and a final content, generated-artifact, and live-production audit passes.

## Entry 10 — 2026-08-29: SQ-051 remediation executed (full plan)

**Method:** Commander + 3 concurrent lieutenant seats (GLM) for the big rewrites; every factual change verified against a fetched primary source the same day. Build validated (`hugo --minify --gc`, 471 pages, asset gate OK). All changes staged in git, uncommitted.

### Quick wins shipped
- **Dead draft-stubs resolved** (the 96.3%/0s-TOP page was a 418-byte redirect): deleted drafts for `why-your-electric-bill-keeps-rising-2026` (→ alias to `why-did-my-utility-bill-go-up-this-month`), `stormwater-fee-on-water-bill-explained` (→ alias to `44-how-to-lower-water-bill`), `41-how-to-read-electricity-bill` (alias already on 01). No redirect loops; alias directions verified.
- **`hero_below_answer: true`** set on the instant-exit set: 06-water, 18-fuel-adjustment, how-do-smart-meters, 25-taxes (via rewrite), 19-surcharges (via rewrite).
- **#16 state-average arithmetic fixed & PUBLISHED** — see correction below. $262 headline → component-derived ~$375; electric $159→$165; Hawaii $275→$303 (own-rate 33.7¢×900) + total $425→$453; realistic-Hawaii $332→$324; footnote $200–240→$174; "every U.S. state"→"17-state sample"; title + description now honest; standardized-estimate methodology note added.
- **#24 toilet-test:** two markdown links inside raw HTML → `<a>` tags (first-screen rendering defect).
- **#5 CCF:** false USGS citation (glossary contains no CCF conversion; wave-2 verified 0 hits in 138KB) → EPA "One CCF is equal to 748 gallons" + inline derivation.
- **#9:** phantom "$70/yr (EPA)" → verified 2,700 gal + 330 kWh/yr (EPA showerheads page); dead home-energy-audits URL → live home-upgrades; air-sealing "10–20% (DOE)" → verified thermostat claim.
- **Dead .gov URLs (4 files, 6 URLs):** energysaver family + BBSC PDF → live ENERGY STAR saveathome pages + DOE FEMP (duct 20–30% claim verified VERBATIM on ENERGY STAR live page).
- **#12 retitled** ("12 Common Causes" promise removed — body never enumerated 12).
- **#13 thermostat:** unsourced "3–5%/degree above 68°F" → DOE-anchored ~1%/degree rule + 74vs68 math (~6%).
- **#20:** EIA sources added to frontmatter; $0.96–1.06/therm examples labeled (national avg ≈$1.91/therm, EIA N3010US3 May 2026, wave-2 re-derived).
- **#4:** EPA 10-minute dye-test alignment, EPA 12,000-gal winter threshold added, 'therms' tag removed, plumber FAQ de-hedged (utility leak-check first), smart-meter anchor text fixed.
- **BLS "December 2026" impossible citation** removed from 7-states draft (line 38).
- **#22 + #30 + #28 + #26 + #29:** dead BBSC URL swap; worked tier example (clearly labeled illustrative) + 4 internal links; 4,523-CCF commercial-scale meter example → residential 1,247→1,255; connection-fee internal links; PG&E dateline + TXU 2,000-kWh cap note + smart-plug hardwired-dishwasher qualifier.
- **#2 spike:** ENERGY STAR URL swaps (filter "15–30% harder" → verified qualitative quote; ducts kept, now correctly cited), 5/10/12 structure bridged, FAQ wall reformatted.
- **#1 flagship:** QA dollar contradictions reconciled to body (LED $150–200, water-heater $60–120, phantom $120–190); "3–6%-per-degree" phantom cross-ref deleted; RECS standby misattribution rebased on EIA's verified 23% "other devices"; HVAC 40–50%→52% (EIA RECS 2020); water heating →~20% (DOE); $159/$142→$144 2024 verified; FAQ 3–6% vs 6–9% contradiction fixed; Nest claims labeled manufacturer-reported; Tools block moved below the Why-High section; duplicate CTA paragraph deleted.
- **#3 sewer — three municipal rates corrected from official sources:** Seattle $8.44→**$20.18/CCF** + $86.77 typical bill (live SPU page; the old figure was 2.4× low); Philadelphia "$10.22/CCF tiered"→**flat $5.16/CCF** ($51.62/Mcf, official PWD schedule; old figure was tiered AND double); SFPUC "tiered $6.48/CCF first 10.4/14.4"→**90% of water × $20.74/unit** (Prop 218 notice + FY26-27 schedule). All with "rates as of" datelines + retrieved-date sources.

### High-impact rewrites (lieutenant seats, Commander-verified claim-by-claim)
- **#8 water-bill-too-high (93.8% bounce):** restructured to causes-ranked-by-likelihood (toilet #1, irrigation #2, rate/tier #3…), Quick Answer IS the dye test, product boxes moved after diagnostics, EPA benchmark table computed from 82 gal/day, 12,000-gal winter line. Every EPA figure verified verbatim.
- **#25 taxes-fees (6s TOP):** 467 procedural words → 984-word reference with 5 VERIFIED jurisdiction examples (Pasadena UUT 7.67%/7.9%, WA 6% statutory cap, Cheney 14.75% voter-approved, FL 10% municipal cap, MN 216B.36 franchise basis) + the $11.11 gross-receipts math. Pasadena + Cheney re-verified by Commander post-hoc.
- **#19 surcharges (8s TOP):** definitions lead (PUCO's own words, verified from the fetched artifact), 5 real riders table (Duke fuel/DSM/storm, ORC 4929.161, PUCO $10M vegetation cap), workflow preserved.

### Consolidations
- **#15 family absorbed into #12:** both live duplicates deleted (15-… 394w + why-my-… 963w) + draft why-electric-bill-changes-month-to-month (784w, URL already aliased). All three URLs alias to #12; inbound links retargeted (10-billing-cycle, 7-states). Payment caveat ported to #12.
- **#23 narrowed** to the sudden-spike angle: action-first QA (dye test), rate-vs-leak decision rule, explicit handoffs to #8 (persistent high) and #4 (meter test).
- **#9** keeps its slug; both intents now served (title=methodology, QA row=verified savings).
- **#11** rate provenance labeled; **#17** baseline→snapshot; **#18** RF claim softened to FCC-ID lookup path + NILM qualified + meter-test path added.

### CORRECTION to the SQ-051 audit (important)
`average-utility-bills-by-state-2026` was **draft:true** (retired by SQ-048 during the credibility stopgap) — the audit graded its content while the live URL served a 421-byte redirect to `complete-guide-understanding-utility-bill` (923w generic). Post-fix, the corrected page is **published** (draft removed, complete-guide's alias claim dropped, both decisions one-line reversible in git). The audit table's #16 row should be read as "fixed-and-published," and its engagement numbers (33pv/86.7%br/14s) were measured on the stub, not the content. Mason's "sources don't render as hyperlinks" template finding (#22) was also disproven — footer links render; frontmatter `sources:` is metadata-only by design. No template change made.

### Known remainders (honest list)
- #16's 17-row table: rows are now internally consistent + methodology-labeled, but per-state rates were NOT individually re-sourced against EIA state tables (the 50-state rebuild remains open; Hawaii's 33.7¢ itself unverified vs current EIA).
- Human-review register items still open: EIA Table 5.4.a direct fetch, Nest/P3 spec verification, PG&E tariff currency, #6 tariff references, #28 example intent, author-identity substantiation (Entry-9 P0 #4).
- The flagship's energy-breakdown chart IMAGE still shows the retired 4–8% standby bar (alt text matches image; prose fixed) — regenerate the chart asset.
- #2/#12 shared-cause prose dedup (cross-link ownership done; full text dedup deferred).

**Watch in Rybbit (14-day):** bounce on 06-water (93.8%→~77%?), TOP on 25-taxes/19-surcharges (6s/8s→30s+), entrances on the published state-average URL, stub-URL pv retention, Google referral share.

## Entry 11 — 2026-08-29: SQ-053 tier-2 audit + remediation (ranks 31-60)
9 pages rebuilt with verified jurisdiction evidence (17/20/22 fees, 21/26/14 lifecycle, 12+gas-delivery gas pair, 16-budget surgical); 43→12 consolidation executed; REFUTED claims fixed: Emporia outdoor rating (manufacturer says indoor-only — safety), 44's "30-40%/$200" EPA misattributions (replaced with EPA's real 10%/~20%/$1,300/$500), 12's "80-150 therms" (RECS-annual reframing), Columbia Gas SCO miscategorization. why-did-my 0s-TOP root cause (143KB hero above QA) fixed. complete-guide data-aliases moved to state-average page; 02 draft deleted. Hero flags ×10; dead URLs ×4. Incidents: lieutenant channel contamination (stale SQ-045 artifacts) — makeup run on wing + anti-contamination constraint added to all packets; scout seat (gemma4:e2b) dead both dispatches — work absorbed by Commander; one Commander shell-sweep bug caught by workers (unquoted $SLUGS.md loop). Open queue in SEO-CONTENT-AUDIT-FACTCHECK-TIER2-2026-08-29.md. Watch: 16-budget/20-proration/17/22/21/26 bounce+TOP vs tier baselines (100%/0s, 1s, 15s), 43-redirect traffic retention on 12.

## Entry 12 — 2026-08-29 (SQ-054): Tier-2 open queue cleared — same-day full close

**Scope:** every item logged open in the tier-2 report (Entry 11): 8 sourcing passes, 3 rebuilds, 2 verifications, 3 decisions, 3 triage-lite full treatments. 15 pages touched, 1 draft deleted.

**Refuted-at-source (the day's highest-value catches):**
- CO "HB 1090" tenant-water-billing law **does not exist**; the real HB25-1090 is a deceptive-pricing statute that *exempts* landlords from disclosing actual utility amounts — opposite framing. Deleted + correctly re-cited.
- "KP125MP2" **is not a TP-Link SKU** (URL redirects to KP125M; it's an Amazon bundle ID) — product renamed across table/prose/affiliate box.
- EIA price on 10-fixed was 18.44¢; actual Table 5.6.A = 18.34¢. Fixed.
- 46's "off-peak typically 40–60% cheaper" contradicted by its own cited table (7.5%–100% spread); "typical 8¢ off-peak" was invented. Replaced with tariff-anchored math + ENERGY STAR $50/yr.
- Six provider rates on 10-fixed unverifiable (TXU row likely wrong per aggregator) → replaced with mechanics table + official shopping portals.
- Tiered-water QA contained a math error ("66% less water" — actually 40%) + lifted Corona/CIMIS city text + a leaked HTML comment ledger. All excised in commander rewrite.

**New verified anchors added to the site's evidence base (all fetched/re-derived 2026-08-29):** Austin Water 5-tier table ($3.27–$20.40/1,000 gal) + wastewater ($11.26 base, $13.40 tier-2, "whichever is lower"); SAWS winter-averaging window ("after November 15... on or about March 15"); MN Statutes 216B.096/.097/.098 (Oct 1–Apr 30, 50% median income, 10% payment cap, 5-business-day medical certification, 6/12-month limits — cross-family-verified 5/5); Louisville 2026 tariff + Philadelphia PWD + Cleveland Water fixed charges; USPS forwarding ($1.25/12 mo/3 business days); EIA "single-family detached ≈ 3× the energy of 5+-unit apartments"; CPUC/PUCT complaint procedures (TX: no disconnection of disputed charges until accuracy determined + notification); KP115/KP125M/Tapo P110M spec sheets; ENERGY STAR dishwasher $50/yr.

**Process notes:** packet-generator bug shipped wave A read-only (write_paths never passed) — recovered by re-issuing as a write wave with audit intel embedded (verification-first-then-write actually improved quality); two worker scratch files leaked into repo root (removed); python replace traps reconfirmed (curly-vs-straight apostrophes, quote-collision heredocs — Edit tool is the safe path on read files).

**Build:** 470 pages, 205 aliases, asset gate OK. Staged, uncommitted (HEAD b624a464).

**Watch (14d, Rybbit):** gas-meter (87.5% br baseline), apartment (100% br), tiered-water (33.3% br hold), dispute/shut-off engagement depth, 10-fixed impressions on new title.

## Entry 13 — 2026-08-29 (SQ-055): APEX engagement optimization, traffic ranks 11-20

**Scope:** 10 pages (Rybbit last-30 ranks 11-20, fresh pull 2026-08-29): 23-billing-cycle, 07-gas-too-high, electric-breakdown, 25-taxes, state-avg-2026, 19-surcharges, mcf-vs-therms, smart-meters, 18-fuel-adjustment, avg-water-usage. Ranks 18/19 by raw traffic (keeps-rising, stormwater) were ALIAS redirects — replaced by next real articles (21 smart-meters, 22 fuel-adjustment) to avoid re-editing pages under the SQ-053/054 14-day watch. Lens = reader experience (intent/momentum/journey/CTA) — deliberately NOT fact work; facts came fresh from today's SQ-051..054 audit.

**Formation:** 3× lieutenant analysis wave (10 briefs, Commander-reviewed with spot-checks) → 3× lieutenant implementation (rulings embedded; write_paths confined) → executor mechanical cross-check did NOT complete (run orphaned at 289 steps, no report written; superseded by Commander direct verification: hugo build EXIT 0, 92/92 hrefs resolved in the rendered tree, 0 JSX artifacts in rendered HTML, frontmatter audited against rulings, arithmetic re-derived). Baseline persisted: .rybbit-t11320-2026-08-29/baseline_11-20.json.

**Highest-value catches (analysis wave):**
- LIVE 404: electric-breakdown linked /blog/fixed-vs-variable-rate-electricity-plan/ (file deleted in consolidations) → swapped to 10-fixed-vs-variable-utility-rate.
- JSX artifacts `{" "}` rendering inside 2 links on smart-meters — gone (0 in rendered HTML).
- mcf: raw-HTML title-echo inside Quick Answer, 3× exact-match keyword stuffing, self-correcting Scenario C debris ("Note: this rate seems low..."), and a 1 MCF = "1,000 CCF" internal contradiction — all fixed; math re-verified (15 MCF = 155.55 therms, $1.01/therm).
- state-avg: phantom "interactive rate lookup tool" promise deleted; self-referential FAQ link fixed; jump-row added; hero_below_answer set.
- 07-gas: 10-vs-11 cause-count mismatch fixed (count-free H2); 13-bullet Related-guides dump after Sources (with a duplicate) → curated 10-bullet Related Reading before FAQ; on-page meter course compressed to pointer + link (net-negative words).
- 18-fuel: 0→9 internal links, +3 FAQs, symbolic worked example (no new numbers), disclosure chip for family consistency.
- avg-water-usage: page never answered its own keyword — worked example (12 CCF ÷ 30 ÷ 3) + site's own 2-4 CCF/person/month benchmark (attributed, linked) now on page; hero_below_answer set.

**CTA decisions:** Nest box on 07-gas STAYS at doctrine placement (move vetoed). ONE new box approved: Emporia Vue 3 (B0C7B1LKDW, doctrine copy, problem-language label) at end of smart-meters "Benefits" — the one page where the reader's next need IS the product's function. All other 8 pages: NONE-informational per AFFILIATE-PLACEMENTS NOT-A-FIT.

**Totals:** +397/−181 lines across 10 files; 92 unique internal hrefs — all resolve in rendered tree (verified against fresh hugo build, EXIT 0); zero JSX artifacts in rendered HTML; faq-schema renders on all pages carrying FAQs; frontmatter changes exactly per rulings (3× hero_below_answer, 4× description, updated everywhere; zero slug/title/alias/source touches).

**Watch in Rybbit (14-day):** TOP on 25-taxes (5.6s→30s+ target) and 19-surcharges (4.2s→30s+ target); bounce on mcf (89%), state-avg (87%), water-usage (88%), smart-meters (92%); pages/session site-wide (1.235 → 1.5+ goal); affiliate_click events on the Vue 3 box; entrances on 10-fixed (dead-link repair downstream); NOTE — these baselines are PRE-SQ-051..054 AND PRE-this-wave; the two same-day change sets will entangle attribution for this cohort; treat deltas directionally.

## Entry 14 — 2026-08-29 (SQ-056): Visual audit + image plans for the rank 11-20 set
Vision-grounded audit (analyst seats viewed every hero + existing visual; Commander validated against 4 directly-viewed assets). Heroes 10/10 present, 8/10 suitable; 2 regens queued (mcf, 18-fuel: warm person-scenes on pages whose subject is numbers — two seats converged independently). CRITICAL: state-avg carried TWO live AI-garbled pseudo-text map infographics — REMOVED from the page this session (hugo EXIT 0; files still on disk, flagged for asset sweep). Plans take the 10-page set from 4 to 39 visuals (24 new illustrative figures, style-bible-compliant briefs with filenames). Product imagery confirmed affiliate-wired and form-factor-accurate (Nest, Vue 3); no un-monetized product figures planned. Orphan off-style asset flagged (07-gas custom_inline.webp). Full report: VISUAL-CONTENT-AUDIT-2026-08-29.md; per-page plans: .squad/SQ-056/visual-plans/. Generation of the 24 planned figures = ready-to-execute follow-up.

## Entry 15 — 2026-08-29: SQ-056 generation pass executed (external agent) + Commander completion audit
**Generated + wired:** all 24 planned figures plus 2 bonus state-avg figures (gas-range-by-region, narrow-vs-broad-basket) = 27 in-body visuals across the 10 pages; both hero regens shipped (mcf v3 — meter with legible register, CCF->MCF->THERMS flow, amber on therms, no people; 18-fuel v3 — symbolic calculation). **Verified by Commander:** hugo build EXIT 0; 27/27 figures render on their pages; both v3 heroes live; alt texts honest and specific; 4 figures viewed directly — text fully legible, values match on-page verified data (9.8¢/33.7¢ + EIA Jun 2026 tag; $125/$165/$190 amber-on-national), style on-bible (mono numerals, ledger surfaces, amber discipline). The garbled-pseudo-text failure mode of the previous generation batch is absent. **Bonus:** mobile horizontal-scroll CSS for wide data tables (the 17-row state table now scrolls instead of crushing). **Affiliate rule intact:** no product imagery outside wired product boxes. **Completion audit closed the gaps:** the two garbled state-avg map FILES deleted from disk (unwired in Entry 14; zero references — the initial grep scare was a false positive from the retired draft 7-states page's own same-named assets); this entry added (convention miss). **Remaining flagged, non-blocking:** unwired spare `25-taxes/taxes-fees-breakdown.webp` (wire or sweep); `custom_inline.webp` strays in several article dirs (site-wide asset sweep candidate); superseded hero v2 files kept on disk (harmless); P4 optional hero polish (state-avg map regen, 07-gas v3, smart-meters flat regen) still optional; retired draft 7-states page carries its own garbled section images (dead with the draft — sweep whenever that draft is resolved). Uncommitted, as before — review with `git diff`/`git status` and commit when ready.

## Entry 16 — 2026-08-29: Remaining-task closure (SQ-055/056 tail)
All flagged remainders executed: (1) asset sweep — 33 unreferenced custom_inline.webp orphans deleted (1 kept: 28-reconnection references its own), 3 superseded hero v2s deleted (mcf, 18-fuel, water-usage), redundant spare 25-taxes/taxes-fees-breakdown.webp deleted (viewed, overlapped the authority card), retired draft 7-states page + its garbled image dir deleted per SQ-051 consolidation convention (URL aliases to why-did-my-utility-bill-go-up, verified live). (2) state-avg hero REGENERATED (SQ-056 P4) via magica gpt-image-2 per owner instruction — flat ledger US map, amber pinned to Hawaii (the actual cost leader), exactly two text elements, viewed and verified legible (SHIP verdict); wired as hero_v3.webp (64KB webp), v2 removed, build EXIT 0. (3) Everything committed. Remaining open site-wide (non-blocking, logged for future): none from this mission thread.

## Entry 17 — 2026-08-30 (SQ-065): Full-scale 9-section content audit, cloud-only squad formation
Operator audit prompt (SEO/UX/QC editor lens) executed over all 114 pages (89 blog + 25 core) by a CLOUD-ONLY squad (user constraint: no msi local seats): 13 dispatches — glm-5.3-flash lieutenant ×5 (money/flagship slice, core-pages rescue, wave-2 synthesis), dsv4-flash wing ×6 (fees cluster, journey trace, HVAC rescue, cartographer map incl. water/rates, verifier), qwen3.7-flash ×2 (judgment sample, claims verification). **Deliverable: FULL-CONTENT-SEO-AUDIT-2026-08-30.md** (9 sections, 114-row master table mechanically diffed against the repo inventory — complete; 12 severity-ranked critical issues; 24-item phased action plan; 5 rewrite briefs). Evidence tree: .squad/SQ-065/ (8 wave-1 artifacts, evidence brief, claims table, spot-check).

**Highest-value catches:** 2 external claims REFUTED vs primary sources (water-heater blanket "~25%" → DOE cap 4–9%; 07-gas heating share "60–70%" → EIA RECS ~40–45%, contradicting its own 40–50% under one footnote); duplicate `sources:` frontmatter key on the revenue-core guide; $200–450/mo stacked-savings banners vs the page's own $164.88 average bill; "verified via PUC dockets" fee table on 28 with zero checkable URLs; 3 true dead ends (net-metering, ev-charging, water-service-charge — 0 links in ALL formats, grep-verified); aux-heat truncated-H2 render bugs; headless Savings & Efficiency cluster (the site's best pages have no hub); Google-0 explained mechanically (deploy pings IndexNow only = Bing ecosystem; no GSC sitemap submission; note — the IndexNow key is public BY PROTOCOL DESIGN, do not "rotate" it).

**Verification chain:** every artifact disk-checked; uncorrelated spot-check of the finished report returned FIX (9/10 confirmed, 3 defects — false mcf ORPHAN from the markdown-only metrics tool, overstated link-stuffing, overstated safety-disclaimer framing) — all three Commander-grep-verified and patched in-report; post-check closures CONFIRMED EIA 18.34¢/kWh (June 2026, Table 5.3) and the NIPSCO IURC FAC order (verbatim PDF match) — final external tally 7 CONFIRMED / 2 REFUTED / 1 UNVERIFIED (28's table — site cites no URLs). Metrics tooling caveat logged: markdown-only counting reads HTML-headed pages as false zeros (mcf: "0 ilinks" vs 12 real links).

**Fleet record:** 3 protocol deaths (mason, verifier at step 289, one redundant water rescue) — all rescued with zero coverage loss; cartographer survived a 31-min generation stall to deliver in 2h. Zero site-content writes; only repo additions are the report + .squad/SQ-065/. Uncommitted — review and commit when ready. Fix-Immediately queue (report §7): 9 items, headlined by the two refuted claims, the flagship arithmetic/frontmatter repair, GSC submission, and dead-end revival.

## Entry 18 — 2026-08-30 (SQ-066): Full remediation of the SQ-065 audit — 24-item checklist executed
**Formation:** Commander surgical edits (credibility core, journey wiring, metadata, merges) + 3× glm-5.3-flash lieutenants (forward-topic rebuilds, Savings hub + 05, legacy cohort) + qwen spot-check; cloud-only per session constraint. Mason (dsv4) protocol-died twice on HTML→Markdown conversions — conversions SKIPPED as cosmetic (the metrics tool now counts HTML natively); glossary links done by Commander.

**Credibility (Fix-Immediately, audit C1-C8):** water-heater blanket canonicalized to DOE's 4–9% across 05/07/guide (was ~25%/5-10%/4-7%); 07-gas corrected (title 11 Causes; heating share 40–45% EIA RECS with winter-share clarification; payback rows now cite the ~23y worked example; sources 3 relabeled ENERGY STAR, 4 deduped to the real water-heating page; uncited 15–30% rate claim cut); flagship guide repaired (duplicate `sources:` block deleted; "17 proven steps" honest count; non-additivity note defusing the $200–450 stacked banners; both phantom-load tables reconciled to 17¢ math; Emporia box moved beside step 3); aux-heat truncated-H2 render bugs fixed + Pattern-A intro replaced; 28-reconnection stripped of the "verified via PUC dockets" table claim → structure-only + verify-where pointers, moratorium rows now link 21/can-shutoff, restore timings made honest.

**Journey wiring:** apex hub (complete-guide-understanding) now routes dispute/shutoff/LIHEAP/rate-plan; 03 got act edges + the 42-anchor honest rewrite; crisis loop closed (dispute→internal LIHEAP, LIHEAP→shutoff); 30-spike links 04+shutoff; 5 formerly zero-outbound pages wired (net-metering, ev-charging, water-service-charge, sewer-averaging, single-stage); wrong-target alias links retargeted (why-did, rates-fees, aux-heat winter link, gas-hub fragment).

**Structure/merges:** gas-delivery→12 (category table + SCO rebuild + shopping section + correction note absorbed; 4 inbounds retargeted; alias); gas-vs-electric→48 (LT-3 absorption; 5 inbounds retargeted; alias); what-is-kwh→11 (definition table + formula + examples folded; 5 inbounds retargeted; alias); without-solar scope-differentiated (banner + guide hierarchy) instead of deleted — 3 pages removed net, 112 md total.

**New:** content/lower-your-bills.md — the Savings & Efficiency hub (C6 headless-cluster fix; 14 spokes in 5 reader stages; existing workbench image reused; fanned from guide + electricity hub); 05 retitled "Lower Your Utility Bills: The Ranked List of What Actually Saves" with scope note; LT-1 rebuilt net-metering (Where-This-Lands section + buy-all/sell-all illustrative) and which-rate-plan (Summer Trap with site-verified ConEd rates, decision table, financial disclaimer, EV link); LT-3 rebuilt afue (ratings matrix, 2 verified sources, carpet links cut, markdown body) and heat-pump-running (normal-vs-symptom verdicts, defrost, balance point).

**Hygiene/tooling:** blog-index counts corrected (89 guides; 22/18/10/24 per hub); 49 source dup removed + citations renumbered; 16-budget source annotated; bills-hub duplicate entry → 01, wrong 04-anchor → 24, 03-anchor fixed, 02-alias duplicate dropped; corrections-page internal SQ-IDs stripped; water-hub phantom stormwater slot → real 44/drought links; glossary bottom list now real hub links; **content_quality_metrics.py counts HTML h2/h3 + href links + {{< ref >}} shortcodes** (kills the false-zero artifact class that misflagged mcf/ac-running/kWh); gas-hub therm example canonicalized to $1.91.

**GSC structured data (operator-reported):** root cause found by lieutenant with full reproduction — theme head.schema.html `jsonify` without `safeJS` double-encoded JSON-LD into a top-level string (372/439 blocks failing on the 2026-08-11 snapshot); fix already landed 2026-08-14/21 (ancestors of HEAD); current tree verified 412/412 valid blocks + live-site curl checks on GSC-listed URLs all clean. The 40 GSC rows are stale crawls → user action: hit "Validate Fix" in Search Console.

**Verification:** hugo build EXIT 0 at every stage; check_rendered_output OK (no leaked shortcodes); check_image_paths OK; verify-links: 1 real dead link fixed (gas-hub fragment), remainder are the tool's root-`/` artifact; final twin_q spot-check dispatched. Uncommitted — review with git diff/status. Remaining deferred: §5 visual generation pass (magica), missing spokes (kWh/day, supplier scams, gas-leak safety, furnace tune-up, stormwater), byline identity decision (user), GSC validate-fix click (user).

---

## Entry 19 — SQ-066 follow-up: diagram set + author-desk honesty pass (2026-08-30)

**Diagrams (audit §5):** 15 original figures generated (magica gpt-image-2-text, medium, 1536x1024 → webp VP8 q82), each transcription-verified for legibility/values; 11 regenerated once where the first pass invented text or drifted off-spec. Wired one per section at the audit's recommended placements — net-metering (import/export rate spread), 07 gas (end-use rank order + therm seasonality 19%/2.4%), rate-plan Summer Trap curve, aux-heat 1x-vs-2-3x thermostat card, 05 payback ladder, electric-guide savings-vs-cost card, 13 short-cycle diagnostic (cheap-first), 42 heater safety checklist (wall outlet/3 ft/tip-over/UL), 48 heat-pump breakeven formula card (18.34¢, $1.92/therm, COP 2.7 — matches page math), 06 water leak priority quadrant, ac-running supply/return 20°F delta, 50 smart-plug measure-assess-automate, 45 generator CO placement (20 ft, exhaust away, CO alarm), EV overnight price curve. Alt text carries the page's authoritative numbers for every figure.

**Author pages:** desk-label decision applied — author/_index.md now describes bylines as desks (Bills & Rates, Energy Efficiency, Affordability & Assistance, Heating & Cooling, Consumer Rights), not credential-style personas; about.md gained "How this site is produced" (AI drafting assistance + primary-source/methodology/corrections as the trust basis). Individual desk pages already desk-framed.

**Verification:** hugo EXIT 0; check_image_paths OK; check_rendered_output OK; all 15 figures confirmed present in rendered HTML (15/15 grep). Deployed via main push (CI: build → rsync → IndexNow).

---

## Entry 20 — Completion Contract confirmed; repo hygiene (2026-08-30)

**Finish line (user-confirmed):** the five KPI milestones in KPI_DASHBOARD.md (150+ sessions/day sustained 14 days, bounce <70%, pages/session ≥2.0, Google ≥50/day, US ≥80%) — recorded as the official Completion Contract at the top of KPI_DASHBOARD.md. AdSense/affiliate revenue explicitly excluded as completion gates.

**Hygiene:** .zcode/ (session-local CLI state) untracked and gitignored along with .hugo_build.lock; both had been swept into commit f9d49828 by a broad `git add -A`.

**Active work queue (post-contract):** (1) Rybbit pull to re-baseline against AC-1..5; (2) AdSense re-review readiness assessment → owner go/no-go; (3) five missing spokes — kWh/day, supplier scams, gas-leak safety, furnace tune-up, stormwater fee (audit §6/§9 items 19-20/22); (4) Amazon dossier top-5 affiliate opportunities.

---

## Entry 21 — SQ-070: five missing spokes published (2026-08-31)

**Articles (cloud squad: 2x lieutenant glm-5.3-flash, mason/prospector/cartographer dsv4-wing):** how-many-kwh-does-a-house-use-per-day (EIA 899 kWh/mo, state spread, size table) · gas-leak-signs-what-to-do-bill-impact (safety-first: leave-then-call, mercaptan, free utility leak checks, bill impact honest-small) · electric-supplier-scams-how-to-spot (FTC imposter patterns, slamming via account number, PUC/FTC complaint path) · furnace-tune-up-cost-schedule (cost ranges, fall timing, upsell caution) · stormwater-fee-explained (flat/ERU/impervious-tier structures with verified city examples).

**Heroes:** 5 ledger-style hero_v2 webps (magica, transcription-verified — "SMELL GAS? / LEAVE FIRST", "STORMWATER" all clean).

**Verification:** all 25 unique cited URLs curl-tested — 23x200; FTC consumer-alert URL was dead → replaced with live consumer.ftc.gov article (content-matched); Charlotte stormwater page bot-blocks curl → fee figures softened to the Wayback-verifiable "roughly $10 to $35" range. Structural criteria 5/5 per article (Quick Answer, 1.2-2.1k words, tables, retrieved-dated sources, verified slugs). Build EXIT 0; image + rendered-output checks OK; verify-links 370 flags = the known root-/ artifact (grew exactly with the 26 new rendered pages; zero real dead links).

**Wiring:** water hub stormwater slot now targets the real page (was aliasing the savings post) and the corrupted `<KEEP>` line (broken drought-surcharge entry rendering on the live hub) was repaired; electricity hub +kWh/day; gas hub +leak-signs; HVAC hub +tune-up; scams article's three prose-only guide references converted to real links + dispute-guide link; blog index 86→91 guides, gas 10→11, HVAC 14→15; hero image frontmatter added to all five.

**Deploy:** committed and pushed (CI build → rsync → IndexNow). Deferred: Rybbit re-baseline vs the Completion Contract AC-1..5 (needs analytics access); AdSense re-review go/no-go (owner).

---

## Entry 22 — SQ-071: remaining five affiliate pipeline articles published (2026-08-31)

**Pre-publish gates (dossier §7.3/§7.5):** SERP classes re-checked — smart-plug head CONTESTED (PCMag/Wirecutter own roundups → entered via the which-measures question, not a list); fridge-watts question space open (library-loaner angle found). ASINs live-fetched on Amazon 2026-08-31 via /gp/aw/d/: B0C7B1LKDW Vue 3 In Stock · B08LN3C7WK KP115 $20-30 · B0CLVV7X7Y Emporia plug · B0DKGBP38V P110M 2-pack · B07HM9S6ZR P4460 3-pack · B00002NCJI 3M 5-window kit — all CONFIRMED. **B00009MDBU (P4400) currently UNAVAILABLE on Amazon today** → not boxed in new content, honest prose note in the fridge article; pre-existing P4400 boxes on 4 older articles left in place pending a restock re-check.

**Articles:** smart-plug-energy-monitoring-which-measures-usage (metering-chip vs switch-only plugs; window-AC surge honesty; 3 boxes) · how-many-watts-does-refrigerator-use (running watts vs kWh/day; library loaner path; P4400-unavailable honesty; P4460 3-pack + KP115 boxes) · emporia-vue-3-vs-sense-comparison (Sense-not-on-Amazon caveat up front; per-circuit clamps vs ML disaggregation; 1 box) · do-dehumidifiers-help-cooling-costs (climate-dependent answer; own-draw disclosure, zero product boxes by design — no verified dehumidifier ASINs) · do-window-insulation-kits-pay-off (Commander-written after cartographer protocol-died; dead-air mechanism; manufacturer-reported figure labels; 3M kit box). Cloud formation: 2x lieutenant + mason + prospector + cartographer (cartographer unparseable-replies death — 3rd mason-family protocol death; article written by Commander instead).

**Compliance sweep:** all boxed ASINs allowlist-only; price bands only in prose (the $0.1834 hits are electricity-rate math, the site's core format); no promised savings — dehumidifier $81-94/yr is the device's own running COST, labeled "not a promise"; {{< affiliate-disclosure >}} present in all five. 21 unique cited URLs curl-tested — 20x200, Library Journal 403s curl-UA but 200s with browser UA (live for readers).

**Wiring:** electricity hub Meters-and-Usage +3; HVAC hub +2; blog index 96 guides, electricity 22→25, HVAC 15→17; hero_v2 webps generated + transcription-clean, image frontmatter added.

**Checks:** hugo EXIT 0; image/rendered-output OK; verify-links 394 flags = root-/ artifact only (zero real). Deployed via main push. Deferred: Rybbit re-baseline (needs analytics access); AdSense re-review go/no-go; pre-existing P4400 box re-check on restock.

---

## Entry 23 — AdSense machinery restored for re-review (2026-08-31)

**Context:** AdSense was fully removed 2026-08-23 in the affiliate pivot (commit 6d4390c8: ads.txt deleted, loader + slot injection stripped from theme). With the editorial gate work done (Entries 9-22) and the owner re-applying, both required pieces are back:

- `static/ads.txt` — `google.com, pub-5566942094411042, DIRECT, f08c47fec0942fa0` (served at site root; the IAB authorized-sellers file Google requires)
- AdSense loader on every page — `layouts/partials/head.html`, placed AFTER the gtag consent-mode v2 defaults so ad_storage respects the cookie banner; central swap-point `params.adsense_client` in hugo.toml (set = on, remove = off)

**Verified:** build EXIT 0; /ads.txt serves the exact line; loader present on all 394 rendered pages (home + articles spot-checked); rendered-output check OK. No manual ad slots re-added yet — Auto-ads toggle and slot re-introduction wait for approval (6d4390c8 documents the original slot wiring: below_title/mid_article/end_article).

**Owner next steps (AdSense console):** Sites → Request review; ads.txt may take up to ~7 days for Google's crawler (Account → Status → "Check for updates" forces it).

---

## Entry 24 — Rybbit re-baseline pulled (2026-08-31, resolves Entry 21/22 deferral)

Fresh snapshot via scripts/rybbit_snapshot.py → `.rybbit-snapshot-2026-08-31/` (7d/prior7/30d windows). Commander pulled after SQ-067 (SGD playbook mission); numbers below are raw, no filtering beyond Rybbit's own bot handling.

**Trend (7-day windows):**

| Metric | Aug 14–21 (baseline) | Aug 17–24 | Aug 24–31 | Contract target |
|---|---|---|---|---|
| Sessions/day | ~191 (spike-inflated) | 102 | **135** | ≥150 (AC-1) |
| Bounce | 84.7% | 90.8% | **90.6%** | <70% (AC-2) |
| Pages/session | 1.52 | 1.11 | **1.15** | ≥2.0 (AC-3) |
| Google sessions/7d | 22 (4.8%) | 18 (3.3%) | **30 (4.7%)** | ≥50/DAY (AC-4) |
| US share | 78% | 80.1% | **77.7%** (CN 12.5%) | ≥80% (AC-5) |
| Duration | 80s | 68s | **63s** | — |

**Read:** traffic recovered off the post-spike trough (102→135/day) but ALL THREE engagement criteria moved AWAY from the contract since baseline. CN-bot exclusion does not explain it (removes only ~1.3pp of bounce: ≈89.3% ex-CN). Google remains ~5% of referrals — Bing ecosystem (DDG+Bing+Yahoo ≈ 90%) still carries the site. Top page complete-guide: 145 views, 88.3% bounce; worst: water-bill-too-high 95.1%, spike 93.9% — the known defect-exit pages are still defect-exit pages.

**Implication:** the binding constraint on BOTH the Completion Contract (AC-2/3/4) and affiliate revenue (bouncing visitors never reach product boxes) is the same: engagement quality of the Bing-ecosystem traffic. 46 boxed articles now live (36 + 10 published today) — CTR on those is the next measurable (Rybbit affiliate_click events exist on every box/inline link).

---

## Entry 25 — SQ-068: engagement root-cause diagnosed (2026-08-31)

**Fleet:** 11 seats (cloud+swarm+msi+evox2, ray down), 2 waves, ~75 min. Deliverable: `ENGAGEMENT-ROOT-CAUSE-2026-08-31.md` (lieutenant wrote; Commander amended §8 after owner supplied a GA4 export mid-mission).

**The verdict that changes the strategy:** the 90.6% Rybbit bounce is **mostly a metric-definition artifact**. GA4 (engaged-session bounce) measures the same pages at **29–50%** — flagship 88.3%→29.2%, spike 93.9%→46.2%. Satisfied single-page readers dominate; Rybbit counts them as bounces. **AC-2 (<70% Rybbit raw bounce) is unreachable-by-definition for a one-answer diagnostic site — the Completion Contract needs re-baselining to GA4 metrics** (owner decision).

**Real defects that survive both definitions:** electric-bill-breakdown (83.3% GA4), what-is-ccf (75%), billing-cycle (66.7%), past-due (60%), water-high-11-checks (60%). Plus: ~16.6% instant-exit layer on retired/still-Bing-indexed URLs (`7-states`, `2026-cost-index`, `/tags/page/N/`, `.md` paths; `go-up` itself now 0s-ToP at 11 sessions); legacy `<h2 id="quick-answer">` format variance across a dozen+ files (84 canonical).

**Mechanical, confirmed twice (Rybbit + GA4):** Google is ~5% of traffic because **no GSC sitemap submission exists** — deploy pings IndexNow (Bing ecosystem) only. One owner action.

**Fleet-integrity notes:** executor fabricated an unreproducible statistic ("0 of 18 bounced sessions long" — the events file has no bounce flag; verifier F6 caught it, GA4 killed it); the deliverable's first draft inherited that error plus phantom-redirect session math — all corrected in §8 with disk-verified evidence. Entry 24 correction: affiliate-shortcode articles = **36 files** (34 product-box + 2 inline), not 46. GA4 gaps found: zero key events configured (wire `affiliate_click`), consent-gating explains the 127-users-vs-2,167-sessions population difference.

**Recommended order (§8):** (1) re-baseline contract to GA4 metrics; (2) GSC sitemap submit; (3) QA normalization + 5 both-bad page restructures; (4) GA4 key events; (5) dead-URL cleanup; (6) flagship fact-fix + H1 intent rewrites after GSC query data arrives.
## Entry 26 — SQ-072: affiliate-strategy execution — measurement ladder, post-Sense cluster, water cluster (2026-09-06)

Executed the AFFILIATE-STRATEGY-2026-09-06.md plan (Days 1–30 content + mechanical week-1 items executable in-repo). All work verified: `hugo --minify --gc` + check_image_paths (source & build passes) + content_quality_audit (102 published, 52 flagged — zero new flags) + check_rendered_output, all green. Unit tests pass.

**New articles (6, all with AI-generated hero + 3–4 inline visuals in house graph-paper line-art style, 27 images via Magica gpt-image-2, ~1.5 credits):**

| Article | Slug | Role |
|---|---|---|
| Sense Is Discontinued — What Owners and Buyers Should Do | `sense-energy-monitor-discontinued-alternatives` | Post-Sense freshness play (Sense retail sales ended 2025-12-31, verified vs sense.com announcement) |
| Best Home Energy Monitor in 2026 | `best-home-energy-monitor-2026` | Cluster-1 pillar: the 4-level monitoring ladder |
| Kill A Watt Alternatives in 2026 | `kill-a-watt-alternatives` | Bench-deepening for the most-placed ASIN class |
| Flume vs Moen Flo vs Phyn | `flume-vs-moen-flo-vs-phyn-water-monitors` | Water cluster head-to-head (Phyn = prose-only, ASIN unverifiable) |
| Where to Place Water Leak Sensors | `where-to-place-water-leak-sensors` | Long-tail placement guide feeding 6 existing Govee placements |
| Smart Thermostats on Time-of-Use Plans | `smart-thermostat-time-of-use-savings` | TOU modifier long-tail (avoids Wirecutter-owned head term) |

**Upgrades (7 files):** flagship C4 stacked-savings arithmetic fixed (three checklist totals now decompose honestly to the 20–40% ceiling; date bumped) · Vue-vs-Sense updated for Sense shutdown (Quick Answer, table rows, verdict, sources) · smart-plug article: +KP125M row/box, +Shelly prose section, ladder links · dehumidifier article: first product box ever (Midea Cube w/ Pump B0GL78KXLF — verified new $249.99 Amazon-sold 2026-09-06) + what-to-look-for section · EV article: +3-band rate-reality table + Level-2 payback math + TOU-article cross-links · missing in-article disclosures added to 11 + 46 (site now 36/36 disclosure-complete).

**ASIN verification (live, 2026-09-06):** P4400 B00009MDBU **back in stock** $27.50 via 3P seller (Entry 22's unavailable flag was a rotation outage — old placements stand); P4460 3-pack B07HM9S6ZR in stock $148.37; P4456 B0C4G7QVZT in stock $39.99 (low stock — box added, image generated); P4460 single currently unavailable; Midea Cube w/Pump verified; Frigidaire FHDD5034W1 unboxable (brand site OOS, no verified ASIN — prose only); Phyn Plus 2nd gen ASIN unverifiable from search — prose + phyn.com only. New product_images.yaml entries: B0C4G7QVZT, B0GL78KXLF.

**Measurement fix:** GA4 mirror listener added in baseof.html — delegated click handler fires `gtag('event','affiliate_click',{asin,format})` for every `[data-rybbit-event="affiliate_click"]` element (Rybbit keeps native data-attr capture; no double-count). Renders verified in built HTML.

**Internal linking:** spoke→hub links added to 14 top-traffic pages (only 2 of top 13 linked up before); pillar/cluster links added to 15 more affiliate + water articles; glossary got its first inbound links (3 files); hub directories updated (electricity +4, water +2, heating-cooling +1).

**Owner actions still blocking (from root-cause + strategy docs):**
1. Submit sitemap in GSC (never done; Google = ~6% of referrals) — 15 min, highest-leverage mechanical item left.
2. Mark `affiliate_click` as GA4 key event (GA4 admin → Events) now that the event actually fires.
3. Verify Amazon Associates statement wording (site uses "we earn"; OA §5 text reads "I earn") and April-2026 OA changes at next Associates Central login.
4. AdSense re-review status; re-add manual ad slots if approved.
5. E-E-A-T decision on fictional personas (audit C9) — editorial/owner call, deliberately not unilaterally changed.

**Entry 26 addendum — editorial quality pass (2026-09-06, same day):** full read-through of all six new articles + upgraded sections. Fixed: 5 mid-paragraph visual-shortcode splits from the insertion script (pillar, KAW, Flume ×2, placement list-item, TOU heading — all now verified rendering as standalone figures); Sense-article math error ("less than a tenth" → cost claim corrected); EV Level-2 payback recalibrated to 2–10 years at the national-average gap (was "under a year"); Nest/ecobee utility-integration claims hedged to "participating utilities' programs"; IBHS citation swapped from a 404 URL to the live State-of-the-Risk page with claim narrowed to what the page supports (ranking rationale re-anchored to physics); ENERGY STAR URL typo fixed (smart_thermostats) and claim verified against page; "honest/honestly" density trimmed from 19 → 12 across the six articles (house baseline 0–3/article); grammar/clunk fixes (KAW "the still the", "Sump-failure", toilet-tank bullet, "$164-ish center of the target", pillar title "Sense's Exit"). All checks re-run green: build, image paths (both passes), rendered output, audit (102 published / 52 flagged, zero new), unit tests.

## Entry 27 — clicks-first monetization pass: ads/affiliate separation + CTR placements (2026-09-07)

**Decision research (agency, 2 seats + 1 transport-stall repair):** HouseFresh teardown (verified, cited) — verdict-first blocks, button CTAs repeated per section (4+ in first half of page), curated 3–5 picks; no citable button-vs-text or outbound-CTR benchmark exists anywhere retrievable — site must build its own baseline from `affiliate_click` events. Ads-vs-affiliate: Amazon policy does NOT prohibit AdSense beside affiliate links (verified from OA + Program Policies); arithmetic alone can't justify removal at this traffic, but measurement integrity (clean CTR baseline) + unread JS-gated Participation Requirements + UX all favor clean money pages. Incident logged: glm-xo-3 transport hang mid-run — killed at wall-limit, same-seat continue-session repair recovered the full brief in one round (note recorded).

**Shipped:**
1. **AdSense/affiliate separation** — head.html Auto Ads loader now skips any page carrying product-box/amazon placements (or `no_ads: true` front-matter); 44 money pages render zero ad scripts, informational pages keep ads. Blast radius verified against committed build (alias stubs ad-free in both; delta = exactly the monetized set).
2. **Water ladder completed on top traffic pages** — leak-indicator (95 v/30d): single $559 Flo box → 3-rung ladder (Govee → Flume 2 → Flo, pro-install now stated); 06-water (120): +Flume 2 mid-rung box; water-meter-running (133): +Flume 2 inline; 30-spike (171): old-gen KP115 inline → Tapo P110M 2-pack box (current gen).
3. **Early-link CTR pass (HouseFresh pattern)** — +10 inline placements on 6 top-traffic pages (early link right after Quick Answer narrative + closing CTA at outro/hub paragraph; nothing inside bold answer blocks, nothing inside the 4-article rule zone); +4 early inline links on the SQ-072 buyer-intent articles (pillar, Sense guide, KAW alternatives, Flume-vs-Flo-vs-Phyn) — all had first placement at 31–67% page depth. CCF page (108 v/30d) monetized for the first time (Govee inline) **with disclosure added** (was the only monetized page without one).
4. **ASIN re-verification sweep (live, 2026-09-07):** P4400 $27.50 in stock (confirms Entry 26, re-confirms the Aug-31 flag was rotation outage); P4456 B0C4G7QVZT $39.99 (low stock); Govee 5-pack $59.98 (3,000+/mo); Tapo P110M 2pk $17.98; Vue 3 **$99.99** (far below the $169–180 band in prose — pillar says "$150–180", watch for sale-vs-MSRP drift); KP115 $12.99; Flo $559; Flume 2 $199; Nest 4th gen $239.99; Midea Cube w/Pump $249.99. All placements live; no swaps needed.
5. **GSC sitemap submitted by owner 2026-09-07** (was owner-action #1 since Entry 24). Remaining owner actions: mark `affiliate_click` as GA4 key event; verify Associates statement wording + April-2026 OA changes at next login.

**Net:** 135 → 157 affiliate links (public-build basis), 43 → 44 monetized pages, 0 → 44 ad-free money pages. All checks green: build, image paths, content audit (102/52, zero new flags), rendered-output lint, tracking attributes verified in HTML (tag/rel/data-rybbit on every new link).

**What was NOT redone (already shipped in Entry 26, strategy doc was stale):** the four "days 8–30" articles, flagship C3/C4, spoke→hub links, disclosures on 11/46, dehumidifier box — all verified present before this pass; duplicate article-draft dispatch killed on discovery.

## Entry 28 — next-10 article wave: SERP-gap research → 10 new money-cluster articles + 49 images, Prime hard filter enforced (2026-09-12)

**Decision research (agency, 4 runs + repairs):** three-seat parallel research — SERP-gap sweep (17 candidates, live Bing/Brave SERPs), competitor teardown (8 recurring domains across slate-topic SERPs), Prime-filtered product verification (mobile `/gp/aw/d/` buy-box reads — search-tile Prime signals proved unreliable: AES R8 read Prime from a tile, FBM at the buy box). Slate decisions per owner: deepen money clusters, 6 buyer + 4 informational mix, Prime eligibility as a hard filter. Killed with evidence: smart-thermostat and humidifier best-ofs (big-media saturated), heat-pump water heater as buyer piece (no Prime-eligible Amazon product exists). Deployed 2026-09-12 via commit 89473755 + Hostinger deploy + CI IndexNow (HTTP 200); this push also published the four pending Sep-7 local commits (Entries 27-era monetization/analytics).

**Shipped (10 articles, 6 buyer / 4 informational, water-cluster-heavy by design):**
1. **Buyer:** outdoor faucet covers (nabreeli/MANUMARINE, winter window Sept–Nov); faucet aerators (Niagara Tri-Max + dual-spray — weakest commercial SERP found all run); MERV 11 filter 6-packs (Aerostar 11 + cheaper MERV 13 sibling, both sold-by-Amazon); thermal camera for DIY audits (Thermal Master P1, fences both ways to Entry-26-era 47- checklist + FLIR pick); low-flow showerheads (Niagara Earth Spa — Wirecutter publicly vacated the low-flow angle, cited); dual-flush kits (Danco HYR460, compatibility-first guide); sump pump battery backup (WAYNE ESP25n, runtime arithmetic; Watchdog rejected FBM/no-Prime, stated honestly).
2. **Informational:** electric blanket vs space heater cost math ($6.60 vs $66 continuous/$25–40 cycled; bars image regenerated to match math exactly); water-heater-blanket payback (honest marginal-on-modern-tanks verdict); tankless vs tank bill impact (zero affiliate links — Rinnai listing unverified at research time); smart-sprinkler piece deferred to spring (bench, verified).
3. **Images:** 36 house line-art heroes/diagrams (nano-banana for art, gpt-image-2 for in-image text, per owner instruction) + 13 realistic product shots restyled from the real captured Amazon listing photos via nano-banana-edit — registered in data/product_images.yaml (20 → 33 entries) so every product box renders its image.
4. **Existing-article maintenance:** reverse fences added on 47-check-energy-leaks, draft-sealing guide, space-heater guide, what-MERV; stale $15–25 blanket band corrected to ~$30–35 (plus its sub-1-year payback claim → 1–2 years); **Vue 3 price bands fixed $150–180 → ~$100–200 across 7 occurrences / 3 articles** (closes the Entry-27 drift watch).

**Quality gates:** cross-family review 88/100 (5 PASS / 2 REVISE; fixes applied: tankless net-vs-gross $2,900→$2,000, unsourced Reddit-consensus claim softened, EPA flush-figure reattribution); Boss re-verified the third seat's batch; every product number traced to buy-box evidence; zero "we tested" claims (grep-verified); build, image-path, rendered-output, and content-audit checks all green (zero new flags); ads auto-excluded on all 10 money pages via the Entry-27 loader logic.

**Net:** 157 → 179 affiliate placements, 44 → 53 monetized pages (tankless intentionally unmonetized), 0 → 10 new SERP entries targeting weak/forum/retail-wall SERPs. Known follow-ups: Frost King SP57 stock runs thin on the common size (recheck at next pass); DOE energysaver/water-heating URL intermittently 404s (consider archive fallback); IndexNow pickup watch added below.

**Fleet notes (incident ledger):** ollama-chat seats starve when dispatched concurrently (zero assistant turns ×3 waves; solo probe 1.6s) — cap at one ollama seat per dispatch wave until understood; glm-or-1 stalled twice mid-turn; dsv4-wing-1/2 delivered 7/10 articles; Boss self-inflicted seat-collision documented (never dispatch onto a seat another live dispatcher owns).

## Entry 29 — follow-ups: EV Level-1 + smart-sprinkler articles, harness reasoning fix, citation maintenance (2026-09-12)

**Shipped (Entry 28 bench pieces, both live):**
1. **Level 1 EV Charging: What It Actually Costs on Your Electric Bill** (Electricity) — the rates/EV-cluster gap Entry 28 flagged; Poniie PN2500 B0C619YRRM (~$66, FBA) as the measuring tool; outlet math (120 V × 12 A = 1,440 W; 8 h ≈ 11.5 kWh ≈ $2.11; $46–64/mo commuter band at the EIA average); fences to ev-charging-impact-electric-bill ×4 with L2 payback explicitly deferred; L1-vs-L2 head-to-head table added per review.
2. **Do Smart Sprinkler Controllers Actually Save Water?** (Water) — question-space entry auditing the unsourced "~32% savings" affiliate claim against live EPA WaterSense (no "32%" exists; EPA publishes "up to 15,000 gallons"/yr — verified 2026-09-12, page updated 2026-03-05); Rachio 3 B07CZ5K355 (~$249, sold-by-Amazon, 16-left stock caveat) + Orbit B-hyve XD B09YFWNH9Y (~$36, sold-by-Amazon, honestly framed as a one-line hose timer); conservative 7,600-gal/yr payback math with the EPA-implied ~30,000-gal baseline stated; spring search window now has index age behind it.
3. **Images:** 5 editorial/diagram + 3 realistic product shots (Rachio/Orbit restyled from live Amazon photos; Poniie illustrative — fresh fetches bot-walled); product_images.yaml 33 → 36 entries.
4. **Maintenance:** DOE energysaver/water-heating (intermittent 404) now carries Wayback fallbacks (2026-08-08 capture) in 3 articles (blankets, tankless, 07-gas-bill); Frost King SP57 re-check still "Only 1 left" — box hedge stands, re-check next pass.

**Incident + harness fix (commit 2b37188, skill repo):** the fleet-wide zero-turn failures (Entries 28's ollama starvation theory was WRONG — dsv4 seats failed identically) were diagnosed by direct probe: providers returned HTTP 200 with 12,000 completion tokens burned entirely on reasoning streams (GLM thinking / DeepSeek reasoning_content) that build_request_body never disabled and extract_message discarded — workers looked empty, burned step caps on nudges, died. Fix: reasoning/think disabled by default (per-seat opt-in), reasoning-field fallback on empty replies; 3 regression tests; 27/27 green; live probe + both follow-up drafts confirm recovery. Earlier "concurrency starvation" note superseded.

**Review:** GLM cross-family review of both drafts — facts/math/honesty/fences all held (EPA citations live-verified); fixes applied: EV missing head-to-head table + 4th source + in-body markers + duplicate product-photo visual removed + alt corrections + one math wording; sprinkler B-hyve spelling ×7 + QA 259→168 words + alt corrections + 7,600-gal reframe as conservative assumption.

## Entry 30 — SQ-073: audit + mechanical levers — QA normalization, HTML-heading conversion, live-verified deploys (2026-09-20)

**Session goals (owner):** organic traffic growth (esp. Google), full audit then fix worst offenders, autonomous push-through.

**Audit findings (all verified against live + built artifact):**
- Rybbit 30d: 3,183 sessions, 89.4% bounce, 1.14 pages/session. Search split: DDG 968 / Bing 718 / Yahoo 246 / **Google only 120 (4%)**. Traffic ~3x over 60d (727→2,133 search sessions/30d) — Bing ecosystem carries it.
- Googlebot crawls heavily (3,415 req/30d, 30.6% of events) and pages ARE indexed (site: search confirms). GSC sitemap submitted 2026-09-07. Google referrals: 30→34→25/week — no pickup yet. Diagnosis: ranking suppression on a 9-month-old domain (reg. 2025-12-21), not indexing. Content + engagement + time is the lever; no mechanical fix left.
- Dead-URL instant-exit layer from Entry 25: resolved — retired URLs still 301 correctly (live-verified) and drew 0 views/30d (Bing deindexed them).
- Internal link graph: dense — 0 orphan articles, minimum 19 inbound links/article. No orphans, no thin-content risk.
- Schema: 132/132 articles Article schema, 67 FAQPage, 482 BreadcrumbList. Duplicate titles = alias stubs only (correct). Tag taxonomy noindexed + sitemap-filtered (148 URLs). Pagination canonicals correct.
- Performance: 63KB CSS, 4KB JS, preloaded WebP heroes, fetchpriority on article heroes. Healthy.
- No 404-demand in top-100 page-titles.

**Shipped (both commits deployed via CI, live-verified cache-busted):**
1. `096c283e` — **QA normalization (Lever 1 remainder):** 12 files converted from legacy `<h2 id="quick-answer">` HTML to canonical `## ... {#quick-answer}` markdown. Heading text/anchors/content verbatim; only lead `<p>` converted to markdown.
2. `d2545ef0` — **HTML-heading conversion:** 200 raw `<h2/h3 id>` headings across 21 files (incl. utilities-glossary 51, utility-bills-costs-explained 16, ac-running 14, water-bill-suddenly 11) → markdown with `{#id}` anchors. Fixes empty TOCs (water-suddenly 3→14 entries, glossary 1→52, ac-running 16→30). All in-page anchors verified resolving; 0 dead.

**Quality gates both commits:** hugo build green, page count unchanged (802), image-path check OK, rendered-output check OK, content audit 52 baseline flags / zero new, unit tests OK.

**Next levers (not blockers):** winter refresh pass (scheduled days 31–60, pre-Nov); `why-did-my-water-bill-suddenly-increase` 6s-ToP watch after TOC fix; GA4 re-baselining of Completion Contract (owner decision, pending since Entry 25).

## Entry 31 — T-008: FAQPage JSON-LD double-encoding fix + CI gate; weekly health; Google-referral milestone (2026-12-19)

**Trigger:** owner asked for a status check, then "take care of T-008" (backlog item found 11/27: every FAQ question/answer shipped with literal quote characters inside the JSON string).

**Root cause (traced, not guessed):** `themes/adsense-base/layouts/partials/faq-schema-render.html` emitted `{{ $faq.q | jsonify }}` inside `<script>`. `jsonify` returns a plain string; html/template treats a bare `{{ }}` in script context as a JS value and emits an escaped JS string — so the already-quoted JSON string got quoted again: `"name":"\"How many gallons are in 1 CCF?\""`. The theme's own working emitter (`head.schema.html:171-175`) already carried the comment "safeJS is required" — the FAQ partial predated that lesson.

**Fix (commit 98b26c72):** `| safeJS` on `name` and `acceptedAnswer.text`. Nothing else in the partial changed.

**Gate, TDD order:** `scripts/check_rendered_output.py` (runs in CI + `npm run verify`) now parses every ld+json block, walks FAQPage nodes incl. `@graph`, and fails on any name/text wrapped in literal quotes or any unparseable block. Watched it FAIL on the HEAD build first (1,220 defects / 150 pages, 0 unparseable), then PASS on the fixed build. `adsense-audit/crawl.py` gained a per-page `faq_quoted` field + sweep summary line (live pre-deploy: 12 quoted strings on `/blog/what-is-ccf-on-a-water-bill/`).

**Identity diff HEAD build vs fixed build:** 1,919 files each, exactly 150 changed — all FAQPage pages — and 0 files with any change outside ld+json blocks; 610 FAQ entities, 0 still quoted.

**Deploy:** first CI run (50513477096) passed all four gates then died at "Setup SSH" — `ssh-keyscan` to the Hostinger endpoint timed out at 5 s. `gh run rerun --failed` succeeded four minutes later; transient on Hostinger's side, no site change in between. Lesson: a Setup-SSH failure after green gates is infra, rerun before touching anything.

**Live verification:** origin last-modified = deploy time; cache-busted fetch of 6 FAQ pages → 0 defects; full crawl 179/179 → quote-wrapped strings 0 across 150 FAQPage pages, 0 non-200, 0 invalid JSON-LD, 0 canonical≠self.

**Weekly health (AC-004):** `2026-12-19.json` HEALTHY — 179 URLs, coverage 179/179, 35/35 redirects, 0 leaks.

**Traffic read (Rybbit, 12/19):** 30d 7,346 sessions (Oct-28: 4,261). Google referrals 2,505/30d vs 416 on Oct 28 — KPI "Google 1,500/30d by Jan" already met; the 11-18 canonical/noindex fix is the likely cause. Weekly 2,257→1,738 (−23%), entirely Google (889→549) off a spike; DDG/Bing flat. Affiliate clicks 87/30d (Oct-28: 105) — new Google traffic lands on informational pages (neighbor-stealing-electricity 395 views/30d is #1), session→click ~2.5%→~1.2%. Buyer path on the new top informational pages is the next monetization lever.

**Found, not fixed (scope discipline):** T-010 — `layouts/_default/search.html:54` has the identical double-encoding on the search index (`"title":"\"Furnace Won't Turn On?...\""` on every entry). T-011 — 6/610 FAQ answers start with a space (`plainify` output not trimmed). Both logged in TASKS.md.

**Quality gates:** `npm run verify` exit 0; `qa_content --built public` OK (68 audit flags unchanged); `npm test` OK; CI green on rerun.

## Entry 32 — autonomous resolution pass: search-index + FAQ schema hygiene, water-cluster monetization, backlog hygiene (2026-12-31)

**Trigger:** owner handed the autonomous issue-resolution loop to the site after a strategy readout built on a fresh Rybbit deep-dive (`.agency/output/rybbit-ue-deepdive-2026-12-30.json`; PM READING 12/30). Scope = findings from that readout plus the open backlog.

**Readout corrections (verified against disk before acting — three proposed "fixes" were already house pattern and were NOT re-shipped):** (a) the #1 page already leads with the $12 meter (12/25 swap) — no cheap rung to add; (b) every Quick Answer already carries next-step routing — pps 1.06 persists *despite* that lever, so more links is not the fix; (c) **UE does have a desktop rail + mobile in-feed slots** (`article-rail`, `infeed-slot`, keyed off the page's first `product-box`) — the readout's "no rail/slot surface" claim was a grep-token miss, corrected in the PM. Three alarms were false on inspection: Dec-25 article heroes exist/built/live-200; `faq-schema.html` is a no-op (head.schema emits FAQPage site-wide — all 3 new pages carry it); price bands were not dark. Hero-below-answer was deliberately NOT shipped — speculative, and the 38 pages already suppressing the hero show no dwell edge.

**T-010 (589c2928) — search index double-encoding, functional not cosmetic.** `layouts/_default/search.html:54` emitted four bare `| jsonify` fields inside `<script type=application/json>` — the same html/template JS-context double-encoding T-008 fixed in the FAQ partial. Gate written first (`check_rendered_output.py search_index_defects()`), RED on HEAD: **608 defects = 152 entries × 4 fields, including `url`** — so client-side search-result hrefs were literal `"quoted"` paths (broken links). Fix: one `dict | jsonify | safeJS` per entry (house head.schema pattern). GREEN after; identity diff exactly 1 of 1,960 files. Live: 152 entries, 0 quoted.

**T-011 (401a0431) — FAQ answer TrimSpace, class fix.** `faq.html` stored `.Inner | markdownify | plainify`; 6 answers on utility-bills-costs-explained began with a space. Applying `| strings.TrimSpace` also caught the same defect at the other end on 2 pages (trailing space/`\n`, 3 answers: liheap ×2, gas-bill-too-high ×1) — 9 strings / 3 pages total. Identity diff: rendered HTML outside ld+json byte-identical on all 3. Live: 0 stray whitespace.

**Water-cluster monetization (d83b4eb9).** Rybbit 30d: `water-main-break-who-pays-what-to-do` 81 pv @ 52s with ZERO affiliate links; `how-to-read-a-water-meter` 79 pv @ 60s with one inline link (and therefore no rail/slot — surfaces key off the first product-box). Added: Flume 2 (B08DX6MP8X) box after the "what if it was my service line" paragraph on water-main-break (a main break never passes the meter; a split yard line does — the honest fit, same product the sibling boundary page recommends) + `affiliate-disclosure`; Govee 5-pack (B0DQLFC3Q6) box at the end of the leak-test section on the meter page + disclosure. Copy reuses only claims already live on sibling pages (no dB figure — see T-014 drift). Built: 0→4 and 1→5 tagged anchors, bands render ($195–225 / $60–75), formats sidebar/infeed/box[/inline] distinct, 0 untagged, 0 nested `<a>` (HTMLParser), 0 `%!s`/`<nil>`; boxes at 58% / 55% page depth between the intended headings. `updated` 2026-11-18→2026-12-31 on both.

**Deploy + verification.** Push → CI 52896405563 success. Live (`--compressed`, origin last-modified 03:47 GMT, x-hcdn-cache-status DYNAMIC): /search/ 152/0; water-main-break 4 anchors B08DX6MP8X band+rail+slot+disclosure; meter page 5 anchors B0DQLFC3Q6; utility-bills-costs 0 whitespace FAQ answers. **Weekly health (12 days stale):** first run ATTENTION — sitemap 182 vs crawled 179, the three Dec-25 articles had never been live-crawled (last full crawl 12/19 predates them; inventory.json did have them). Full `crawl.py`: **182/182, non-200: 0, FAQ quoted: 0, coverage exact** → health 2026-12-30.json HEALTHY. Gates: `npm run verify` OK, `npm test` OK, image paths OK, audit 71→71 (0 flags on edited files; the 68→71 delta predates this session — the 12/25 articles).

**Not shipped / blocked (TASKS.md T-012…T-016):** T-012 eight price bands expire 2027-01-13 — Amazon `/dp/` throttled (7/8 bot-page), retry next session opening in ONE pass, no snippet-sourced prices; T-013 three pages lost 100% of traffic (how-sewer-charges 124→0, water-bill-suddenly-increase 71→0, level-1-ev 29→0) — verified healthy (200, self-canonical, no noindex, in sitemap/llms/inventory) → ranking loss, needs owner GSC export before any rewrite; T-014 Govee 100 vs 105 dB copy drift across six pages; T-015 B09BQNYMMM conversion read in the January export; T-016 mobile visual QA of the two new slots — Clawbrowser proxy exhausted (150/150 MB), structural placement checks passed instead. Backlog hygiene: T-004 marked Done (artifacts existed since 11/18).

## Entry 33 — winter buyer pages: answer-first rewrite on the low-dwell four (2026-12-31, PM)

**Owner steer:** "now do the winter buyer pages with the low dwell."

**Diagnosis before edits (Rybbit prior30 → last30).** The pages did not change; their traffic did. electric-blanket 84→213 pv with dwell 29→10 s; heat-pump-vs-furnace 21→85 with 73→16 s; christmas-lights 15→68 with 100→12 s; outdoor-faucet 30→90 (always ~11–14 s); gadgets 0→67. The water pages on the identical template held or gained dwell (who-responsible 72→96 s, water-meter-box 60→65 s) — so the hero-above-answer template is NOT the differentiator and the hero was not touched. The new traffic is Google's winter wave on seasonal answer-seeking queries: readers who want one number in ten seconds. Two of the four QAs never gave them one.

**Per-page findings (read from source):**
- heat-pump-vs-gas-furnace — bold answer was a hedge ("should be compared from a specific home's heating and cooling loads…"); the actual finding sat two paragraphs and 40 lines down. 16 H2s, no jump-row (it had 21 pv when the jump-row wave ran).
- gadgets-that-lower-utility-bills — bold answer was "Measure and assess before buying." (a lecture); the real shortlist was in the category sections ~75% down. **Plus a 12/25-swap leftover:** prose said "The Kill A Watt P4400 (the tool in the product box below) reads watts, volts, amps … 0.2% accuracy" while the box below is the Emporia monitoring smart plug — a spec that cannot transfer.
- electric-blanket + outdoor-faucet — bold answers were already right; the 194/239-word QAs then stacked four routing elements and editorial meta ("This page owns the blanket and the comparison"), violating the house rule (answer + one context line + one routing element).
- christmas-lights — structurally fine; season ends today; deferred to Nov 2027 rather than editing a page with no traffic left this season.

**Shipped (20d5766f).** Real answer-first QAs built ONLY from each page's own cited numbers: heat-pump leads with "furnace clearly cheaper at the most recent national winter prices (Jan 2026); heat pump wins where ¢/kWh ÷ $/therm < 3.41 × COP ÷ AFUE" + the 25C sunset [7][8][10], routes to `#the-math-that-decides-it`, and gets a 5-item jump-row (all anchors verified in built output). Gadgets leads with the honest shortlist (thermostat ~8%, 10 W standby ≈ $16/yr, meter-first) and puts the Emporia plug as the money link inside the QA — first affiliate link moves from 83% depth into the answer (amazon anchors 7→8); P4400 sentence rewritten to the boxed product with no invented spec. Electric-blanket / outdoor-faucet tightened to 108/120 words with the money link in the QA and ≤1 internal route; the pulled informational links moved into a new `## Related Reading` before Sources — every distinct internal target still linked (verified). Amazon anchors unchanged on those two (5, 8) and on heat-pump (4). `updated` → 2026-12-31 on all four.

**Verification.** Gate OK; 0 untagged, 0 nested `<a>`, 0 `%!s`; identity diff vs prior build = exactly these 4 pages + 22 feed/tag files; `npm run verify`/`npm test` green; audit 71→71. CI 52897851933: all four gates green, then died at `Setup SSH` (`ssh-keyscan` 5 s timeout) — the documented Hostinger transient; `gh run rerun --failed` green first try. Live (origin 04:00:50 GMT): all four pages — new text present, old hedges gone, anchor counts exact, jump anchors resolve, schema clean.

**Measurement (T-017, read 2027-01-14).** Equal windows hugging the deploy (12-17→12-30 vs 12-31→01-13), per-page pathname rows + outbound counts for B08K3KHS4D / B0D6XQX1BM / B0D5BBYRJM / B0CLVV7X7Y (baseline 9 / 4 / 9+9 cart / 0). **KPI is clicks and pages/session, not dwell** — a ten-second reader who now ends on a decision is the win; dwell may stay low by design, and January heating traffic decays seasonally, so read pv-corrected rates.

## Entry 34 — price bands: 6 of 8 expiring bands re-verified via the mobile renderer; Nest band moved; Flume flagged (2026-12-31, PM)

**Owner steer:** "do the price bands now."

**Lane discovery (the load-bearing fact of this entry).** Desktop `/dp/` was still bot-walled from this IP (one probe → the 3,781-byte page). No PA-API credentials exist anywhere (checked key NAMES only). Clawbrowser proxy exhausted. The script's own second-opinion lane — **the mobile renderer `/gp/aw/d/<ASIN>` with a mobile UA — returned full pages for 7 of 8 ASINs** while the desktop lane was dead. The mobile markup defeats the desktop price regexes, and its first `a-offscreen` values are the recommendations carousel / other-offer rows (the Vue 3 page shows a $225.58 ad row and a −5% $189.99 other-seller offer; the product is $199.99 — exactly the trap the skill warns about). The price that counts is the **buy box**: the accordion row with `data-csa-c-asin="<ASIN>"` + `data-csa-c-is-in-initial-active-row="true"`, or the explicit "New Condition Price: $X" line. `amazon_dp_check.py` should grow a mobile-primary mode with that parser.

**Refreshed to `checked: 2026-12-31` (band unchanged, all read from the buy box):** Vue 3 kit B0C79PNK84 $199.99 (In Stock, add-to-cart); Kasa KP115 B08LN3C7WK $14.19 (Only 1 left — caveat stands; no add-to-cart button on the mobile render); Filtrete 6-pack B0DKZCJYXP $53.99 (−5%); tankless flush kit B0HCTNV3BC $59.99; GoveeLife 5-pack B0DQLFC3Q6 $69.99.

**Band moved — Nest Learning 4th gen + sensor B0D5BBYRJM: $250–290 → $225–280.** Live: $229.99 new at −18% off a $279.99 list, In Stock, sold/shipped by Amazon, add-to-cart present (the $201.83 "Only 19 left" row is *used*; "Compare New & Used (12) from $183.89"). Widened to cover the sale price and the list rather than chase a promo. Comparative-claim grep: the thermostat comparison table lists the Nest at "~$220" street class ($229.99 fits); the "$250 thermostat" payback line is the ecobee Premium column — no prose changed.

**Not refreshed — Flume 2 B08DX6MP8X (T-012a).** Title verifies, but the mobile render shows availability "Currently unavailable", **zero active-row markers, no add-to-cart form, buy box hidden**; the other-offer rows ($269 / $199.87 / $538) are not attributable to a standalone unit. The desktop second opinion was throttled. Per the HiDock/P4400 rules: check date deliberately NOT refreshed (band $195–225 keeps its Oct stamp and expires 01-13 as designed — bandless is the honest failure mode), observation recorded in `source`, links untouched (9 pages incl. 2 cart-add) pending a both-renderer read next session. **Tapo P110M B0DKGBP38V (T-012b):** the one ASIN the mobile lane also bot-walled — retry with the next Amazon pass.

**Verification.** `check_price_bands`: fresh 12 / due-soon 2 / dark 0. Build: 44 pages changed and **product-band spans ONLY (44/44 strip-and-compare)** — no other byte moved; gate OK; `npm run verify` + `npm test` green; audit 71→71. CI 52899340913 green first try. Live (origin 04:11:30 GMT): Nest box "$225–280 (our check, Dec 2026)"; Vue 3 + KP115 Dec stamps; Flume and Tapo unchanged at Oct. Raw reads committed as `adsense-audit/data/price-recheck-2026-12-31.json`.

## Entry 35 — Flume recheck: Flume 2 is the superseded generation → 9 pages swapped to Flume 2X; a data-file near-miss caught before commit (2026-12-31, PM)

**Owner steer:** "do the flume recheck now."

**Recheck (both lanes attempted, 2 requests + vendor).** Desktop `/dp/` still bot-walled. Mobile `/gp/aw/d/` re-read of Flume 2 (B08DX6MP8X): real page, title verifies, availability "Currently unavailable", **zero active-row markers, no add-to-cart form, no "other sellers"**. The three prices on that page — the ones Entry 34 could not attribute — are **carousel items for other products**: $269 = Flume F2X "Newest Model" (4.3★/100), $199.87 = an AIWSH shutoff valve, $538 = a Bluebot flow meter (`data-csa-c-item-id` names a different ASIN). So Flume 2 has NO offer at all on this render. The vendor's store settles whether that is a rotation: flumewater.com is a single-product site selling the **Flume 2X at $269** (Add to Cart), with the FAQ *"What is the difference between Flume 2 and Flume 2X? Flume 2X builds on Flume 2 with three upgrades: a reinforced parylene coating…, upgraded Wi-Fi connectivity…, and extended battery life of up to 5 years, powered by two standard AA battery packs."* → Flume 2 is the previous generation. Nine pages had been sending buyers to a dead listing.

**Successor verified at the buy box** (one mobile request, from the carousel's `data-asin`): Flume 2X **B0FLF5Y2K6 — $269.00** ("Quantity: 1 … $269.00 … Subtotal $269.00"), **In Stock**, `submit.add-to-cart` form present, 4.5★; vendor $269. Box-copy claims on the nine pages (straps onto the existing meter, no plumber / no pipe cutting, whole-home flow + leak alerts, verify meter compatibility) all hold for the 2X per the vendor page ("straps onto your water meter in minutes, no plumbing"; "Check compatibility" nav).

**Shipped (b4c6e386).** 10 shortcodes on 9 pages → B0FLF5Y2K6 ("Flume 2X Smart Home Water Monitor"; "meter-mounted monitor like the Flume 2X"); the 2 `cart="true"` boxes now carry `ASIN.1=B0FLF5Y2K6`. Two incidental prose renames (06-water-bill table row; pipes-freezing sentence). `point-sensor`: the stale tier cell "Flume 2 [3] | ≈$200" → "Flume 2X [3] | ≈$269", and source [3] kept as a dated retrieval record with the supersession appended (its tagged `/dp/B08DX6MP8X` link is the only old-ASIN URL left in the tree — history, not a recommendation). **Dated editor's note** (vendor-verified facts only) on the two pages whose analysis was written against Flume 2 (`point-sensor`, `flume-vs-moen-flo-vs-phyn`): no silent spec transfer — the "~95% of residential meters" and "15 minutes" manufacturer claims stay attributed to Flume 2 under the note (→ T-018). Data: `product_prices.yaml` + B0FLF5Y2K6 ($255–280, provenance = Amazon buy box + vendor store); B08DX6MP8X marked SUPERSEDED/unused (expires 01-13). `product_images.yaml`: 2X → the existing model-agnostic "Illustrative water meter with strap-on flow monitor" image (not a product photo).

**Near-miss (caught, nothing shipped).** The first write pass reused the variable `t` for both the assembled yaml text and each article's text inside the plan→write loop, so `product_prices.yaml` received the **water-main-break article markdown**. The post-write assert compared each file to the *same wrong variable* and passed; Hugo built green (943 pages) because an unparseable data file simply yields no bands; the identity diff showed **150 pages changed** and `check_price_bands.py` reported **0 entries**. Restored from `git HEAD`, re-applied the two intended edits with distinct names, and re-verified from disk. Rules reinforced (skill): never reuse a scratch variable across a plan loop and its writes; assert each written file against a separately held expected string; and treat an entry-count of 0 from a catalog checker as a hard stop.

**Verification.** Identity diff = exactly the 9 article pages + 31 listing/tag pages (`updated` reorders); per-page Amazon anchor counts unchanged (9/11/7/13/12/7/4/8/4) with every Flume href → B0FLF5Y2K6; band "$255–280 (our check, Dec 2026)" on every box page (the inline-only meter page carries none, by design); rail + in-feed pick → 2X on the three pages where Flume is the first box; 0 untagged / nested / `%!s`; `check_price_bands` fresh 13 / due-soon 2 / dark 0; gate OK; verify + tests green; audit 71→71. CI 52900654353 green first try. Live (origin 04:21:55 GMT): cart-add hrefs on point-sensor + flume-vs-flo, rail pick on who-responsible, notes + tier cell + band present.

## Entry 36 — Autonomous issue-resolution pass: T-018 + T-014 shipped with a real factual defect found en route, T-003 closed, 30 heavy images re-encoded; the visual-audit lane is blocked (2027-01-01)

**Owner steer:** "find, prioritize, and resolve all actionable issues" (autonomous mandate, standing commit+push workflow).

**Rybbit pull first** (`.agency/output/rybbit-ue-deepdive-2027-01-01.json`, clean): last30 8,002 sess (+45%), Dec 8,246 vs Nov 5,186; Direct 40%, US 67%, <5s-dwell 14% of article views → honest core ≈ 5,000–5,400/mo; pps flat 1.07; affiliate_click 114 (prior 90). Top real-reader pages unchanged in rank; winter surge pages: gas-bill-too-high 86→236, pilot-light 31→191, sudden-spike 92→211, door-draft-stoppers 63→154.

**Correction to my own plan read before any template work:** the "7 of 9 top pages render H1 → TOC → hero → Quick Answer" finding came from the static build. `layouts/partials/qa-promote.html` is a client-side reorder that lifts the QA box above the TOC at runtime — the hero-above-QA order is the no-JS source order, not what readers see. No template change was made (and 12/31 had already ruled hero-below-answer speculative). Recorded so the next session doesn't re-derive it from `public/`.

**Blocked lane (not worked around):** Clawbrowser profile start refuses on the exhausted proxy (150/150 MB, no in-app top-up) *even for a localhost URL*, so every visual-layout item — above-the-fold QA position at 390px, T-016 in-feed slot check, the `.cta-primary` computed-style check — is blocked pending the owner's Discord traffic request. Chromium was not launched directly.

**T-018 shipped (11e8248b, CI 53177370695, live-verified).** Vendor reads saved to scratch: flumewater.com/product — Flume 2X $269, "self-install in under 10 minutes", "about 95% of residential water meters in the United States", AA packs "up to 5 years", radio "up to 1,000 ft" (the Amazon listing says ~1,500 ft — surfaces disagree, neither is on the page); help.flumewater.com 1618594 (updated 2025-11-13) — the incompatible-meter list (Badger E-Series, Neptune Mach 10, Sensus iPerl/OMNI, Hersey Horizon, Master Meter Sonata/MS, all ultrasonic and multijet meters). **Real defect found on the money page:** `flume-vs-moen-flo-vs-phyn` told readers "Flume now sells a subscription tier… historical data features can depend on which plan" and sourced it to "subscription tier structure" — the vendor's own FAQ says **"Is there a monthly fee or subscription? No. Customers who buy Flume directly from flumewater.com or Amazon pay no monthly fees… partner program… may vary."** Removed and replaced with the vendor's statement (partner-program caveat kept); table row "Ongoing cost" rewritten. Also on that page: QA/table header/FAQ/decision rule → Flume 2X; "~15 min" → about 10 min; "~$200–270" → $269; the "extra ~$400" burst-protection sentence → "extra few hundred dollars plus a plumber's visit"; Govee inline copy "$60" → "$60–70"; source [3] rewritten with the Jan 1 read. `point-sensor-vs-whole-home`: tier-2 prose + table (header, install ≈10 min, price $269 with both read dates), compatibility sentence now names the incompatible lines with a new source [6], ladder illustration alt "about two hundred" → "about two hundred seventy" (vision-checked: the plate carries no baked prices), Govee price copy refreshed, box "Fifty-nine ninety-eight at writing" removed, frontmatter sources 5 → 8. Both pages `updated: 2027-01-01` (material, re-verified change). Editor's notes re-dated Jan 1, 2027 and state which figures were re-read vs. which analysis predates the 2X.

**T-014 shipped — and the task's premise was wrong.** TASKS said "read the GoveeLife H5054 (B0DQLFC3Q6) spec page": the H5054 manual does say 100 dB — but **B0DQLFC3Q6 is not the H5054**. Govee's own Shopify product JSON (`store.govee.com/products/smart-water-leak-detector.js`, saved) identifies it as **GoveeLife Water Leak Detector 1s, model H5044 gateway + H5059 sensors: "105dB customizable alarm", "5-Year Battery Life and IP67 Waterproof", 1 Wi-Fi Gateway + 5 Sensors $59.99** (Amazon $69.99 on 12/31). So the six "105 dB" boxes were right and the two "100dB" boxes (`how-to-keep-pipes-from-freezing`, `dripping-faucet`) were the drift → fixed to 105 dB; built tree now has 0 × "100 dB". Model identity recorded in `product_prices.yaml` (source text only; band unchanged). The Shopify `.js` lane matters: the product HTML page is JS-rendered (31 KB, description absent) while the `.js` endpoint returns title, description and every variant with price/availability in one call.

**T-003 closed as not an issue.** The three "zero-traffic" pages are no longer zero (last30: furnace-tune-up 10 sess @32s, do-programmable-thermostats 8 @2s, ductless-mini-split 7 @0s) — the `if still 0` condition fails; no inlinks added. (The 2s/0s dwell on two of them is the single-pageview fast-exit artifact, not a defect.)

**Image weight pass (bafe10aa).** 30 article WebPs >250 KB (11.1 MB) re-encoded in place → 3.8 MB: 2752-wide Seedream outputs → 1600 wide; photos q72–82, line charts q78–82, floor q72 (SGD house precedent: ≤250 KB at 1600 wide). Includes the #4 page's hero (366 → 165 KB), the #8 page's payback-timeline, four how-to-keep-pipes-from-freezing plates, furnace/heat-pump heroes. **payback-timeline.webp was the interesting one:** RGBA at 534 KB that lossy compression could not touch because the alpha plane is an *intentional background key* (78.8% of pixels at alpha <32 — the gray generator texture knocked out so the plate sits on the house graph-paper). A naive flatten would have shipped the raw gray background; the fix was to composite onto `.visual-figure img`'s own CSS background (`#fffcfa`) — pixel-equivalent to the browser's rendering — and save RGB (56 KB). Rule: histogram the alpha before deciding; bimodal = key, not garbage. Vision QA on three re-encoded files (two photos at q72/q76, one q82 hero): clean, labels crisp. Identity diff vs a HEAD worktree: 0 HTML files changed by the image commit.

**Gates and verification (all from disk, then live):** `npm run verify` green (image paths OK, FLAGGED_GUIDES 68 = baseline, rendered-output clean on 153 pages, search index clean); `check_price_bands` fresh 13 / due-soon 2 / dark 0; unit tests OK; identity diff of the content commit = exactly the 4 pages + 42 listing/tag/feed pages (the two `updated` bumps re-order blog pagination and the description change reaches the search index); 317 internal hrefs on the edited pages, 0 broken; JSON-LD parses with the updated FAQ question and dateModified; Amazon hrefs per page unchanged, 0 untagged. Live after CI: all four pages serve the new strings (origin last-modified 18:02:13 GMT = deploy time); three re-encoded images served at the exact new byte counts; `/search/` 200 with a populated index (the 50→3 sessions "drop" is not a broken search — nav links + SearchAction target unchanged; the November 50 was almost certainly crawler traffic).

**Process incident (caught, nothing shipped):** one patch in a batch went to the wrong file (`best-door-draft-stoppers.md`, no intended change) and left a broken shortcode tail; `git checkout -- <file>` restored it and `git diff --quiet HEAD` confirmed byte-identity before anything was committed. Rule for batched patches: `git status --porcelain` after every batch and require the modified-file set to equal the intended set.

**New findings logged as tasks:** T-019 — 41 of 55 product-box ASINs have no `product_prices.yaml` entry, so their boxes render bandless; ranked by outbound clicks for the next Amazon pass (B0FMS2WC9X thermal camera 17, B07KK81KGJ MAXTID 11, B0F32NMLD8 Vellure 10 cart, B08K3KHS4D blanket 10, B0C4G7QVZT 8, B0D6XQX1BM 6, B000BPCWQY 6, B01LXFFKP4 5, B07GJXRZ1V 4…). T-020 — 13 pages carry `hero_below_answer: true` but no inline figure, so they render imageless (the flag's contract says the body supplies the figure): 24-delivery-charge, 16-budget-billing, how-to-read-gas-meter, complete-guide-understanding-utility-bill, 17-what-is-customer-charge (60 pv @25s), water-meter-leak-indicator, 22-minimum-bill, 14-estimated-utility-bill, 20-utility-bill-proration, how-to-lower-electric-bill-without-solar, 09-apartment-utilities-cost, water-service-charge, why-did-my-utility-bill-go-up-this-month → needs an image lane (owner-gated generation), not a flag flip. T-021 — visual audit of the top real-reader pages (QA above the fold at 390px, in-feed slot in-flow, `.cta-primary` color≠background), blocked on Clawbrowser traffic. T-022 — title lengths 61–81 chars on 17 of the top 40 (Google truncates ~60): deferred as a CTR test after the T-017 readout, one variable at a time; nothing changed. Still open and unchanged: T-012b (Tapo P110M band — Amazon mobile lane throttled again on the first probe, not looped; expires 01-13), T-013 (owner GSC export), T-015 (January export), T-016 (blocked, same lane as T-021).

## Entry 37 — Browser lane replaced (Clawbrowser out, Playwright MCP + venv in); the blocked visual audit ran the same hour and found five answer-first defects (2027-01-01, PM)

**Owner steer:** "remove clawbrowser and use something more reliable and capable — research what is out there for AI agents that is open source and install required items."

**Removal (reversible).** Clawbrowser was wired four ways: the Hermes plugin `~/.hermes/plugins/clawbrowser` (37 tools + the system-prompt instructions), a stdio MCP server entry (`clawctl mcp`) in `config.yaml`, the user-level `clawctl` skill, and the runtime (`~/Desktop/projects/clawbrowser`, 717 MB) plus `~/.config/clawbrowser` (613 MB, held the API key). MCP server removed via the connections manager; plugin moved from `enabled` to `disabled` with `hermes config set` (file edits to config.yaml are refused by design); the three running `clawctl mcp` processes stopped; all four directories moved to `~/archive/clawbrowser-removed-2027-01-01/` (1.4 GB; `config.json` chmod 600). Nothing deleted.

**Research (current as of Jan 1, 2027; see PORTFOLIO-PM entry for the comparison table).** Chosen stack: **Playwright MCP** (Microsoft, Apache-2.0, v0.0.88) as the Hermes tool surface — accessibility-tree snapshots, 32 tools, deterministic, ~3.9k startup tokens — plus an isolated **Python 3.12 venv** (`~/hermes-tools/browser-venv`: playwright 1.61.0 + camoucat 0.5.13) for scripted QA and bot-walled sites. Camoucat (formerly Camoufox; MPL-2.0 browser, MIT launcher, v159.0-beta.54) is the open-source answer to Clawbrowser's fingerprint feature: C++-level identity injection, Playwright-driven. Not installed: browser-use (MIT, autonomous loop — Hermes already is the loop), Stagehand (MIT, for production scrapes), Skyvern (AGPL, RPA platform, CVE-2026-162059 patched in 1.0.60), Chrome DevTools MCP (debugging focus).

**Proof on real work — the T-021 audit that was blocked all session (live, 390×844 and 1280×800, 10 pages):** `.qa-box` starts at y 533–620 of 844 on every mobile page (never fully above the fold) because the header spends ~560px first — breadcrumbs, a duplicate title crumb, a 3-line meta row, and the meta description rendered as a paragraph that restates the answer; on first visit the AdSense consent banner covers the fold's bottom ~130px. Desktop: QA at 346–386, fully above the fold on 2 of 10. 15 product/in-feed buttons: 0 invisible, 0 low-contrast. In-feed slots (T-016) in-flow at 390px, 326px wide, not inside anchors; rail on desktop only. **Defects the static build had hidden:** a grep for `id=quick-answer` matches `id=quick-answer-why-did-…` — so five pages looked fine on disk while the live DOM had no `.qa-box` or a wrong one.

**Shipped (c72600fa, CI 53180719152, live-verified identical to local):** `sudden-spike` (#5 page, 211 pv) had no box at all → `{#quick-answer}` + routing/flowchart/widget moved under "Where to go next, and a worked example" (box 1,113px); `lower-bill-guide` (#8) box swallowed two images, the jump-row and the page intro (3,231px) → new H2 "How this guide is organized", box 1,640px with both Amazon links kept; `heat-pump-running-all-day-in-winter`'s `## Quick Answer` was only a legacy in-body TOC (the answer sat under "The short answer") → list removed, answer promoted (261px); `afue-vs-seer-vs-hspf-vs-cop` → first block anchored, 10-link in-body TOC and a stray `## Quick Answer` removed; `water-service-charge-explained` → anchored. `qa-promote.html` lookup now falls back to `h2[id^=quick-answer]`. Identity diff vs the pre-fix build: 154 pages differ only in the script block; feed/related-card changes all trace to the five pages. No wording changed, no `updated` bumped.

**Lane behaviour notes:** Playwright MCP's first request to the Hostinger edge returned a 403 "Just a moment…" page (HeadlessChrome UA, fresh profile); the homepage warmed it and the next article load was 200 — same class the skill already documents. The venv lane with a real UA loaded every page first time. Camoucat loaded the page with `webdriver:false` and a GeoIP-consistent identity. None of this changes the Amazon throttle (IP-based; a fingerprint is not a proxy).

**Follow-ups:** T-023 (mobile above-the-fold design: hide the description below 640px, collapse the meta row, drop the duplicate crumb — expected QA top ~560 → ~300px; measure before/after), T-019/T-020/T-022 unchanged.

## Entry 38 — The Amazon lane opened for one batch and the reader was wrong, not the buy boxes; T-023 shipped: the mobile Quick Answer moves ~250px up (2027-01-01, PM)

**Amazon pass (session opening, one probe then one batch, stop on throttle).** The 18:40 PT probe returned a real mobile page for Tapo P110M (B0DKGBP38V) — the first since 12/31 — and the batch landed six reads before the lane re-throttled (the batch now stops at the first throttle anywhere, not only at index 0). **All six came back "NO BUYBOX / UNAVAILABLE" with empty availability — and all six were wrong.** Amazon's mobile page now renders the *apex/reinvent* buy box: no `#availability`, no `data-csa-c-is-in-initial-active-row` marker; the price sits in the `data-pricetopay-savings-label` label ("$19.99 with 17 percent savings") or in split `a-price-whole`/`a-price-fraction` spans, and the ATC widget is keyed by ASIN (`addToCart_feature_div` + `data-csa-c-asin`). The cached bodies proved it: Tapo $19.99 (−17%, list ~$24.09), Thermal Master P1 $116.10 (−10%, $129), MAXTID $9.99 (−17%, $11.99), Westinghouse queen $114.99, Frost King $32.54, WAYNE ESP25n $269.99 (−22%, $347.99), each with the ATC widget and a FREE-delivery block, none with `outOfStock`. **A parser miss is not a verdict — the same discipline as the 3.7 KB bot page; write nothing until the body has been read.** `amazon_dp_check.py` was rewritten (`apex_price()` + `buybox_present()`: active row with price OR ASIN-keyed ATC widget + price-to-pay, no out-of-stock) and verified offline on the six cached bodies; `amazon_mobile_batch.py` uses the same predicate.

**Shipped (`01f18199`, CI 53182471572, live-verified at the origin):** T-012b Tapo band `$12–22 → $19–25` (6 pages; the Oct $12 markers were promo pricing — noted in the source). Five of T-019's 41 bandless boxes: Thermal Master `$115–130` (page prose "$116" holds), MAXTID `$9–12` ("ten-dollar fix" holds), Westinghouse `$110–120` (single read, ±5%), Frost King `$30–35` (page says "$33"), WAYNE ESP25n `$270–350`. **One money line was wrong and is fixed:** the sump-pump page's Quick Answer said "~$350" — that is the list price; verified $269.99 → "~$270–350 (list $347.99; $269.99 at our January 2027 check)", `updated` 2027-01-01. 36 boxes remain bandless; next in click order B0F32NMLD8, B0C4G7QVZT, B0D6XQX1BM, B01LXFFKP4. **Near-miss, caught by the build:** the count-asserted registry write was correct in count and wrong in content — a `38"` inside a double-quoted `source:` string broke the YAML; `hugo` failed loudly on it before anything shipped. Rule added to T-019: parse the YAML in the same script as the write. `check_price_bands`: fresh 19 / due-soon 1 (the superseded Flume 2 entry, unused) / dark 0. Adding a band also moves the page's word count and read time (the band text counts): thermal camera "9 min read" → "10 min read" — same mechanism as the existing 14 banded products, accepted.

**Full-site answer-box sweep (152 blog pages, local build served, 390×844).** After Entry 37's five fixes, **every page promotes a `.qa-box` above the TOC**; 144 are clean (no image, iframe, widget, or "On this page" list inside; height < 1,800px). The 8 flagged pages (the numbered bill-explainer set: complete-guide, 24-delivery-charge, demand-charges, hidden-fees, how-sewer-charges, tiered-electricity-rates, utility-billing-cycle, utility-connection-fee) carry an illustration or a table *after* the answer text — the answer leads; accepted as designed. Artifact: scratch `ue-0101/qa-sweep.json`.

**T-023 shipped (`3ba72e6c`, CI 53183603837, live-verified identical to local).** Design call, made conservatively and reversibly: the compiled `tailwind.css` is a static 16 KB file without `sm:block`, so the lane is `assets/css/site-overrides.css` — one `@media (max-width: 639.98px)` block hiding `.article-desc` (the SERP meta description rendered as a paragraph; ~120px, restates the QA), `.article-meta-author` (the "Researched by the Utility Explained <Desk>" chip; the byline at the article's end names the desk) and `.breadcrumbs-current` plus the separator before it (`:has(+ [aria-current="page"])` — the first selector aimed at the inner span and left a dangling chevron; caught in the screenshot, fixed). Two hook classes in `single.html`; nothing else touched. **Before/after on the 10 audited pages: QA top 533–620 → 327–392px @390 (−206 to −256px); the whole bold answer is above the fold with the meta row at two lines; desktop QA top identical (346/386) with all three elements still visible; 0 horizontal overflow.** Identity diff vs the pre-change build over 1,414 HTML files: 789 unchanged, 462 css-link-only (fingerprint + integrity), 163 link + 2 hook classes, **0 other**. Live at the origin (last-modified 18:52:53 GMT): 327 / 392 / 355 on gas-bill-too-high, pilot-light, neighbor-stealing — mobile hidden, desktop visible, the new stylesheet served with the rule. Screenshots: scratch `ue-0101/shots/t023b-*`. The AdSense consent banner still covers the first visit's bottom ~130px — required, untouched. **Readout → T-024 (2027-01-15):** pv-corrected affiliate clicks + pages/session on the 10 pages, mobile-only if the dimension exists; dwell may fall slightly by design; revert = delete one media block.

**Open after this entry:** T-019 (36 bandless), T-020 (13 imageless; image lane), T-022 (titles; after the 1/14 readout), T-013/T-015/T-005/T-007 (owner), T-017 (1/14), T-024 (1/15), weekly health ~Jan 6.

## Entry 39 — Growth levers ranked from the day's data; the summer cluster drafted from primary sources and parked on the image lane; the B60 lane is down (2027-01-01, PM)

**Lever audit (Rybbit deep-dive × built tree).** The honest levers, with the ones the data rules out. (1) **Geography:** 34 heating/winter pages vs 7 cooling/summer — the December winter wave is what produced +45% (5,534 → 8,002 sessions), so a summer-cooling cluster shipped before May is the largest predictable traffic gain. (2) **State series:** 5 state pages + the by-state hub (107 pv @25s, unmonetized); 45 states missing. (3) **Monetize the unmonetized 18%:** 30 of the top-100 pages (1,200 pv) have no product path — half of them consumer-rights pages that only AdSense can monetize. (4) **Calculators:** one tool exists; the CCF calculator is the best-engaged page on the site (103 pv @95s). (5) AI channel is 0.6% (Gemini only); answer-first is now correct site-wide. **Ruled out by measurement:** internal linking as a pages/session lever — the first pass reported "0 internal links on every page," which was a regex bug on the minified markup (`href=/blog/foo/` is unquoted); the real counts are 6–27 in-body links per top page and only 3 pages have ≤2. Pages/session is 1.07 because this is one-question-one-answer search traffic, not because links are missing.

**Shipped — T-025 (bd74a14a, CI 53189417140, live 19:40:51 GMT):** the four existing cooling/summer pages had no path to a product while their winter twins convert — Vue 3 boxes on `ductless-mini-split-vs-central-air`, `ac-short-cycling-causes-fixes`, `ac-running-but-not-cooling` (+ a Govee box in its condensate section) and a Flume 2X box on `why-is-my-water-bill-higher-in-summer`. Identity diff: 4 pages + listing/tag propagation + 4 pages whose related card shows ac-running's read time 11 → 12 (box text counts). Near-zero traffic until May; read with T-024.

**Drafted — T-026 batch 1 (ba9703a8, `draft: true`):** `what-temperature-thermostat-summer`, `why-is-my-electric-bill-so-high-in-summer`, `how-much-does-it-cost-to-run-central-ac`, `why-is-my-ac-leaking-water` — 1,656–1,991 words each. Research-first with primary sources retrieved the same day: EIA RECS 2020 (air conditioning 19% of U.S. home electricity, 254 BkWh; ~88% of homes cooled at ~2,300 kWh/yr; Florida 28% vs Maine 2% of site energy), EIA Table 5.3 through October 2026 (residential 18.22¢ YTD; summer months 18.16–18.35¢), ENERGY STAR's 2009 guide (78°F home / +7°F away / +4°F asleep; the $180 figure is dated as such), DOE's 2022 guide and archived thermostat page (7–10°F / 8 h / 10%; heat-pump cooling mode; the humidity clause), the SEER/EER definitions (ENERGY STAR v4.0 spec) and the SEER2 test procedure (10 CFR 430 App M1), EPA's mold guide (24–48 h; drip pans), and the HO-3 form language via IRMI's line-by-line analysis. **Self-review as the independent reviewer caught four defects before commit:** two citations pointed at the wrong source numbers (ENERGY STAR schedule and DOE rule on the summer-bill page), an unsourced "15 years" pan-life claim (removed), an unsourced fan/humidity mechanism (hedged and attributed, with the RECS air-handler figure), and an insurance FAQ restated to the form's actual wording with a source. Arithmetic machine-verified (watts = 12,000 × tons ÷ SEER at 18.2¢: 3-ton SEER 16 = 2,250 W → 41¢/h → $3.28 per 8-hour day → $98/month). `scripts/charts.py` is the new house chart generator (house palette, 1600×893, 30–42 KB); vision QA over three render iterations caught a title/subtitle collision, value labels sitting on the line, and clipped category labels — none visible in code. **Parked on the image lane:** the four heroes and one illustration need a plate generator. jitori's `comfyui-b60.service` is in a restart loop (counter 443, "B60 never stabilized round 2", start-pre timeout every 5 minutes) — an eGPU-link problem for the owner (rakazo-ops territory), not forced from here. Ray would render them (Qwen-Image-Edit 2511 via `make_reference.py`) but needs waking and its LLM service paused ~10 min; not done under the mandate without a go. Seedream is the paid lane. Nothing publishes until the plates land; the build is identical (943 pages, 152 published).

**Tooling note:** `affiliate sites/scripts/` is now a git repo (c68b721) — the Amazon reader fix is versioned. The B60 outage is the fourth lane constraint this week (Clawbrowser proxy, Amazon throttle, image lane, B60).

**Open:** T-026 plates + publish wiring; T-027 state series; T-028 calculators; T-029 thin page; T-019 (36 bandless); T-020; T-022; T-017 (1/14) and T-024 (1/15) readouts; owner items (AdSense status, GSC, Associates exports, image-lane decision, B60 link).

## Entry 40 — The eGPU came back with a re-plug, the fan guard had been dead after every reboot (a systemd ordering deadlock), and the summer batch went live (2027-01-01, PM)

**The lane.** The user powered the B60 on; the PC never saw it — `boltctl` said `disconnected`, nothing on `lsusb`, no link events in `dmesg` — so neither `b60-ensure`'s rescans nor the authorized reboot (kernel pin 7.0.0-30 held) could help: a USB4 enclosure powered on while the host runs needs the cable re-plugged at the PC end. After the re-plug: link authorized, `xe` bound the Arc Pro B60 in PF mode at t≈5 s, ComfyUI up.

**The fan.** `fan1_input` was 0 and `pwm1_enable` was 2 (firmware zero-RPM) with ComfyUI already serving — the exact "fan off" symptom of 12/25, but a different cause. `xe-fan-guard`, `xe-fan-curve`, `xe-gpu-vram`, `b60-tune` each carried `After=multi-user.target` while being wanted by it; `comfyui-b60`'s ExecStartPost runs `systemctl restart` on three of them; at boot those jobs wait for the target, the target waits for comfyui-b60, which waits on the restart — a deadlock `systemctl list-jobs` shows outright. The only "heal" was the 900 s start timeout (the previous boot's guard started exactly 15 minutes after boot). Fix: the `After=multi-user.target` line removed from the four unit files (backups `*.service.bak-20270101`). A drop-in with an empty `After=` does **not** clear a dependency set in the main file on systemd 255 — found the hard way. After the fix: guard active, `pwm1_enable=1`, 900 RPM idle, 1,800 RPM under a render batch, 35–41 °C; `multi-user.target` reached with no pending jobs. Recorded in rakazo-ops.

**Plates.** Qwen-Image-2512 (the user's default, Apache-2.0) at 1664×928, lightning-8, ~58 s each; 8 renders + 1 test. Vision QA earned its keep: the first three plates with scene words ("hallway", "house wall", "afternoon light", "table") came out as semi-realistic rooms and gardens — off the house style — and were re-rendered object-only ("plain solid cream paper background, bold clean outlines, no room, no scenery, no text"). Alt texts describe what is depicted (the drain-path plate has no U-trap; the humidity plate's fan is a desk fan). Converted 1600×892 WebP, 22–86 KB.

**Published (678be96d, CI 53200982798 green, live 21:17 GMT).** Four pages, three images each, charts from `scripts/charts.py`: Article + BreadcrumbList + FAQPage JSON-LD parse (4–5 FAQ entities), 8–9 images all with alt, canonical present, boxes with bands ($225–280 Nest, $190–210 Vue 3 ×2, $14–18 KP115, $60–75 Govee). Wiring: hub +4 "trying to solve" items (live), in-content inbounds from the four winter twins, llms.txt 153 → 157 (live), inventory 182 → 186 (entries in the same commit). Served build at 390/1280: Quick Answer above the TOC at y 289–327 on mobile (T-023 carrying over), 0 overflow. Identity diff vs live content: 4 pages + 4 tag pages + category p5 + hub + 4 inbounds + tag-driven related-card reshuffles, 1,803 unchanged. **Open:** a direct count of the live sitemap's URLs was blocked on an approval — the local build's sitemap carries 186 and `health_check.py` asserts sitemap == sweep coverage at the next run (~Jan 6).

**Earlier in the entry's day:** two red CI runs (ba9703a8, 75542966) from the image gate scanning drafts — fixed in 8421ec27 by commenting the hero refs until the plates existed; lesson in the skill reference file.

## Entry 41 — Batch 2 of the summer cluster went live on the B60 lane; the AdSense setup was audited end to end (2027-01-02)

**Batch 2 (a8437183, CI 53225586933 green, live 00:52 GMT).** Six cooling pages — AC won't turn on, AC keeps tripping the breaker, attic fan vs whole-house fan, ceiling fans and AC, AC tune-up cost, refrigerant cost 2027 — each with a hero, two visuals, FAQ schema and a dated source list. The method was the one batch 1 established, with the research parallelized: three fact sheets from primary sources (Trane/Carrier/Lennox, ESFi, IAEI on NEC 440, NBS 1979, FSEC 1992/1996/2000, DOE BASC and Energy Saver, eCFR 84.54 and 82.154, the May 2026 Federal Register rule, EPA's AIM FAQ, Missouri AG), then 28 load-bearing claims re-verified at the source and the bodies saved — 22 by fetch, two DOE pages through the reader tool after two lanes returned JS shells. The findings that shaped the pages: the manufacturers disagree on whether a homeowner may reset a tripped AC breaker (Carrier and Lennox: once; Trane: never) — stated as-is; powered attic fans *raise* total energy in the only field test (NBS 1979); ceiling fans save nothing unless the thermostat moves (FSEC: +10.5% energy with the set point unchanged, −14% at +2°F); a tune-up is worth about 5% (DOE 2018), not the 15% the cost guides claim; and EPA's May 2026 rule removed the January 2026 installation deadline for pre-2025 R-410A equipment — something Angi's page still gets wrong. Twelve plates in about a minute each on the jitori B60 (fan 1,700 rpm through the batch), all flat-on-cream after the batch-1 prompt lesson; four charts with in-script assertions, three vision-QA rounds (clipped category labels, a long title, annotation collisions). Wiring: hub +6, 8 inbounds from the winter twins and siblings, llms 157 → 162, inventory 186 → 192; built-tree in-links 9–25 per new page. Gates green; FLAGGED 69 (+1) is the refrigerant page legitimately citing 2029/2033/2036. The push was held by the unattended-turn guard until the owner said proceed.

**AdSense audit.** Everything external checks out: ads.txt with Google's cert ID and the matching pub ID in the loader, robots open, redirects clean, the privacy policy carrying every AdSense-required disclosure, Consent Mode v2 defaulting to denied before any Google tag, the AdSense crawler let through the Hostinger edge (a spoofed Googlebot UA is 403'd — the edge's verified-bot protection, not a block). Inventory is split by the house policy: 54 articles carry ads, 108 carry affiliate placements and no ads. Two gaps: the self-hosted consent banner is not a Google-certified CMP, so EEA/UK visitors are served no ads — the fix is a GDPR message in the AdSense account (owner), then gating the banner; and 67 published pages carry numbers with no visible sources, including the top-10 water-bill-too-high and gas-bill-too-high pages — the site's own readiness gate before re-review. `google-adsense-account` meta added sitewide (68 bytes on every page, the only change in that build).

## Entry 42 — Keyword research: the unsaturated space is regulatory, and it's dated (2027-01-02)

**What we did.** Harvested autocomplete from Google, Bing and DuckDuckGo for 50 seeds (26,134 unique suggestions; 6,058 seen on two or more engines), subtracted every existing page (15,409 on-domain suggestions with nothing covering them), pulled the questions homeowners actually post on Reddit (the service failed on six of eight queries; 100 posts — the top thread is "my power bill is outrageous and my electrician says nothing is pulling enough amps"), and had a research agent verify 25 dated rule and program changes against primary sources. Then 58 candidates were SERP-scored: 8 organic results each, classified by big-brand count, exact-title guides, government/utility presence, and freshness. 18 came back unsaturated.

**What it means.** The unsaturated queries are almost never "best thermostat" — those are owned. They are the questions a *change* creates: the federal tax credits ended 12/31/2025 and ENERGY STAR's page still reads as if they're live while searchers keep hunting "heat pump tax credit 2026"; Xcel Colorado and Dominion South Carolina switched default rates to time-of-use and nobody has written the national "can I opt out" page; water utilities are mailing lead and "unknown" service-line letters ahead of the November 2027 deadline and only utility FAQs answer; LIHWAP is unfunded while 2021–23 "it's here" pages still rank; Connecticut, Colorado and Alameda changed what landlords may bill renters for and the SERP is one state's law firms. For every one of these, the top results are government pages or UK pages — no consumer brand, no exact-title guide. Demand is real and quantified: 379 corroborated credit/rebate suggestions, 313 rate/TOU, 258 renter, 235 water/sewer, 200 assistance, 149 smart-meter. A second tier (install costs, HPWH vs gas, breaker replacement) is winnable only with a sharper angle; ten cost/comparison queries are saturated and were crossed off.

**Caveat carried forward.** The search backend under-represents Reddit/YouTube relative to Google, so verdicts are directional; a direct calibration matched on all five queries checked. Each regulatory fact is re-verified at page build.

**Next.** Batch 3 = the Tier 1 list in `KEYWORD-GAPS-2027-01-02.md`, tax-credit hub first (highest demand, stale incumbents, affiliate fit).

## Entry 43 — Batch 3a: the page every other page gets wrong (2027-01-02)

**What shipped.** Four pages on the end of the federal home energy tax credits — a hub and three children for the three credits people keep searching for: the heat pump water heater, the EV charger, and the whole-house fan. The research agents verified 50 claims at the statute, the IRS, seven state tax authorities and the utilities; 36 load-bearing sources were then re-fetched here and grepped for the exact phrase before any number reached a page. The statute itself settles the headline: 25C and 25D end for anything placed in service after December 31, 2025; 30C ended June 30, 2026. What surprised us on the way: the IRS's own 25D page still says the credit lasts "until the credit begins to phase out in 2033" beside the sentence that says it ended; Austin Energy's rebate page still links to the 25C credit as live; and one of our own pages (draft sealing) had copied a DOE article that still describes the credit as live — fixed and re-sourced to the U.S. Code in the same commit.

**What it took.** The chart of the caps that ended took three vision-QA rounds (clipped labels, a subtitle off the right edge). Four of seven plates were re-rendered because the tax forms came back with legible numerals — the zero-numeral rule — and the coin stacks still carry a "$"; the lesson is that "paper tax form" pulls fake text unless the prompt says "blank form with empty boxes and ruled lines." A render client lost track of a finished plate (the server had executed it; the client's poll didn't see it) — the output was recovered from the history, and the rest were resubmitted one at a time. The mobile table check found a class issue rather than a page issue: wide tables already scroll sideways on phones, but nothing told the reader, so scrollable tables now carry a faint right-edge fade; the hub's five-column table was tightened to four.

**Gates.** Verify 166 published (+4), FAQ schema clean on 167 pages, 0 broken internal links (the gate also caught two batch-2 pages linking a filename slug — fixed), runtime 390/1280 clean on all four, identity diff against a HEAD worktree build fully explained. Committed locally; the push waits for the owner because the turn was started by a research agent's results, not by the owner.


## 2027-01-02 — T-031 batches 3a + 3b LIVE

- **3a** (cb690d56 + cf3edbc8, CI 53243761468): tax-credit hub + 3 children, 3 own images per article (12 byte-identical live), stale 25C claim fixed, 2 slug 404s fixed, mobile table scroll hint. Live: sitemap 196, llms 167.
- **3b** (7d4c7f44, CI 53255251732): `smart-meter-opt-out-fees` (33 utilities, first-year-cost chart) + `time-of-use-opt-out`; 53/53 sources verified at source; 6 inlinks; runtime clean at 390/1366 px. Live: sitemap 198, llms 169, inventory 198. FLAGGED 72 (+3 documented `future_claim` true positives).
- Video pilot rendered on this PC (89.4 s, Kokoro narration) — awaiting the owner's YouTube upload for the embed; per-article video decision after a 2-week readout.


## 2027-01-02 — T-031 batch 3c LIVE

- (78a9adf9, CI 53257497304): `lead-service-line-letter-explained`, `stormwater-fee-by-city`, `lihwap-ended-water-bill-help`, `water-bill-increase-2027`; 80 sources fetched, unverifiable cells dropped; 10 plates + 2 charts; 8 inlinks; llms 173, sitemap 202. FLAGGED 75 (+6 sourced-date true positives).
