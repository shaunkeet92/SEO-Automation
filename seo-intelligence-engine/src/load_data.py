# load_data.py
# Reads the Search Console CSV file and returns a clean pandas DataFrame.
# This is the first step in the pipeline — everything else depends on this data.

import pandas as pd
import os
import sys


REQUIRED_COLUMNS = {"query", "page", "clicks", "impressions", "ctr", "position"}


def load_search_console_data(filepath: str) -> pd.DataFrame:
    """
    Load and validate a Google Search Console CSV export.

    Expected columns: query, page, clicks, impressions, ctr, position
    Returns a cleaned DataFrame ready for analysis.
    """
    if not os.path.exists(filepath):
        print(f"[ERROR] File not found: {filepath}")
        print("  Place your Search Console CSV in the /data folder and try again.")
        sys.exit(1)

    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        print(f"[ERROR] Could not read CSV: {e}")
        sys.exit(1)

    # Normalise column names — lowercase and strip spaces
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        print(f"[ERROR] CSV is missing required columns: {missing}")
        print(f"  Found columns: {list(df.columns)}")
        sys.exit(1)

    # Coerce numeric columns so comparisons work reliably
    for col in ["clicks", "impressions", "ctr", "position"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop rows where key numeric fields are missing
    before = len(df)
    df = df.dropna(subset=["clicks", "impressions", "ctr", "position"])
    dropped = before - len(df)
    if dropped > 0:
        print(f"[WARN] Dropped {dropped} row(s) with missing numeric values.")

    # Strip whitespace from text columns
    df["query"] = df["query"].astype(str).str.strip().str.lower()
    df["page"] = df["page"].astype(str).str.strip()

    print(f"[OK] Loaded {len(df)} queries from {filepath}")
    return df
