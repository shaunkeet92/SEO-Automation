# EFGH SEO Intelligence Engine

A simple Python tool that reads Google Search Console data and generates:

- A **keyword opportunities report** (CSV)
- A **topic clusters summary** (Markdown)
- **Content briefs** ready for writer review (Markdown)

> This system generates reports for human review only. Nothing is published automatically.

---

## Project Structure

```
seo-intelligence-engine/
  data/
    search_console_sample.csv   ← Place your Search Console export here
  outputs/
    keyword_opportunities.csv   ← Generated: opportunities with tags
    topic_clusters.md           ← Generated: queries grouped by topic
    content_briefs.md           ← Generated: full briefs for each topic
  src/
    main.py                     ← Run this to start the engine
    load_data.py                ← Loads and validates the CSV
    opportunity_finder.py       ← Applies SEO opportunity rules
    topic_clusterer.py          ← Groups queries into topic clusters
    brief_generator.py          ← Writes content briefs per cluster
    compliance_checker.py       ← Flags risky phrases in briefs
  README.md
  requirements.txt
```

---

## How to Install

You need Python 3.8 or later. Then install the one dependency:

```bash
pip install -r requirements.txt
```

---

## How to Use Your Own Search Console Data

1. Go to **Google Search Console → Performance → Search results**
2. Set your date range (last 3–6 months recommended)
3. Click **Export → Download CSV**
4. Rename the file or keep its original name
5. Place it in the `/data` folder
6. Run the engine with the `--data` flag (see below)

The CSV must have these columns (Search Console exports them by default):

| Column | Description |
|--------|-------------|
| `query` | The search query |
| `page` | The landing page URL |
| `clicks` | Number of clicks |
| `impressions` | Number of impressions |
| `ctr` | Click-through rate (as a percentage) |
| `position` | Average ranking position |

---

## How to Run

Using the included sample data:

```bash
python src/main.py
```

Using your own Search Console export:

```bash
python src/main.py --data data/your_export.csv
```

---

## How to Read the Outputs

### keyword_opportunities.csv

A table of every query that matches one of three opportunity rules:

| Opportunity Type | What it means |
|-----------------|---------------|
| **High Opportunity** | Position 5–20 with impressions above 300. Strong candidate for a content push to move into top 5. |
| **CTR Improvement** | Position 1–10 but CTR below 2%. The page ranks but users aren't clicking — try a better title tag or meta description. |
| **Content Mismatch** | Impressions above 500 but fewer than 10 clicks. High visibility but the content doesn't match what users are searching for. |

### topic_clusters.md

Queries grouped into topic areas relevant to EFGH:
- Embedded Insurance
- Remittance Infrastructure
- Finternet
- API Infrastructure
- Compliance Workflows
- Cross-Border Payments
- Embedded Finance
- Singapore Fintech Ecosystem

Each cluster shows total impressions and clicks so you can prioritise by volume.

### content_briefs.md

A full structured brief for each topic cluster, including:
- Recommended blog title
- Target audience
- Search intent
- Suggested H1 and H2s
- FAQ ideas
- Internal link suggestions
- Meta title and meta description
- Compliance notes

---

## Compliance Notes

EFGH publishes for regulated financial institutions and government decision-makers.
Content must never imply guaranteed financial outcomes.

**Avoid:**
- guaranteed revenue / guaranteed ROI / guaranteed returns
- increase your revenue / will increase revenue
- risk-free / no risk
- passive income / high yield
- financial guarantee / profit guarantee

**Use instead:**
- enables / supports / helps platforms explore
- provides infrastructure for / can support / may help
- designed to support

The compliance checker in `src/compliance_checker.py` will flag risky phrases automatically in the content briefs output.

---

## What This System Does Not Do

- It does **not** connect to the Google Search Console API directly
- It does **not** publish or schedule any content
- It does **not** generate full article drafts
- It does **not** make editorial decisions — that is for your team

---

## Planned Future Improvements

- Direct Google Search Console API connection (replacing CSV import)
- Competitor gap analysis
- SERP feature detection (featured snippets, PAA boxes)
- Historical trend tracking across multiple exports
