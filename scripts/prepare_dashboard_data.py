
import pandas as pd
from pathlib import Path

# Load the complete classified dataset
input_file = Path("data/processed/reviews_classified.csv")
output_file = Path("data/dashboard/dashboard_reviews.csv")

df = pd.read_csv(input_file)

# Keep only fields needed for dashboard analysis.
# Exclude usernames, profile images, review IDs and raw review text.
dashboard = df[
    [
        "score",
        "review_date",
        "review_month",
        "review_year",
        "review_length",
        "rating_sentiment",
        "sentiment",
        "issue_category",
        "churn_risk",
        "urgency_score",
    ]
].copy()

# Identify which reviews have completed AI classification
dashboard["classification_status"] = (
    dashboard["churn_risk"]
    .notna()
    .map({True: "Classified", False: "Not Classified"})
)

# Create output folder and save
output_file.parent.mkdir(parents=True, exist_ok=True)
dashboard.to_csv(output_file, index=False)

print("Dashboard dataset created successfully!")
print("Total reviews:", len(dashboard))
print("Classified:", dashboard["classification_status"].eq("Classified").sum())
print("Not classified:", dashboard["classification_status"].eq("Not Classified").sum())
print("\nChurn risk distribution:")
print(dashboard["churn_risk"].value_counts(dropna=False))
print("\nSaved to:", output_file)
