# Technical Methodology

## Data Pipeline

| Script | Purpose | Output |
|---|---|---|
| collect_data.py | Collect public model metadata | models.csv |
| analyze_data.py | Identify category demand | category_summary.csv |
| opportunity_analysis.py | Evaluate demand concentration | opportunity_summary.csv |
| publisher_analysis.py | Segment model publishers | publisher_summary.csv |
| deployment_analysis.py | Investigate inference coverage | deployment_summary.csv |
| segment_analysis.py | Screen potential opportunities | segment_summary.csv, opportunity_candidates.csv |
| dashboard.py | Visualize findings and strategy | Interactive dashboard |

## Metric Definitions

- Recorded downloads: download counts reported by the Hub API.
- Category download share: category downloads divided by sample downloads.
- Top model share: leading model downloads divided by category or publisher downloads.
- Provider coverage: percentage of sampled models with a listed live inference provider.
- Opportunity candidates: models without listed live providers after preliminary format screening.

## Sampling

The analysis uses the 1,000 most-downloaded models returned
at collection time. It is not a random or representative
sample of the complete Hugging Face ecosystem.

Initial collection occurred on December 25, 2026 Pacific Time.

Separate API requests may produce different snapshots.
Reproducing the pipeline later may yield different results.

## Data Quality

The original sample contained 136 records with missing
category information. These were retained as Uncategorized.

Download counts do not represent unique customers, paying
users, or confirmed demand for managed services.

## Opportunity Screening

Repository name patterns were used as a preliminary flag
for format-specific models requiring further investigation.

This heuristic does not establish technical compatibility,
commercial feasibility, or actual willingness to pay.

## Reproducibility

Raw CSV files are excluded from version control pending
verification of redistribution permissions.

All collection and analysis scripts are included so the
datasets can be regenerated using the public API.

No API secrets, paid inference calls, or private company
data are required by the current pipeline.
