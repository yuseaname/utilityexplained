# STATUS — utilityexplained AdSense Restoration

**As of:** 2027-01-01 (autonomous issue-resolution pass; PM day 55)
**Milestone:** M-001 COMPLETE (T-001/T-002 closed at the ≥1,500-word definition of done); M-002 COMPLETE (4 waves shipped); M-003 on cadence (artifacts through 12-30; next ~Jan 6); M-004 FINALIZED (FINAL-GO-NOGO.md — GO, checklist complete)
**Active task:** **Edgar: confirm the AdSense re-review was submitted (AC-006 — no record on disk since 11/27); then capture Google's decision (M-005).** Owner-gated items blocking agent lanes: Clawbrowser proxy traffic (Discord) → unblocks the visual audit T-021/T-016; GSC export for the 3 dead URLs (T-013); December Associates export (revenue truth + T-015).

## Done (2027-01-01)
- **Autonomous pass shipped in two commits, one CI run (53177370695), live-verified** — full detail GROWTH_LOG Entry 36:
  - `11e8248b` content(water): **T-018** both Flume comparison pages refreshed to Flume 2X figures read at flumewater.com + help center ($269, ~10-minute self-install, ~95% compatibility kept/attributed, incompatible-meter list added as source [6]); **a real money-page defect removed** — the page claimed Flume "sells a subscription tier"; the vendor FAQ says no monthly fee direct/Amazon (partner programs may differ). **T-014** two boxes 100dB → 105 dB after identifying B0DQLFC3Q6 as the GoveeLife 1s (H5044+H5059) via the vendor's product JSON — the task's H5054 premise was wrong. **T-003 closed** as not-an-issue (pages now 10/8/7 sess last30).
  - `bafe10aa` perf(images): 30 article WebPs >250 KB re-encoded 11.1 MB → 3.8 MB (floor q72, 1600-wide cap), incl. the #4 page's hero 366→165 KB; `payback-timeline.webp` had an intentional background-key alpha — composited onto the figure's CSS background (pixel-equivalent), not flattened; vision QA clean on 3.
- Gates: `npm run verify` green (FLAGGED_GUIDES 68 = baseline), bands fresh 13 / due-soon 2 / dark 0, tests OK; identity diffs exactly the intended files; 317 internal hrefs 0 broken; JSON-LD parses; live: 4 pages + 3 images byte-verified, `/search/` 200.
- Corrections recorded: the "hero above Quick Answer" read from the static build is the no-JS order — `qa-promote.html` lifts the QA box above the TOC at runtime; no template change made. Clawbrowser start refuses on the exhausted proxy even for localhost → all visual-layout work blocked (T-021), not worked around with a raw Chromium launch.
- New backlog: **T-019** 41 bandless product boxes (ranked by clicks for the next Amazon pass), **T-020** 13 pages with `hero_below_answer: true` and no inline figure (imageless; image lane), **T-022** title lengths (deferred CTR test).
- Traffic read (Rybbit, pulled 1/1): last30 8,002 sess (+45% vs prior30), Dec 8,246 vs Nov 5,186; Direct 40%, US 67%, <5s dwell 14% of article views → honest core ≈ 5,000–5,400/mo; pps flat 1.07; affiliate_click 114 (prior 90); Vue 3 kit the top product (21 dp + 21 cart).

## Done (2026-12-19)
- **Weekly health check → HEALTHY** (`adsense-audit/data/health/2026-12-19.json`): 179 sitemap URLs, sweep coverage 179/179, 35/35 redirects, key pages 200, 0 leaks, Rybbit 7d 1,784 sessions. Live origin last-modified matched the 11-27 commit before today's deploy; www/http/index.html/page-1 variants all 301 correctly.
- **T-008 CLOSED (commit 98b26c72, CI run 50513477096, live-verified):** FAQPage JSON-LD no longer double-encodes question names / answer texts. Root cause was html/template JS-context escaping of a bare `jsonify` inside `<script>`; fix is `| safeJS` in `themes/adsense-base/layouts/partials/faq-schema-render.html`. Identity diff HEAD→fixed build: exactly 150 files changed (all FAQPage pages), 0 changes outside ld+json blocks, 610 strings. Gate added to `scripts/check_rendered_output.py` (CI + `npm run verify`): RED on HEAD build = 1,220 defects / 150 pages; GREEN after fix. `crawl.py` gained `faq_quoted`. **Post-deploy full crawl: 179/179, quote-wrapped strings 0 across 150 FAQ pages, 0 non-200, 0 invalid JSON-LD, 0 canonical≠self.** New backlog from the same investigation: T-010 (search index has the identical double-encoding — not touched), T-011 (6/610 answers start with a space).
- CI note: the first run of 98b26c72 failed at "Setup SSH" (ssh-keyscan to the Hostinger endpoint timed out after 5s — all four gates had already passed); `gh run rerun --failed` succeeded ~4 min later. Transient on Hostinger's side; watch for recurrence.
- Traffic read (Rybbit, pulled 12/19): 30d 7,346 sessions (Oct-28 card: 4,261). **Google referrals 2,505/30d vs 416 on Oct 28 — the "1,500/30d by Jan" KPI is already beaten**, most plausibly the 11-18 canonical/noindex fix. Weekly pullback 2,257→1,738 (−23%) is entirely Google (889→549) off a spike; DDG/Bing flat. Affiliate clicks 87/30d (Oct-28: 105): the new Google traffic lands on informational pages, so session→click fell ~2.5%→~1.2%.

## Done (2026-11-27)
- **GSC "Excluded by noindex" list triaged — EXPECTED, no defect (artifact: `adsense-audit/data/health/2026-11-27-gsc-triage.json`).** Edgar supplied 10 example URLs + "316 pending". 9 are tag pages: noindex is the designed outcome (Entry 30), canonical suppressed since the Nov-18 fix (commits 5f987cc7+7b0b92c0), 0 tag URLs in the sitemap; live-verified `noindex, follow` with no canonical; the slash-less duplicates 301 to the slash form. The 10th, `/blog/why-is-my-electricity-bill-so-high-in-winter/`, is a retired slug → 301 to the indexable pillar (in sitemap); GSC's "noindex" is its stale last crawl of the pre-Nov-18 alias stub and will become "Page with redirect". Full retired-slug probe: **61/61 return 301, 38/38 destinations 200.** The "316 pending" is the Validate-fix queue draining — tag URLs are moving from "Duplicate, Google chose different canonical" to "Excluded by noindex", which is the fix succeeding. Owner guidance: do not re-validate or resubmit; let it finish (days–weeks).
- Local build hygiene: gitignored `public/` still held Nov-7 alias-stub ghosts (never deployed); rebuilt with `--cleanDestinationDir`. Fresh build emits 0 blog alias stubs — the Nov-18 removal is holding.
- **Submission-day checklist COMPLETE (§5 of FINAL-GO-NOGO.md):** health_check → HEALTHY (`2026-11-27.json`: 179 sitemap URLs, coverage 179/179, 35/35 redirects, key pages 200, 0 leaks, Rybbit 7d 1,596 sessions, +33% vs 11-18); full 179-URL gate sweep all green (0 non-200, 0 h1≠1, 0 invalid JSON-LD, 0 canonical≠self, Article 167 / FAQPage 150, 0 imgs without alt, 90/90 money pages disclosed, 0 money pages with AdSense loader); audit flag set identical at 68; CI green, nothing unpushed. Report finalized: **GO**.
- **Audit-coverage defect found and fixed:** the Nov-18 evening wave's 5 articles were never added to `adsense-audit/data/inventory.json`, so the "174/174 all green" sweep had been silently excluding 5 live pages for 9 days while health passed on a `>=170` URL floor. All 5 gated live (green) and added (inventory 179); `crawl.py` now compares key sets against the live sitemap and exits 2 on drift; `health_check.py` records `sweep_coverage` and its verdict depends on set-equality.
- **T-001 + T-002 closed (commit ccbdb6e5, CI run 46103766368 green, live-verified cache-busted):** ccf-calculator body prose 977 → **1,912** words, rates-fees 1,035 → **1,769** (article-content only; live words_main 2,586 / 2,409; Article schema wordCount 1,896 / 1,733). All additions grounded and machine-verified (21 arithmetic checks); ccf worked examples cross-checked against the live calculator headlessly. **Structural defect fixed en route:** rates-fees shipped 4 `<ContentImage>` JSX remnants as unknown HTML elements — its 4 inline images had been invisible to every visitor since the Next.js→Hugo migration. Body converted to markdown (23 H3s now in the TOC); 4 house-style plates regenerated (nano-banana-2-1, vision-QA PASS, 32–55 KB) and rendering live. Gates: `npm run verify` green, audit flag set identical at 68, 40+53 internal links / 11+19 anchors resolve, FAQPage JSON-LD parses (5 + 6 Q&As), mobile 390 px no table overflow. `updated: 2026-11-27` on both.
- Discovered (not fixed, logged as T-008): site-wide FAQPage JSON-LD wraps every question/answer in literal quotes (149 pages) — pre-existing, out of scope for this commit.

## Done (2026-11-18)
- Content wave (owner request): 5 winter-traffic articles + 15 images shipped, deployed, live-verified (commit a4359140). Research-first: gaps verified against the 145-article inventory; SERP demand checked (Reddit/forum-heavy); every number verified at source (ENERGY STAR 215/395 kWh, EIA RECS 570 kWh, CPSC heater rules, 5 city/utility main-break pages); arithmetic machine-verified. Articles: furnace-wont-turn-on, water-main-break-who-pays-what-to-do, pilot-light-keeps-going-out, space-heater-keeps-tripping-breaker, chest-freezer-cost-to-run (monetized: P4460 + KP115 boxes). Images: 15 textless house-style plates via nano-banana-2-1, 15/15 vision-QA PASS. Wiring: 4 hubs, 15 in-content inbounds across 13 pages, llms.txt +5/0 lost. Gates: flag set identical to 68 baseline; sitemap 179; FAQPage 150; affiliate +2. NOTE: Magica API announces shutdown 2026-12-01 — next image batch needs a new backend (Spiral migration is an owner decision)
- GSC "Duplicate, Google chose different canonical than user" (311 URLs, examples supplied by Edgar 11/18): ROOT-CAUSED + FIXED. Cluster was (a) ~470 tag URLs shipping noindex + self-canonical (documented signal conflict — canonical now suppressed on noindexed pages in head.html), (b) Hugo alias stubs serving 200 beside correct 301s (frontmatter aliases removed from 39 files; 61 stub paths == 61 .htaccess rules, set-equality verified; .htaccess now sole redirect source), (c) 365 /page/1 pagination-alias stubs (CI post-build drop + generic 301 rule). Knock-on: 5 internal links to retired alias URLs retargeted. All gates green; live-verified (tags: noindex-only head; /page/1 + retired URLs 301; previously-stale hCDN entries cleared). Commits 5f987cc7 + 7b0b92c0. Edgar action: GSC → Validate fix on the report; expect rows to clear over days-weeks.
- Weekly health check: 2026-11-18.json HEALTHY (174 URLs, 35/35 redirects, 0 leaks; Rybbit 7d 1,201 sessions, +11% WoW)
- M-002 wave 2 shipped + live-verified (commit 9fb464a2): answer-first polish on the 6 worst-engagement top-traffic pages — electric-bill-breakdown (4.8s dwell), state-avg-2026 (7.0s), read-electric (14.5s, incl. literal dangling "Then:" fix), leak-indicator (16s, duplicate next-step cut), read-water-meter (33s), sudden-spike (38s); hero-above-QA suppressed on 5; updated: advanced on all six
- Full 174-URL gate sweep re-run post-wave-2: ALL GREEN (0 non-200, 0 h1≠1, 0 unparseable JSON-LD, 0 numbered slugs, keys==sitemap)
- Tooling: inventory.json rekeyed to post-rename slugs (35 stale numbered paths fixed); crawl.py now prunes stale keys
- FINAL-GO-NOGO.md drafted: GO verdict, evidence-complete, submission date-gated

## Next actions
1. **Edgar: AdSense console — confirm the re-review was submitted; record the date here (AC-006).** Then capture Google's decision (M-005).
2. **Edgar (3 unlocks, ~15 min):** request Clawbrowser proxy traffic in the Discord (https://discord.gg/CK62brtKhe) → unblocks T-021 visual audit + T-016; export GSC Performance for the 3 dead URLs (T-013); export December Associates Linked-Product + Tracking-ID summary (revenue truth, T-015: is the $12 meter converting?).
3. T-017 readout **2027-01-14** (equal windows hugging the 12/31 deploy; KPI = clicks + pages/session, not dwell).
4. Next session opening, ONE Amazon pass (probe first, stop on throttle): T-012b Tapo P110M band (expires 01-13), then T-019 bandless boxes in click order.
5. T-019 (Amazon-lane dependent) → T-021 (browser-lane dependent) → T-020 (image-lane dependent) → T-022 (after the 1/14 readout).
6. T-009: let the GSC duplicate-canonical validation drain; weekly spot-check — no site action, do not re-validate
7. Weekly: rerun adsense-audit/health_check.py (last 12-30 HEALTHY; next ~Jan 6)
8. T-005: Associates baseline — needs Edgar's dashboard access method

## Blockers / decisions needed
- AdSense re-review submission state unknown since 11/27 (AC-006) — Edgar
- Clawbrowser proxy traffic exhausted (150/150 MB; no in-app top-up) — Discord request; blocks T-021/T-016 (visual QA lane)
- Amazon read lane throttled from this IP on both lanes (12/31 and 1/1) — blocks T-012b (expires 01-13) and T-019; retry once at a fresh session opening
- Contract parameters still unconfirmed by Edgar: ≥$25 revenue number (AC-008)
- T-005: Associates dashboard access method for baseline
- Image lane for T-020 (13 imageless flagged pages) — owner decision on generator/backend

## Health snapshot (2027-01-01)
- 182 URLs live per sitemap; CI 53177370695 green (gates: image refs, rendered output, content QA); last full crawl 12-30 HEALTHY 182/182 (0 non-200, 0 FAQ quoted); weekly health run due ~Jan 6
- Article images: 0 files >250 KB (was 30, 11.1 MB); disclosure present on every built page with a product box (0 misses); 0 blog pages without a frontmatter image
- Rybbit 7d: 2,241 sessions (+44% WoW); 30d: 8,002; pps 1.07; affiliate clicks 114/30d

## Health snapshot (2026-12-19)
- 179 URLs live, all gates green on a 179/179 sweep (0 non-200, 0 h1≠1, 0 invalid JSON-LD, 0 canonical≠self, 0 FAQ quote-wrapped strings); 35/35 redirects correct; sitemap 179
- Rybbit 7d: 1,784 sessions (prior 7d: 2,257); 30d: 7,346

## Health snapshot (2026-11-27)
- 179 URLs live, all gates green on a 179/179 sweep; 35/35 redirects correct; CI green (46103766368, e9d794eb); sitemap 179
- Rybbit 7d: 1,596 sessions (+33% vs 11/18 artifact's 1,201)
- Traffic quality note: Rybbit bounce/dwell artifactually pessimistic vs GA4 (SQ-068)
