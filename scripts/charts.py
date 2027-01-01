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

if __name__ == "__main__":
    thermostat_schedule(); summer_share(); price_2026(); ac_cost()
