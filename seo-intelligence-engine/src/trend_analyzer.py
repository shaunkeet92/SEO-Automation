# trend_analyzer.py
# Reads the daily Chart.csv export from Search Console and produces
# trend summaries: totals, weekly splits, best/worst days, and position movement.

import pandas as pd
import os
from datetime import datetime


def load_chart(filepath: str) -> pd.DataFrame:
    """Load and parse the daily performance CSV."""
    df = pd.read_csv(filepath)
    df.columns = [c.strip().lower() for c in df.columns]

    df["date"] = pd.to_datetime(df["date"])

    # CTR arrives as "3.79%" — strip the percent sign and convert
    df["ctr"] = df["ctr"].astype(str).str.replace("%", "").str.strip().astype(float)

    for col in ["clicks", "impressions", "position"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna()
    return df.sort_values("date").reset_index(drop=True)


def analyze_trends(df: pd.DataFrame) -> dict:
    """
    Compute summary statistics across the full date range.
    Splits the period into weekly chunks and flags the best/worst days.
    """
    total_days = len(df)
    totals = {
        "period_start": df["date"].min().strftime("%Y-%m-%d"),
        "period_end": df["date"].max().strftime("%Y-%m-%d"),
        "total_days": total_days,
        "total_clicks": int(df["clicks"].sum()),
        "total_impressions": int(df["impressions"].sum()),
        "avg_ctr": round(df["ctr"].mean(), 2),
        "avg_position": round(df["position"].mean(), 2),
        "best_click_day": df.loc[df["clicks"].idxmax()].to_dict(),
        "worst_click_day": df.loc[df["clicks"].idxmin()].to_dict(),
        "best_ctr_day": df.loc[df["ctr"].idxmax()].to_dict(),
    }

    # Split into weekly buckets for trend comparison
    df["week"] = ((df.index) // 7) + 1
    weekly = df.groupby("week").agg(
        clicks=("clicks", "sum"),
        impressions=("impressions", "sum"),
        avg_ctr=("ctr", "mean"),
        avg_position=("position", "mean"),
        start_date=("date", "min"),
        end_date=("date", "max"),
    ).reset_index()

    totals["weekly"] = weekly.to_dict(orient="records")

    # Position direction: compare first half vs second half
    mid = total_days // 2
    first_half_pos = df.iloc[:mid]["position"].mean()
    second_half_pos = df.iloc[mid:]["position"].mean()
    totals["position_trend"] = "improving" if second_half_pos < first_half_pos else "declining"
    totals["first_half_avg_position"] = round(first_half_pos, 2)
    totals["second_half_avg_position"] = round(second_half_pos, 2)

    return totals
