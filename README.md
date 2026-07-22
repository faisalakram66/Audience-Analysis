[README.md](https://github.com/user-attachments/files/30279116/README.md)
# Audience Analysis for Event-Based Campaigns
### Samsung-Style Audience Segmentation, Intent Tiering & Launch Planning

An end-to-end audience analytics project that recreates the audience specialist workflow used for large consumer electronics brands: reading 1st- and 3rd-party audience signals, scoring customers for purchase intent, tiering them into **Hot / Warm / Cold** audiences, and mapping the right audiences to event-based marketing campaigns (Super Bowl, Black Friday, 4th of July, and more).

The project ends with a full **New Year product launch audience strategy** — sizing, signal ranking, persona mapping, media mix, and a presentation-ready deck.

> **Note:** All data is synthetic, generated to mimic realistic audience behavior (intent-driven conversion, signal strength, campaign seasonality). No real customer or company data is used.

---

## Business Context

At a large electronics brand, audience specialists work with tens of millions of customer signals:

- **1st-party data** — site behavior (Samsung.com-style), CRM/account data, app signals
- **3rd-party data** — retail purchase data (e.g., Best Buy), in-market audiences from data brokers

These signals are read and combined into **audience personas** and **intent tiers**:

| Tier | Intent Score | Meaning | Treatment |
|------|-------------|---------|-----------|
| **Hot** | 70–100 | High intent (cart abandoners, trade-in checkers) | Aggressive paid retargeting |
| **Warm** | 40–69 | Medium intent (browsers, in-market) | Prospecting media |
| **Cold** | 1–39 | Low/no intent | Low-cost email nurture only |

Every major US retail event (Super Bowl, March Madness, Black Friday, Christmas…) gets its own campaign, and the specialist's job is to select which audiences fit each campaign. This repo rebuilds that entire workflow in Python.

---

## Repository Structure

```
audience-campaign-analysis/
├── data/
│   └── audience_data.csv               # 5,000 synthetic customers × 11 campaigns
├── scripts/
│   ├── generate.py                     # Builds the synthetic dataset
│   ├── new_year_launch_analysis.py     # 7-step launch audience analysis
│   ├── audience_segmentation.py        # Exports Hot/Warm/Cold audience lists
│   ├── launch_visualizations.py        # Generates the 6 presentation charts
│   └── build_deck.js                   # Builds the PowerPoint deck (pptxgenjs)
├── analysis/                           # Summary tables (CSV) from the analysis
├── charts/                             # 6 presentation-ready PNG charts
├── deliverables/
│   ├── Samsung_Style_Audience_Campaign_Dataset.xlsx   # Data + live campaign summary + data dictionary
│   ├── New_Year_Launch_Audience_Lists.xlsx            # Activation-ready Hot/Warm/Cold lists
│   └── New_Year_Launch_Audience_Strategy.pptx         # 9-slide marketing presentation
└── README.md
```

---

## The Dataset

`data/audience_data.csv` — 5,000 customer rows, one per customer per campaign:

| Column | Description |
|--------|-------------|
| `Customer_ID` | Unique synthetic ID |
| `Age_Group`, `City`, `State`, `Region` | Demographics & location (top 20 US metros) |
| `Data_Source` | 1st party (site, CRM, app) vs 3rd party (Best Buy, in-market brokers) |
| `Paid_Media_Tactic` | Paid Search, Paid Social, Display, CTV/OLV, Email, Affiliate, Retail Media |
| `Product_Interest` | TV, Mobile, Home Appliances, Wearables, Audio |
| `Audience_Signal` | The behavior that qualified the customer (cart abandon, trade-in check, in-market, upgrade window…) |
| `Audience_Persona` | Marketing persona (e.g., Sports Superfan Upgrader, Trade-In Switcher) |
| `Intent_Score` | 1–100 model score |
| `Audience_Tier` | Hot / Warm / Cold |
| `Campaign`, `Campaign_Month` | One of 11 US event campaigns |
| `Impressions`, `Clicks`, `Email_Opened`, `Converted`, `Revenue_USD` | Media outcomes |

**Campaigns modeled:** Super Bowl TV Blitz · Presidents Day Sale · March Madness Big Screen · Memorial Day Sale · 4th of July Sale · Back to School Mobile Push · Labor Day Sale · Wicked Movie Launch Promo · Black Friday Doorbusters · Cyber Monday Online Deals · Christmas Holiday Gifting

**Realism built into the generator:** strong signals (cart abandonment, trade-in, pre-order) boost intent scores; 1st-party data scores higher than 3rd-party; product interest skews toward each campaign's focus; and conversion rates follow the tier hierarchy (Hot ≫ Warm ≫ Cold).

---

## The Analysis: New Year Launch (No Historical Campaign)

A New Year launch has no past campaign of its own, so the analysis answers: **which existing audiences most resemble January buyers?**

1. **Seed profile** — study converters from the two closest lookalike campaigns (Christmas Holiday Gifting + Cyber Monday)
2. **Audience sizing** — tier the TV + Mobile intent pool: **1,360 Hot / 1,635 Warm / 246 Cold**
3. **Signal ranking** — rank every audience signal by historical conversion
4. **Persona mapping** — identify which Hot personas drive volume vs revenue
5. **Tactic × tier efficiency** — which media channels convert each tier
6. **Geo prioritization** — regional revenue and conversion weighting
7. **Recommendation brief** — auto-generated audience activation plan

---

## Key Findings

| # | Finding | Number |
|---|---------|--------|
| 1 | Hot audiences convert ~4x better than Warm | **13.4% vs 3.3%** (Cold: 0%) |
| 2 | Cart abandonment is the strongest signal | Neo QLED abandoners: **13.2%** conv |
| 3 | Trade-in checkers are launch-ready | **12.5%** conv — pair with trade-in offer |
| 4 | Ecosystem cross-sell alone is weak | "Owns mobile, no TV": **2.4%** conv |
| 5 | Best closers for Hot audiences | Affiliate **18.5%**, Paid Social **16.2%** |
| 6 | Best prospecting for Warm | Paid Social **4.3%**, Retail Media **4.2%** |
| 7 | Top persona by revenue | Sports Superfan Upgrader — 17% conv, ~$2.0K AOV |
| 8 | Top persona by rate | Contract Renewal Prospect — 20% conv (lower AOV) |
| 9 | Regional priorities | South = volume ($129K rev), Northeast = efficiency (10.1%) |
| 10 | Launch KPI target | **≥ 7% blended conversion** (lookalike range: 5.6–9.3%) |

**Recommended budget split:** ~60% Hot retargeting / ~30% Warm prospecting / ~10% testing. Zero paid spend on Cold (email nurture only).

---

## Visualizations

| Chart | What it shows |
|-------|---------------|
| ![Tier sizing](charts/1_tier_sizing.png) | Audience size and conversion by intent tier |
| ![Signal ranking](charts/2_signal_ranking.png) | Conversion rate by audience signal vs pool average |
| ![Personas](charts/3_persona_performance.png) | Hot personas: size × conversion × order value |
| ![Heatmap](charts/4_tactic_heatmap.png) | Tactic × tier conversion heatmap |
| ![Regions](charts/5_region_performance.png) | Regional revenue vs conversion |
| ![Benchmarks](charts/6_campaign_benchmarks.png) | Historical campaign benchmarks (lookalikes highlighted) |

---

## How to Run

```bash
# Requirements: Python 3.10+, pandas, numpy, matplotlib, openpyxl
pip install pandas numpy matplotlib openpyxl

cd scripts

# 1. Generate the dataset (writes ../data/audience_data.csv)
python generate.py

# 2. Run the launch analysis (prints report, writes summary CSVs)
python new_year_launch_analysis.py

# 3. Export Hot/Warm/Cold audience lists (Excel)
python audience_segmentation.py

# 4. Generate the 6 presentation charts (PNG)
python launch_visualizations.py

# 5. (Optional) Rebuild the PowerPoint deck — requires Node.js + pptxgenjs
npm install pptxgenjs
node build_deck.js
```

> Scripts read `audience_data.csv` from their working directory — run them from a folder containing the CSV (or copy it from `data/`).

To analyze a different launch (e.g., Home Appliances), edit two variables at the top of the analysis scripts:

```python
LOOKALIKE_CAMPAIGNS = ["Presidents Day Sale", "Memorial Day Sale"]
LAUNCH_PRODUCTS = ["Home Appliances"]
```

---

## Skills Demonstrated

- **Audience strategy:** signal reading, intent scoring, Hot/Warm/Cold tiering, persona development, lookalike modeling
- **Marketing analytics:** conversion analysis, media mix evaluation, geo prioritization, KPI benchmarking
- **Python:** pandas, numpy, matplotlib, openpyxl
- **Data storytelling:** executive-ready charts and a full stakeholder presentation
- **Campaign planning:** budget allocation, activation timelines, channel-audience matching

---

## Deliverables

| File | Purpose |
|------|---------|
| `deliverables/Samsung_Style_Audience_Campaign_Dataset.xlsx` | Full dataset + live formula-driven campaign summary + data dictionary |
| `deliverables/New_Year_Launch_Audience_Lists.xlsx` | Activation-ready audience lists by tier, sorted by intent |
| `deliverables/New_Year_Launch_Audience_Strategy.pptx` | 9-slide stakeholder deck with speaker notes |

---

*This is a portfolio project using fully synthetic data, inspired by real-world audience specialist workflows in consumer electronics marketing.*
