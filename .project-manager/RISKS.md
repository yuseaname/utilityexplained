# RISKS — utilityexplained AdSense Restoration

## R-001: Re-review submitted too early
- Probability: Medium | Impact: High
- Evidence: Google's rejection was recent; fixes deployed 2026-11-07
- Trigger: submitting before ~2 weeks clean serving + re-indexation of new URLs
- Mitigation: hard date gate Nov 21; AC-004 health artifacts must show stable serving
- Contingency: if submitted early and rejected, wait longer before second request (requests are limited)
- Status: Monitoring

## R-002: Google rejects again despite quality fixes
- Probability: Medium | Impact: Critical
- Evidence: "low value content" verdicts often include site-age/footprint factors; site is ~11 months old with small Google-indexed share (841 Google referrals vs 5,300 Bing/DDG, 90d)
- Trigger: reviewer samples pages but site-level factors dominate
- Mitigation: curation waves (M-002) + time; grow Google footprint before submission
- Contingency: second cycle from any reviewer signal; contract amendment discussion with Edgar
- Status: Open

## R-003: Old-URL 301 rot or re-indexation failure
- Probability: Low | Impact: Medium
- Evidence: 35 redirects verified 2026-11-07; RedirectMatch fix deployed. 2026-11-27: ALL 61 retired blog slugs return 301 and all 38 destinations return 200 (`adsense-audit/data/health/2026-11-27-gsc-triage.json`), including the one GSC listed as "Excluded by noindex" (why-is-my-electricity-bill-so-high-in-winter → pillar); fresh build emits 0 alias stubs, so the server 301 is the only redirect path live.
- Trigger: hosting config changes, .htaccess regeneration drift
- Mitigation: weekly health check samples redirects (T-004); T-009 watches the GSC reclassification
- Status: Monitoring

## R-004: Revenue threshold (≥$25 proposed) not reached by completion
- Probability: Medium | Impact: Low (definition flexibility)
- Evidence: revenue is market-dependent; Associates clicks exist (89 monetized pages) but volume unproven
- Mitigation: honest trajectory documentation if absolute number missed; contract allows amendment
- Status: Open

## R-005: Content edits during wait introduce regressions
- Probability: Low | Impact: Medium
- Evidence: today's review caught a pre-existing leak class; edits always carry risk
- Mitigation: full gate sweep after every wave (established pattern)
- Status: Mitigated (process exists)

# DECISIONS

## D-001: Definition of completion includes Google's approval
- Date: 2026-11-07 | Status: Accepted (Edgar, clarify session)
- Decision: project runs until AdSense approval, not just submission
- Consequence: timeline is partly external; M-005 may take weeks

## D-002: Wait-window scope = full momentum
- Date: 2026-11-07 | Status: Accepted (Edgar)
- Decision: fix 5 minor items + keep shipping curation improvements
- Consequence: M-001/M-002 active now

## D-003: Revenue included in completion
- Date: 2026-11-07 | Status: Accepted (Edgar); threshold number pending
- Decision: ≥$25 incremental proposed; Edgar to confirm/adjust

## D-004: PM system location
- Date: 2026-11-07 | Status: Accepted
- Decision: .project-manager/ in repo; adsense-audit/ stays page-level truth; PORTFOLIO-PM.md stays portfolio truth
- Rationale: no duplicate sources of truth

## D-005: Tag pages stay noindexed through the GSC validation window
- Date: 2026-11-27 | Status: Accepted (Hermes, standing house decision from Entry 30; owner informed)
- Decision: do not re-enable indexing on /tags/ while the "Duplicate, Google chose different canonical" validation is draining; GSC's "Excluded by noindex" rows for tag URLs are the intended terminal state, not a defect
- Rationale: the 311-URL duplicate cluster was caused by noindex + self-canonical on tag pages; flipping tags back to indexable mid-validation would recreate the cluster and reset the clock. If tag pages are ever wanted in the index, that is a deliberate project (enrich the listing pages, drop the noindex, keep the canonical) — not a quick toggle
- Related: T-009, R-003

# CHANGELOG
- 2026-11-07: PM system created; contract drafted (2 params flagged)
- 2026-11-07: M-001 complete (T-001..004); tracker 170/174 FIXED + 4 accepted/monitoring; health artifact #1 HEALTHY
- 2026-11-07: AC-002 corrected — thin gate is the audit's original <1,200 rendered words (draft said ≥1,500 aspirationally; actuals 1,347/1,448 clear the real gate; no padding added to chase the aspirational number)
- 2026-11-27: T-001/T-002 closed at the ≥1,500 criterion on grounded decision content (ccbdb6e5, body prose 1,912/1,769, live-verified); rates-fees `<ContentImage>` never-rendering defect fixed; M-001 COMPLETE. New T-008 logged (site-wide FAQPage JSON-LD quote-wrapping, 149 pages, pre-existing).
- 2026-11-27: Submission-day checklist complete, FINAL-GO-NOGO finalized GO (179/179 sweep). Audit sweep-coverage gap fixed (5 Nov-18 articles were outside the inventory; crawl.py/health_check.py now enforce sitemap==sweep). GSC "Excluded by noindex" paste triaged as expected reclassification (T-009 opened; 61/61 retired slugs 301, 38/38 destinations 200); D-005 recorded.
