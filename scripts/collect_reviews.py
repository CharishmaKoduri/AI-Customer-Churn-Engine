
from google_play_scraper import reviews, Sort
import pandas as pd
import time
import os

app_id = "in.swiggy.android"

all_reviews = []
token = None
target = 5000

while len(all_reviews) < target:

    result, token = reviews(
        app_id,
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=200,
        continuation_token=token
    )

    if not result:
        break

    all_reviews.extend(result)

    print("Reviews collected:", len(all_reviews))

    if token is None:
        break

    time.sleep(2)

df = pd.DataFrame(all_reviews)

df = df.drop_duplicates(subset=["reviewId"])

os.makedirs("data/raw", exist_ok=True)

df.to_csv(
    "data/raw/reviews_raw.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Dataset successfully created!")
print("Total reviews:", len(df))
print(df.head())
