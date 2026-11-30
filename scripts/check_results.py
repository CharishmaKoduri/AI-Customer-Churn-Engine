
import json
import pandas as pd
import os

CACHE_FILE = "data/processed/classification_cache.jsonl"
INPUT_FILE = "data/processed/reviews_clean.csv"
OUTPUT_FILE = "data/processed/reviews_classified.csv"

# Load original cleaned reviews
df = pd.read_csv(INPUT_FILE)
df["reviewId"] = df["reviewId"].astype(str)

# Load all cached classifications
cache = {}

if os.path.exists(CACHE_FILE):
    with open(CACHE_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                item = json.loads(line)
                cache[str(item["reviewId"])] = item

# Create classification dataframe
ai_df = pd.DataFrame(cache.values())

if not ai_df.empty:
    ai_df["reviewId"] = ai_df["reviewId"].astype(str)

    # Remove any old AI columns before merging
    ai_columns = [
        "sentiment",
        "issue_category",
        "churn_risk",
        "urgency_score",
        "one_line_summary"
    ]

    df = df.drop(
        columns=[c for c in ai_columns if c in df.columns],
        errors="ignore"
    )

    df = df.merge(ai_df, on="reviewId", how="left")

# Save complete output
df.to_csv(OUTPUT_FILE, index=False)

print("Total reviews:", len(df))
print("Successfully classified:", df["sentiment"].notna().sum())
print("Not classified:", df["sentiment"].isna().sum())

print("\nSentiment distribution:")
print(df["sentiment"].value_counts())

print("\nChurn risk distribution:")
print(df["churn_risk"].value_counts())

print("\nSaved:", OUTPUT_FILE)
