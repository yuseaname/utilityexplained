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
- Status: Backlog
- Priority: Medium
- Milestone: M-001
- Related ACs: AC-002
- Objective: check current Rybbit traffic; if still 0, add 2-3 contextual inbound links from high-traffic siblings (already linked from 1 sibling each); document action
- Notes: links already exist (verified 2026-11-07); do-programmable got FAQs today; recheck traffic before acting

## T-004: Health-check script + first artifact
- Status: Backlog
- Priority: High
- Milestone: M-003
- Related ACs: AC-004
- Objective: adsense-audit/health_check.py — sitemap count, sampled 301 integrity, homepage/pillar 200s, Rybbit 7-day sessions; writes dated JSON artifact
- Definition of done: first artifact in adsense-audit/data/health/
- Notes: weekly cadence; cron local-only — artifacts in repo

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

## T-008: FAQPage JSON-LD double-quotes every question name and answer (site-wide, 149 pages)
- Status: Backlog (discovered 2026-11-27 during T-001/T-002 verification)
- Priority: Medium
- Milestone: none yet (new)
- Objective: decide whether to fix — `themes/adsense-base/layouts/partials/faq-schema-render.html` emits `"name": {{ $faq.q | jsonify }}`, and the live output is `"name":"\"How many gallons is one CCF?\""` — the JSON string's CONTENT carries literal quote characters (same for `acceptedAnswer.text`). Valid JSON, parses, but Google sees questions wrapped in quote marks on every FAQ page. Pre-existing (present in the Nov-7 baseline build and in untouched articles); NOT introduced by T-001/T-002. Left out of that commit on scope discipline — a theme-partial change touching 149 pages' schema needs its own build + gate run.
- Verification: after a fix, `json.loads` every FAQPage block and assert `name == name.strip('"')` on all 149 pages; grep built tree for `\"name\":\"\\\"`

## T-009: GSC duplicate-canonical validation — monitor the drain (no site action)
- Status: Monitoring (opened 2026-11-27 from Edgar's "Excluded by noindex" paste)
- Priority: Low
- Milestone: M-005 (post-submission monitoring)
- Objective: track the Validate-fix queue Edgar started on the "Duplicate, Google chose different canonical than user" report to zero, and confirm every reclassification is an expected terminal state
- Evidence (2026-11-27): 10 supplied examples triaged — 9 tag URLs now "Excluded by noindex" (designed; canonical suppressed since 7b0b92c0; live: `noindex, follow`, no canonical; slash-less forms 301), 1 retired blog slug (why-is-my-electricity-bill-so-high-in-winter → 301 to the indexable pillar; stale noindex from the pre-Nov-18 alias stub, will reclassify as "Page with redirect"). Full retired-slug probe 61/61 → 301, 38/38 destinations 200. "316 pending" = validation queue awaiting recrawl. Artifact: `adsense-audit/data/health/2026-11-27-gsc-triage.json`
- Rules: do NOT re-validate or resubmit (no effect); do NOT re-enable tag indexing mid-validation (D-005 — would recreate the cluster). Close when GSC shows the duplicate report passed validation. Spot-check: weekly health run.
- Unexpected states to escalate: any money/article URL under "Excluded by noindex" that is NOT a retired slug; any retired slug returning 200 or 404; "Duplicate" rows growing rather than shrinking over two weekly checks

## Completed (this project)
- 2026-11-07: full audit + 4 remediation waves + review pass + literal-heading fix (commits 8cf33631..2156ef42) — evidence: adsense-audit/, session verification reports
