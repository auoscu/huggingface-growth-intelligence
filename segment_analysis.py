
import pandas as pd

df = pd.read_csv("deployment_summary.csv")

df["category"] = df["category"].fillna("Uncategorized")

df["format_review_flag"] = df["model_id"].str.contains(
    r"gguf|coreml|mlx|onnx|gptq|awq",
    case=False,
    regex=True,
    na=False
)

df["no_live_provider"] = ~df["has_live_provider"]

df["no_live_provider_downloads"] = df["downloads"].where(
    df["no_live_provider"], 0
)

summary = df.groupby("category").agg(
    model_count=("model_id", "count"),
    hosted_models=("has_live_provider", "sum"),
    total_downloads=("downloads", "sum"),
    no_live_provider_downloads=(
        "no_live_provider_downloads", "sum"
    )
).reset_index()

summary["coverage_pct"] = (
    summary["hosted_models"]
    / summary["model_count"] * 100
).round(2)

summary["no_live_provider_download_share"] = (
    summary["no_live_provider_downloads"]
    / summary["total_downloads"] * 100
).round(2)

summary = summary.sort_values(
    "no_live_provider_downloads",
    ascending=False
)

print("\n=== CATEGORY DEPLOYMENT COVERAGE ===")
print(summary.head(12).to_string(index=False))

candidates = df[
    df["no_live_provider"]
    & ~df["format_review_flag"]
].sort_values("downloads", ascending=False)

print("\n=== CANDIDATES FOR FURTHER RESEARCH ===")
print(
    candidates[
        ["model_id", "publisher", "category", "downloads"]
    ].head(15).to_string(index=False)
)

summary.to_csv("segment_summary.csv", index=False)
candidates.to_csv("opportunity_candidates.csv", index=False)
