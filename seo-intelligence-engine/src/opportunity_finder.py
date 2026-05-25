# opportunity_finder.py
# Applies three SEO opportunity rules to the Search Console data and
# returns a labelled DataFrame saved to /outputs/keyword_opportunities.csv.

import pandas as pd
import os


OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__), "..", "outputs", "keyword_opportunities.csv"
)


def find_opportunities(df: pd.DataFrame) -> pd.DataFrame:
    """
    Tag each query with one or more opportunity types based on performance signals.

    Rules:
      - HIGH OPPORTUNITY   : position 5–20 AND impressions > 300
      - CTR IMPROVEMENT    : position 1–10 AND CTR < 2 %
      - CONTENT MISMATCH   : impressions > 500 AND clicks < 10
    """
    opportunities = []

    for _, row in df.iterrows():
        tags = []

        # Rule 1 — Page ranks well enough to climb but isn't in the top 5 yet
        if 5 <= row["position"] <= 20 and row["impressions"] > 300:
            tags.append("High Opportunity")

        # Rule 2 — Page already shows in top 10 but users aren't clicking
        if row["position"] <= 10 and row["ctr"] < 2.0:
            tags.append("CTR Improvement")

        # Rule 3 — Lots of eyes on it but almost nobody clicks (wrong intent / weak title)
        if row["impressions"] > 500 and row["clicks"] < 10:
            tags.append("Content Mismatch")

        if tags:
            opportunities.append(
                {
                    "query": row["query"],
                    "page": row["page"],
                    "clicks": int(row["clicks"]),
                    "impressions": int(row["impressions"]),
                    "ctr_%": round(row["ctr"], 2),
                    "position": round(row["position"], 1),
                    "opportunity_type": " | ".join(tags),
                }
            )

    result_df = pd.DataFrame(opportunities)

    if result_df.empty:
        print("[INFO] No opportunities found with current thresholds.")
        return result_df

    # Sort: most impressions first so the biggest wins appear at the top
    result_df = result_df.sort_values("impressions", ascending=False).reset_index(
        drop=True
    )

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    result_df.to_csv(OUTPUT_FILE, index=False)

    print(f"[OK] Found {len(result_df)} keyword opportunities → {OUTPUT_FILE}")
    return result_df
