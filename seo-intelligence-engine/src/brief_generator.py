# brief_generator.py
# Generates a structured content brief for each topic cluster.
# Briefs are for human review only — nothing is published automatically.

import os
from datetime import date
from compliance_checker import format_compliance_block


OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__), "..", "outputs", "content_briefs.md"
)

# Each entry defines the brief template for a cluster.
# Fields are designed to give a writer everything they need to start drafting.
BRIEF_TEMPLATES = {
    "Embedded Insurance": {
        "title": "What Is Embedded Insurance and How Can Platforms Explore It?",
        "audience": "Product managers, platform leads, and B2B technology decision-makers at fintechs, banks, and enterprise platforms in Southeast Asia.",
        "search_intent": "Informational — readers want to understand what embedded insurance is, how it works, and how platforms can access it through APIs or middleware.",
        "h1": "Embedded Insurance: What It Is and How Platforms Can Explore It",
        "h2s": [
            "What Is Embedded Insurance?",
            "How Embedded Insurance Differs from Traditional Distribution",
            "Key Components: APIs, Middleware, and Carrier Connectivity",
            "How ConnectSure Provides Infrastructure for Embedded Insurance",
            "Use Cases: Lending Platforms, Wallets, and E-Commerce",
            "Compliance and Regulatory Considerations in Singapore",
            "How to Evaluate an Embedded Insurance Partner",
        ],
        "faqs": [
            "What is the difference between embedded insurance and bancassurance?",
            "Can a non-insurance platform distribute insurance products?",
            "What regulations govern embedded insurance in Singapore?",
            "How does insurance middleware work?",
            "What is ConnectSure and what infrastructure does it provide?",
        ],
        "internal_links": [
            "ConnectSure product overview",
            "Insurance middleware explainer",
            "B2B2C financial ecosystem overview",
            "Compliance workflow documentation",
        ],
        "meta_title": "Embedded Insurance Singapore | API & Middleware Infrastructure | EFGH",
        "meta_description": "Explore how embedded insurance works in Singapore and how platforms can access insurance distribution through APIs and middleware infrastructure designed for B2B ecosystems.",
        "compliance_sample": "EFGH provides infrastructure that enables platforms to explore embedded insurance distribution. This supports product teams in expanding their service offering.",
    },
    "Remittance Infrastructure": {
        "title": "Remittance Infrastructure for B2B Platforms in Singapore",
        "audience": "Treasury teams, fintech product leads, and enterprise platform architects exploring cross-border money movement infrastructure in Southeast Asia.",
        "search_intent": "Commercial investigation — readers are evaluating remittance infrastructure options and want to understand how B2B remittance APIs work.",
        "h1": "Remittance Infrastructure for B2B Platforms: A Practical Overview",
        "h2s": [
            "What Is Remittance Infrastructure?",
            "B2B vs Consumer Remittance: Key Differences",
            "How Remittance APIs Work for Platform Integration",
            "Compliance Requirements for Remittance in Singapore",
            "Cost Structures in Cross-Border Money Movement",
            "EFGH's Approach to Remittance Infrastructure",
            "Evaluating a Remittance Infrastructure Partner",
        ],
        "faqs": [
            "What is remittance infrastructure and who needs it?",
            "How do platforms integrate remittance via API?",
            "What MAS regulations apply to remittance services in Singapore?",
            "What is the difference between payment rails and remittance infrastructure?",
            "How can platforms explore low-cost remittance options?",
        ],
        "internal_links": [
            "Cross-border payments infrastructure overview",
            "Compliance workflow documentation",
            "Financial API integration guide",
            "B2B2C financial ecosystem overview",
        ],
        "meta_title": "Remittance Infrastructure Singapore | B2B API Platform | EFGH",
        "meta_description": "Learn how remittance infrastructure works for B2B platforms in Singapore, including API integration, compliance considerations, and cross-border payment support.",
        "compliance_sample": "EFGH's remittance infrastructure is designed to support platforms in exploring cross-border money movement capabilities. It may help reduce friction in B2B settlement workflows.",
    },
    "Finternet": {
        "title": "Finternet Explained: A Guide for Financial Institutions and Platform Teams",
        "audience": "Senior decision-makers at regulated financial institutions, government bodies, and enterprise technology teams seeking to understand the Finternet concept.",
        "search_intent": "Informational — readers want a clear explanation of what Finternet is, its origins, and its relevance to financial infrastructure strategy.",
        "h1": "What Is Finternet? A Plain-Language Guide for Financial Decision-Makers",
        "h2s": [
            "What Is the Finternet?",
            "The Origins of the Finternet Concept",
            "How Finternet Relates to Digital Financial Infrastructure",
            "Finternet vs Open Banking vs Open Finance",
            "Implications for Regulated Financial Institutions",
            "How EFGH's Infrastructure Supports Finternet-Aligned Approaches",
            "What Decision-Makers Should Know About Finternet",
        ],
        "faqs": [
            "What is the Finternet and who coined the term?",
            "How does Finternet differ from open banking?",
            "Is Finternet relevant to Singapore's financial ecosystem?",
            "What infrastructure does the Finternet require?",
            "How can financial institutions prepare for Finternet-aligned models?",
        ],
        "internal_links": [
            "Digital financial infrastructure overview",
            "Open finance and API infrastructure",
            "Singapore fintech ecosystem context",
            "Compliance and regulatory considerations",
        ],
        "meta_title": "What Is Finternet? Guide for Financial Institutions | EFGH Singapore",
        "meta_description": "A plain-language guide to the Finternet concept for financial institutions and platform teams, exploring digital financial infrastructure and its implications.",
        "compliance_sample": "EFGH provides digital financial infrastructure designed to support platforms exploring Finternet-aligned approaches. It is intended to help institutions evaluate interoperability options.",
    },
    "API Infrastructure": {
        "title": "Financial API Infrastructure: What B2B Platforms Need to Know",
        "audience": "CTO-level and engineering leads at fintechs, banks, and enterprise platforms in Singapore and Southeast Asia evaluating financial API integration.",
        "search_intent": "Commercial investigation — readers are assessing financial API providers and want to understand integration approaches, capabilities, and compliance requirements.",
        "h1": "Financial API Infrastructure: A B2B Guide for Platform Teams",
        "h2s": [
            "What Is Financial API Infrastructure?",
            "Key Components of a Financial API Layer",
            "How Open Banking APIs Differ from Proprietary Financial APIs",
            "Integration Considerations for Enterprise Platforms",
            "Security and Compliance in Financial API Design",
            "EFGH's Financial API Infrastructure Overview",
            "Evaluating a Financial API Partner in Singapore",
        ],
        "faqs": [
            "What is financial API infrastructure and who uses it?",
            "How do open banking APIs work in Singapore?",
            "What compliance requirements apply to financial API providers?",
            "How long does financial API integration typically take?",
            "What is the difference between a financial API and a payment gateway?",
        ],
        "internal_links": [
            "Embedded finance API overview",
            "Embedded insurance API guide",
            "Compliance workflow documentation",
            "B2B financial ecosystem context",
        ],
        "meta_title": "Financial API Infrastructure Singapore | B2B Platform Guide | EFGH",
        "meta_description": "Understand financial API infrastructure for B2B platforms in Singapore, including integration approaches, compliance considerations, and open banking API context.",
        "compliance_sample": "EFGH provides financial API infrastructure designed to support platform integration. It enables teams to explore connectivity across financial services in a structured way.",
    },
    "Compliance Workflows": {
        "title": "Compliance Workflow Automation for Regulated Financial Platforms",
        "audience": "Compliance officers, risk managers, and operations leads at regulated financial institutions, fintechs, and enterprise platforms in Singapore.",
        "search_intent": "Informational and commercial — readers want to understand how compliance workflows can be structured and whether automation can support regulatory requirements.",
        "h1": "Compliance Workflow Automation: What Regulated Platforms Need to Know",
        "h2s": [
            "What Are Compliance Workflows in Financial Services?",
            "Key Regulatory Requirements: KYC, AML, and MAS Guidelines",
            "How Automation Can Support Compliance Processes",
            "Designing a Compliance Workflow for a Fintech Platform",
            "Common Compliance Gaps in B2B Financial Platforms",
            "How EFGH's Infrastructure Supports Compliance Workflows",
            "Choosing a Compliance-Ready Financial Infrastructure Partner",
        ],
        "faqs": [
            "What is a compliance workflow in the context of financial services?",
            "How does KYC automation work for fintech platforms?",
            "What does MAS require for AML compliance in Singapore?",
            "Can compliance workflows be integrated via API?",
            "What is compliance-as-a-service and how does it work?",
        ],
        "internal_links": [
            "Financial API infrastructure overview",
            "Remittance compliance context",
            "Cross-border payment compliance guide",
            "Embedded insurance regulatory notes",
        ],
        "meta_title": "Compliance Workflow Automation Singapore | Regulated Fintech | EFGH",
        "meta_description": "Learn how compliance workflow automation supports regulated financial platforms in Singapore, covering KYC, AML, and MAS requirements for fintech and B2B ecosystems.",
        "compliance_sample": "EFGH's infrastructure is designed to support compliance workflows for regulated platforms. It may help teams structure KYC and AML processes in alignment with MAS guidelines.",
    },
    "Cross-Border Payments": {
        "title": "Cross-Border Payment Infrastructure for B2B Platforms in Singapore",
        "audience": "Treasury managers, product leaders, and enterprise architects at financial institutions and platforms exploring cross-border payment infrastructure in Southeast Asia.",
        "search_intent": "Commercial investigation — readers are evaluating cross-border payment infrastructure and want to understand how API-based solutions work for B2B use cases.",
        "h1": "Cross-Border Payment Infrastructure: A B2B Platform Guide",
        "h2s": [
            "What Is Cross-Border Payment Infrastructure?",
            "How Cross-Border Payments Work for B2B Platforms",
            "Payment Rails vs API-Based Cross-Border Solutions",
            "Compliance and Regulatory Considerations",
            "Instant Cross-Border Payment Approaches",
            "EFGH's Infrastructure for Cross-Border Payments",
            "Evaluating a Cross-Border Payment Infrastructure Partner",
        ],
        "faqs": [
            "What is cross-border payment infrastructure and who needs it?",
            "How do B2B cross-border payments differ from consumer transfers?",
            "What regulations apply to cross-border payments in Singapore?",
            "What are payment rails and how do they relate to cross-border payments?",
            "How can platforms explore instant cross-border payment capabilities?",
        ],
        "internal_links": [
            "Remittance infrastructure overview",
            "Financial API infrastructure guide",
            "Compliance workflow documentation",
            "B2B2C financial ecosystem context",
        ],
        "meta_title": "Cross-Border Payment Infrastructure Singapore | B2B API Guide | EFGH",
        "meta_description": "Explore cross-border payment infrastructure for B2B platforms in Singapore, including API integration approaches, compliance requirements, and payment rail context.",
        "compliance_sample": "EFGH provides infrastructure designed to support cross-border payment workflows for B2B platforms. It is intended to help platforms explore compliant, scalable payment connectivity.",
    },
    "Embedded Finance": {
        "title": "Embedded Finance for Enterprise Platforms: Infrastructure and Use Cases",
        "audience": "Product leaders, enterprise architects, and B2B technology decision-makers at platforms exploring embedded finance capabilities in Singapore and Southeast Asia.",
        "search_intent": "Informational — readers want to understand what embedded finance is, how it works, and how enterprise platforms can explore it through API-based infrastructure.",
        "h1": "Embedded Finance for Enterprise Platforms: A Practical Guide",
        "h2s": [
            "What Is Embedded Finance?",
            "How Embedded Finance Differs from Traditional Financial Services",
            "Key Use Cases: Payments, Lending, Insurance, and More",
            "The Role of APIs in Embedded Finance",
            "B2B2C Models and How They Work",
            "EFGH's Infrastructure for Embedded Finance",
            "What to Look for in an Embedded Finance Partner",
        ],
        "faqs": [
            "What is embedded finance and how does it work?",
            "What is the difference between embedded finance and open banking?",
            "How do B2B2C embedded finance models work?",
            "What APIs are needed to build an embedded finance product?",
            "What compliance considerations apply to embedded finance platforms?",
        ],
        "internal_links": [
            "Embedded insurance overview",
            "Financial API infrastructure guide",
            "Cross-border payment infrastructure",
            "Compliance workflow documentation",
        ],
        "meta_title": "Embedded Finance Singapore | Enterprise Platform Infrastructure | EFGH",
        "meta_description": "Understand embedded finance infrastructure for enterprise platforms in Singapore, including API integration, B2B2C use cases, and compliance considerations.",
        "compliance_sample": "EFGH provides embedded finance infrastructure designed to help platforms explore financial product integration. It supports B2B2C ecosystem development in a structured, compliant way.",
    },
    "Singapore Fintech Ecosystem": {
        "title": "Singapore's Fintech Ecosystem: What Regulated Institutions Need to Know",
        "audience": "Senior decision-makers, compliance leads, and government stakeholders at regulated financial institutions and enterprises operating in Singapore's financial sector.",
        "search_intent": "Informational — readers want a clear overview of Singapore's fintech landscape, regulatory environment, and infrastructure considerations for regulated institutions.",
        "h1": "Singapore's Fintech Ecosystem: A Guide for Regulated Institutions",
        "h2s": [
            "Overview of Singapore's Fintech Ecosystem",
            "MAS's Role in Shaping Singapore Fintech",
            "Key Regulatory Frameworks for Fintech Platforms",
            "How Regulated Financial Institutions Engage with Fintech",
            "Government Initiatives Supporting Fintech Innovation",
            "Infrastructure Considerations for Fintech at Scale",
            "EFGH's Position in Singapore's Financial Infrastructure",
        ],
        "faqs": [
            "What makes Singapore a leading fintech hub in Southeast Asia?",
            "What MAS regulations apply to fintech platforms in Singapore?",
            "How do regulated financial institutions work with fintech providers?",
            "What government programmes support fintech in Singapore?",
            "What infrastructure do fintech platforms in Singapore typically use?",
        ],
        "internal_links": [
            "Compliance workflow documentation",
            "Digital financial infrastructure overview",
            "Embedded finance platform context",
            "API infrastructure guide",
        ],
        "meta_title": "Singapore Fintech Ecosystem | Regulated Infrastructure Guide | EFGH",
        "meta_description": "An overview of Singapore's fintech ecosystem for regulated financial institutions, covering MAS regulations, government initiatives, and infrastructure considerations.",
        "compliance_sample": "EFGH operates within Singapore's regulated financial infrastructure landscape. Our systems are designed to support compliance with MAS guidelines and relevant regulatory frameworks.",
    },
}


def generate_briefs(clusters: dict) -> None:
    """
    For each cluster with matching queries, write a full content brief to Markdown.
    Clusters without a predefined template get a generic brief.
    """
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    today = date.today().strftime("%Y-%m-%d")

    lines = [
        "# EFGH Singapore — Content Briefs",
        f"_Generated: {today}_",
        "",
        "> These briefs are for **human review only**. Nothing is published automatically.",
        "> A writer or editor should review each brief, verify compliance notes,",
        "> and approve the content direction before any drafting begins.",
        "",
    ]

    brief_count = 0

    for cluster_name, rows in clusters.items():
        if not rows:
            continue

        template = BRIEF_TEMPLATES.get(cluster_name)
        top_queries = sorted(rows, key=lambda x: x["impressions"], reverse=True)[:5]

        lines.append("---")
        lines.append(f"## Content Brief: {cluster_name}")
        lines.append("")

        if template:
            lines.append(f"### Recommended Blog Title")
            lines.append(f"> {template['title']}")
            lines.append("")

            lines.append(f"### Target Audience")
            lines.append(template["audience"])
            lines.append("")

            lines.append(f"### Search Intent")
            lines.append(template["search_intent"])
            lines.append("")

            lines.append(f"### Suggested H1")
            lines.append(f"> {template['h1']}")
            lines.append("")

            lines.append(f"### Suggested H2s")
            for h2 in template["h2s"]:
                lines.append(f"- {h2}")
            lines.append("")

            lines.append(f"### FAQ Ideas")
            for faq in template["faqs"]:
                lines.append(f"- {faq}")
            lines.append("")

            lines.append(f"### Internal Link Suggestions")
            for link in template["internal_links"]:
                lines.append(f"- {link}")
            lines.append("")

            lines.append(f"### Meta Title")
            lines.append(f"`{template['meta_title']}`")
            lines.append("")

            lines.append(f"### Meta Description")
            lines.append(f"`{template['meta_description']}`")
            lines.append("")

            lines.append(f"### Compliance Check")
            compliance_result = format_compliance_block(template["compliance_sample"])
            lines.append(compliance_result)
            lines.append("")

        else:
            # Generic brief for clusters without a template
            lines.append(f"_No predefined template for this cluster. Brief auto-generated from data._")
            lines.append("")
            lines.append(f"### Recommended Blog Title")
            lines.append(f"> Deep Dive: {cluster_name} for Digital Financial Platforms")
            lines.append("")
            lines.append(f"### Target Audience")
            lines.append("B2B technology and product decision-makers in Singapore and Southeast Asia.")
            lines.append("")
            lines.append(f"### Search Intent")
            lines.append("Informational — readers want to understand this topic in a financial platform context.")
            lines.append("")

        lines.append(f"### Top Queries in This Cluster")
        lines.append("| Query | Impressions | Position | Opportunity |")
        lines.append("|-------|-------------|----------|-------------|")
        for r in top_queries:
            lines.append(
                f"| {r['query']} | {r['impressions']:,} | {r['position']} | {r['opportunity_type']} |"
            )
        lines.append("")

        brief_count += 1

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[OK] Generated {brief_count} content brief(s) → {OUTPUT_FILE}")
