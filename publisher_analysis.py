
import pandas as pd

df = pd.read_csv("models.csv")

publisher_summary = df.groupby("publisher").agg(
    model_count=("model_id", "count"),
    total_downloads=("downloads", "sum"),
    median_downloads=("downloads", "median"),
    total_likes=("likes", "sum"),
    category_count=("category", "nunique"),
    top_model_downloads=("downloads", "max")
).reset_index()

publisher_summary["download_share_pct"] = (
    publisher_summary["total_downloads"]
    / df["downloads"].sum() * 100
).round(2)

publisher_summary["top_model_share_pct"] = (
    publisher_summary["top_model_downloads"]
    / publisher_summary["total_downloads"] * 100
).round(2)

publisher_summary = publisher_summary.sort_values(
    "total_downloads", ascending=False
)

print("\n=== TOP 15 PUBLISHERS ===")
print(publisher_summary.head(15).to_string(index=False))

publisher_summary.to_csv(
    "publisher_summary.csv", index=False
)
