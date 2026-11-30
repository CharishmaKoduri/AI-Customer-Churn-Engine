
import pandas as pd
import os
import re

# 1. Load raw dataset
input_file = "data/raw/reviews_raw.csv"

df = pd.read_csv(input_file)

print("Original dataset:", len(df))

# 2. Remove duplicate reviews
df = df.drop_duplicates(subset="reviewId")

# 3. Remove reviews with missing text
df = df.dropna(subset=["content"])

# 4. Remove empty reviews
df["content"] = df["content"].astype(str).str.strip()
df = df[df["content"] != ""]

# 5. Clean review text
def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["content"] = df["content"].apply(clean_text)

# 6. Keep valid ratings (1 to 5)
df["score"] = pd.to_numeric(df["score"], errors="coerce")
df = df[df["score"].between(1, 5)]

# 7. Convert dates
df["at"] = pd.to_datetime(df["at"], errors="coerce", utc=True)

# 8. Create useful columns
df["review_date"] = df["at"].dt.date
df["review_month"] = df["at"].dt.month
df["review_year"] = df["at"].dt.year
df["review_length"] = df["content"].str.len()

# 9. Create rating-based sentiment
def get_sentiment(rating):
    if rating <= 2:
        return "Negative"
    elif rating == 3:
        return "Neutral"
    else:
        return "Positive"

df["rating_sentiment"] = df["score"].apply(get_sentiment)

# 10. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

output_file = "data/processed/reviews_clean.csv"
df.to_csv(output_file, index=False)

# 11. Display results
print("\nCleaning completed!")
print("Original reviews:", len(pd.read_csv(input_file)))
print("Clean reviews:", len(df))
print("Removed reviews:", len(pd.read_csv(input_file)) - len(df))

print("\nRating distribution:")
print(df["score"].value_counts().sort_index())

print("\nSentiment distribution:")
print(df["rating_sentiment"].value_counts())

print("\nSaved to:", output_file)
