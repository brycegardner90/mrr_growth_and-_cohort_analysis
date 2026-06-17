# SaaS MRR Growth & Cohort Analysis

**Tools:** Python (pandas) · SQLite · SQL · Tableau  
**Dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/bryce.gardner/viz/MRRGrowthandCohortAnalysis/MRRGrowthandCohortAnalysis)

> This is Project 3 of 3 in a SaaS Analytics series exploring churn, sales pipeline performance, and MRR growth cohort analysis.

---

## Data

Raw data not included in this repo due to file size.  
Source: [UCI/Kaggle — Online Retail Dataset](https://www.kaggle.com/datasets/vijayuv/onlineretail)

> Note: This dataset is transaction-level retail data, not native subscription billing data. The same cohort and recurring-revenue methodology used by SaaS companies to track MRR was applied here to demonstrate the technique on real, individually-attributable transaction data.

---

![MRR Growth and Cohort Analysis Dashboard](screenshots/mrr_growth_and_cohort_analysis.png)

---

## Overview

Total revenue going up doesn't tell you whether a business is healthy — it can hide a shrinking, less loyal customer base behind a few large early accounts. This project builds a full cohort analysis on 397,000+ cleaned transactions spanning December 2010 through December 2011, tracking how customer value and retention actually evolve over time, not just in aggregate.

**The headline finding:** The earliest customer cohort generates nearly **11 times** more lifetime revenue per customer than the most recent cohort — and retains customers at meaningfully higher rates throughout their entire lifecycle.

---

## The Data

- **Source:** [Kaggle — Online Retail Dataset](https://www.kaggle.com/datasets/vijayuv/onlineretail)
- **Size:** 397,884 cleaned transaction rows (from 541,909 raw rows)
- **Cleaning removed:** missing Customer IDs, cancelled orders, negative quantities, and zero/negative-price rows
- **Date range:** December 1, 2010 – December 9, 2011 (final month is partial)

---

## Process

| Step | File | Description |
|------|------|-------------|
| 1 | `01_explore.py` | Initial data load, shape, nulls, cancellation and return checks |
| 2 | `02_clean.py` | Remove missing IDs, cancellations, invalid prices; build Revenue field |
| 3 | `03_analyze.py` | Build cohort assignment, period numbers, retention and revenue tables |
| 4 | `04_load_sqlite.py` | Load cohort-tagged data into SQLite database |
| 5 | `05_queries.py` | SQL business questions — monthly trends, cohort lifetime value, top customers |
| 6 | `06_tableau_export.py` | Export heatmap, monthly trend, and cohort summary tables for dashboard |

---

## Key Findings

### 1. Early Cohorts Generate Dramatically More Lifetime Value
| Cohort | Cohort Size | Revenue per Customer |
|--------|-------------|------------------------|
| Dec 2010 | 885 | $5,098 |
| Jan 2011 | 417 | $2,700 |
| May 2011 | 284 | $1,604 |
| Nov 2011 | 323 | $470 |

The December 2010 cohort generates nearly **11x** more lifetime revenue per customer than the November 2011 cohort. This isn't a small variance — it's a fundamental difference in customer value tied to when someone was acquired.

### 2. The December 2010 Cohort Retains Better at Every Stage
While every other cohort decays to roughly 10-25% retention by mid-life and stays there, the December 2010 cohort never drops below 26.6% and actually climbs back to **50.3%** by month 11 — the only cohort in the dataset to show this kind of re-engagement pattern.

### 3. Newer Cohorts Disengage Much Faster
Comparing transaction volume (not just unique customers) from Period 0 to Period 1: the December 2010 cohort drops from 26,157 to 10,188 transactions (a 61% decline), while the November 2011 cohort drops from 11,199 to just 1,130 (a 90% decline). Newer customers are walking away far faster than the original base did.

### 4. Revenue Is Concentrated in a Small Number of Early, High-Value Customers
8 of the top 10 customers by lifetime revenue belong to the December 2010 or January 2011 cohorts. The single highest-value customer generated $280,206 across 73 orders. Overall revenue growth is disproportionately driven by these early whales rather than reflecting broad-based improvement across the customer base.

### 5. Total Revenue Still Shows Real Growth — With a Caveat
Monthly revenue climbs from $572,714 in December 2010 to a peak of $1,161,817 in November 2011, with a strong acceleration in the final quarter. The drop to $518,193 in December 2011 is not a decline — that month's data only runs through December 9th.

---

## Business Recommendations

1. **Study what made the December 2010 cohort different.** Whatever drove their early loyalty and re-engagement at month 11 is worth replicating in onboarding or retention campaigns for new cohorts.
2. **Intervene immediately after the first purchase.** The steepest drop-off happens between Period 0 and Period 1 for every cohort, and it's getting worse over time — this is the highest-leverage moment for a retention campaign.
3. **Don't mistake total revenue growth for broad-based health.** A small number of early, high-value customers are carrying a disproportionate share of total revenue. Diversifying the high-value customer base should be a priority alongside acquisition.
4. **Treat cohort revenue per customer as a leading indicator**, not just total revenue. It reveals declining customer value years before it would show up in a simple top-line trend.

---

## Dashboard

Built in Tableau Public with 3 views:
- Total Monthly Revenue Trend (Dec 2010 – Dec 2011)
- Customer Retention Heatmap by Cohort
- Revenue per Customer by Cohort

[**View the full interactive dashboard →**](https://public.tableau.com/app/profile/bryce.gardner/viz/MRRGrowthandCohortAnalysis/MRRGrowthandCohortAnalysis)

---

## SaaS Analytics Series

| Project | Description | Tools | Dashboard | Code |
|---------|-------------|-------|-----------|------|
| **01 — SaaS Churn Analysis** | Identifying who churns, why, and the revenue impact | Python · SQL · Tableau | [View](https://public.tableau.com/app/profile/bryce.gardner/viz/SaaS_Churn/SaaSChurnAnalysis) | [GitHub](https://github.com/brycegardner90/saas-churn-analysis) |
| **02 — SaaS Sales Pipeline Analysis** | Win/loss patterns across channels, deal sizes, and technology lines | Python · SQL · Tableau | [View](https://public.tableau.com/app/profile/bryce.gardner/viz/SaaS_Sales_Funnel_Analysis/SaaSSalesFunnelAnalysis) | [GitHub](https://github.com/brycegardner90/saas_sales_pipeline_analysis) |
| **03 — MRR Growth & Cohort Analysis** *(this project)*| Customer lifetime value and retention patterns by acquisition cohort | Python · SQL · Tableau | [View](https://public.tableau.com/app/profile/bryce.gardner/viz/MRRGrowthandCohortAnalysis/MRRGrowthandCohortAnalysis) | [GitHub](https://github.com/brycegardner90/mrr_growth_and-_cohort_analysis) |
