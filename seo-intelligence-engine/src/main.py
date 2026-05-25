# main.py
# Entry point for the EFGH SEO Intelligence Engine.
# Run this file to generate all three output reports from Search Console data.
#
# Usage:
#   python src/main.py
#   python src/main.py --data data/my_export.csv

import argparse
import os
import sys

# Make sure sibling modules in /src are importable
sys.path.insert(0, os.path.dirname(__file__))

from load_data import load_search_console_data
from opportunity_finder import find_opportunities
from topic_clusterer import cluster_topics
from brief_generator import generate_briefs


DEFAULT_DATA_FILE = os.path.join(
    os.path.dirname(__file__), "..", "data", "search_console_sample.csv"
)


def main():
    parser = argparse.ArgumentParser(
        description="EFGH SEO Intelligence Engine — generates keyword reports and content briefs."
    )
    parser.add_argument(
        "--data",
        default=DEFAULT_DATA_FILE,
        help="Path to your Search Console CSV file (default: data/search_console_sample.csv)",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("  EFGH SEO Intelligence Engine")
    print("=" * 60)
    print()

    # Step 1 — Load the CSV
    print("Step 1: Loading Search Console data...")
    df = load_search_console_data(args.data)
    print()

    # Step 2 — Find keyword opportunities
    print("Step 2: Finding SEO opportunities...")
    opportunities = find_opportunities(df)
    if opportunities.empty:
        print("[WARN] No opportunities found. Check your thresholds or data.")
        return
    print()

    # Step 3 — Cluster into topic groups
    print("Step 3: Clustering queries into topics...")
    clusters = cluster_topics(opportunities)
    print()

    # Step 4 — Generate content briefs
    print("Step 4: Generating content briefs...")
    generate_briefs(clusters)
    print()

    # Summary
    print("=" * 60)
    print("  Done. Review your output files:")
    print("  - outputs/keyword_opportunities.csv")
    print("  - outputs/topic_clusters.md")
    print("  - outputs/content_briefs.md")
    print("=" * 60)
    print()
    print("REMINDER: These outputs are for human review only.")
    print("No content has been published. A writer and editor")
    print("should review all briefs before any drafting begins.")


if __name__ == "__main__":
    main()
