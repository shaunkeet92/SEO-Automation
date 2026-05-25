# topic_clusterer.py
# Groups opportunity queries into topic clusters based on keyword themes
# relevant to EFGH's content strategy. Writes /outputs/topic_clusters.md.

import os
from collections import defaultdict
from datetime import date


OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__), "..", "outputs", "topic_clusters.md"
)

# Each cluster maps to a list of keywords that signal membership.
# Order matters: first match wins if a query fits multiple clusters.
CLUSTER_RULES = [
    (
        "Embedded Insurance",
        [
            "embedded insurance",
            "connectsure",
            "insurance middleware",
            "insurtech",
            "insurance api",
            "insurance distribution",
            "insurance technology",
        ],
    ),
    (
        "Remittance Infrastructure",
        [
            "remittance",
            "low cost remittance",
            "remittance fintech",
            "remittance compliance",
            "remittance platform",
        ],
    ),
    (
        "Finternet",
        [
            "finternet",
            "open finance",
            "digital financial infrastructure",
            "fintech infrastructure",
        ],
    ),
    (
        "API Infrastructure",
        [
            "financial api",
            "api integration",
            "open banking api",
            "api for financial",
            "infrastructure api",
            "b2b financial api",
            "payment middleware",
        ],
    ),
    (
        "Compliance Workflows",
        [
            "compliance",
            "kyc",
            "aml",
            "regulatory",
            "mas fintech",
        ],
    ),
    (
        "Cross-Border Payments",
        [
            "cross-border payment",
            "cross-border finance",
            "payment rails",
            "instant cross-border",
            "b2b cross-border",
            "payment infrastructure",
        ],
    ),
    (
        "Embedded Finance",
        [
            "embedded finance",
            "embedded payment",
            "b2b2c",
            "financial ecosystem",
        ],
    ),
    (
        "Singapore Fintech Ecosystem",
        [
            "singapore fintech",
            "fintech singapore",
            "government fintech",
            "regulated financial",
        ],
    ),
]


def cluster_topics(opportunities_df) -> dict:
    """
    Assign each opportunity query to the best-matching topic cluster.
    Queries that don't match any cluster go into 'Uncategorised'.
    Returns a dict of {cluster_name: [list of query dicts]}.
    """
    clusters = defaultdict(list)

    for _, row in opportunities_df.iterrows():
        query = row["query"].lower()
        assigned = False

        for cluster_name, keywords in CLUSTER_RULES:
            if any(kw in query for kw in keywords):
                clusters[cluster_name].append(row.to_dict())
                assigned = True
                break

        if not assigned:
            clusters["Uncategorised"].append(row.to_dict())

    _write_markdown(clusters)
    return dict(clusters)


def _write_markdown(clusters: dict) -> None:
    """Write the cluster summary to a readable Markdown file."""
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    today = date.today().strftime("%Y-%m-%d")

    lines = [
        "# EFGH Singapore — Topic Clusters",
        f"_Generated: {today}_",
        "",
        "Each cluster groups related search queries to guide content planning.",
        "Use these clusters to decide which topic area needs the most attention.",
        "",
    ]

    total_queries = sum(len(v) for v in clusters.values())
    lines.append(f"**Total queries clustered:** {total_queries}")
    lines.append("")

    for cluster_name, rows in clusters.items():
        if not rows:
            continue

        total_impressions = sum(r["impressions"] for r in rows)
        total_clicks = sum(r["clicks"] for r in rows)

        lines.append(f"---")
        lines.append(f"## {cluster_name}")
        lines.append(
            f"- **Queries in cluster:** {len(rows)}"
        )
        lines.append(f"- **Total impressions:** {total_impressions:,}")
        lines.append(f"- **Total clicks:** {total_clicks:,}")
        lines.append("")
        lines.append("| Query | Impressions | Clicks | CTR % | Position | Opportunity |")
        lines.append("|-------|-------------|--------|-------|----------|-------------|")

        # Sort by impressions descending within each cluster
        for r in sorted(rows, key=lambda x: x["impressions"], reverse=True):
            lines.append(
                f"| {r['query']} | {r['impressions']:,} | {r['clicks']} "
                f"| {r['ctr_%']} | {r['position']} | {r['opportunity_type']} |"
            )
        lines.append("")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[OK] Topic clusters written → {OUTPUT_FILE}")
