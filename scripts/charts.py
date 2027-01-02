#!/usr/bin/env python3
"""charts.py — original data charts for utilityexplained, drawn from the verified numbers the
articles cite. Run with ~/hyperframes-venv/bin/python (the default interpreter lacks matplotlib).
Every chart is a claim: re-run this whenever the underlying figure changes, in the same commit,
and update the alt text in the article. Vision-QA each render.

Palette = house (cream #fffcfa, teal #1f4e5f, amber #e0a030). Output: 1600x893 WebP, <= 250 KB.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "static", "images", "articles")
CREAM, TEAL, AMBER, INK, GRID = "#fffcfa", "#1f4e5f", "#e0a030", "#2b2b2b", "#e8e0d4"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "text.color": INK, "axes.facecolor": CREAM,
    "figure.facecolor": CREAM, "savefig.facecolor": CREAM, "axes.spines.top": False, "axes.spines.right": False,
})

def save(fig, slug, name):
    from PIL import Image
    out = os.path.join(ROOT, slug); os.makedirs(out, exist_ok=True)
    png = os.path.join(out, name[:-5] + "-qa.png")
    fig.savefig(png, dpi=200)                                   # figsize 8 x 4.465 in @200dpi = 1600x893
    plt.close(fig)
    path = os.path.join(out, name)
    Image.open(png).convert("RGB").save(path, "WEBP", quality=82, method=6)
    os.remove(png)
    print(f"{path}  {os.path.getsize(path):,} bytes")

# ---------------------------------------------------------------- 1. thermostat summer schedule
def thermostat_schedule():
    # ENERGY STAR, A Guide to Energy-Efficient Heating and Cooling (EPA 430-K-09-004): cooling column
    # Wake 6am 78F+, Day 8am setup >=7F (85F), Evening 6pm 78F+, Sleep 10pm setup >=4F (82F)
    hours = [0, 6, 8, 18, 22, 24]; temps = [82, 78, 85, 78, 82, 82]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    ax.step(hours, temps, where="post", color=AMBER, linewidth=5, solid_capstyle="round")
    ax.fill_between(hours, 70, temps, step="post", color=AMBER, alpha=0.10)
    for x, y, label in [(3, 82, "82°F  asleep"), (7, 78, "78°F  home"), (13, 85, "85°F  away"), (20, 78, "78°F  home")]:
        ax.text(x, y + 1.6, label, ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.set_ylim(70, 92); ax.set_xlim(0, 24)
    ax.set_xticks(range(0, 25, 3)); ax.set_xticklabels([f"{h}am" if h < 12 else ("12pm" if h == 12 else f"{h-12}pm") for h in range(0, 25, 3)])
    ax.set_yticks([70, 75, 78, 80, 85, 90]); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}°F"))
    ax.set_ylabel("Cooling setpoint")
    ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("ENERGY STAR's starting-point cooling schedule", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "78°F or higher when home · up at least 7°F away · up at least 4°F asleep", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "what-temperature-thermostat-summer", "thermostat-summer_schedule.webp")

# ---------------------------------------------------------------- 2. share of U.S. home electricity
def summer_share():
    # EIA 2020 RECS — largest individually identified end uses, percent of residential site electricity
    uses = [("Air conditioning", 19), ("Space heating", 12), ("Water heating", 12), ("Refrigerators", 8), ("TVs and related", 6), ("Lighting", 6), ("Clothes dryers", 4)]
    uses = uses[::-1]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    colors = [AMBER if u == "Air conditioning" else TEAL for u, _ in uses]
    bars = ax.barh([u for u, _ in uses], [v for _, v in uses], color=colors, height=0.62)
    for b, (u, v) in zip(bars, uses):
        ax.text(v + 0.4, b.get_y() + b.get_height() / 2, f"{v}%", va="center", fontsize=12, fontweight="bold")
    ax.set_xlim(0, 23); ax.set_xlabel("Share of U.S. household electricity use, 2020 (percent)")
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("Cooling is the largest single use of home electricity", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.21, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "EIA Residential Energy Consumption Survey 2020 — largest identified end uses", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "why-is-my-electric-bill-so-high-in-summer", "summer-bill_share.webp")

# ---------------------------------------------------------------- 3. residential price by month, 2026
def price_2026():
    # EIA Electric Power Monthly Table 5.3 — residential, cents per kWh, 2026 through October
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
    price = [17.45, 17.65, 18.60, 18.86, 18.44, 18.35, 18.31, 18.16, 18.17, 18.64]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    ax.plot(months, price, color=TEAL, linewidth=3, marker="o", markersize=7)
    ax.axvspan(5 - 0.5, 7 + 0.5, color=AMBER, alpha=0.15)
    for i, p in enumerate(price):
        slope = price[min(i + 1, len(price) - 1)] - price[max(i - 1, 0)]
        below = slope > 0          # rising: label under the point; falling/flat: above
        ax.text(i, p - 0.09 if below else p + 0.09, f"{p:.2f}¢", ha="center", va="top" if below else "bottom", fontsize=10)
    ax.set_ylim(17.0, 19.2); ax.set_ylabel("Cents per kWh")
    ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("U.S. average residential electricity price, 2026", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "EIA Electric Power Monthly, Table 5.3 — summer months shaded", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "why-is-my-electric-bill-so-high-in-summer", "summer-bill_price-2026.webp")

# ---------------------------------------------------------------- 4. central AC hourly cost
def ac_cost():
    # watts = 12000 * tons / SEER (ENERGY STAR SEER definition); price 18.2 cents/kWh (EIA 2026 YTD)
    PRICE = 0.182
    tons = [1.5, 2, 3, 4, 5]; seers = [14, 16, 18, 20]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    width = 0.19; shades = [TEAL, "#3a6f7f", "#6f9aa5", AMBER]
    for i, (seer, c) in enumerate(zip(seers, shades)):
        cents = [12000 * t / seer / 1000 * PRICE * 100 for t in tons]
        xs = [j + (i - 1.5) * width for j in range(len(tons))]
        bars = ax.bar(xs, cents, width=width * 0.92, color=c, label=f"SEER {seer}")
        for b, v in zip(bars, cents):
            ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.0f}¢", ha="center", va="bottom", fontsize=8.5)
    ax.set_xticks(range(len(tons))); ax.set_xticklabels([f"{t:g} ton" + ("" if t == 1 else "s") for t in tons])
    ax.set_ylim(0, 90); ax.set_ylabel("Cents per hour while running")
    ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.legend(frameon=False, ncol=4, loc="upper left")
    ax.set_title("What it costs to run central AC, by size and SEER", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.80, bottom=0.14)
    ax.text(0, 1.005, "watts ≈ 12,000 × tons ÷ SEER · 18.2¢ per kWh (EIA, 2026 year to date)", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "how-much-does-it-cost-to-run-central-ac", "central-ac-cost_cost-by-seer.webp")

# ---------------------------------------------------------------- 5. fan vs AC hourly cost
def fan_cost_per_hour():
    # watts: 3-ton SEER 16 AC = 12000*3/16 (ENERGY STAR SEER definition); whole-house fan 350 W high (FSEC-PF-273-92
    # measured); powered attic ventilator 275 W (FSEC-GP-171-00: 250-300 W); ceiling fan 40 W medium (DOE/BASC).
    # price 18.17 cents/kWh (EIA Electric Power Monthly Table 5.03, September 2026).
    PRICE = 0.1817
    rows = [("Central AC, 3-ton SEER 16", 12000 * 3 / 16, AMBER),
            ("Whole-house fan, high", 350, TEAL),
            ("Attic ventilator (powered)", 275, TEAL),
            ("Ceiling fan, medium", 40, TEAL)]
    cents = [w / 1000 * PRICE * 100 for _, w, _ in rows]
    assert abs(cents[0] - 40.9) < 0.1 and abs(cents[1] - 6.4) < 0.1 and abs(cents[3] - 0.73) < 0.05, cents
    fig, ax = plt.subplots(figsize=(8, 4.465))
    labels = [r[0] for r in rows][::-1]; vals = cents[::-1]; cols = [r[2] for r in rows][::-1]; watts = [r[1] for r in rows][::-1]
    bars = ax.barh(labels, vals, color=cols, height=0.6)
    for b, v, w in zip(bars, vals, watts):
        ax.text(v + 0.6, b.get_y() + b.get_height() / 2, f"{v:.1f}¢   ({w:,.0f} W)", va="center", fontsize=12, fontweight="bold")
    ax.set_xlim(0, 58); ax.set_xlabel("Cents per hour while running")
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("A sixth of the AC's power — or just a cost", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.27, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "FSEC and DOE wattage · 18.17¢ per kWh (EIA, Sept 2026)", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "attic-fan-vs-whole-house-fan", "attic-fan-vs-whole-house-fan_cost-per-hour.webp")

# ---------------------------------------------------------------- 6. ceiling fan + set point (FSEC 1996 simulation)
def ceiling_fan_net_savings():
    # FSEC-PF-306-96 (1996), simulated Florida homes, ceiling fans running, net change in annual cooling energy
    # including the fans' own electricity: 78F set point +10.5%; +0.5F -3.7%; +1F +2.6% saved; +2F ~14% saved.
    rows = [("Set point\nunchanged", 10.5), ("Raised\n0.5°F", 3.7), ("Raised\n1°F", -2.6), ("Raised\n2°F", -14.0)]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    xs = range(len(rows)); cols = [AMBER if v > 0 else TEAL for _, v in rows]
    bars = ax.bar(xs, [v for _, v in rows], color=cols, width=0.58)
    ax.axhline(0, color=INK, linewidth=1)
    for b, (_, v) in zip(bars, rows):
        ax.text(b.get_x() + b.get_width() / 2, v + (0.7 if v > 0 else -0.7), f"{v:+.1f}%" if abs(v) >= 1 else f"{v:+.1f}%",
                ha="center", va="bottom" if v > 0 else "top", fontsize=12, fontweight="bold")
    ax.text(2.0, 7.5, "more energy used", ha="center", fontsize=10, color="#8a6520")
    ax.text(1.0, -8.5, "net savings, after the fans' own electricity", ha="center", fontsize=10, color=TEAL)
    ax.set_xticks(list(xs)); ax.set_xticklabels([l for l, _ in rows])
    ax.set_ylim(-18, 14.5); ax.set_ylabel("Change in annual cooling energy (percent)")
    ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("The fan saves nothing until the thermostat moves", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.84, bottom=0.15)
    ax.text(0, 1.005, "FSEC 1996 simulation, Florida homes, ceiling fans running at the shown set point", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "ceiling-fan-and-ac", "ceiling-fan-and-ac_net-savings.webp")

# ---------------------------------------------------------------- 7. AC tune-up cost ranges (cost guides, read 2027-01-01)
def tuneup_ranges():
    # Angi (annual AC tune-up) $60-200; This Old House 2026 guide $65-200; Angi maintenance plan $150-300 a year;
    # This Old House central AC average $143; Angi average repair/tune-up reference ~$129 service call (not shown).
    rows = [("Angi — annual tune-up", 60, 200, None), ("This Old House — tune-up", 65, 200, 143),
            ("Angi — yearly plan", 150, 300, None)]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    for i, (label, lo, hi, avg) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, hi - lo, left=lo, height=0.5, color=TEAL if i < 2 else "#6f9aa5")
        ax.text(hi + 6, y, f"${lo}–${hi}", va="center", fontsize=12, fontweight="bold")
        if avg: ax.plot([avg], [y], marker="D", markersize=9, color=AMBER, zorder=5); ax.text(avg, y + 0.38, f"avg ${avg}", ha="center", fontsize=10, color="#8a6520")
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1])
    ax.set_xlim(0, 360); ax.set_xlabel("U.S. dollars per visit, or per year for the plan")
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("What an AC tune-up costs, by cost guide", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.27, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "Published ranges read January 1, 2027 — orientative, national averages", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "ac-tune-up-cost", "ac-tune-up-cost_ranges.webp")

# ---------------------------------------------------------------- 8. EPA HFC phase-down (AIM Act)
def hfc_phasedown():
    # EPA AIM Act allowance schedule, percent of historic baseline: 2020-2023 90; 2024-2028 60; 2029-2033 30; 2034-2035 20; 2036+ 15.
    years = [2020, 2024, 2029, 2034, 2036, 2037]; pct = [90, 60, 30, 20, 15, 15]
    fig, ax = plt.subplots(figsize=(8, 4.465))
    ax.step(years, pct, where="post", color=AMBER, linewidth=5, solid_capstyle="round")
    ax.fill_between(years, 0, pct, step="post", color=AMBER, alpha=0.10)
    for x, y, t in [(2022, 90, "90%"), (2026, 60, "60%"), (2031.5, 30, "30%"), (2034.5, 20, "20%"), (2036.5, 15, "15%")]:
        ax.text(x, y + 3.5, t, ha="center", va="bottom", fontsize=12, fontweight="bold")
    ax.axvline(2025, color=TEAL, linewidth=1.5, linestyle="--")
    ax.text(2025.15, 86, "Jan 2025: R-410A banned in new equipment", fontsize=10, color=TEAL, va="top")
    ax.axvline(2027, color=INK, linewidth=1, linestyle=":")
    ax.text(2027.15, 44, "2027", fontsize=10, color=INK, va="bottom", fontweight="bold")
    ax.text(2029.15, 66, "next step: 2029", fontsize=10, color="#8a6520", va="bottom")
    ax.set_xlim(2020, 2037); ax.set_ylim(0, 100)
    ax.set_xticks(range(2020, 2038, 2)); ax.set_ylabel("HFC production and import allowed (percent of baseline)")
    ax.grid(axis="y", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("The EPA phase-down behind the refrigerant price", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.84, bottom=0.12)
    ax.text(0, 1.005, "AIM Act allowance schedule (EPA) — consumption and production caps by step", transform=ax.transAxes, fontsize=10, color="#666", va="bottom")
    save(fig, "refrigerant-cost-2027", "refrigerant-cost-2027_phasedown.webp")

# ---------------------------------------------------------------- 10. the 25C caps that ended (26 U.S.C. 25C, 2023-2025)
def credit_caps_25c():
    # Annual credit caps under 26 U.S.C. 25C(b) as in force 2023-2025 (30% of cost, capped per item):
    # $1,200 general (b)(1); $600 per item of energy property (b)(2); windows $600 aggregate (b)(3);
    # doors $250 each / $500 total (b)(4); heat pumps & HPWH $2,000 (b)(5); audit $150 (b)(6)(A).
    # The $50 advanced main air circulating fan cap existed only in the pre-2023 version (amendment notes).
    rows = [("Heat pump or HP water heater", 2000, AMBER, "30% of cost, up to"),
            ("Insulation & air sealing", 1200, AMBER, "30% of cost, up to"),
            ("Windows & skylights", 600, TEAL, "30% of cost, up to"),
            ("Furnace, AC or panel, each", 600, TEAL, "30% of cost, up to"),
            ("Exterior doors, combined", 500, TEAL, "30% of cost, up to"),
            ("Home energy audit", 150, TEAL, "30% of cost, up to"),
            ("Furnace fan (pre-2023 only)", 50, TEAL, "removed in 2023:")]
    assert [r[1] for r in rows[:3]] == [2000, 1200, 600] and rows[5][1] == 150 and rows[6][1] == 50
    fig, ax = plt.subplots(figsize=(8, 4.465))
    labels = [r[0] for r in rows][::-1]; vals = [r[1] for r in rows][::-1]; cols = [r[2] for r in rows][::-1]
    bars = ax.barh(labels, vals, color=cols, height=0.62)
    for b, v in zip(bars, vals):
        ax.text(v + 28, b.get_y() + b.get_height() / 2, f"${v:,}", va="center", fontsize=12, fontweight="bold")
    ax.set_xlim(0, 2350); ax.set_xlabel("Most a household could claim in one year (30% of cost, up to the cap)")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"${x:,.0f}"))
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("The caps that ended with the 2025 credit", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.36, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "§25C caps, 2023–2025 · nothing installed after 12/31/2025 qualifies",
            transform=ax.transAxes, fontsize=9.5, color="#666", va="bottom")
    save(fig, "home-energy-tax-credits-2027", "home-energy-tax-credits-2027_25c-caps.webp")


# ---------------------------------------------------------------- 11. utility heat-pump rebate ranges (utility pages, read 2027-01-02)
def rebate_ranges():
    # Verified program limits (sources 21-27 of home-energy-tax-credits-2027): Austin Energy tiers $1,000/$1,300/$1,600;
    # ComEd midstream Tier 1 up to $1,400, Tier 2 up to $2,000; Efficiency Maine $1,500-$3,000 per outdoor unit by income;
    # DTE cold-climate $900/$1,000/$1,200; Idaho Power ducted ASHP $800 (single value); Dominion SC $400-$500.
    rows = [("Efficiency Maine (ME)", 1500, 3000),
            ("ComEd (IL)", 1400, 2000),
            ("Austin Energy (TX)", 1000, 1600),
            ("DTE (MI)", 900, 1200),
            ("Idaho Power (ID)", 800, 800),
            ("Dominion Energy SC", 400, 500)]
    assert rows[0][2] == 3000 and rows[3][1] == 900 and rows[4][1] == rows[4][2] == 800 and rows[5][2] == 500
    fig, ax = plt.subplots(figsize=(8, 4.465))
    labels = [r[0] for r in rows][::-1]; lo = [r[1] for r in rows][::-1]; hi = [r[2] for r in rows][::-1]
    ys = range(len(rows))
    for y, l, h in zip(ys, lo, hi):
        if h > l:
            ax.plot([l, h], [y, y], color=TEAL, linewidth=9, solid_capstyle="round")
            ax.plot([l], [y], "o", color=INK, markersize=6); ax.plot([h], [y], "o", color=INK, markersize=6)
            ax.text(h + 60, y, f"${l:,} – ${h:,}", va="center", fontsize=11, fontweight="bold", parse_math=False)
        else:
            ax.plot([l], [y], "o", color=AMBER, markersize=11)
            ax.text(l + 60, y, f"${l:,}", va="center", fontsize=11, fontweight="bold", parse_math=False)
    ax.set_yticks(list(ys)); ax.set_yticklabels(labels)
    ax.set_xlim(0, 4300); ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xlabel("Dollars back on a qualifying heat pump", parse_math=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("The heat-pump money is utility money now", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.27, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "Published program limits, Jan 2, 2027 · tiers and eligibility in the table above",
            transform=ax.transAxes, fontsize=9.5, color="#666", va="bottom", parse_math=False)
    save(fig, "home-energy-tax-credits-2027", "home-energy-tax-credits-2027_rebate-ranges.webp")


# ---------------------------------------------------------------- 12. first-year cost of a smart-meter opt-out (utility tariffs/pages, read 2027-01-02)
def optout_first_year():
    # one-time enrollment/exchange fee + 12 x monthly reading fee, per the sources on smart-meter-opt-out-fees.
    rows = [("CenterPoint Energy (TX)", 220.00, 51.00), ("ComEd (IL)", 65.93, 40.79), ("Oncor (TX)", 287.35, 20.10),
            ("Portland General (OR)", 158.00, 30.00), ("Eversource (MA)", 42.00, 34.00), ("Entergy Mississippi", 91.78, 26.73),
            ("Southern California Edison", 60.00, 26.00), ("Dominion Energy NC", 0.00, 30.88), ("National Grid (MA)", 33.00, 26.00),
            ("Consumers Energy (MI)", 168.07, 12.61), ("Georgia Power", 0.00, 25.45), ("Rhode Island Energy", 36.00, 20.00)]
    total = [(n, round(o + 12 * m, 2)) for n, o, m in rows]
    assert total[0][1] == 832.00 and abs(total[1][1] - 555.41) < 0.01 and total[-1][1] == 276.00, total
    fig, ax = plt.subplots(figsize=(8, 4.465))
    labels = [t[0] for t in total][::-1]; vals = [t[1] for t in total][::-1]
    bars = ax.barh(labels, vals, color=[AMBER if v >= 450 else TEAL for v in vals], height=0.62)
    for b, v in zip(bars, vals):
        ax.text(v + 8, b.get_y() + b.get_height() / 2, f"${v:,.0f}", va="center", fontsize=11, fontweight="bold", parse_math=False)
    ax.set_xlim(0, 960); ax.set_xlabel("Enrollment fee plus twelve months of the reading charge", parse_math=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("What opting out costs in the first year", loc="left", fontsize=14, fontweight="bold", pad=28)
    fig.subplots_adjust(left=0.30, right=0.97, top=0.84, bottom=0.14)
    ax.text(0, 1.005, "Published fees, Jan 2, 2027 · the twelve highest of the utilities we verified",
            transform=ax.transAxes, fontsize=9.5, color="#666", va="bottom", parse_math=False)
    save(fig, "smart-meter-opt-out-fees", "smart-meter-opt-out-fees_first-year-cost.webp")


# ---------------------------------------------------------------- 13. LCRI timeline (40 CFR 141.80/.84/.85; EPA fact sheets 2024-10; EPA primacy FAQ 2026-06-29)
def lcri_timeline():
    events = [("Oct 16, 2024", "Initial inventory due\n(2021 LCRR)"), ("Nov 1, 2027", "Compliance date: baseline\ninventory + replacement plan"),
              ("~Dec 1, 2027", "First letters to homes\n(within 30 days)"), ("Jan 30, 2029", "First annual update;\nthen every Jan 30"), ("Dec 31, 2037", "Replacement complete\n(10 years)")]
    assert len(events) == 5 and events[1][0] == "Nov 1, 2027"
    fig, ax = plt.subplots(figsize=(8, 3.6))
    xs = list(range(len(events)))
    ax.hlines(0, 0, len(events) - 1, color=TEAL, linewidth=3, zorder=1)
    for i, (d, label) in enumerate(events):
        top = i % 2 == 0
        ax.plot(i, 0, 'o', color=AMBER if i in (1, 4) else TEAL, markersize=12, zorder=2)
        ax.plot([i, i], [0, 0.35 if top else -0.35], color=GRID, linewidth=1, zorder=0)
        ax.text(i, (0.42 if top else -0.42), d, ha='center', va='bottom' if top else 'top', fontsize=11, fontweight='bold', parse_math=False)
        ax.text(i, (0.72 if top else -0.72), label, ha='center', va='bottom' if top else 'top', fontsize=9.5, color='#444', parse_math=False)
    ax.set_xlim(-0.5, len(events) - 0.5); ax.set_ylim(-1.35, 1.35); ax.axis('off')
    ax.set_title("The lead service line rule, date by date", loc="left", fontsize=14, fontweight="bold", pad=36, parse_math=False)
    ax.text(0, 1.04, "Community water systems · dates from 40 CFR 141.80–141.85 and EPA fact sheets (Oct 2024)",
            transform=ax.transAxes, fontsize=9.5, color="#666", va="bottom", parse_math=False)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.80, bottom=0.04)
    save(fig, "lead-service-line-letter-explained", "lead-service-line-letter-explained_timeline.webp")


# ---------------------------------------------------------------- 14. monthly stormwater charge for a single-family home (municipal pages, read 2027-01-02)
def stormwater_monthly():
    rows = [("Portland, OR (2,400 sq ft)", round(14.739 * 2.4, 2)), ("Philadelphia, PA (flat)", 23.05), ("Seattle, WA (<2,000 sq ft)", 21.63), ("Minneapolis, MN", 16.35),
            ("Charlotte, NC (tier 2)", 14.78), ("Burleson, TX", 8.00), ("Nashville, TN (2,001–6,000 sq ft)", 6.00), ("Washington, DC", 4.03), ("Kerrville, TX", 2.00)]
    assert rows[0][1] == 35.37 and abs(rows[2][1] - 259.54 / 12) < 0.01 and rows[-1][1] == 2.00, rows
    fig, ax = plt.subplots(figsize=(8, 4.465))
    labels = [r[0] for r in rows][::-1]; vals = [r[1] for r in rows][::-1]
    bars = ax.barh(labels, vals, color=[AMBER if v >= 15 else TEAL for v in vals], height=0.62)
    for b, v in zip(bars, vals):
        ax.text(v + 0.5, b.get_y() + b.get_height() / 2, f"${v:,.2f}", va="center", fontsize=11, fontweight="bold", parse_math=False)
    ax.set_xlim(0, 42); ax.set_xlabel("Monthly stormwater charge for a single-family home", parse_math=False)
    ax.grid(axis="x", color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title("What a home pays for stormwater", loc="left", fontsize=14, fontweight="bold", pad=42, parse_math=False)
    ax.text(0, 1.005, "Published single-family rates, Jan 2, 2027\nDC excludes the separate DC Water charge",
            transform=ax.transAxes, fontsize=9.5, color="#666", va="bottom", parse_math=False)
    fig.subplots_adjust(left=0.33, right=0.97, top=0.80, bottom=0.14)
    save(fig, "stormwater-fee-by-city", "stormwater-fee-by-city_monthly.webp")


if __name__ == "__main__":
    import sys
    all_charts = {"thermostat": thermostat_schedule, "share": summer_share, "price": price_2026, "ac_cost": ac_cost,
                  "fan_cost": fan_cost_per_hour, "fan_net": ceiling_fan_net_savings, "tuneup": tuneup_ranges, "phasedown": hfc_phasedown,
                  "credit_caps": credit_caps_25c, "rebate_ranges": rebate_ranges, "optout_cost": optout_first_year,
                  "lcri_timeline": lcri_timeline, "stormwater_monthly": stormwater_monthly}
    names = sys.argv[1:] or list(all_charts)
    for n in names: all_charts[n]()
