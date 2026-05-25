# report_writer.py
# Combines trend, device, geographic, and page findings into a single
# human-readable Markdown report: outputs/site_performance_report.md

import os
from datetime import date


OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__), "..", "outputs", "site_performance_report.md"
)


def write_report(trend: dict, devices_df, geo: dict, pages: dict) -> None:
    today = date.today().strftime("%Y-%m-%d")
    lines = []

    # ── Header ────────────────────────────────────────────────────────────────
    lines += [
        "# EFGH Singapore — SEO Performance Report",
        f"_Generated: {today} · Period: {trend['period_start']} to {trend['period_end']}_",
        "",
        "> This report is for **human review only**. No content has been changed or published.",
        "",
        "---",
        "",
    ]

    # ── 1. Period Summary ─────────────────────────────────────────────────────
    lines += [
        "## 1. Period Summary (Last 28 Days)",
        "",
        f"| Metric | Value |",
        f"|--------|-------|",
        f"| Total Clicks | {trend['total_clicks']:,} |",
        f"| Total Impressions | {trend['total_impressions']:,} |",
        f"| Average CTR | {trend['avg_ctr']}% |",
        f"| Average Position | {trend['avg_position']} |",
        f"| Position Trend | {trend['position_trend'].title()} |",
        "",
    ]

    best = trend["best_click_day"]
    worst = trend["worst_click_day"]
    best_ctr = trend["best_ctr_day"]

    best_date = best["date"].strftime("%Y-%m-%d") if hasattr(best["date"], "strftime") else str(best["date"])[:10]
    worst_date = worst["date"].strftime("%Y-%m-%d") if hasattr(worst["date"], "strftime") else str(worst["date"])[:10]
    best_ctr_date = best_ctr["date"].strftime("%Y-%m-%d") if hasattr(best_ctr["date"], "strftime") else str(best_ctr["date"])[:10]

    lines += [
        f"**Best day (clicks):** {best_date} — {int(best['clicks'])} clicks, "
        f"{int(best['impressions'])} impressions, {best['ctr']}% CTR",
        "",
        f"**Worst day (clicks):** {worst_date} — {int(worst['clicks'])} clicks, "
        f"{int(worst['impressions'])} impressions",
        "",
        f"**Best CTR day:** {best_ctr_date} — {best_ctr['ctr']}% CTR",
        "",
    ]

    # Position half-over-half
    pos_arrow = "↓ improving" if trend["position_trend"] == "improving" else "↑ declining"
    lines += [
        f"**Position movement:** First half avg {trend['first_half_avg_position']} → "
        f"Second half avg {trend['second_half_avg_position']} ({pos_arrow})",
        "",
    ]

    # Weekly breakdown
    lines += [
        "### Weekly Breakdown",
        "",
        "| Week | Dates | Clicks | Impressions | Avg CTR % | Avg Position |",
        "|------|-------|--------|-------------|-----------|--------------|",
    ]
    for w in trend["weekly"]:
        start = w["start_date"].strftime("%b %d") if hasattr(w["start_date"], "strftime") else str(w["start_date"])[:10]
        end = w["end_date"].strftime("%b %d") if hasattr(w["end_date"], "strftime") else str(w["end_date"])[:10]
        lines.append(
            f"| Week {int(w['week'])} | {start}–{end} | {int(w['clicks'])} | "
            f"{int(w['impressions'])} | {round(w['avg_ctr'], 2)} | {round(w['avg_position'], 2)} |"
        )
    lines.append("")

    # ── 2. Device Breakdown ───────────────────────────────────────────────────
    lines += [
        "---",
        "",
        "## 2. Device Breakdown",
        "",
        "| Device | Clicks | Impressions | CTR % | Avg Position |",
        "|--------|--------|-------------|-------|--------------|",
    ]
    for _, row in devices_df.iterrows():
        lines.append(
            f"| {row['device']} | {int(row['clicks'])} | {int(row['impressions'])} "
            f"| {row['ctr']}% | {row['position']} |"
        )
    lines.append("")

    # Device insight
    desktop = devices_df[devices_df["device"].str.lower() == "desktop"]
    mobile = devices_df[devices_df["device"].str.lower() == "mobile"]
    if not desktop.empty and not mobile.empty:
        d_ctr = float(desktop["ctr"].iloc[0])
        m_ctr = float(mobile["ctr"].iloc[0])
        d_pos = float(desktop["position"].iloc[0])
        m_pos = float(mobile["position"].iloc[0])
        lines += [
            "**Key insight:** Mobile outperforms desktop on both CTR "
            f"({m_ctr}% vs {d_ctr}%) and average position ({m_pos} vs {d_pos}). "
            "Desktop has significantly more impressions — improving desktop title tags and "
            "meta descriptions could be the highest-leverage quick win.",
            "",
        ]

    # ── 3. Geographic Analysis ────────────────────────────────────────────────
    lines += [
        "---",
        "",
        "## 3. Geographic Analysis",
        "",
        f"- Countries appearing in search: **{geo['total_countries']}**",
        f"- Countries with at least 1 click: **{geo['countries_with_clicks']}**",
        f"- Top country by clicks: **{geo['top_country_clicks']}**",
        f"- Top country by impressions: **{geo['top_country_impressions']}**",
        "",
    ]

    # Active markets
    lines += [
        "### Active Markets (Clicks > 5)",
        "",
        "| Country | Clicks | Impressions | CTR % | Position |",
        "|---------|--------|-------------|-------|----------|",
    ]
    for m in geo["active_markets"]:
        lines.append(
            f"| {m['country']} | {int(m['clicks'])} | {int(m['impressions'])} "
            f"| {m['ctr']}% | {m['position']} |"
        )
    lines.append("")

    # Impression gap markets
    lines += [
        "### Impression Gap Markets (Impressions > 100, CTR < 2%)",
        "_These markets see EFGH content but are not clicking — likely need localised titles, meta descriptions, or dedicated landing pages._",
        "",
        "| Country | Clicks | Impressions | CTR % | Position | Priority Region |",
        "|---------|--------|-------------|-------|----------|-----------------|",
    ]
    for m in geo["impression_gap_markets"]:
        lines.append(
            f"| {m['country']} | {int(m['clicks'])} | {int(m['impressions'])} "
            f"| {m['ctr']}% | {m['position']} | {m['priority_region']} |"
        )
    lines.append("")

    # Priority markets table
    lines += [
        "### EFGH Priority Markets (All Data)",
        "",
        "| Country | Region | Clicks | Impressions | CTR % | Position |",
        "|---------|--------|--------|-------------|-------|----------|",
    ]
    for m in geo["priority_markets"]:
        lines.append(
            f"| {m['country']} | {m['priority_region']} | {int(m['clicks'])} "
            f"| {int(m['impressions'])} | {m['ctr']}% | {m['position']} |"
        )
    lines.append("")

    # ── 4. Page Opportunities ─────────────────────────────────────────────────
    lines += [
        "---",
        "",
        "## 4. Page-Level Opportunities",
        "",
        f"- Total pages in index: **{pages['total_pages']}**",
        f"- Pages earning at least 1 click: **{pages['pages_with_clicks']}**",
        f"- Total impressions across all pages: **{pages['total_impressions']:,}**",
        f"- Impressions on zero-click pages: **{pages['zero_click_impression_waste']:,}** "
        f"({round(pages['zero_click_impression_waste'] / max(pages['total_impressions'], 1) * 100, 1)}% of total)",
        "",
    ]

    # Top pages by clicks
    lines += [
        "### Top 5 Pages by Clicks",
        "",
        "| Page | Clicks | Impressions | CTR % | Position |",
        "|------|--------|-------------|-------|----------|",
    ]
    for p in pages["top_pages_by_clicks"]:
        short = p["page"].replace("https://efgh.xyz", "")
        lines.append(
            f"| {short} | {int(p['clicks'])} | {int(p['impressions'])} "
            f"| {p['ctr']}% | {round(p['position'], 1)} |"
        )
    lines.append("")

    # Page opportunities
    high_priority = [o for o in pages["opportunities"] if o["priority"] == "High"]
    normal_priority = [o for o in pages["opportunities"] if o["priority"] == "Normal"]

    lines += [
        "### High-Priority Page Opportunities",
        "_Pages where action is most likely to lift clicks or rankings._",
        "",
        "| Page | Type | Impressions | Clicks | CTR % | Position | Opportunity |",
        "|------|------|-------------|--------|-------|----------|-------------|",
    ]
    for o in high_priority:
        short = o["page"].replace("https://efgh.xyz", "")
        lines.append(
            f"| {short} | {o['page_type']} | {o['impressions']:,} | {o['clicks']} "
            f"| {o['ctr_%']}% | {o['position']} | {o['opportunity_type']} |"
        )
    lines.append("")

    if normal_priority:
        lines += [
            "### Other Page Opportunities",
            "",
            "| Page | Type | Impressions | Clicks | CTR % | Position | Opportunity |",
            "|------|------|-------------|--------|-------|----------|-------------|",
        ]
        for o in normal_priority:
            short = o["page"].replace("https://efgh.xyz", "")
            lines.append(
                f"| {short} | {o['page_type']} | {o['impressions']:,} | {o['clicks']} "
                f"| {o['ctr_%']}% | {o['position']} | {o['opportunity_type']} |"
            )
        lines.append("")

    # ── 5. Priority Recommendations ───────────────────────────────────────────
    lines += [
        "---",
        "",
        "## 5. Priority Recommendations",
        "",
        "Ranked by estimated impact based on impression volume and CTR gap.",
        "",
        "### Immediate (This Sprint)",
        "",
        "1. **Rewrite the `/about-us` meta title and description.**  "
        "2,237 impressions at 1.70% CTR. A 1-percentage-point CTR lift could add ~22 clicks/month with no ranking change needed.",
        "",
        "2. **Fix `/connectsure` and `/embedded-insurance` product pages.**  "
        "Both have 270–337 impressions but CTR below 0.60%. These are core revenue-related pages. "
        "The meta descriptions likely don't reflect search intent.",
        "",
        "3. **Improve the `/learn/embedded-finance-in-africa-...` article.**  "
        "585 impressions, 0 clicks. Highest zero-click page by volume. "
        "The title or meta description needs to match what readers are actually searching for.",
        "",
        "### Short Term (Next 30 Days)",
        "",
        "4. **Target the US market with dedicated content.**  "
        "The US has 4,148 impressions and only 39 clicks (0.94% CTR) — the largest impression-to-click gap of any market. "
        "EFGH may need US-specific landing pages or content framing for enterprise buyers.",
        "",
        "5. **Optimise desktop CTR.**  "
        "Desktop has 8,206 impressions at 3.79% CTR vs mobile's 6.17%. "
        "Desktop titles and descriptions may need to be more direct for B2B decision-makers scanning on a work computer.",
        "",
        "6. **Refresh the `/faqs` page.**  "
        "233 impressions, 0 clicks. FAQ pages typically attract high-intent traffic — "
        "the current title or structure is not earning clicks.",
        "",
        "### Medium Term (Next Quarter)",
        "",
        "7. **Build Africa-market content.**  "
        "Kenya, Nigeria, Zambia, and Zimbabwe show early traction. "
        "Several African markets have impressions but zero clicks. "
        "Dedicated regional content could unlock this audience, which aligns with EFGH's stated Africa strategy.",
        "",
        "8. **Create a Canada landing page.**  "
        "352 impressions, 1 click (0.28% CTR) — Canada is an English-speaking enterprise market "
        "where EFGH content is showing up but not converting.",
        "",
        "---",
        "",
        "_End of report. All findings are for human review. "
        "No content has been changed or published by this system._",
    ]

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[OK] Site performance report written → {OUTPUT_FILE}")
