import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

N = 5000

# --- Campaigns (US event calendar) ---
campaigns = {
    "Super Bowl TV Blitz":        {"month": "Feb", "focus": "TV",        "weight": 0.14},
    "Presidents Day Sale":        {"month": "Feb", "focus": "Home Appliances","weight": 0.08},
    "March Madness Big Screen":   {"month": "Mar", "focus": "TV",        "weight": 0.10},
    "Wicked Movie Launch Promo":  {"month": "Nov", "focus": "TV",        "weight": 0.06},
    "Memorial Day Sale":          {"month": "May", "focus": "Home Appliances","weight": 0.07},
    "4th of July Sale":           {"month": "Jul", "focus": "TV",        "weight": 0.09},
    "Back to School Mobile Push": {"month": "Aug", "focus": "Mobile",    "weight": 0.08},
    "Labor Day Sale":             {"month": "Sep", "focus": "Home Appliances","weight": 0.06},
    "Black Friday Doorbusters":   {"month": "Nov", "focus": "TV",        "weight": 0.15},
    "Cyber Monday Online Deals":  {"month": "Dec", "focus": "Mobile",    "weight": 0.09},
    "Christmas Holiday Gifting":  {"month": "Dec", "focus": "TV",        "weight": 0.08},
}
camp_names = list(campaigns.keys())
camp_w = np.array([campaigns[c]["weight"] for c in camp_names])
camp_w = camp_w / camp_w.sum()

cities = [
    ("New York","NY","Northeast"),("Los Angeles","CA","West"),("Chicago","IL","Midwest"),
    ("Houston","TX","South"),("Phoenix","AZ","West"),("Philadelphia","PA","Northeast"),
    ("San Antonio","TX","South"),("Dallas","TX","South"),("Atlanta","GA","South"),
    ("Miami","FL","South"),("Seattle","WA","West"),("Denver","CO","West"),
    ("Boston","MA","Northeast"),("Newark","NJ","Northeast"),("Minneapolis","MN","Midwest"),
    ("Detroit","MI","Midwest"),("Charlotte","NC","South"),("Portland","OR","West"),
    ("Columbus","OH","Midwest"),("Nashville","TN","South"),
]

tactics = ["Paid Search","Paid Social","Programmatic Display","CTV/OLV","Email","Affiliate","Retail Media (Best Buy)"]
tactic_w = [0.20,0.22,0.15,0.15,0.15,0.06,0.07]

sources = ["1st Party - Samsung.com","1st Party - Samsung Account/CRM","1st Party - App Signals",
           "3rd Party - Best Buy Purchase Data","3rd Party - Electronics Retail Aggregator","3rd Party - Data Broker (In-Market)"]
source_w = [0.24,0.20,0.12,0.18,0.14,0.12]

products = ["TV","Mobile","Home Appliances","Wearables","Audio"]

signals_by_product = {
    "TV": ["Viewed TV product pages 3+ times","Cart abandoner - Neo QLED","Owns Samsung mobile, no TV on file",
           "Purchased TV at Best Buy 4+ yrs ago (upgrade window)","In-market: big-screen TV (3rd party)",
           "Searched 'best TV for sports'","Streamed sports content on Samsung TV app","Compared TV models on site"],
    "Mobile": ["Trade-in value checked","Pre-order page visit","Contract renewal window (CRM)",
               "Cart abandoner - Galaxy S series","In-market: smartphone (3rd party)","Opened last 3 launch emails"],
    "Home Appliances": ["Viewed appliance bundles","New mover signal (3rd party)","Registered older appliance (5+ yrs)",
                        "In-market: refrigerator/washer (3rd party)","Cart abandoner - Bespoke line"],
    "Wearables": ["Owns Galaxy phone, no watch on file","Fitness app usage signal","Viewed watch pages 2+ times"],
    "Audio": ["Purchased TV in last 90 days (soundbar cross-sell)","Viewed soundbar pages","In-market: home audio (3rd party)"],
}

personas = {
    "TV": ["Sports Superfan Upgrader","Home Theater Enthusiast","Loyal Samsung Household","Deal-Driven Big Screen Shopper","Movie Night Family"],
    "Mobile": ["Early Adopter Tech Lover","Trade-In Switcher","Contract Renewal Prospect","Value-Seeking Upgrader"],
    "Home Appliances": ["New Homeowner Nester","Aging Appliance Replacer","Premium Kitchen Remodeler"],
    "Wearables": ["Fitness-Focused Ecosystem User","Gift Buyer"],
    "Audio": ["Recent TV Buyer Cross-Sell","Home Theater Enthusiast"],
}

age_groups = ["18-24","25-34","35-44","45-54","55-64","65+"]
age_w = [0.10,0.24,0.26,0.20,0.13,0.07]

rows = []
for i in range(N):
    camp = np.random.choice(camp_names, p=camp_w)
    focus = campaigns[camp]["focus"]
    # product interest skews toward campaign focus
    if random.random() < 0.65:
        product = focus
    else:
        product = random.choice(products)
    signal = random.choice(signals_by_product[product])
    persona = random.choice(personas[product])
    source = np.random.choice(sources, p=source_w)
    tactic = np.random.choice(tactics, p=tactic_w)
    city, state, region = random.choice(cities)
    age = np.random.choice(age_groups, p=age_w)

    # intent score: base + boosts for strong signals + first party + product/campaign match
    score = np.random.normal(45, 15)
    if "Cart abandoner" in signal or "Pre-order" in signal or "Trade-in" in signal: score += 25
    if "3+ times" in signal or "Compared" in signal or "renewal" in signal: score += 15
    if "In-market" in signal: score += 10
    if source.startswith("1st"): score += 5
    if product == focus: score += 8
    score = int(np.clip(score, 1, 100))

    if score >= 70: tier = "Hot"
    elif score >= 40: tier = "Warm"
    else: tier = "Cold"

    # media outcomes influenced by tier
    impressions = int(np.random.gamma(3, 6)) + 3
    base_ctr = {"Hot": 0.045, "Warm": 0.02, "Cold": 0.007}[tier]
    clicks = np.random.binomial(impressions, min(base_ctr*2.2, 0.5)) if tactic != "Email" else np.random.binomial(impressions, base_ctr*1.5)
    email_open = np.random.binomial(1, {"Hot":0.55,"Warm":0.32,"Cold":0.12}[tier]) if tactic=="Email" else 0
    conv_p = {"Hot": 0.16, "Warm": 0.05, "Cold": 0.008}[tier]
    if clicks == 0: conv_p *= 0.25
    converted = np.random.binomial(1, conv_p)
    price_map = {"TV": (450, 3500), "Mobile": (300, 1400), "Home Appliances": (500, 3200), "Wearables": (150, 450), "Audio": (120, 900)}
    revenue = round(np.random.uniform(*price_map[product]), 2) if converted else 0.0

    rows.append({
        "Customer_ID": f"CUST-{100000+i}",
        "Age_Group": age,
        "City": city, "State": state, "Region": region,
        "Data_Source": source,
        "Paid_Media_Tactic": tactic,
        "Product_Interest": product,
        "Audience_Signal": signal,
        "Audience_Persona": persona,
        "Intent_Score": score,
        "Audience_Tier": tier,
        "Campaign": camp,
        "Campaign_Month": campaigns[camp]["month"],
        "Impressions": impressions,
        "Clicks": clicks,
        "Email_Opened": email_open,
        "Converted": converted,
        "Revenue_USD": revenue,
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/audience/audience_data.csv", index=False)
print(df.shape)
print(df["Audience_Tier"].value_counts())
print(df.groupby("Campaign")["Converted"].agg(["count","sum"]))
