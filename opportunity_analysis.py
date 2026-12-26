
import pandas as pd

df = pd.read_csv("models.csv")
df["category"] = df["category"].fillna("Uncategorized")

summary = df.groupby("category").agg(
    model_count=("model_id", "count"),
    publisher_count=("publisher", "nunique"),
    total_downloads=("downloads", "sum"),
    avg_downloads=("downloads", "mean"),
    median_downloads=("downloads", "median"),
    top_model_downloads=("downloads", "max")
).reset_index()

summary["top_model_share_pct"] = (
    summary["top_model_downloads"]
    / summary["total_downloads"] * 100
).round(2)

summary = summary.sort_values(
    "total_downloads", ascending=False
)

print("\n=== CATEGORY CONCENTRATION ===")
print(summary.head(10).to_string(index=False))

print("\n=== TOP FORECASTING MODELS ===")

forecasting = df[
    df["category"] == "time-series-forecasting"
].sort_values("downloads", ascending=False)

print(
    forecasting[
        ["model_id", "publisher", "downloads", "likes"]
    ].head(10).to_string(index=False)
)

summary.to_csv("opportunity_summary.csv", index=False)
