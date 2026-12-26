
from huggingface_hub import HfApi
import pandas as pd

api = HfApi()

print("Collecting inference provider data...")

models = api.list_models(
    sort="downloads",
    limit=1000,
    expand=[
        "author",
        "downloads",
        "pipeline_tag",
        "inferenceProviderMapping"
    ]
)

rows = []

for model in models:
    providers = model.inference_provider_mapping or []

    live_providers = [
        p.provider for p in providers
        if p.status == "live"
    ]

    rows.append({
        "model_id": model.id,
        "publisher": model.author,
        "category": model.pipeline_tag,
        "downloads": model.downloads,
        "live_provider_count": len(live_providers),
        "live_providers": ", ".join(live_providers)
    })

df = pd.DataFrame(rows)
df["collected_at"] = pd.Timestamp.now(tz="UTC")

df["has_live_provider"] = (
    df["live_provider_count"] > 0
)

df.to_csv("deployment_summary.csv", index=False)

print("\n=== INFERENCE COVERAGE ===")
print(df["has_live_provider"].value_counts())

coverage = df["has_live_provider"].mean() * 100

print(f"\nLive provider coverage: {coverage:.2f}%")

missing = df[
    ~df["has_live_provider"]
].sort_values("downloads", ascending=False)

print("\n=== TOP MODELS WITHOUT LIVE PROVIDERS ===")

print(
    missing[
        ["model_id", "category", "downloads"]
    ].head(15).to_string(index=False)
)

if not df["has_live_provider"].any():
    print("\nWarning: Verify provider metadata before interpreting results.")
