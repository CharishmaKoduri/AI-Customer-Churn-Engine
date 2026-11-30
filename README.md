# AI-Powered Customer Feedback & Churn Root-Cause Engine

## Project Overview
An end-to-end data analytics project that uses AI to analyze customer reviews, identify dissatisfaction patterns, categorize complaints, and estimate potential churn risk.

## Business Problem
Businesses receive thousands of customer reviews but often struggle to identify recurring problems and customers who may be considering leaving.

This project converts unstructured customer feedback into actionable business insights.

## Technology Stack
- **Python:** Data collection, cleaning, and preprocessing
- **Ollama (Qwen 2.5:3B):** AI-based review classification
- **PostgreSQL:** Data storage and SQL analysis
- **Power BI:** Interactive dashboards and visualizations
- **Pandas:** Data manipulation

## Project Workflow
1. Collected 5,000 Swiggy customer reviews.
2. Cleaned and transformed the raw review data.
3. Classified 1,019 reviews using a local AI model.
4. Identified sentiment, issue category, churn risk, and urgency score.
5. Stored classified data in PostgreSQL.
6. Created interactive Power BI dashboards.

## Dashboard Pages
### 1. Customer Experience Overview
- Total reviews and negative reviews
- Customer sentiment distribution
- Reviews by issue category
- Monthly review trends

### 2. Churn Root-Cause Analysis
- AI-estimated churn risk distribution
- High-risk reviews by issue category
- Average urgency analysis
- High-risk customer feedback details

## Dataset Coverage
- Total cleaned reviews: 5,000
- AI-classified reviews: 1,019
- Classification coverage: 20.38%

## Important Note
Churn risk is an AI-estimated signal based on review language. It does not represent verified customer cancellations or actual customer churn.

## Key Learning Outcomes
- End-to-end data analytics workflow
- Data cleaning and preprocessing
- AI-assisted text classification
- PostgreSQL database integration
- SQL-based business analysis
- Power BI dashboard development

## Dashboard Preview

### Customer Experience Overview
![Customer Experience Overview](screenshots/customer-experience-overview.png)

### Churn Root-Cause Analysis
![Churn Root-Cause Analysis](screenshots/churn-root-cause-analysis.png)

## System Architecture

The project follows an end-to-end data analytics pipeline:

```mermaid
flowchart TD
    A[Google Play Reviews] --> B[Python Data Collection]
    B --> C[Data Cleaning with Pandas]
    C --> D[AI Classification using Ollama]
    D --> E[PostgreSQL Database]
    E --> F[SQL Business Analysis]
    F --> G[Power BI Dashboard]
    G --> H[Customer Experience Insights]
```

## Key Analytical Findings

Based on the initial AI classification of 1,019 customer reviews:

- **AI Sentiment:** 578 Positive, 357 Negative and 84 Neutral reviews.
- **High Churn Risk:** 241 reviews were flagged as high risk.
- **Medium Churn Risk:** 7 reviews were classified as medium risk.
- **Low Churn Risk:** 771 reviews were classified as low risk.
- **High-Risk Share:** Approximately 23.65% of AI-classified reviews.

### Business Value

- Identify customer complaints that may require immediate attention.
- Understand recurring customer experience issues.
- Prioritize negative feedback using urgency scores.
- Support data-driven decisions through interactive dashboards.

*These are preliminary AI-generated classifications from a sample of 1,019 reviews. Churn risk is an estimated language-based signal, not verified customer churn. The results should be validated before operational use.*
