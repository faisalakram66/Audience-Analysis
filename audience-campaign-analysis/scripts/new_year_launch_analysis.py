"""
New Year Launch — Audience Analysis
====================================
Goal: Identify which audiences to target for an upcoming New Year product launch,
using historical campaign data (Samsung-style audience workflow).

Approach:
  1. Use lookalike campaigns (Christmas Holiday Gifting + Cyber Monday) as the seed.
  2. Size audiences by tier (Hot / Warm / Cold).
  3. Rank audience signals by conversion rate.
  4. Map top personas for messaging.
  5. Evaluate paid media tactic efficiency by tier.
  6. Prioritize geography (region-level).
Output: printed report + CSV summary tables in ./analysis/
"""

import pandas as pd

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 30)

# ------------------------------------------------------------------
# 0. Load data
# ------------------------------------------------------------------
df = pd.read_csv("audience_data.csv")
print(f"Loaded {len(df):,} customer rows across {df['Campaign'].nunique()} campaigns\n")

# ------------------------------------------------------------------
# 1. Seed audience: lookalike campaigns for a New Year launch
# ------------------------------------------------------------------
LOOKALIKE_CAMPAIGNS = ["Christmas Holiday Gifting", "Cyber Monday Online Deals"]
seed = df[df["Campaign"].isin(LOOKALIKE_CAMPAIGNS)].copy()

print("=" * 70)
print("STEP 1 — SEED PROFILE (lookalike campaigns)")
print("=" * 70)
camp_perf = seed.groupby("Campaign").agg(
    customers=("Customer_ID", "count"),
    conversions=("Converted", "sum"),
    revenue=("Revenue_USD", "sum"),
)
camp_perf["conv_rate"] = (camp_perf["conversions"] / camp_perf["customers"]).round(4)
print(camp_perf, "\n")

# ------------------------------------------------------------------
# 2. Audience sizing by tier (full database, launch-relevant products)
# ------------------------------------------------------------------
LAUNCH_PRODUCTS = ["TV", "Mobile"]  # adjust to whatever the launch is
pool = df[df["Product_Interest"].isin(LAUNCH_PRODUCTS)].copy()

print("=" * 70)
print("STEP 2 — AUDIENCE SIZING BY TIER (TV + Mobile intent pool)")
print("=" * 70)
tier_size = pool.groupby("Audience_Tier").agg(
    customers=("Customer_ID", "nunique"),
    avg_intent=("Intent_Score", "mean"),
    conv_rate=("Converted", "mean"),
).round(3).reindex(["Hot", "Warm", "Cold"])
tier_size["pct_of_pool"] = (tier_size["customers"] / tier_size["customers"].sum() * 100).round(1)
print(tier_size, "\n")

# ------------------------------------------------------------------
# 3. Signal ranking — which signals actually convert
# ------------------------------------------------------------------
print("=" * 70)
print("STEP 3 — SIGNAL RANKING (min 50 customers)")
print("=" * 70)
sig = pool.groupby("Audience_Signal").agg(
    customers=("Customer_ID", "count"),
    conv_rate=("Converted", "mean"),
    avg_intent=("Intent_Score", "mean"),
    revenue=("Revenue_USD", "sum"),
).round(3)
sig = sig[sig["customers"] >= 50].sort_values("conv_rate", ascending=False)
print(sig, "\n")

# ------------------------------------------------------------------
# 4. Persona mapping — who are the high-intent people
# ------------------------------------------------------------------
print("=" * 70)
print("STEP 4 — TOP PERSONAS AMONG HOT AUDIENCE")
print("=" * 70)
hot = pool[pool["Audience_Tier"] == "Hot"]
persona = hot.groupby("Audience_Persona").agg(
    customers=("Customer_ID", "count"),
    conv_rate=("Converted", "mean"),
    avg_revenue_per_conv=("Revenue_USD", lambda s: s[s > 0].mean() if (s > 0).any() else 0),
).round(2).sort_values("customers", ascending=False)
print(persona, "\n")

# ------------------------------------------------------------------
# 5. Tactic efficiency by tier
# ------------------------------------------------------------------
print("=" * 70)
print("STEP 5 — PAID MEDIA TACTIC x TIER (conversion rate)")
print("=" * 70)
tactic_tier = pool.pivot_table(
    index="Paid_Media_Tactic", columns="Audience_Tier",
    values="Converted", aggfunc="mean",
).round(3)[["Hot", "Warm", "Cold"]]
print(tactic_tier, "\n")

# ------------------------------------------------------------------
# 6. Geo prioritization
# ------------------------------------------------------------------
print("=" * 70)
print("STEP 6 — REGION PERFORMANCE")
print("=" * 70)
geo = pool.groupby("Region").agg(
    customers=("Customer_ID", "count"),
    conv_rate=("Converted", "mean"),
    revenue=("Revenue_USD", "sum"),
).round(3).sort_values("revenue", ascending=False)
print(geo, "\n")

# ------------------------------------------------------------------
# 7. Final recommendation brief
# ------------------------------------------------------------------
print("=" * 70)
print("STEP 7 — NEW YEAR LAUNCH: AUDIENCE RECOMMENDATION BRIEF")
print("=" * 70)
top_signals = sig.head(3).index.tolist()
top_personas = persona.head(3).index.tolist()
best_region = geo.index[0]
n_hot = int(tier_size.loc["Hot", "customers"])
n_warm = int(tier_size.loc["Warm", "customers"])
n_cold = int(tier_size.loc["Cold", "customers"])

print(f"""
TARGET POOL ............ {LAUNCH_PRODUCTS} intent customers
AUDIENCE SIZING ........ Hot: {n_hot:,} | Warm: {n_warm:,} | Cold: {n_cold:,}
PRIORITY SIGNALS ....... {'; '.join(top_signals)}
PRIORITY PERSONAS ...... {'; '.join(top_personas)}
TOP REGION ............. {best_region}
BUDGET GUIDANCE ........ Retarget Hot aggressively (highest conv rate),
                         prospect Warm via best tactics from Step 5,
                         send Cold low-cost email only.
""")

# ------------------------------------------------------------------
# Save summary tables
# ------------------------------------------------------------------
import os
os.makedirs("analysis", exist_ok=True)
tier_size.to_csv("analysis/tier_sizing.csv")
sig.to_csv("analysis/signal_ranking.csv")
persona.to_csv("analysis/persona_ranking.csv")
tactic_tier.to_csv("analysis/tactic_by_tier.csv")
geo.to_csv("analysis/region_performance.csv")
print("Summary tables saved to ./analysis/")
