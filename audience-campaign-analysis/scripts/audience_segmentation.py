"""
Audience Segmentation — New Year Launch
========================================
Splits the launch-relevant pool (TV + Mobile intent) into activation-ready
audience lists, exactly like campaign audience selection:

  HOT  (Intent 70-100) -> aggressive retargeting (Paid Social, Affiliate)
  WARM (Intent 40-69)  -> prospecting media (Retail Media, Display, CTV)
  COLD (Intent 1-39)   -> low-cost email nurture only

Outputs one Excel file with a tab per tier + an overview tab.
"""

import pandas as pd

df = pd.read_csv("audience_data.csv")

LAUNCH_PRODUCTS = ["TV", "Mobile"]
pool = df[df["Product_Interest"].isin(LAUNCH_PRODUCTS)].copy()

# Columns useful for activation
cols = ["Customer_ID", "Age_Group", "City", "State", "Region",
        "Data_Source", "Product_Interest", "Audience_Signal",
        "Audience_Persona", "Intent_Score", "Audience_Tier",
        "Paid_Media_Tactic", "Converted"]

# Sort each tier by intent score descending (highest priority first)
hot  = pool[pool["Audience_Tier"] == "Hot"][cols].sort_values("Intent_Score", ascending=False)
warm = pool[pool["Audience_Tier"] == "Warm"][cols].sort_values("Intent_Score", ascending=False)
cold = pool[pool["Audience_Tier"] == "Cold"][cols].sort_values("Intent_Score", ascending=False)

# Recommended activation per tier
activation = {
    "Hot":  "Retargeting: Paid Social + Affiliate. High frequency. Launch pre-order + trade-in offer.",
    "Warm": "Prospecting: Retail Media + Programmatic Display + CTV. Medium frequency. Awareness + deal creative.",
    "Cold": "Email nurture only. Low frequency. Generic launch announcement, no paid media spend.",
}

overview = pd.DataFrame({
    "Tier": ["Hot", "Warm", "Cold"],
    "Intent_Score_Range": ["70-100", "40-69", "1-39"],
    "Customers": [len(hot), len(warm), len(cold)],
    "Avg_Intent": [round(hot.Intent_Score.mean(),1), round(warm.Intent_Score.mean(),1), round(cold.Intent_Score.mean(),1)],
    "Historical_Conv_Rate": [round(hot.Converted.mean(),3), round(warm.Converted.mean(),3), round(cold.Converted.mean(),3)],
    "Recommended_Activation": [activation["Hot"], activation["Warm"], activation["Cold"]],
})

with pd.ExcelWriter("New_Year_Launch_Audience_Lists.xlsx", engine="openpyxl") as xl:
    overview.to_excel(xl, sheet_name="Overview", index=False)
    hot.to_excel(xl,  sheet_name="Hot_Audience", index=False)
    warm.to_excel(xl, sheet_name="Warm_Audience", index=False)
    cold.to_excel(xl, sheet_name="Cold_Audience", index=False)

print(overview.to_string(index=False))
print(f"\nSaved: New_Year_Launch_Audience_Lists.xlsx")
print(f"Hot top-5 preview:\n{hot.head(5)[['Customer_ID','Intent_Score','Audience_Signal','Audience_Persona']].to_string(index=False)}")
