# main.py
# Entry point for the EFGH SEO Intelligence Engine.
#
# Pipeline A — Keyword analysis (uses a query-level CSV):
#   Step 1: Load Search Console query data
#   Step 2: Find keyword opportunities
#   Step 3: Cluster queries into topic groups
#   Step 4: Generate content briefs
#
# Pipeline B — Site performance report (uses chart/countries/devices/pages CSVs):
#   Step 5: Trend analysis from chart.csv
#   Step 6: Geographic analysis from countries.csv
#   Step 7: Device breakdown from devices.csv
#   Step 8: Page-level analysis from pages.csv
#   Step 9: Write combined site_performance_report.md
#
# Usage:
#   python src/main.py                   # runs both pipelines with defaults
#   python src/main.py --data data/my_queries.csv
#   python src/main.py --skip-queries    # run only Pipeline B

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from load_data import load_search_console_data
from opportunity_finder import find_opportunities
from topic_clusterer import cluster_topics
from brief_generator import generate_briefs
from trend_analyzer import load_chart, analyze_trends
from geo_analyzer import load_countries, analyze_geo
from page_analyzer import load_pages, analyze_pages
from report_writer import write_report

import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

DEFAULTS = {
    "queries":   os.path.join(DATA_DIR, "search_console_sample.csv"),
    "chart":     os.path.join(DATA_DIR, "chart.csv"),
    "countries": os.path.join(DATA_DIR, "countries.csv"),
    "devices":   os.path.join(DATA_DIR, "devices.csv"),
    "pages":     os.path.join(DATA_DIR, "pages.csv"),
}


def _exists(path):
    return os.path.exists(path)


def main():
    parser = argparse.ArgumentParser(
        description="EFGH SEO Intelligence Engine"
    )
    parser.add_argument("--data", default=DEFAULTS["queries"],
                        help="Query-level Search Console CSV (for Pipeline A)")
    parser.add_argument("--chart", default=DEFAULTS["chart"],
                        help="Daily chart CSV from Search Console")
    parser.add_argument("--countries", default=DEFAULTS["countries"],
                        help="Countries CSV from Search Console")
    parser.add_argument("--devices", default=DEFAULTS["devices"],
                        help="Devices CSV from Search Console")
    parser.add_argument("--pages", default=DEFAULTS["pages"],
                        help="Pages CSV from Search Console")
    parser.add_argument("--skip-queries", action="store_true",
                        help="Skip Pipeline A (keyword analysis)")
    parser.add_argument("--skip-report", action="store_true",
                        help="Skip Pipeline B (site performance report)")
    args = parser.parse_args()

    print("=" * 60)
    print("  EFGH SEO Intelligence Engine")
    print("=" * 60)
    print()

    # ── Pipeline A: Keyword analysis ──────────────────────────────────────────
    if not args.skip_queries:
        print("── Pipeline A: Keyword Analysis ──")
        print()

        print("Step 1: Loading Search Console query data...")
        df = load_search_console_data(args.data)
        print()

        print("Step 2: Finding SEO opportunities...")
        opportunities = find_opportunities(df)
        print()

        if not opportunities.empty:
            print("Step 3: Clustering queries into topic groups...")
            clusters = cluster_topics(opportunities)
            print()

            print("Step 4: Generating content briefs...")
            generate_briefs(clusters)
            print()
        else:
            print("[WARN] No opportunities found — skipping clustering and briefs.")
            print()

    # ── Pipeline B: Site performance report ───────────────────────────────────
    if not args.skip_report:
        all_present = all(_exists(p) for p in [
            args.chart, args.countries, args.devices, args.pages
        ])
        if not all_present:
            missing = [k for k, v in {
                "chart": args.chart, "countries": args.countries,
                "devices": args.devices, "pages": args.pages,
            }.items() if not _exists(v)]
            print(f"[WARN] Pipeline B skipped — missing files: {missing}")
            print("  Export these from Search Console and place them in /data.")
            print()
        else:
            print("── Pipeline B: Site Performance Report ──")
            print()

            print("Step 5: Analysing daily trend data...")
            chart_df = load_chart(args.chart)
            trend = analyze_trends(chart_df)
            print(f"[OK] {trend['total_days']} days | {trend['total_clicks']:,} clicks | "
                  f"{trend['total_impressions']:,} impressions")
            print()

            print("Step 6: Analysing geographic data...")
            countries_df = load_countries(args.countries)
            geo = analyze_geo(countries_df)
            print(f"[OK] {geo['total_countries']} countries | "
                  f"{geo['countries_with_clicks']} with clicks")
            print()

            print("Step 7: Loading device data...")
            devices_df = pd.read_csv(args.devices)
            devices_df.columns = [c.strip().lower() for c in devices_df.columns]
            devices_df["ctr"] = (
                devices_df["ctr"].astype(str).str.replace("%", "").str.strip().astype(float)
            )
            print(f"[OK] {len(devices_df)} device types loaded")
            print()

            print("Step 8: Analysing page-level data...")
            pages_df = load_pages(args.pages)
            pages = analyze_pages(pages_df)
            print()

            print("Step 9: Writing site performance report...")
            write_report(trend, devices_df, geo, pages)
            print()

    # ── Summary ───────────────────────────────────────────────────────────────
    print("=" * 60)
    print("  Done. Output files:")
    if not args.skip_queries:
        print("  - outputs/keyword_opportunities.csv")
        print("  - outputs/topic_clusters.md")
        print("  - outputs/content_briefs.md")
    if not args.skip_report:
        print("  - outputs/page_opportunities.csv")
        print("  - outputs/site_performance_report.md")
    print("=" * 60)
    print()
    print("REMINDER: All outputs are for human review only.")
    print("Nothing has been published or changed on the website.")


if __name__ == "__main__":
    main()
