"""
New Year Launch — Audience Analysis Visualizations
===================================================
Generates presentation-ready charts (PNG, 150 dpi) from audience_data.csv:

  1_tier_sizing.png         - Audience size + conversion by intent tier
  2_signal_ranking.png      - Conversion rate by audience signal
  3_persona_performance.png - Hot personas: size vs conv rate vs order value
  4_tactic_heatmap.png      - Tactic x Tier conversion heatmap
  5_region_performance.png  - Regional revenue + conversion
  6_campaign_benchmarks.png - Historical campaign conversion benchmarks

Run:  python launch_visualizations.py
Charts are saved to ./charts/
"""

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----- Style ------------------------------------------------------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 13, "axes.titleweight": "bold",
    "figure.facecolor": "white",
})
NAVY, RED, ORANGE, BLUE, GRAY = "#1428A0", "#C0392B", "#E67E22", "#2980B9", "#95A5A6"
TIER_COLORS = {"Hot": RED, "Warm": ORANGE, "Cold": BLUE}

os.makedirs("charts", exist_ok=True)
df = pd.read_csv("audience_data.csv")
pool = df[df["Product_Interest"].isin(["TV", "Mobile"])].copy()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"charts/{name}", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"saved charts/{name}")


# ----- 1. Tier sizing ---------------------------------------------
tiers = ["Hot", "Warm", "Cold"]
sizes = [len(pool[pool.Audience_Tier == t]) for t in tiers]
convs = [pool[pool.Audience_Tier == t].Converted.mean() * 100 for t in tiers]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
bars = ax1.barh(tiers[::-1], sizes[::-1], color=[TIER_COLORS[t] for t in tiers[::-1]])
for b, v in zip(bars, sizes[::-1]):
    ax1.text(b.get_width() + 20, b.get_y() + b.get_height() / 2, f"{v:,}",
             va="center", fontweight="bold")
ax1.set_title("Audience Size by Intent Tier")
ax1.set_xlabel("Customers (TV + Mobile pool)")

bars = ax2.bar(tiers, convs, color=[TIER_COLORS[t] for t in tiers])
for b, v in zip(bars, convs):
    ax2.text(b.get_x() + b.get_width() / 2, v + 0.3, f"{v:.1f}%",
             ha="center", fontweight="bold")
ax2.set_title("Historical Conversion Rate by Tier")
ax2.set_ylabel("Conversion Rate (%)")
ax2.set_ylim(0, max(convs) * 1.25)
fig.suptitle("New Year Launch — Audience Sizing & Intent Quality",
             fontsize=14, fontweight="bold", y=1.03)
save(fig, "1_tier_sizing.png")

# ----- 2. Signal ranking ------------------------------------------
sig = (pool.groupby("Audience_Signal")
       .agg(customers=("Customer_ID", "count"), conv=("Converted", "mean"))
       .query("customers >= 50").sort_values("conv"))
sig["conv"] *= 100

fig, ax = plt.subplots(figsize=(10, 6.5))
colors = [RED if v >= 10 else ORANGE if v >= 6 else GRAY for v in sig["conv"]]
bars = ax.barh(sig.index, sig["conv"], color=colors)
for b, v in zip(bars, sig["conv"]):
    ax.text(b.get_width() + 0.15, b.get_y() + b.get_height() / 2, f"{v:.1f}%",
            va="center", fontsize=9)
ax.set_title("Conversion Rate by Audience Signal (min 50 customers)")
ax.set_xlabel("Conversion Rate (%)")
ax.axvline(pool.Converted.mean() * 100, color=NAVY, ls="--", lw=1.2)
ax.text(pool.Converted.mean() * 100 + 0.1, 0.2, "Pool avg", color=NAVY, fontsize=9)
save(fig, "2_signal_ranking.png")

# ----- 3. Persona performance (Hot tier) --------------------------
hot = pool[pool.Audience_Tier == "Hot"]
per = hot.groupby("Audience_Persona").agg(
    customers=("Customer_ID", "count"),
    conv=("Converted", "mean"),
    aov=("Revenue_USD", lambda s: s[s > 0].mean() if (s > 0).any() else 0),
)
per["conv"] *= 100

fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(per["customers"], per["conv"], s=per["aov"] / 4,
           c=NAVY, alpha=0.55, edgecolors="black", linewidths=0.8)
for name, row in per.iterrows():
    ax.annotate(name, (row["customers"], row["conv"]),
                xytext=(6, 6), textcoords="offset points", fontsize=9)
ax.set_title("Hot Audience Personas — Size vs Conversion (bubble = avg order value)")
ax.set_xlabel("Customers in Hot Tier")
ax.set_ylabel("Conversion Rate (%)")
save(fig, "3_persona_performance.png")

# ----- 4. Tactic x Tier heatmap -----------------------------------
tt = pool.pivot_table(index="Paid_Media_Tactic", columns="Audience_Tier",
                      values="Converted", aggfunc="mean")[["Hot", "Warm", "Cold"]] * 100

fig, ax = plt.subplots(figsize=(8, 5.5))
im = ax.imshow(tt.values, cmap="Reds", aspect="auto")
ax.set_xticks(range(3), tt.columns)
ax.set_yticks(range(len(tt)), tt.index)
for i in range(len(tt)):
    for j in range(3):
        v = tt.values[i, j]
        ax.text(j, i, f"{v:.1f}%", ha="center", va="center",
                color="white" if v > tt.values.max() * 0.55 else "black",
                fontweight="bold")
ax.set_title("Conversion Rate: Paid Media Tactic × Intent Tier")
fig.colorbar(im, label="Conversion Rate (%)")
save(fig, "4_tactic_heatmap.png")

# ----- 5. Region performance --------------------------------------
geo = pool.groupby("Region").agg(conv=("Converted", "mean"),
                                 revenue=("Revenue_USD", "sum")).sort_values(
    "revenue", ascending=False)
geo["conv"] *= 100

fig, ax1 = plt.subplots(figsize=(9, 5))
x = np.arange(len(geo))
bars = ax1.bar(x - 0.2, geo["revenue"] / 1000, width=0.4, color=NAVY)
ax1.set_ylabel("Revenue ($K)", color=NAVY)
ax1.set_xticks(x, geo.index)
for b, v in zip(bars, geo["revenue"] / 1000):
    ax1.text(b.get_x() + b.get_width() / 2, v + 2, f"${v:.0f}K",
             ha="center", fontsize=9, color=NAVY)
ax2 = ax1.twinx()
ax2.spines.top.set_visible(False)
bars2 = ax2.bar(x + 0.2, geo["conv"], width=0.4, color=ORANGE)
ax2.set_ylabel("Conversion Rate (%)", color=ORANGE)
for b, v in zip(bars2, geo["conv"]):
    ax2.text(b.get_x() + b.get_width() / 2, v + 0.2, f"{v:.1f}%",
             ha="center", fontsize=9, color=ORANGE)
ax1.set_title("Regional Performance — Revenue vs Conversion Rate")
save(fig, "5_region_performance.png")

# ----- 6. Campaign benchmarks -------------------------------------
cb = df.groupby("Campaign").agg(conv=("Converted", "mean")).sort_values("conv") * 100
lookalike = ["Christmas Holiday Gifting", "Cyber Monday Online Deals"]
colors = [NAVY if c in lookalike else GRAY for c in cb.index]

fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.barh(cb.index, cb["conv"], color=colors)
for b, v in zip(bars, cb["conv"]):
    ax.text(b.get_width() + 0.1, b.get_y() + b.get_height() / 2, f"{v:.1f}%",
            va="center", fontsize=9)
ax.set_title("Historical Campaign Conversion Benchmarks\n"
             "(navy = New Year launch lookalike campaigns)")
ax.set_xlabel("Conversion Rate (%)")
save(fig, "6_campaign_benchmarks.png")

print("\nAll 6 charts saved to ./charts/")
