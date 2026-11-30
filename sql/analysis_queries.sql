
-- 1. Overall customer review and churn-risk summary
SELECT
    COUNT(*) AS total_reviews,
    COUNT(*) FILTER (WHERE churn_risk = 'High') AS high_risk,
    COUNT(*) FILTER (WHERE churn_risk = 'Medium') AS medium_risk,
    COUNT(*) FILTER (WHERE churn_risk = 'Low') AS low_risk
FROM customer_reviews;

-- 2. High-risk reviews by issue category
SELECT
    issue_category,
    COUNT(*) AS total_reviews,
    COUNT(*) FILTER (WHERE churn_risk = 'High') AS high_risk_reviews,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE churn_risk = 'High')
        / NULLIF(COUNT(*), 0), 2
    ) AS high_risk_percentage
FROM customer_reviews
GROUP BY issue_category
ORDER BY high_risk_percentage DESC;

-- 3. AI sentiment distribution
SELECT
    sentiment,
    COUNT(*) AS review_count
FROM customer_reviews
GROUP BY sentiment
ORDER BY review_count DESC;

-- 4. Average urgency by issue category
SELECT
    issue_category,
    COUNT(*) AS complaint_count,
    ROUND(AVG(urgency_score), 2) AS average_urgency
FROM customer_reviews
WHERE churn_risk = 'High'
GROUP BY issue_category
ORDER BY average_urgency DESC;

-- 5. Monthly review and high-risk trend
SELECT
    DATE_TRUNC('month', review_date)::DATE AS review_month,
    COUNT(*) AS total_reviews,
    COUNT(*) FILTER (WHERE churn_risk = 'High') AS high_risk_reviews
FROM customer_reviews
GROUP BY 1
ORDER BY 1;
