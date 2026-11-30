
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database configuration
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL missing from .env")

# File containing AI-classified reviews
INPUT_FILE = "data/processed/reviews_classified.csv"

# Connect to PostgreSQL
engine = create_engine(DATABASE_URL)

# Read classified dataset
df = pd.read_csv(INPUT_FILE)

# Keep only successfully classified reviews
df = df[df["sentiment"].notna()].copy()

# Convert CSV columns into database columns
df = df.rename(columns={
    "reviewId": "review_id",
    "userName": "user_name",
    "thumbsUpCount": "thumbs_up_count",
    "reviewCreatedVersion": "review_created_version",
    "at": "review_timestamp",
    "appVersion": "app_version"
})

# Select the columns in the database
columns = [
    "review_id",
    "user_name",
    "content",
    "score",
    "thumbs_up_count",
    "review_created_version",
    "review_timestamp",
    "app_version",
    "review_date",
    "review_month",
    "review_year",
    "review_length",
    "rating_sentiment",
    "sentiment",
    "issue_category",
    "churn_risk",
    "urgency_score",
    "one_line_summary"
]

# Check required columns
missing = [c for c in columns if c not in df.columns]

if missing:
    raise ValueError(f"Missing CSV columns: {missing}")

df = df[columns]

# Convert missing values to Python None
df = df.astype(object).where(pd.notna(df), None)

# PostgreSQL insert with duplicate handling
insert_sql = text("""
    INSERT INTO customer_reviews (
        review_id, user_name, content, score,
        thumbs_up_count, review_created_version,
        review_timestamp, app_version, review_date,
        review_month, review_year, review_length,
        rating_sentiment, sentiment, issue_category,
        churn_risk, urgency_score, one_line_summary
    )
    VALUES (
        :review_id, :user_name, :content, :score,
        :thumbs_up_count, :review_created_version,
        :review_timestamp, :app_version, :review_date,
        :review_month, :review_year, :review_length,
        :rating_sentiment, :sentiment, :issue_category,
        :churn_risk, :urgency_score, :one_line_summary
    )
    ON CONFLICT (review_id) DO UPDATE SET
        sentiment = EXCLUDED.sentiment,
        issue_category = EXCLUDED.issue_category,
        churn_risk = EXCLUDED.churn_risk,
        urgency_score = EXCLUDED.urgency_score,
        one_line_summary = EXCLUDED.one_line_summary
""")

# Insert in batches
batch_size = 500

with engine.begin() as connection:
    for start in range(0, len(df), batch_size):
        batch = df.iloc[start:start + batch_size]
        records = batch.to_dict(orient="records")
        connection.execute(insert_sql, records)

print("Database loading completed!")
print("Classified reviews processed:", len(df))

# Verify database count
with engine.connect() as connection:
    count = connection.execute(
        text("SELECT COUNT(*) FROM customer_reviews")
    ).scalar_one()

print("Total reviews in PostgreSQL:", count)

engine.dispose()
