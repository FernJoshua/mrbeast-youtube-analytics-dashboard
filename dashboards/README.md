#  Business Intelligence Dashboard Guide

The Business Intelligence layer represents the final stage of the analytics pipeline, transforming engineered YouTube data into interactive dashboards that support strategic decision-making and analytical exploration.

Built upon a shared PostgreSQL analytical data model, the project includes two complementary Business Intelligence implementations:

- **Microsoft Power BI** — Designed as an Executive Decision Support System, focusing on KPI monitoring, business storytelling, and strategic recommendations.
- **Tableau** — Designed as an Interactive Analytics Workspace, emphasizing exploratory analysis, comparative visualizations, and user-driven discovery.

Although both platforms consume the same engineered dataset, each dashboard solution showcases the unique strengths of its respective Business Intelligence ecosystem.



#  Dashboard Highlights

Across both Business Intelligence platforms, the project includes:

- 14 Interactive Dashboards (7 Power BI + 7 Tableau)
- Executive KPI Reporting
- Custom Virality Score Analysis
- VADER Sentiment Analysis
- Strategic Content Classification
- Audience Behaviour Analytics
- Interactive Filtering & Cross-Highlighting
- Power BI Mobile Layout
- Microsoft Power BI Service Deployment
- End-to-End Data Pipeline Integration



#  Dashboard Pipeline

The dashboards are powered by a complete end-to-end analytics pipeline developed specifically for this project.


Google YouTube Data API v3
            │
            ▼
      Python ETL Pipeline
            │
            ▼
 PostgreSQL Relational Database
            │
            ▼
 Feature Engineering
(Virality & Engagement Metrics)
            │
            ▼
VADER Sentiment Analysis
            │
            ▼
 PostgreSQL Analytics Views
            │
            ▼
Clean Excel Dashboard Dataset
            │
     ┌──────┴──────┐
     ▼             ▼
Microsoft      Tableau
 Power BI        Story


Both dashboard platforms consume the same cleaned and feature-engineered analytical dataset, ensuring analytical consistency across the entire project.



#  Analytics Views

The PostgreSQL database exposes three analytical views specifically designed for dashboard development and reporting.

### `analytics_video_performance`

The primary analytical view powering both Power BI and Tableau dashboards.

It combines:

- Video metadata
- Engagement metrics
- Virality metrics
- Audience sentiment metrics
- Feature-engineered performance indicators



### `analytics_comment_sentiment`

A comment-level analytical view containing individual YouTube comments together with their sentiment analysis results.

This view supports:

- Comment drill-through
- Audience behaviour exploration
- Detailed sentiment analysis
- Comment-level investigation



### `analytics_channel_summary`

A channel-level summary providing aggregated performance statistics including:

- Subscribers
- Total Views
- Total Videos
- Overall Engagement
- Average Virality
- Overall Audience Sentiment

This view serves as the executive summary layer of the analytical database.



# 📁 Dashboard Dataset

For dashboard development, the analytical PostgreSQL views are exported into a cleaned Excel dataset.

Primary Dataset: data/tableau_video_performance_clean.xlsx
Worksheet: all_dashboard_data

The dataset contains engineered performance metrics, audience sentiment statistics, engagement indicators, and business-ready analytical features used throughout both dashboard implementations.



#  Core Business Metrics

The dashboards are built around two complementary analytical dimensions.

## Audience Sentiment Metrics

These metrics evaluate how audiences emotionally responded to uploaded content.

- **avg_sentiment_score** — Overall audience sentiment ranging from **-1 (Negative)** to **+1 (Positive)**.
- **positive_ratio** — Percentage of comments classified as Positive.
- **neutral_ratio** — Percentage of comments classified as Neutral.
- **negative_ratio** — Percentage of comments classified as Negative.
- **total_comments_analyzed** — Number of comments included in sentiment analysis.
- **sentiment_updated_at** — Timestamp of the most recent sentiment refresh.



## Performance & Engagement Metrics

These metrics evaluate overall content performance beyond simple view counts.

- **view_count** — Total YouTube views.
- **like_count** — Total YouTube likes.
- **engagement_density** — Overall engagement relative to views.
- **likes_per_1k_views** — Likes normalized per 1,000 views.
- **views_per_day** — Daily viewing velocity.
- **virality_score** — Custom feature-engineered metric combining audience reach and engagement intensity.



#  Business Intelligence Story

Both dashboard implementations follow a structured seven-stage analytical narrative designed to transform raw YouTube data into actionable business insights.

### 1️⃣ Executive Overview

Provides a high-level summary of channel performance through executive KPIs, growth trends, project information, and key business insights.

### 2️⃣ Audience Sentiment Overview

Examines how audiences emotionally responded to uploaded content using sentiment distributions, engagement comparisons, and confidence analysis.

### 3️⃣ Virality Winners & Performance Analysis

Identifies exceptional content by combining virality, engagement, audience reach, and sentiment metrics.

### 4️⃣ Sentiment vs Virality Matrix

Combines audience sentiment with content performance to classify videos into strategic content categories including Repeat & Scale, Review Risk, Niche Positive Opportunity, and Rework or Deprioritize.

### 5️⃣ Positive Audience Drivers

Highlights videos that consistently generated strong audience appreciation while identifying repeatable engagement patterns.

### 6️⃣ Negative Response & Audience Risk

Investigates videos associated with comparatively higher negative audience reactions and identifies potential content risks.



### 7️⃣ Strategic Action Plan

Converts analytical findings into practical business recommendations through strategic content classifications and sentiment-weighted performance metrics.

flowchart LR
    A["Executive Overview"] --> B["Audience Sentiment"]
    B --> C["Virality Winners"]
    C --> D["Decision Matrix"]
    D --> E["Positive Drivers"]
    E --> F["Audience Risk"]
    F --> G["Strategic Action Plan"]




#  Dashboard Philosophy

Although both dashboard implementations are built upon the same analytical foundation, they were intentionally designed for different Business Intelligence objectives.

## Microsoft Power BI

Designed as an **Executive Decision Support System**, emphasizing:

- Executive KPI Reporting
- Strategic Business Storytelling
- Decision Support
- Interactive Dashboards
- Mobile Optimization
- Microsoft Power BI Service Deployment



## Tableau

Designed as an **Interactive Analytics Workspace**, emphasizing:

- Exploratory Data Analysis
- Comparative Performance Analysis
- Dashboard Actions
- Story Point Navigation
- Interactive Filtering
- User-Driven Insight Discovery

Together, these implementations demonstrate how the same analytical foundation can support two complementary Business Intelligence approaches while leveraging the strengths of each platform.



#  Analytical Design Principles

This project prioritizes **audience quality over audience quantity**.

Raw interaction counts provide engagement context, while sentiment analysis reveals how viewers actually responded to each piece of content.

Consequently, the dashboards emphasize:

- Audience Sentiment
- Virality
- Engagement Quality
- Strategic Content Classification
- Performance Trends
- Business Decision Support

rather than relying solely on raw interaction counts.



#  Dataset Refresh Workflow

After executing the ETL pipeline, regenerate the analytical dataset using:

```powershell
& "C:\Program Files\PostgreSQL\17\bin\psql.exe" -h localhost -p 5432 -U postgres -d youtube_analytics -c "\copy (SELECT * FROM analytics_video_performance) TO 'data/tableau_video_performance.csv' CSV HEADER ENCODING 'UTF8'"

python export_tableau_clean_csv.py

python export_tableau_excel.py
```

Finally, refresh the Tableau workbook or Microsoft Power BI report to load the latest analytical dataset.