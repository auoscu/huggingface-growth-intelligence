
from huggingface_hub import HfApi
import pandas as pd

api = HfApi()

print("Collecting Hugging Face model data...")

models = api.list_models(
    sort="downloads",
    limit=1000,
    expand=[
        "downloads",
        "likes",
        "pipeline_tag",
        "createdAt",
        "author"
    ]
)

rows = []

for model in models:
    rows.append({
        "model_id": model.id,
        "publisher": model.author,
        "downloads": model.downloads,
        "likes": model.likes,
        "category": model.pipeline_tag,
        "created_at": model.created_at
    })

df = pd.DataFrame(rows)
df["collected_at"] = pd.Timestamp.now(tz="UTC")

df.to_csv("models.csv", index=False)

print(df.head())
print(f"Collected {len(df)} models.")
