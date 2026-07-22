[README.md](https://github.com/user-attachments/files/30278931/README.md)
# World of Hyatt — Multi-Channel Attribution & Performance Analysis

Marketing analytics project for World of Hyatt / Inclusive Collection (Jan–Jul 2024): multi-touch attribution modeling, paid media efficiency, traffic mix, and conversion-path analysis. All figures and charts are generated in **Python (pandas + matplotlib)** from the raw exports.

**Author:** Faisal Akram

---

## 📁 Project Files

| File | Description |
|---|---|
| [`attribution_analysis.py`](attribution_analysis.py) | The full analysis pipeline — loads the three data sources, builds the linear multi-touch attribution model, and generates every chart, table, and report below |
| [`Hyatt_Attribution_Analysis.pptx`](Hyatt_Attribution_Analysis.pptx) | Executive presentation (11 slides) — every chart is a matplotlib PNG produced by the script |
| [`Attribution_Analysis_Report.xlsx`](Attribution_Analysis_Report.xlsx) | Formatted workbook: summary, paid media tables with live formulas, GA4 traffic, attribution model comparison, journey stats, and an individual scorecard sheet per channel |
| [`FINDINGS.md`](FINDINGS.md) | Written findings backing each slide, with computed numbers and caveats |
| [`charts/`](charts/) | All 10 matplotlib charts as PNGs |
| [`tables/`](tables/) | Backing CSV extracts + slide-ready table images |

## 🔑 Key Findings

- **Google + Facebook generate $109.0M of $139.9M (78%)** of paid-media revenue (de-duplicated across Brand/NonBrand reporting)
- **Facebook (12.5x) narrowly edges Google (12.4x) on ROAS**; The Trade Desk and TikTok run at or below breakeven
- **Organic carries 49.8% of conversion credit** under linear multi-touch attribution, with CPC at 25.4%
- **87% of all traffic** comes from just four sources: Facebook Paid Social, Google Organic, Direct, and Google CPC
- **CPC closes fastest** (1.6 touchpoints, 2.4 days); Metasearch journeys average 20 touchpoints
- Touchpoint position mix — Early 17.6% / Mid 31.3% / Late 51.0% — validates closely against GA4's own funnel report

## 📊 Highlight Charts

| ROAS by Channel | Channel Contribution (linear multi-touch) |
|---|---|
| ![ROAS by Channel](charts/roas_by_channel.png) | ![Channel Contribution](charts/channel_contribution.png) |

| Traffic Contribution | Avg Touchpoints to Conversion |
|---|---|
| ![Traffic Contribution](charts/traffic_contribution.png) | ![Avg Touchpoints](charts/avg_touchpoints_by_channel.png) |

## ⚙️ How to Run

```bash
pip install pandas openpyxl matplotlib
python attribution_analysis.py --data-dir /path/to/data
```

Expects three input files in the data directory (not included in this repo):
`Paid_Media_Data_Jan-Jul24.xlsx`, `GA4_Data_Jan-Jul24.csv`, `Attribution_Paths_Jan-Jul24.csv`

Outputs: `charts/` (10 PNGs), `tables/` (CSVs + table images), `Attribution_Analysis_Report.xlsx`, and `FINDINGS.md`.

## 🧮 Methodology

- **Attribution:** linear multi-touch — each touchpoint in a GA4 conversion path receives equal credit for that path's key events; last-touch computed alongside for comparison ([`tables/channel_contribution_models.csv`](tables/channel_contribution_models.csv))
- **Journey stats:** touchpoints and days to conversion, weighted by key events, grouped by each path's dominant medium
- **Paid media:** Google Paid Search Brand/NonBrand/Total rows de-duplicated before aggregation to avoid double counting
- **CLV proxy:** revenue per conversion (noted caveat: with this dataset, CLV:CPA reduces mathematically to ROAS)
