![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17-blue)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Tableau](https://img.shields.io/badge/Tableau-Story-orange)
![License](https://img.shields.io/badge/License-MIT-green)

#  YouTube Virality & Audience Sentiment Analytics

An end-to-end Business Intelligence and Data Analytics project that analyzes YouTube channel performance by combining engagement metrics, virality analysis, and Natural Language Processing (NLP)-based audience sentiment.

The project collects video and comment data using the Google YouTube Data API v3, stores and processes the data in PostgreSQL, performs sentiment analysis using VADER, engineers custom engagement and virality metrics, and presents interactive business dashboards in both Microsoft Power BI and Tableau.

Unlike traditional YouTube analytics that primarily focus on views, likes, and comments, this project evaluates how audiences actually respond to videos by analyzing comment sentiment. This enables a deeper understanding of content performance and supports data-driven content strategy decisions.

The complete analytics workflow covers:

- Data Collection
- Database Design
- Data Cleaning & Transformation
- Feature Engineering
- Sentiment Analysis
- Business Intelligence Reporting
- Interactive Dashboards
- Desktop and Mobile Dashboard Deployment



#  Project Objectives

This project aims to provide a complete analytics solution for understanding YouTube content performance beyond traditional engagement metrics.

The primary objectives are:

- Extract YouTube channel, video, and comment data automatically using the Google YouTube Data API v3.
- Store and manage structured data efficiently using PostgreSQL.
- Perform sentiment analysis on YouTube comments using the VADER NLP model.
- Generate custom engagement and virality metrics through feature engineering.
- Build interactive dashboards that combine audience sentiment with performance analytics.
- Identify high-performing content, audience preferences, and potential content risks.
- Support data-driven decision making for future content strategy.



#  Technology Stack

Programming Language: Python

Database: PostgreSQL (pgAdmin 4)

API: Google YouTube Data API v3

Natural Language Processing: VADER Sentiment Analysis

Data Processing:
- Pandas
- NumPy

Business Intelligence:
- Microsoft Power BI
- Tableau

Data Export:
- Microsoft Excel (.xlsx)
- CSV

Version Control:
- Git
- GitHub



#  Key Features

- Automated YouTube data extraction using the Google YouTube Data API v3.
- Relational PostgreSQL database with normalized schema.
- Comment-level sentiment analysis using VADER.
- Video-level sentiment aggregation.
- Custom engagement and virality score calculation.
- Interactive Microsoft Power BI dashboard.
- Mobile-optimized Power BI report.
- Tableau Story dashboard following the same business narrative.
- Executive KPI reporting.
- Strategic content classification.
- Business intelligence reporting for content planning.



#  End-to-End Data Pipeline

Google YouTube Data API v3

            ↓

Extract Channel Information

            ↓

Extract Video Metadata

            ↓

Extract Comments

            ↓

Perform VADER Sentiment Analysis

            ↓

Store Data in PostgreSQL Database

            ↓

Generate Feature Engineering Metrics

            ↓

Create Analytics Views

            ↓

Export Clean Excel Dataset

            ↓

Microsoft Power BI Dashboard

            ↓

Tableau Dashboard

            ↓

Desktop & Mobile Analytics Reports



#  Database Architecture

The PostgreSQL database follows a normalized relational structure consisting of five primary tables and three analytics views.

Tables:

• channel
Stores channel-level metadata including subscriber count, total views, total videos, descriptions, and update timestamps.

• videos
Stores detailed information for every collected YouTube video including views, likes, comments, category, tags, duration, thumbnails, and publishing date.

• comments
Stores individual YouTube comments together with sentiment scores, sentiment labels, author information, timestamps, and engagement metrics.

• video_features
Stores engineered metrics including:

- Engagement Density
- Likes per 1K Views
- Comments per 1K Views
- Like-Comment Ratio
- Video Age
- Views per Day
- Virality Score

• video_sentiment

Stores aggregated sentiment information for each video including:

- Total Comments Analyzed
- Positive Comments
- Neutral Comments
- Negative Comments
- Positive Ratio
- Neutral Ratio
- Negative Ratio
- Average Sentiment Score



#  Analytics Views

The project creates optimized PostgreSQL views specifically designed for Business Intelligence tools.

analytics_video_performance

This is the primary dataset used for Microsoft Power BI and Tableau.

It combines:

- Channel Information
- Video Metadata
- Feature Engineering Metrics
- Sentiment Metrics

analytics_comment_sentiment

Provides comment-level sentiment information for detailed analysis and drill-through pages.

analytics_channel_summary

Provides aggregated channel-level statistics including performance, engagement, virality, and audience sentiment.



#  Feature Engineering

Several custom metrics were developed to provide deeper analytical insights beyond the default YouTube statistics.

The engineered features include:

- Engagement Density
- Likes per 1,000 Views
- Comments per 1,000 Views
- Like-to-Comment Ratio
- Video Age (Days)
- Views per Day
- Virality Score

These metrics normalize video performance, allowing fair comparisons between older and newer videos.



#  Sentiment Analysis

Audience sentiment is analyzed using the VADER (Valence Aware Dictionary and sEntiment Reasoner) Natural Language Processing model.

Each YouTube comment receives:

- Sentiment Score
- Sentiment Label

Sentiment Score ranges from:

-1 → Very Negative

0 → Neutral

+1 → Very Positive

Each comment is classified into one of three categories:

- Positive
- Neutral
- Negative

Video-level sentiment summaries are then generated automatically.



#  Strategic Content Classification

One of the most important features of the project is the automatic classification of videos based on both Virality Score and Average Sentiment Score.

Each video belongs to one of four strategic categories.

Repeat & Scale

- Videos with both high virality and positive audience sentiment.

- These represent successful content strategies worth repeating.

Review Risk

- Videos with high virality but comparatively lower audience sentiment.

- These videos generated significant reach but may require further content evaluation before repeating similar formats.

Niche Positive Opportunity

- Videos with positive audience reception but relatively lower virality.

- These videos demonstrate potential for increased promotion or improved discoverability.

Rework or Deprioritize

- Videos with both lower virality and lower audience sentiment.

- These represent opportunities for refinement or reduced strategic priority.



#  Microsoft Power BI Dashboard

The Microsoft Power BI report was designed as an **Executive Decision Support System** that transforms raw YouTube data into meaningful business insights. By combining engagement metrics, audience sentiment analysis, and custom feature engineering, the dashboard enables stakeholders to quickly evaluate channel performance, identify successful content strategies, and make informed, data-driven decisions.

The report is organized into seven interconnected analytical pages, each answering a specific business question while contributing to a complete understanding of channel performance.



##  Executive Overview

The Executive Overview serves as the landing page of the report, providing a high-level summary of the YouTube channel's overall performance.

This page enables users to quickly assess the health of the channel through executive KPIs before exploring deeper analytical insights.

This page presents:

- Executive KPI cards summarizing channel performance, engagement, virality, and audience activity.
- Monthly Views Trend illustrating long-term channel growth and identifying periods of exceptional performance.
- Executive Insights highlighting key observations and business findings derived from the dataset.
- Dashboard Navigation for seamless movement across all analytical pages.
- Project Information summarizing the technology stack, data sources, and end-to-end data pipeline.

**Purpose**

Provide executives and stakeholders with an immediate understanding of overall channel performance and establish context for the remaining analytical dashboards.



##  Sentiment Overview

This page explores audience perception by analyzing the emotional response expressed in YouTube comments using VADER Sentiment Analysis.

Rather than focusing solely on engagement metrics, this dashboard provides insight into how viewers genuinely reacted to the channel's content through sentiment distribution, confidence analysis, and engagement behaviour.

This page presents:

- Audience Sentiment Distribution visualizing the proportion of Positive, Neutral, and Negative comments.
- Sentiment Band analysis categorizing videos based on overall audience reception.
- Scatter Plot comparing Average Sentiment Score against Engagement Actions, enabling users to examine how audience sentiment varies across different engagement levels.
- Detailed Sentiment Summary Table displaying Average Sentiment Score, Positive Ratio, Neutral Ratio, Negative Ratio, Sentiment Band, Sentiment Confidence, and Total Comments Analyzed.

**Purpose**

Understand audience perception, evaluate how viewer engagement aligns with audience sentiment, and identify videos that consistently generate positive community reactions.



##  Virality Winners & Performance Analysis

This section highlights the channel's highest-performing videos using a custom Virality Score developed during feature engineering.

Rather than evaluating videos based solely on total views, this dashboard combines multiple engagement metrics to identify content that achieved exceptional audience reach and interaction.

This page presents:

- Top Performing Videos ranked by Virality Score.
- Scatter Plot comparing Total Views against Virality Score to visualize the relationship between audience reach and overall content performance.
- Winner Detail Matrix summarizing Views, Likes, Views per Day, Virality Score, Average Sentiment Score, Positive Ratio, and Negative Ratio for each top-performing video.
- Executive KPI cards highlighting Highest Virality Score, Highest Views per Day, Average Virality Score, and Average Audience Sentiment Score.

**Purpose**

Identify exceptional content, evaluate the relationship between audience reach and virality, and recognize the characteristics that contribute to sustained audience engagement.



##  Sentiment vs Virality Matrix

This page represents the core analytical framework of the project by combining audience sentiment with content performance.

Videos are automatically classified into strategic content categories using their Average Sentiment Score and Virality Score, allowing users to distinguish between highly successful content, emerging opportunities, and videos requiring strategic review.

This page presents:

- Interactive Decision Matrix plotting Average Sentiment Score against Virality Score.
- Strategic Category Performance Bar Chart comparing the Average Virality Score across each Content Action category.
- Audience Approval Index summarizing the overall audience reception of the selected content.
- Interactive filtering and drill-down capabilities for deeper exploration.

Videos are automatically classified into four strategic categories:

- Repeat & Scale
- Review Risk
- Niche Positive Opportunity
- Rework or Deprioritize

**Purpose**

Provide a strategic decision-making framework that combines audience sentiment with content performance, enabling stakeholders to identify successful content, investigate potential risks, and prioritize future content strategies.



##  Positive Audience Drivers

This analysis focuses on identifying videos that generated the strongest positive audience reactions.

Rather than measuring popularity alone, the dashboard highlights content that successfully combines audience appreciation with strong engagement, helping uncover repeatable success patterns.

This page presents:

- Videos with the Highest Positive Comment Ratio.
- Videos with the Highest Average Sentiment Score.
- Scatter Plot comparing Positive Ratio against Likes per 1,000 Views.
- Positive Playbook Candidate Table highlighting videos that consistently generated strong audience approval and positive engagement, providing valuable reference points for future content planning.
- Executive KPI cards summarizing positive audience performance metrics.

**Purpose**

Identify repeatable content characteristics that consistently generate positive audience responses and support future content planning based on proven success.



##  Negative Response & Risk

This section investigates videos that attracted comparatively higher levels of negative audience sentiment.

The objective is not to identify unsuccessful videos, but rather to understand where audience expectations may not have been fully met despite strong engagement and reach.

This page presents:

- Videos with the Highest Negative Comment Ratio.
- Scatter Plot comparing Total Views against Negative Ratio.
- High-Risk Viral Video Analysis identifying videos that achieved exceptional reach despite comparatively negative audience reactions.
- Audience Risk Matrix summarizing Virality Score, Average Sentiment Score, Negative Ratio, and Audience Engagement metrics.
- Executive KPI cards highlighting the Highest Negative Ratio, Average Negative Ratio, Highest Risk Virality Score, and Average Comments across Risk Videos.

**Purpose**

Identify potential content risks, monitor audience dissatisfaction, and support proactive improvements for future content strategy.



##  Strategic Action Plan

The final dashboard transforms analytical findings into practical business recommendations.

Using the custom strategic classification framework developed during feature engineering, videos are grouped into actionable categories that support future content planning and decision-making.

This page presents:

- Content Portfolio Distribution showing the number of videos within each strategic Content Action category.
- Sentiment Weighted Virality comparison to prioritize future content opportunities.
- Strategic Recommendation Matrix summarizing Content Action, Virality Score, Audience Sentiment, Engagement Metrics, and supporting performance indicators.
- Interactive filtering for detailed exploration of recommended content.

**Purpose**

Convert analytical findings into actionable business recommendations by identifying which content should be repeated, monitored, improved, or strategically deprioritized.



#  Power BI Mobile Dashboard

In addition to the desktop report, a dedicated mobile dashboard was developed using Power BI's Mobile Layout feature.

The mobile experience was redesigned specifically for smartphones while preserving the complete analytical workflow.

The mobile dashboard includes:

- Responsive KPI cards.
- Vertically optimized visual layouts.
- Mobile-friendly navigation.
- Interactive filtering and cross-highlighting.
- Touch-optimized report experience.
- Executive performance summaries for on-the-go analytics.

This ensures that business users can monitor channel performance from any device without sacrificing usability or analytical depth.



#  Microsoft Power BI Service

The completed report has been published to Microsoft Power BI Service, enabling cloud-based access and interactive business reporting.

The published report supports:

- Secure cloud deployment.
- Interactive desktop and mobile reports.
- Cross-filtering and cross-highlighting between visuals.
- Dashboard pinning for executive KPI monitoring.
- Dynamic tooltips.
- Drill-through navigation.
- Mobile application accessibility.
- Shareable business intelligence reports.

This deployment demonstrates the complete lifecycle of a professional Business Intelligence solution, from development and visualization to cloud-based reporting and mobile accessibility.





#  Tableau Dashboard

Alongside Microsoft Power BI, this project also includes a comprehensive Tableau Story developed using the same analytical dataset, feature engineering pipeline, and business logic.

While the Power BI implementation is designed as an **Executive Decision Support System**, the Tableau implementation serves as an **Interactive Analytics Workspace**, enabling users to explore, investigate, and compare performance metrics through responsive visual analytics.

The Tableau Story is composed of seven interconnected dashboards linked through Story Points, encouraging users to progressively explore channel performance, audience behaviour, engagement trends, and strategic content insights.

Unlike the Power BI report, which focuses on presenting business recommendations, the Tableau dashboards emphasize exploratory analysis, interactive filtering, comparative visualizations, and user-driven discovery.



##  Executive Overview

The Executive Overview introduces users to the overall performance of the YouTube channel through an interactive summary of key business metrics and long-term performance trends.

This dashboard serves as the entry point into the analytical story, allowing users to understand overall channel growth before exploring more detailed analyses.

This dashboard presents:

- Interactive KPI indicators summarizing channel performance.
- Monthly performance trends visualizing long-term growth.
- Dynamic rankings of top-performing videos.
- Responsive filters enabling exploration by performance metrics.
- Interactive navigation through Tableau Story Points.

**Purpose**

Provide an analytical starting point for exploring overall channel performance while encouraging interactive investigation through dynamic filtering and comparisons.



##  Audience Sentiment Analysis

This dashboard explores how audiences respond emotionally to uploaded content using VADER Sentiment Analysis.

Users can investigate audience behaviour through interactive sentiment visualizations, confidence analysis, and detailed engagement comparisons.

This dashboard presents:

- Audience Sentiment Distribution across Positive, Neutral, and Negative comments.
- Sentiment Band classifications for video-level audience reception.
- Interactive sentiment distributions and comparative visualizations.
- Detailed sentiment tables with filtering capabilities.
- Rich tooltips providing additional engagement and sentiment metrics.

**Purpose**

Enable users to explore audience perception, compare sentiment patterns across videos, and understand how engagement relates to overall audience satisfaction.



##  Virality & Performance Analysis

This dashboard investigates the channel's highest-performing content using the custom Virality Score developed during feature engineering.

Rather than presenting static rankings, users can interactively compare videos, investigate engagement metrics, and identify performance trends through linked visualizations.

This dashboard presents:

- Interactive rankings of top-performing videos.
- Scatter Plot comparing Total Views with Virality Score.
- Performance comparison tables with detailed engagement metrics.
- Dynamic filtering across all visualizations.
- Reference lines highlighting average performance benchmarks.

**Purpose**

Allow users to investigate why certain videos significantly outperformed others while exploring the relationship between audience reach, engagement, and virality.



##  Sentiment vs Virality Exploration

This dashboard combines audience sentiment with content performance to provide an interactive strategic analysis framework.

Users can dynamically investigate how audience reception influences overall content success through linked visualizations and responsive dashboard interactions.

This dashboard presents:

- Interactive Decision Matrix comparing Average Sentiment Score and Virality Score.
- Strategic Content Action classifications.
- Comparative analysis across strategic content categories.
- Interactive highlighting and dashboard filtering.
- Dynamic exploration using parameter-driven visualizations.

Videos are classified into:

- Repeat & Scale
- Review Risk
- Niche Positive Opportunity
- Rework or Deprioritize

**Purpose**

Encourage users to explore strategic content opportunities by interactively comparing audience sentiment and virality across different content categories.



##  Positive Audience Behaviour

This dashboard focuses on identifying videos that generated exceptional audience appreciation while allowing users to investigate the characteristics that contributed to positive engagement.

Instead of simply highlighting successful videos, the dashboard encourages comparative exploration through interactive visualizations.

This dashboard presents:

- Videos with the highest Positive Comment Ratios.
- Videos with the highest Average Sentiment Scores.
- Interactive engagement comparison scatter plots.
- Positive Playbook candidates for future content inspiration.
- Cross-filtering between visualizations for deeper analysis.

**Purpose**

Explore successful audience engagement patterns and identify repeatable characteristics associated with highly appreciated content.



##  Audience Risk Analysis

This dashboard investigates videos associated with comparatively higher levels of negative audience response.

Interactive visualizations enable users to examine whether highly viewed content also attracted higher criticism and explore potential causes behind audience dissatisfaction.

This dashboard presents:

- Videos with the highest Negative Comment Ratios.
- Scatter Plot comparing Total Views against Negative Ratio.
- Interactive High-Risk Video Analysis.
- Comparative Risk Matrix summarizing sentiment and engagement metrics.
- Dynamic filtering for detailed investigation.

**Purpose**

Support exploratory investigation into audience dissatisfaction and identify opportunities for improving future content strategy.



##  Strategic Content Analysis

The final dashboard integrates engagement metrics, audience sentiment, virality indicators, and strategic classifications into an interactive analytical workspace.

Rather than presenting fixed recommendations, users can explore strategic content opportunities through responsive dashboard interactions and comparative analysis.

This dashboard presents:

- Interactive Content Action Distribution.
- Comparative Sentiment Weighted Virality analysis.
- Strategic recommendation tables with responsive filtering.
- Dynamic ranking controls using parameter-driven exploration.
- Linked dashboard actions connecting multiple analytical views.

**Purpose**

Enable analysts to investigate content strategy from multiple perspectives and explore how engagement, audience sentiment, and virality collectively influence long-term content success.



### Interactive Tableau Features

The Tableau implementation emphasizes advanced interactive analytics through:

- Tableau Story Point navigation.
- Dashboard Actions.
- Filter Actions.
- Highlight Actions.
- Interactive legends.
- Rich analytical tooltips.
- Cross-dashboard filtering.
- Dynamic parameter controls.
- Responsive visual interactions.
- Comparative performance exploration.
- User-driven analytical discovery.

The Tableau dashboards complement the Microsoft Power BI report by transforming the same analytical foundation into an interactive environment where users can investigate relationships, compare performance, and discover insights beyond executive reporting.



#  Business Insights

Rather than relying solely on traditional engagement metrics, this project demonstrates that successful YouTube content should be evaluated using multiple dimensions simultaneously.

The dashboards enable users to:

- Measure audience satisfaction.
- Identify highly engaging content.
- Detect potentially risky viral videos.
- Discover positive niche opportunities.
- Prioritize future content strategies.
- Support data-driven business decisions.



#  Project Deliverables

The completed project includes:

- Python ETL Pipeline
- PostgreSQL Database
- Database Schema
- Analytics Views
- Feature Engineering Scripts
- Sentiment Analysis Pipeline
- Clean Excel Dataset
- Tableau Dashboard
- Microsoft Power BI Dashboard
- Mobile Dashboard
- Power BI Service Deployment



#  Future Enhancements

Potential future improvements include:

- Machine Learning-based Virality Prediction
- Time Series Forecasting
- Real-time YouTube API Streaming
- Multi-channel Comparative Analysis
- Automated Dashboard Refresh
- Azure Cloud Deployment
- Power BI Row-Level Security
- Interactive AI-powered Insights



#  Conclusion

This project demonstrates a complete end-to-end Business Intelligence workflow, beginning with automated data extraction through the Google YouTube Data API and progressing through database design, data transformation, feature engineering, Natural Language Processing, and interactive dashboard development.

By combining traditional YouTube performance metrics with audience sentiment analysis, the project delivers deeper business insights into content performance and strategic decision-making.

The final solution showcases practical applications of Data Engineering, Database Management, Natural Language Processing, Business Intelligence, and Data Visualization, making it a comprehensive portfolio project for aspiring Data Analysts, Business Intelligence Developers, and Data Scientists.