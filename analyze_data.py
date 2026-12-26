
import pandas as pd

df = pd.read_csv("models.csv")

print("\n=== DATASET OVERVIEW ===")
print(f"Total models: {len(df):,}")
print(f"Unique publishers: {df['publisher'].nunique():,}")
print(f"Total recorded downloads: {df['downloads'].sum():,}")

print("\n=== MISSING VALUES ===")
print(df.isna().sum())

df["category"] = df["category"].fillna("Uncategorized")

category_summary = df.groupby("category").agg(
    model_count=("model_id", "count"),
    total_downloads=("downloads", "sum"),
    avg_downloads=("downloads", "mean"),
    total_likes=("likes", "sum")
).reset_index()

category_summary["download_share_pct"] = (
    category_summary["total_downloads"]
    / df["downloads"].sum() * 100
).round(2)

category_summary = category_summary.sort_values(
    "total_downloads", ascending=False
)

print("\n=== TOP 10 MODEL CATEGORIES ===")
print(category_summary.head(10).to_string(index=False))

category_summary.to_csv("category_summary.csv", index=False)
