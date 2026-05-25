# geo_analyzer.py
# Reads the Countries.csv export and segments markets into three tiers:
#   - Active markets      : clicks > 5
#   - Impression gaps     : impressions > 100, CTR < 2 % (high-value untapped)
#   - Zero-click markets  : impressions > 20, 0 clicks (ranking but not converting)
# EFGH priority regions are flagged separately for strategic context.

import pandas as pd


# Markets that matter most to EFGH's growth strategy
PRIORITY_MARKETS = {
    "Southeast Asia": ["Singapore", "Vietnam", "Indonesia", "Malaysia", "Thailand",
                       "Philippines", "Taiwan"],
    "Africa":         ["Kenya", "Nigeria", "South Africa", "Zimbabwe", "Zambia",
                       "Ghana", "Uganda", "Congo - Kinshasa", "Mozambique",
                       "Côte d'Ivoire", "Ethiopia", "Tanzania", "Rwanda"],
    "English-speaking enterprise hubs": ["United States", "United Kingdom",
                                          "Canada", "Australia"],
    "Middle East & Gulf":               ["United Arab Emirates", "Saudi Arabia",
                                          "Bahrain", "Kuwait"],
}


def load_countries(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df.columns = [c.strip().lower() for c in df.columns]
    df["ctr"] = df["ctr"].astype(str).str.replace("%", "").str.strip().astype(float)
    for col in ["clicks", "impressions", "position"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    return df


def analyze_geo(df: pd.DataFrame) -> dict:
    """
    Segment countries and return structured findings.
    """
    # Annotate priority region first so all filtered slices inherit the column
    def tag_region(country):
        for region, countries in PRIORITY_MARKETS.items():
            if country in countries:
                return region
        return "Other"

    df = df.copy()
    df["priority_region"] = df["country"].apply(tag_region)

    active = df[df["clicks"] > 5].sort_values("clicks", ascending=False)

    # High impressions, poor CTR — page probably ranks but title/meta is wrong for that market
    impression_gap = df[
        (df["impressions"] > 100) & (df["ctr"] < 2.0)
    ].sort_values("impressions", ascending=False)

    # Appearing in search but getting zero clicks — either intent mismatch or very low position
    zero_click = df[
        (df["impressions"] > 20) & (df["clicks"] == 0)
    ].sort_values("impressions", ascending=False)

    priority_df = df[df["priority_region"] != "Other"].sort_values(
        "impressions", ascending=False
    )

    return {
        "active_markets": active.to_dict(orient="records"),
        "impression_gap_markets": impression_gap.to_dict(orient="records"),
        "zero_click_markets": zero_click.to_dict(orient="records"),
        "priority_markets": priority_df.to_dict(orient="records"),
        "total_countries": len(df),
        "countries_with_clicks": int((df["clicks"] > 0).sum()),
        "top_country_clicks": active.iloc[0]["country"] if not active.empty else "—",
        "top_country_impressions": df.loc[df["impressions"].idxmax(), "country"],
    }
