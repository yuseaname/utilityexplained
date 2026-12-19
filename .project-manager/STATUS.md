# STATUS — utilityexplained AdSense Restoration

**As of:** 2026-12-19 (PM day 42)
**Milestone:** M-001 COMPLETE (T-001/T-002 closed at the ≥1,500-word definition of done); M-002 COMPLETE (4 waves shipped); M-003 on cadence (4 artifacts); M-004 FINALIZED (FINAL-GO-NOGO.md — GO, checklist complete)
**Active task:** **Edgar: confirm the re-review was submitted (AC-006 — no record on disk since 11/27); then capture Google's decision (M-005).** Site side is ready and was re-verified clean on 12/19.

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
1. **Edgar: AdSense console → Sites → Request review, by Nov 28.** Then record the date here (AC-006).
2. T-009: let the GSC duplicate-canonical validation drain (316 pending on 11-27); spot-check in the weekly health run — no site action, do not re-validate
3. ~~T-008~~ DONE 12/19. Optional hygiene backlog: T-010 (search-index double-encoding, same root cause), T-011 (6 FAQ answers with leading space)
4. T-003: recheck zero-traffic pages in Rybbit; add inbounds only if still 0
5. Weekly: rerun adsense-audit/health_check.py (done 12/19 → HEALTHY; next ~Dec 26)
6. T-005: Associates baseline — needs Edgar's dashboard access method
7. Post-submission: capture Google's decision (M-005); revenue tracking begins (M-006)

## Blockers / decisions needed
- Contract parameters still unconfirmed by Edgar: ≥$25 revenue number (AC-008)
- T-005: Associates dashboard access method for baseline
- Image backend after Magica shuts down Dec 1 (Spiral migration) — owner decision; only blocks new image batches

## Health snapshot (2026-12-19)
- 179 URLs live, all gates green on a 179/179 sweep (0 non-200, 0 h1≠1, 0 invalid JSON-LD, 0 canonical≠self, 0 FAQ quote-wrapped strings); 35/35 redirects correct; sitemap 179
- Rybbit 7d: 1,784 sessions (prior 7d: 2,257); 30d: 7,346

## Health snapshot (2026-11-27)
- 179 URLs live, all gates green on a 179/179 sweep; 35/35 redirects correct; CI green (46103766368, e9d794eb); sitemap 179
- Rybbit 7d: 1,596 sessions (+33% vs 11/18 artifact's 1,201)
- Traffic quality note: Rybbit bounce/dwell artifactually pessimistic vs GA4 (SQ-068)
