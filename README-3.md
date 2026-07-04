# Task 4 — Dashboard Design

**Data Analyst Internship — Elevate Labs**

An interactive Sales & Financial Performance dashboard built for business stakeholders, plus a PPT summary of the design and key insights.

## Objective

Design an interactive dashboard that helps stakeholders quickly answer:
- Where is revenue and profit coming from (region, category, segment)?
- How healthy is profitability (margin)?
- How is performance trending over time (monthly, YoY)?

## What's in this repo

| File | Description |
|---|---|
| `dashboard.html` | The interactive dashboard. Open directly in any browser — no server or install needed. |
| `Sales_Financial_Dataset.csv` | The dataset used (5,237 orders, Jan 2023–Dec 2024). |
| `generate_data.py` | Script that generated the dataset (synthetic, Kaggle-style Sales/Financial data — realistic seasonality, regional mix, and category margins). |
| `Task4_Dashboard_Summary.pptx` | PPT summary: objective, KPI rationale, dashboard walkthrough, and key insights. |
| `screenshot_*.png` | Screenshots of each dashboard tab. |

## Tooling note

The task hints suggest Power BI or Tableau. I don't have access to either in this environment, so I built the same dashboard experience — KPI cards, slicers/filters, time-series, navigation menu, consistent color theme — as a self-contained interactive HTML/JavaScript dashboard (Chart.js for charts). All the design principles (right KPI choice, interactivity, drill-down navigation) carry over directly to a Power BI/Tableau rebuild if needed; the `Sales_Financial_Dataset.csv` can be loaded straight into either tool.

## Dashboard features (mapped to the task's mini-guide)

- **Right KPIs** — Total Sales, Total Profit, Profit Margin %, Units Sold, each with a live YoY or order-count delta.
- **Slicers/filters** — Year, Region, Category, Segment dropdowns filter every chart, card and table simultaneously; a "Reset filters" button clears them.
- **Time-series analysis** — Monthly Sales & Profit trend line (Overview), regional trend comparison (Regional), YoY monthly comparison and margin trend (Trends).
- **Cards for totals/summary** — Four KPI cards pinned above every tab.
- **Consistent color theme** — A single "ledger" palette (ink navy, teal, brass, plum, rust) used consistently across every chart, table and card.
- **Navigation menu** — Four tabs (Overview, Regional, Product Mix, Trends), styled like ledger index tabs.

## Key insights surfaced by the dashboard

- **East region leads** sales at $791K, narrowly ahead of North ($776K) — a tight four-way race.
- **Electronics dominates the mix** at 58% of total sales ($1.72M of $2.95M).
- **FY2024 grew 24.1%** over FY2023 ($1.31M → $1.63M), with Nov–Dec seasonal peaks both years.
- **Margin stayed stable near 21%** month over month — FY24 growth didn't come at the cost of profitability.

## How to view

Open `dashboard.html` in any modern browser (Chrome, Edge, Firefox). It loads Chart.js and fonts from a CDN, so an internet connection is needed the first time it renders.

## Interview questions — quick answers

1. **What are the key elements of a dashboard?** KPI/summary cards, charts (trend, comparison, composition), filters/slicers for interactivity, a consistent visual theme, and navigation if the dashboard spans multiple views.
2. **What is a KPI?** A Key Performance Indicator — a measurable value (e.g. Total Sales, Profit Margin) that shows how effectively a business is achieving a core objective.
3. **What are slicers in Power BI?** Visual filter controls that let users narrow a report to a specific value or range (e.g. a region or date) without editing the underlying query; every visual on the page updates accordingly.
4. **Difference between Power BI and Tableau?** Power BI is tightly integrated with the Microsoft ecosystem (Excel, Azure), has a gentler learning curve, and a free/cheaper licensing tier; Tableau is often considered stronger for complex, highly custom visual analytics and handles very large datasets a bit more gracefully, but has a steeper learning curve and higher cost.
5. **How do you make a dashboard interactive?** Add slicers/filters, drill-through or drill-down actions, tooltips, cross-highlighting between visuals (clicking one chart filters the others), and navigation buttons/tabs.
6. **How do you deal with large datasets in dashboards?** Aggregate data before visualizing (pre-summarize at the grain you need), use incremental refresh, filter early, index/partition the source, and avoid unnecessary row-level visuals; in this project, filtering happens over pre-loaded, already-clean data rather than a live database query.
7. **What chart types do you use for trend analysis?** Line charts (the default for time-series), area charts to emphasize magnitude, and bar charts for period-over-period comparisons like year-over-year.
