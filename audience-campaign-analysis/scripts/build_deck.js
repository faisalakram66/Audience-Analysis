const pptxgen = require("pptxgenjs");

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5

// ---- Samsung-inspired palette ----
const NAVY = "1428A0";      // Samsung brand blue
const DARKNAVY = "0B1560";
const WHITE = "FFFFFF";
const INK = "1A1A2E";
const GRAY = "5A6472";
const LIGHT = "F0F3FA";     // pale blue tint for cards
const RED = "C0392B";
const ORANGE = "E67E22";

const FONT = "Arial";
const W = 13.33, H = 7.5;

function brandFooter(slide, page, dark = false) {
  slide.addText("Samsung  |  New Year Launch — Audience Strategy", {
    x: 0.55, y: H - 0.42, w: 6.5, h: 0.3, fontFace: FONT, fontSize: 9,
    color: dark ? "9FB0E8" : GRAY, margin: 0,
  });
  slide.addText(String(page), {
    x: W - 1.0, y: H - 0.42, w: 0.5, h: 0.3, fontFace: FONT, fontSize: 9,
    color: dark ? "9FB0E8" : GRAY, align: "right", margin: 0,
  });
}

function titleBlock(slide, kicker, title) {
  slide.addText(kicker.toUpperCase(), {
    x: 0.55, y: 0.42, w: 12, h: 0.32, fontFace: FONT, fontSize: 12,
    bold: true, color: NAVY, charSpacing: 3, margin: 0,
  });
  slide.addText(title, {
    x: 0.55, y: 0.72, w: 12.2, h: 0.75, fontFace: FONT, fontSize: 30,
    bold: true, color: INK, margin: 0,
  });
}

function takeawayCard(slide, x, y, w, h, header, lines) {
  slide.addShape("roundRect", {
    x, y, w, h, rectRadius: 0.08, fill: { color: LIGHT },
    line: { color: "D8DFF0", width: 0.75 },
  });
  slide.addText(header, {
    x: x + 0.25, y: y + 0.2, w: w - 0.5, h: 0.35, fontFace: FONT,
    fontSize: 14, bold: true, color: NAVY, margin: 0,
  });
  slide.addText(
    lines.map((t, i) => ({
      text: t,
      options: { bullet: { code: "2022", indent: 12 }, breakLine: i < lines.length - 1, paraSpaceAfter: 8 },
    })),
    {
      x: x + 0.25, y: y + 0.62, w: w - 0.5, h: h - 0.85, fontFace: FONT,
      fontSize: 12.5, color: INK, margin: 0, valign: "top",
    }
  );
}

// =====================================================================
// SLIDE 1 — TITLE (dark)
// =====================================================================
let s = pres.addSlide();
s.background = { color: DARKNAVY };
s.addShape("rect", { x: 0, y: 0, w: W, h: H, fill: { color: DARKNAVY } });
// big soft circle motif
s.addShape("ellipse", { x: 9.1, y: -2.4, w: 7.5, h: 7.5, fill: { color: NAVY, transparency: 35 }, line: { type: "none" } });
s.addShape("ellipse", { x: 10.9, y: 3.9, w: 4.6, h: 4.6, fill: { color: "2A3FBF", transparency: 55 }, line: { type: "none" } });

s.addText("Samsung", {
  x: 0.75, y: 0.65, w: 5, h: 0.5, fontFace: FONT, fontSize: 22, bold: true,
  color: WHITE, charSpacing: 4, margin: 0,
});
s.addText("NEW YEAR LAUNCH 2027", {
  x: 0.75, y: 2.55, w: 9, h: 0.4, fontFace: FONT, fontSize: 14, bold: true,
  color: "8FA3F0", charSpacing: 4, margin: 0,
});
s.addText("Audience Strategy &\nCampaign Recommendations", {
  x: 0.75, y: 2.95, w: 10.5, h: 1.9, fontFace: FONT, fontSize: 44, bold: true,
  color: WHITE, margin: 0, lineSpacing: 52,
});
s.addText("Data-driven audience analysis across 5,000 customers and 11 historical event campaigns", {
  x: 0.75, y: 5.05, w: 8.6, h: 0.6, fontFace: FONT, fontSize: 16, color: "C9D4F6", margin: 0,
});
s.addText("Integrated Marketing  ·  Audience & Media Planning  ·  January 2027", {
  x: 0.75, y: 6.55, w: 9, h: 0.35, fontFace: FONT, fontSize: 12, color: "8FA3F0", margin: 0,
});
s.addNotes("Opening: goal of this deck is to align on which audiences we activate for the New Year launch, based on historical campaign data.");

// =====================================================================
// SLIDE 2 — WHY THIS ANALYSIS
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Context", "Why this analysis: launch with no history of its own");
s.addText(
  "A New Year launch has no past campaign to learn from. Instead of guessing, we profiled the audiences from our closest lookalike campaigns — Christmas Holiday Gifting and Cyber Monday — and scored every customer in our 1st- and 3rd-party database for launch intent.",
  { x: 0.55, y: 1.65, w: 12.2, h: 0.85, fontFace: FONT, fontSize: 15, color: GRAY, margin: 0 }
);

const steps = [
  ["1", "Seed profile", "Study converters from lookalike holiday campaigns (Christmas + Cyber Monday)"],
  ["2", "Score & tier", "Intent score 1–100 from behavioral signals → Hot / Warm / Cold tiers"],
  ["3", "Rank signals", "Identify which signals (cart abandon, trade-in, in-market) actually convert"],
  ["4", "Activate", "Match tiers to best-performing tactics, personas, and regions"],
];
steps.forEach((st, i) => {
  const x = 0.55 + i * 3.22;
  s.addShape("roundRect", { x, y: 2.85, w: 2.95, h: 3.35, rectRadius: 0.08, fill: { color: LIGHT }, line: { color: "D8DFF0", width: 0.75 } });
  s.addShape("ellipse", { x: x + 0.25, y: 3.1, w: 0.62, h: 0.62, fill: { color: NAVY }, line: { type: "none" } });
  s.addText(st[0], { x: x + 0.25, y: 3.1, w: 0.62, h: 0.62, fontFace: FONT, fontSize: 20, bold: true, color: WHITE, align: "center", valign: "middle", margin: 0 });
  s.addText(st[1], { x: x + 0.25, y: 3.95, w: 2.5, h: 0.4, fontFace: FONT, fontSize: 16, bold: true, color: INK, margin: 0 });
  s.addText(st[2], { x: x + 0.25, y: 4.4, w: 2.5, h: 1.6, fontFace: FONT, fontSize: 12.5, color: GRAY, margin: 0, valign: "top" });
});
s.addText("Data foundation: 5,000 customers · 11 US event campaigns · 1st-party (Samsung.com, CRM, app) + 3rd-party (Best Buy, in-market) signals", {
  x: 0.55, y: 6.5, w: 12.2, h: 0.4, fontFace: FONT, fontSize: 12, italic: true, color: NAVY, margin: 0,
});
brandFooter(s, 2);
s.addNotes("Frame the methodology in 4 steps. Emphasize we are reusing proven signals, not starting cold.");

// =====================================================================
// SLIDE 3 — AUDIENCE SIZING (chart 1)
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Audience Sizing", "3,241 launch-ready customers, tiered by intent");
s.addImage({ path: "charts/1_tier_sizing.png", x: 0.55, y: 1.75, w: 8.6, h: 3.69 });
takeawayCard(s, 9.45, 1.75, 3.35, 4.6, "What it means", [
  "Hot (1,360): 13.4% historical conversion — 4x the Warm rate. Our launch retargeting core.",
  "Warm (1,635): largest pool; efficient prospecting target with the right tactics.",
  "Cold (246): zero paid conversion — email nurture only, no media spend.",
]);
s.addText("Pool: customers with TV or Mobile intent signals", {
  x: 0.55, y: 5.75, w: 8.5, h: 0.35, fontFace: FONT, fontSize: 11, italic: true, color: GRAY, margin: 0,
});
brandFooter(s, 3);
s.addNotes("Key stat: Hot converts at 13.4% vs 3.3% Warm. This justifies concentrating budget on 42% of the pool.");

// =====================================================================
// SLIDE 4 — SIGNAL RANKING (chart 2)
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Signal Analysis", "Cart abandonment and trade-in are our highest-intent signals");
s.addImage({ path: "charts/2_signal_ranking.png", x: 0.55, y: 1.7, w: 7.35, h: 4.7 });
takeawayCard(s, 8.35, 1.7, 4.45, 4.7, "Priority signals for launch", [
  "Neo QLED cart abandoners: 13.2% conversion — first audience live on day 1.",
  "Trade-in value checkers: 12.5% — pair with launch trade-in offer.",
  "Galaxy S cart abandoners: 10.5% — core mobile launch retargeting.",
  "Below pool average: ecosystem cross-sell (\u201cowns mobile, no TV\u201d) at 2.4% — deprioritize for paid.",
]);
brandFooter(s, 4);
s.addNotes("Signals above the dashed pool-average line get retargeting budget. Cross-sell audiences underperform — keep them in email only.");

// =====================================================================
// SLIDE 5 — PERSONAS (chart 3)
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Personas", "Three personas anchor our creative and messaging");
s.addImage({ path: "charts/3_persona_performance.png", x: 0.55, y: 1.7, w: 7.9, h: 4.7 });
takeawayCard(s, 8.9, 1.7, 3.9, 4.7, "Messaging map", [
  "Sports Superfan Upgrader — biggest & 17% conv, ~$2.0K AOV. Lead with big-screen + game-day creative.",
  "Contract Renewal Prospect — 20% conv, lower AOV. Push trade-in and carrier-deal messaging.",
  "Loyal Samsung Household — 16% conv. Ecosystem and loyalty-offer angle.",
]);
brandFooter(s, 5);
s.addNotes("Bubble size = average order value. Sports Superfans drive revenue; Contract Renewal drives unit volume.");

// =====================================================================
// SLIDE 6 — TACTIC x TIER (chart 4)
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Media Mix", "Match the tactic to the tier — not one plan for everyone");
s.addImage({ path: "charts/4_tactic_heatmap.png", x: 0.55, y: 1.7, w: 6.85, h: 4.71 });
takeawayCard(s, 7.85, 1.7, 4.95, 4.71, "Channel plan", [
  "Hot: Affiliate (18.5%) and Paid Social (16.2%) are the strongest closers — high-frequency retargeting.",
  "Warm: Paid Social (4.3%) and Retail Media / Best Buy (4.2%) lead prospecting.",
  "Cold: no tactic converts — hold paid dollars, send low-cost launch email only.",
]);
brandFooter(s, 6);
s.addNotes("The heatmap is the budget allocation argument: darkest cells get funded first.");

// =====================================================================
// SLIDE 7 — GEO + BENCHMARKS (charts 5 & 6)
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Where & How Much", "Regional weighting and what success looks like");
s.addImage({ path: "charts/5_region_performance.png", x: 0.55, y: 1.85, w: 6.2, h: 3.41 });
s.addImage({ path: "charts/6_campaign_benchmarks.png", x: 6.95, y: 1.85, w: 5.85, h: 3.17 });
s.addText(
  [
    { text: "Geo: ", options: { bold: true, color: NAVY } },
    { text: "South delivers the most revenue ($129K); Northeast converts best (10.1%) — weight spend to these two regions.   ", options: {} },
    { text: "Benchmark: ", options: { bold: true, color: NAVY } },
    { text: "lookalike campaigns (navy bars) converted at 5.6–9.3% — our launch target: \u2265 7% blended conversion.", options: {} },
  ],
  { x: 0.55, y: 5.5, w: 12.2, h: 0.95, fontFace: FONT, fontSize: 14, color: INK, margin: 0, valign: "top" }
);
brandFooter(s, 7);
s.addNotes("Two decisions here: regional budget skew (South + Northeast) and the KPI target derived from lookalike benchmarks.");

// =====================================================================
// SLIDE 8 — RECOMMENDATIONS
// =====================================================================
s = pres.addSlide();
s.background = { color: WHITE };
titleBlock(s, "Recommendations", "Five moves for the New Year launch");
const recs = [
  ["Fund Hot first", "Put ~60% of launch media behind the 1,360 Hot customers via Paid Social + Affiliate retargeting with pre-order and trade-in offers."],
  ["Prospect Warm smartly", "~30% of budget to the 1,635 Warm pool through Retail Media (Best Buy) and Paid Social; deal-led awareness creative."],
  ["Lead with 3 signals", "Day-1 audiences: Neo QLED cart abandoners, trade-in checkers, Galaxy S cart abandoners."],
  ["Message by persona", "Sports/big-screen creative for Superfans; trade-in/carrier offers for Renewal Prospects; ecosystem angle for Loyal Households."],
  ["Protect the floor", "No paid spend on Cold (0% conv) — email nurture only. Skew geo budget to South (volume) and Northeast (efficiency)."],
];
recs.forEach((r, i) => {
  const col = i % 3, row = Math.floor(i / 3);
  const x = 0.55 + col * 4.28, y = 1.85 + row * 2.45;
  s.addShape("roundRect", { x, y, w: 4.0, h: 2.2, rectRadius: 0.08, fill: { color: LIGHT }, line: { color: "D8DFF0", width: 0.75 } });
  s.addShape("ellipse", { x: x + 0.22, y: y + 0.22, w: 0.5, h: 0.5, fill: { color: i < 3 ? NAVY : ORANGE }, line: { type: "none" } });
  s.addText(String(i + 1), { x: x + 0.22, y: y + 0.22, w: 0.5, h: 0.5, fontFace: FONT, fontSize: 16, bold: true, color: WHITE, align: "center", valign: "middle", margin: 0 });
  s.addText(r[0], { x: x + 0.85, y: y + 0.24, w: 3.0, h: 0.45, fontFace: FONT, fontSize: 15, bold: true, color: INK, margin: 0 });
  s.addText(r[1], { x: x + 0.22, y: y + 0.85, w: 3.6, h: 1.25, fontFace: FONT, fontSize: 11.5, color: GRAY, margin: 0, valign: "top" });
});
// KPI card in the 6th grid cell
const kx = 0.55 + 2 * 4.28, ky = 1.85 + 2.45;
s.addShape("roundRect", { x: kx, y: ky, w: 4.0, h: 2.2, rectRadius: 0.08, fill: { color: NAVY }, line: { type: "none" } });
s.addText("TARGET", { x: kx + 0.25, y: ky + 0.22, w: 3.5, h: 0.3, fontFace: FONT, fontSize: 11, bold: true, color: "9FB0E8", charSpacing: 3, margin: 0 });
s.addText("\u2265 7%", { x: kx + 0.25, y: ky + 0.5, w: 3.5, h: 0.95, fontFace: FONT, fontSize: 48, bold: true, color: WHITE, margin: 0 });
s.addText("blended launch conversion vs. 5.6–9.3% lookalike range", { x: kx + 0.25, y: ky + 1.5, w: 3.5, h: 0.6, fontFace: FONT, fontSize: 11.5, color: "C9D4F6", margin: 0 });
brandFooter(s, 8);
s.addNotes("Budget split 60/30/10 across Hot/Warm/testing. KPI: 7%+ blended conversion.");

// =====================================================================
// SLIDE 9 — WAY FORWARD (dark)
// =====================================================================
s = pres.addSlide();
s.background = { color: DARKNAVY };
s.addShape("ellipse", { x: -2.8, y: 3.8, w: 7.0, h: 7.0, fill: { color: NAVY, transparency: 40 }, line: { type: "none" } });
s.addText("WAY FORWARD", {
  x: 0.75, y: 0.55, w: 8, h: 0.35, fontFace: FONT, fontSize: 13, bold: true, color: "8FA3F0", charSpacing: 4, margin: 0,
});
s.addText("From analysis to activation in four weeks", {
  x: 0.75, y: 0.95, w: 11.8, h: 0.7, fontFace: FONT, fontSize: 30, bold: true, color: WHITE, margin: 0,
});
const phases = [
  ["Week 1", "Build & sync audiences", "Push Hot/Warm lists to Meta, DV360, and Best Buy retail media; QA match rates."],
  ["Week 2", "Creative & offers", "Persona-mapped creative; lock trade-in and pre-order offer structure."],
  ["Week 3", "Launch flight 1", "Hot retargeting live (Paid Social + Affiliate); Warm prospecting starts mid-week."],
  ["Week 4", "Optimize & scale", "Shift budget to winning signals/regions; weekly readout vs. 7% conversion target."],
];
phases.forEach((p, i) => {
  const x = 0.75 + i * 3.1;
  s.addShape("roundRect", { x, y: 2.15, w: 2.85, h: 3.3, rectRadius: 0.08, fill: { color: "18246E" }, line: { color: "2A3FBF", width: 0.75 } });
  s.addText(p[0], { x: x + 0.22, y: 2.4, w: 2.4, h: 0.35, fontFace: FONT, fontSize: 13, bold: true, color: "8FA3F0", charSpacing: 2, margin: 0 });
  s.addText(p[1], { x: x + 0.22, y: 2.8, w: 2.45, h: 0.75, fontFace: FONT, fontSize: 15.5, bold: true, color: WHITE, margin: 0 });
  s.addText(p[2], { x: x + 0.22, y: 3.6, w: 2.45, h: 1.7, fontFace: FONT, fontSize: 11.5, color: "C9D4F6", margin: 0, valign: "top" });
});
s.addText("Decision needed today:  approve the 60 / 30 / 10 budget split and the day-1 audience list.", {
  x: 0.75, y: 5.95, w: 11.8, h: 0.45, fontFace: FONT, fontSize: 16, bold: true, color: WHITE, margin: 0,
});
s.addText("Samsung  |  Integrated Marketing — Audience & Media Planning", {
  x: 0.75, y: 6.75, w: 9, h: 0.35, fontFace: FONT, fontSize: 11, color: "8FA3F0", margin: 0,
});
s.addNotes("Close with the ask: approve budget split and day-1 audiences so week-1 syncs can start.");

pres.writeFile({ fileName: "New_Year_Launch_Audience_Strategy.pptx" }).then(() => console.log("deck written"));
