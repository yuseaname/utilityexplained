---
title: "CCF Calculator: Water Bill Units to Gallons + Dollars"
slug: "ccf-calculator"
description: "Enter your CCF usage and rate to convert water-bill units to gallons, calculate tiered cost, and find your household's gallons-per-person-day baseline."
date: 2026-08-28
updated: 2026-11-27
author: "Bills & Rates Desk"
category: "Water"
categories: ["Water"]
tags: ["water bill", "CCF", "calculator", "water rates"]
keywords: ["ccf calculator", "water bill calculator", "ccf to gallons", "water usage calculation"]
image: "/images/articles/ccf-calculator/ccf-conversion-chain.webp"
image_alt: "A CCF conversion chain showing one CCF becoming 748 gallons and then a water-use cost calculation."
og_image: "/images/social/og-ccf-calculator.webp"
sources:
  - https://www.epa.gov/watersense/understanding-your-water-bill (retrieved 2026-08-29)
  - https://www.epa.gov/watersense/how-watersense-calculator-works (retrieved 2026-08-29)
---

{{< jump-row "The conversion|#the-conversion-by-hand" "Where the inputs live|#where-each-input-lives-on-your-bill" "Compare two bills|#compare-two-bills-the-right-way" "Catch the leak|#catch-the-leak-before-it-bills" >}}

{{< affiliate-disclosure >}}

## Quick Answer

**One CCF (centum cubic feet) is 100 cubic feet — about 748 gallons.** Enter your bill's usage below to convert it, price it under a flat or tiered rate, and get the gallons-per-person-day baseline that makes period-to-period comparison possible.

<div id="ccf-calc" style="max-width:34rem;border:1px solid #e2e8f0;border-radius:.5rem;padding:1.25rem;background:#f8fafc;">
  <p style="margin-top:0;font-weight:600;">Your water bill numbers</p>
  <label style="display:block;margin:.5rem 0;">Usage (CCF): <input id="ccf-in" type="number" min="0" step="0.1" value="8" style="width:6rem;padding:.25rem;"> CCF</label>
  <label style="display:block;margin:.5rem 0;">Rate structure:
    <select id="tier-mode" style="padding:.25rem;">
      <option value="flat">Flat rate</option>
      <option value="tier">Two-tier rate</option>
    </select>
  </label>
  <div id="flat-row">
    <label style="display:block;margin:.5rem 0;">Rate per CCF: $<input id="rate-flat" type="number" min="0" step="0.01" value="4.10" style="width:6rem;padding:.25rem;"></label>
  </div>
  <div id="tier-rows" style="display:none;">
    <label style="display:block;margin:.5rem 0;">Tier 1: first <input id="tier1-ccf" type="number" min="0" step="1" value="6" style="width:5rem;padding:.25rem;"> CCF at $<input id="tier1-rate" type="number" min="0" step="0.01" value="3.60" style="width:5rem;padding:.25rem;"></label>
    <label style="display:block;margin:.5rem 0;">Tier 2: beyond that at $<input id="tier2-rate" type="number" min="0" step="0.01" value="5.20" style="width:5rem;padding:.25rem;"></label>
  </div>
  <label style="display:block;margin:.5rem 0;">People in the household: <input id="people" type="number" min="1" step="1" value="3" style="width:5rem;padding:.25rem;"></label>
  <label style="display:block;margin:.5rem 0;">Billing days: <input id="days" type="number" min="1" step="1" value="30" style="width:5rem;padding:.25rem;"></label>
  <button id="ccf-go" type="button" style="margin-top:.75rem;padding:.5rem 1rem;border:none;border-radius:.375rem;background:#b45309;color:#fff;font-weight:600;cursor:pointer;">Calculate</button>
  <div id="ccf-out" style="margin-top:1rem;padding:.75rem;border-radius:.375rem;background:#fff;border:1px solid #e2e8f0;font-size:.95rem;"></div>
</div>

<script>
(function () {
  var GAL_PER_CCF = 748; /* 100 cubic feet x 7.48052 gal/cu ft, EPA convention */
  function val(id) { return parseFloat(document.getElementById(id).value) || 0; }
  function money(x) { return "$" + x.toFixed(2); }
  function calc() {
    var ccf = val("ccf-in"), mode = document.getElementById("tier-mode").value;
    document.getElementById("flat-row").style.display = mode === "flat" ? "block" : "none";
    document.getElementById("tier-rows").style.display = mode === "tier" ? "block" : "none";
    var cost, breakdown = "";
    if (mode === "flat") {
      cost = ccf * val("rate-flat");
      breakdown = money(val("rate-flat")) + " x " + ccf.toFixed(1) + " CCF";
    } else {
      var t1 = val("tier1-ccf"), r1 = val("tier1-rate"), r2 = val("tier2-rate");
      var q1 = Math.min(ccf, t1), q2 = Math.max(ccf - t1, 0);
      cost = q1 * r1 + q2 * r2;
      if (q2 > 0) {
        breakdown = "Tier 1: " + q1.toFixed(1) + " CCF x " + money(r1) + " = " + money(q1 * r1) +
          "<br>Tier 2: " + q2.toFixed(1) + " CCF x " + money(r2) + " = " + money(q2 * r2);
      } else {
        breakdown = "All usage in Tier 1: " + q1.toFixed(1) + " CCF x " + money(r1);
      }
    }
    var gal = ccf * GAL_PER_CCF;
    var gpd = gal / Math.max(val("days"), 1);
    var gppd = gpd / Math.max(val("people"), 1);
    document.getElementById("ccf-out").innerHTML =
      "<strong>" + gal.toLocaleString() + " gallons</strong> this period (" + ccf.toFixed(1) + " CCF x 748)<br>" +
      "<strong>Usage cost: " + money(cost) + "</strong><br><span style='color:#64748b;'>" + breakdown + "</span><br>" +
      "<strong>" + gpd.toFixed(0) + " gal/day</strong> household — " +
      "<strong>" + gppd.toFixed(0) + " gal/person/day</strong> baseline";
  }
  document.getElementById("ccf-go").addEventListener("click", calc);
  document.getElementById("tier-mode").addEventListener("change", calc);
  calc();
})();
</script>

## Where Each Input Lives on Your Bill

The calculator needs five numbers. Four are printed on the statement; the fifth is a headcount. Knowing where each one lives — and the one trap hiding in each field — is the difference between a result you trust and one you second-guess.

| Input | Where it is on the bill | What to watch for |
|---|---|---|
| Usage (CCF) | The usage line, or the current meter read minus the previous read | Some utilities print gallons or cubic feet instead. Divide gallons by 748, or cubic feet by 100, to get CCF before entering it. |
| Rate structure and rates | The rate schedule printed on the bill or on the utility's tariff page | If sewer is charged per CCF of water, add the sewer rate to the water rate for a combined usage cost — or run water alone; the gallons are the same either way. |
| Tier 1 CCF threshold | The same rate schedule, next to the tier prices | A bill that already lists tier line items tells you how many CCF landed in each tier — a quick check on the calculator's breakdown. |
| People | Not on the bill — count regular occupants | Include everyone whose water use runs through this meter; the per-person number is only as honest as the headcount. |
| Billing days | The two read dates, subtracted | The 30-day default is just a default. A 31-day bill is 3% longer than a 30-day one, so enter the real count. |

Two of these deserve a link rather than a paragraph: [what is CCF on a water bill](/blog/what-is-ccf-on-a-water-bill/) has the full conversion table for every unit a utility might print, and [how sewer charges work on your water bill](/blog/how-sewer-charges-work-on-your-water-bill/) explains why the sewer rate often moves with your water CCF.

The rate-structure field is the one that changes the math the most. Pick **Flat rate** when every CCF on the bill costs the same. Pick **Two-tier rate** when the schedule prices usage past a threshold higher — the calculator then splits your usage across the two prices instead of applying one rate to everything, which is what the staircase below shows.

{{< visual src="/images/articles/ccf-calculator/tier-math-staircase.webp" alt="Two-tier water-rate staircase showing a lower first tier, a higher second tier, and the usage threshold between them." wide="true" >}}

## The Conversion, By Hand

No JavaScript? The math is three lines:

| Step | Example (8 CCF, flat $4.10/CCF, 3 people, 30 days) |
|---|---|
| Gallons: CCF × 748 | 8 × 748 = **5,984 gallons** |
| Cost: CCF × rate | 8 × $4.10 = **$32.80** (usage portion) |
| Baseline: gallons ÷ days ÷ people | 5,984 ÷ 30 ÷ 3 = **~66 gal/person/day** |

Utilities round the conversion differently — some bill in gallons, some in CCF, a few in cubic feet or 1,000-gallon units. EPA WaterSense notes that rate structures and units vary by utility, so confirm which unit your bill uses before comparing bills. [What is CCF on a water bill?](/blog/what-is-ccf-on-a-water-bill/) walks through reading the unit off a real statement.

## Three Bills, Worked End to End

The calculator is easiest to trust once you've seen it eat a real statement. Here are three typical bills, run through the same three lines of math as the table above.

**Bill 1 — one person, apartment, no yard.** Usage: 3 CCF at a flat $4.60/CCF, 30-day period. The math: 3 × 748 = **2,244 gallons**; 3 × $4.60 = **$13.80** usage cost; 2,244 ÷ 30 ÷ 1 = **75 gal/person/day**. That's a normal single-person indoor number — small households often land between 60 and 90 because fixed activities (dishes, laundry, showers) don't shrink with headcount. Nothing to fix here; the value is having the baseline recorded for next period.

**Bill 2 — family of four, summer, irrigated yard.** Usage: 14 CCF on a two-tier rate — Tier 1 covers 8 CCF at $3.20, everything above at $5.80; 31-day period. The math: 14 × 748 = **10,472 gallons**; Tier 1: 8 × $3.20 = $25.60, Tier 2: 6 × $5.80 = $34.80, total **$60.40**; 10,472 ÷ 31 ÷ 4 = **~84 gal/person/day**. Two things to notice: the yard, not the people, put this bill in Tier 2 — and Tier 2 delivered $34.80 of the $60.40. Cutting *only* irrigation drops the most expensive gallons first. That asymmetry is the whole reason tier mode exists in the calculator.

**Bill 3 — the jump that isn't a habit change.** A couple's usage moves from 6 CCF to 11 CCF with no new routine, on a flat $4.10/CCF, 30-day period. The math: 11 × 748 = **8,228 gallons**; 8,228 ÷ 30 ÷ 2 = **~137 gal/person/day** — roughly double a typical two-person baseline. The 5 extra CCF is about 3,700 gallons in a month, which is the signature of a continuously running toilet or a slow leak, not of behavior. This bill goes straight to the meter test in the leak section below before anyone adjusts a single habit.

The pattern across all three: the raw CCF number tells you almost nothing until it's converted to gallons, cost, and a per-person baseline. That trio is what makes one bill comparable to the next — and what turns the calculator from a converter into a diagnostic tool.

## Compare Two Bills the Right Way

The comparison is where most people get fooled, because two consecutive bills rarely cover the same number of days. Say this period shows **10 CCF over 31 days** and last period showed **8 CCF over 28 days**, same three people. The raw numbers say usage jumped 25%. Run both through the calculator:

| | This period | Last period |
|---|---|---|
| Usage | 10 CCF over 31 days | 8 CCF over 28 days |
| Gallons | 10 × 748 = **7,480** | 8 × 748 = **5,984** |
| Gallons per person per day | 7,480 ÷ 31 ÷ 3 = **80** | 5,984 ÷ 28 ÷ 3 = **71** |

On a per-person-day basis the change is about **13%**, not 25% — an eighth more water, not a quarter more. Of the roughly 1,500 extra gallons, about 640 are the calendar (three more days at last period's daily rate of about 214 gallons); the remaining 855 are real. That is what the **Billing days** field is for: each period gets divided by its own length before the two are compared.

Two rules follow. First, **always compare corrected numbers**, never raw CCF. Second, **compare like seasons**: a July bill against an April bill shows the yard, not a leak — [average water usage per person](/blog/average-water-usage-per-person/) covers the seasonal shape and the EPA leak screen that goes with it.

When the corrected per-person-day number still moved and nothing in the household routine changed, the meter test in the leak section below is the next step, not a habit change. The household size field handles the other common correction: a roommate moving in moves the gallons and the headcount together, and only the per-person figure shows whether use per person actually rose.

## Why the Per-Person Baseline Matters More Than Any National Average

A single number from your own bill beats a generic target: it reflects your household size, your climate, your fixtures, and your irrigation. Track the gallons-per-person-day figure across similar seasons — a jump that survives a billing-length correction is the cheapest early warning that something changed, from a new roommate to a silent toilet leak. See [how to calculate water use per person](/blog/average-water-usage-per-person/) for the full method and its caveats.

Tiered rates make the cost line bend: if your utility charges more per CCF past a threshold, the calculator's tier mode shows how much of your bill sits in the expensive tier — and [how tiered water rates work](/blog/tiered-water-rates-explained/) explains why cutting the top tier is worth more than cutting the first.

### What your effective rate tells you

Divide the usage cost by the CCF and you get the **effective rate** — the blended price you actually paid per unit. On a flat rate it equals the printed rate, every period. On a tiered rate it lands *between* the two tier prices, and where it lands tells you how deep into Tier 2 you are. Bill 2 above: $60.40 ÷ 14 CCF = **$4.31 per CCF**, about 43% of the way from the $3.20 Tier 1 price toward the $5.80 Tier 2 price — the same 43% of the usage (6 of 14 CCF) that billed at Tier 2. The blended rate's position between the tier prices always mirrors the share of usage that landed in the top tier.

That number is the one to track when you are trying to cut a tiered bill. If irrigation cuts push the effective rate toward Tier 1's price, the savings are landing at Tier 2's price, which is the whole point. If it does not move, the usage you cut came out of the cheap tier.

## Catch the Leak Before It Bills

Usage-based math only sees a leak after the meter has run. If your baseline keeps climbing with no explanation, a whole-home monitor watches the flow continuously and can close the valve on its own — {{< amazon asin="B00C03D01Q" text="see the Moen Flo Smart Water Monitor & automatic shutoff on Amazon" >}} (monitors flow, pressure, and temperature; detects drops-per-minute leaks; Moen 900-001 spec). For a lower-cost first step, [check your water meter's leak indicator](/blog/water-meter-leak-indicator-explained/).


## Frequently asked questions {#faq}

{{< faq "How many gallons is one CCF?">}}

One CCF — hundred cubic feet — is 748 gallons. Your meter records cubic feet; the bill groups them into CCF, which is why the number on the statement looks small next to the gallons you actually used.

{{< /faq >}}

{{< faq "How much water does a person use per month?">}}

A typical household runs about 2–4 CCF (roughly 1,500–3,000 gallons) per person per month. The per-person baseline matters more than any national average because household size, not geography, is the biggest driver of your number.

{{< /faq >}}

{{< faq "My CCF jumped — what should I check first?">}}

Toilets first: a running flapper wastes water continuously without any visible sign, and it lands on your bill as pure CCF. The catch-the-leak section walks the meter check that confirms it in ten minutes.

{{< /faq >}}

{{< faq "How do I compare a 31-day bill to a 28-day bill?">}}

Divide each period's gallons by its billing days — and by the people in the household — before comparing. The calculator's Billing days field does this: a 31-day bill next to a 28-day bill differs by about 10% on the calendar alone, before any real change in use.

{{< /faq >}}

{{< faq "Should sewer charges go into the rate?">}}

If your utility charges sewer per CCF of water, add the sewer rate to the water rate for a combined usage cost, or run water alone to track the baseline. The gallons are the same either way; only the cost line changes.

{{< /faq >}}

## Sources

1. [U.S. EPA WaterSense: Understanding Your Water Bill](https://www.epa.gov/watersense/understanding-your-water-bill)
2. [U.S. EPA WaterSense: How the WaterSense Calculator Works](https://www.epa.gov/watersense/how-watersense-calculator-works)
