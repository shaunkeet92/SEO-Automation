# page_analyzer.py
# Reads the Pages.csv export and identifies page-level SEO opportunities.
# Outputs page_opportunities.csv and returns structured findings for the report.
#
# Opportunity rules:
#   - PRODUCT PAGE LOW CTR  : key product/service URL with CTR < 2 %
#   - HIGH IMPRESSION NO CLICK : impressions > 50, 0 clicks
#   - WEAK CTR HIGH VOLUME  : impressions > 200, CTR < 2 %
#   - DEEP POSITION         : position > 15 with any impressions > 30

import pandas as pd
import os


OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__), "..", "outputs", "page_opportunities.csv"
)

# URLs that represent EFGH's core product and content assets
PRODUCT_PAGES = [
    "/connectsure",
    "/embedded-insurance",
    "/labs",
    "/embedded-insurance/gig-economy",
    "/embedded-insurance/travel-and-lifestyle",
    "/embedded-insurance/fintech-and-financial-services",
    "/embedded-insurance/ecommerce-and-retail",
    "/embedded-insurance/digital-life-and-cybersecurity",
    "/embedded-insurance/mobility-and-auto",
    "/about-us",
    "/partners",
    "/leadership-voices",
    "/learn",
    "/events",
    "/careers",
    "/faqs",
]

LEARN_PREFIX = "/learn/"
LEADERSHIP_PREFIX = "/leadership-voices/"


def load_pages(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    # First column is "Top pages"
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df.rename(columns={"top_pages": "page"}, inplace=True)

    df["ctr"] = df["ctr"].astype(str).str.replace("%", "").str.strip().astype(float)
    for col in ["clicks", "impressions", "position"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    # Extract the path for matching
    df["path"] = df["page"].str.replace("https://efgh.xyz", "", regex=False).str.split("?").str[0].str.split("#").str[0]

    return df


def _is_product_page(path: str) -> bool:
    return any(path == p or path.startswith(p + "/") for p in PRODUCT_PAGES)


def _page_type(path: str) -> str:
    if path.startswith(LEARN_PREFIX):
        return "Learn article"
    if path.startswith(LEADERSHIP_PREFIX):
        return "Leadership Voices"
    if path.startswith("/newsroom/press-releases"):
        return "Press release"
    if path.startswith("/newsroom/announcements"):
        return "Announcement"
    if path.startswith("/newsroom"):
        return "Newsroom"
    if path.startswith("/embedded-insurance"):
        return "Product page"
    if path.startswith("/events"):
        return "Event"
    if _is_product_page(path):
        return "Product/Service page"
    if path == "/":
        return "Homepage"
    return "Other"


def analyze_pages(df: pd.DataFrame) -> dict:
    """
    Tag each page with opportunity types and priority flags.
    Returns structured findings and writes page_opportunities.csv.
    """
    opportunities = []

    for _, row in df.iterrows():
        path = row["path"]
        tags = []
        priority = "Normal"

        # Rule 1 — product/service page with poor CTR
        if _is_product_page(path) and row["ctr"] < 2.0 and row["impressions"] > 30:
            tags.append("Product Page Low CTR")
            priority = "High"

        # Rule 2 — ranking, visible, but zero clicks
        if row["impressions"] > 50 and row["clicks"] == 0:
            tags.append("High Impression No Click")
            if row["impressions"] > 200:
                priority = "High"

        # Rule 3 — high volume, weak CTR (not already flagged above)
        if row["impressions"] > 200 and row["ctr"] < 2.0 and "Product Page Low CTR" not in tags:
            tags.append("Weak CTR High Volume")
            if row["impressions"] > 500:
                priority = "High"

        # Rule 4 — deep position but still getting impressions
        if row["position"] > 15 and row["impressions"] > 30:
            tags.append("Deep Position")

        if tags:
            opportunities.append({
                "page": row["page"],
                "page_type": _page_type(path),
                "clicks": int(row["clicks"]),
                "impressions": int(row["impressions"]),
                "ctr_%": round(row["ctr"], 2),
                "position": round(row["position"], 2),
                "opportunity_type": " | ".join(tags),
                "priority": priority,
            })

    result_df = pd.DataFrame(opportunities)

    if not result_df.empty:
        result_df = result_df.sort_values(
            ["priority", "impressions"], ascending=[True, False]
        ).reset_index(drop=True)
        os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
        result_df.to_csv(OUTPUT_FILE, index=False)
        print(f"[OK] Found {len(result_df)} page opportunities → {OUTPUT_FILE}")

    # Summary stats
    total_impressions = int(df["impressions"].sum())
    total_clicks = int(df["clicks"].sum())
    zero_click_impressions = int(df[df["clicks"] == 0]["impressions"].sum())

    return {
        "opportunities": result_df.to_dict(orient="records") if not result_df.empty else [],
        "total_pages": len(df),
        "pages_with_clicks": int((df["clicks"] > 0).sum()),
        "total_impressions": total_impressions,
        "total_clicks": total_clicks,
        "zero_click_impression_waste": zero_click_impressions,
        "top_pages_by_clicks": df.nlargest(5, "clicks")[
            ["page", "clicks", "impressions", "ctr", "position"]
        ].to_dict(orient="records"),
        "top_pages_by_impressions": df.nlargest(5, "impressions")[
            ["page", "clicks", "impressions", "ctr", "position"]
        ].to_dict(orient="records"),
    }
