
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="HF Growth Intelligence",
    layout="wide",
)

models = pd.read_csv("deployment_summary.csv")
segments = pd.read_csv("segment_summary.csv")
publishers = pd.read_csv("publisher_summary.csv")
candidates = pd.read_csv("opportunity_candidates.csv")

models["category"] = models["category"].fillna(
    "Uncategorized"
)

st.title("Hugging Face Growth Intelligence")
st.caption(
    "Independent growth analytics and GTM case study. "
    "Not affiliated with Hugging Face."
)

st.info(
    "Business objective: identify developer demand, "
    "evaluate inference coverage, and prioritize "
    "potential commercialization opportunities."
)

# Executive KPIs

c1, c2, c3, c4 = st.columns(4)

c1.metric("Models analyzed", f"{len(models):,}")

c2.metric(
    "Recorded downloads",
    f"{models['downloads'].sum() / 1e9:.2f}B"
)

c3.metric(
    "Live provider coverage",
    f"{models['has_live_provider'].mean() * 100:.1f}%"
)

c4.metric(
    "No live provider listed",
    f"{(~models['has_live_provider']).sum():,}"
)

tab1, tab2, tab3, tab4 = st.tabs([
    "Developer Demand",
    "Publisher Landscape",
    "GTM Opportunities",
    "Growth Strategy"
])

with tab1:
    st.subheader("Demand by Model Category")

    top_segments = segments.nlargest(
        10, "total_downloads"
    )

    fig = px.bar(
        top_segments,
        x="total_downloads",
        y="category",
        orientation="h",
        color="coverage_pct",
        color_continuous_scale="Viridis",
        labels={
            "total_downloads": "Recorded downloads",
            "coverage_pct": "Provider coverage (%)"
        }
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        segments,
        use_container_width=True,
        hide_index=True
    )

with tab2:
    st.subheader("Publisher Concentration")

    fig = px.scatter(
        publishers.head(50),
        x="model_count",
        y="total_downloads",
        size="model_count",
        color="top_model_share_pct",
        hover_name="publisher",
        color_continuous_scale="Viridis",
        labels={
            "model_count": "Models in sample",
            "total_downloads": "Recorded downloads",
            "top_model_share_pct": "Top model share (%)"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        publishers.head(20),
        use_container_width=True,
        hide_index=True
    )

with tab3:
    st.subheader("Inference Coverage and Demand")

    fig = px.scatter(
        segments,
        x="coverage_pct",
        y="total_downloads",
        size="model_count",
        hover_name="category",
        color="category",
        labels={
            "coverage_pct": "Provider coverage (%)",
            "total_downloads": "Recorded downloads"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    selected = st.selectbox(
        "Filter opportunity candidates",
        ["All"] + sorted(
            candidates["category"].dropna().unique()
        )
    )

    filtered = candidates.copy()

    if selected != "All":
        filtered = filtered[
            filtered["category"] == selected
        ]

    st.dataframe(
        filtered[
            ["model_id", "publisher",
             "category", "downloads"]
        ].head(30),
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "These are unvalidated candidates, "
        "not confirmed revenue opportunities."
    )

with tab4:
    st.subheader("Executive Recommendations")

    st.markdown("""
    ### 1. Investigate multimodal inference

    **Target segment:** Developers building document processing,
    computer vision, and image understanding applications.

    **Evidence:** Image-text-to-text accounts for approximately
    404.7 million recorded downloads, but only 8.59% of
    sampled models have a listed live inference provider.

    **Proposed action:** Evaluate a managed vision inference
    pilot with selected model publishers.

    **Success metric:** First successful inference rate.

    **Validation required:** Deployment compatibility,
    licensing, customer demand, and serving costs.

    ---

    ### 2. Evaluate lightweight model adoption

    **Target segment:** Startups and developers building
    cost-sensitive language model applications.

    **Evidence:** Text generation has approximately
    290.7 million recorded downloads and 9.09%
    listed live provider coverage in the sample.

    **Proposed action:** Test a curated deployment experience
    for lightweight language models.

    **Success metric:** Activated developers who return
    within 30 days.

    **Validation required:** Demand for hosted versus local
    inference, existing offerings, and unit economics.

    ---

    ### 3. Explore forecasting partnerships

    **Target segment:** Enterprise teams working on demand
    forecasting and business planning.

    **Evidence:** Forecasting accounts for 161.5 million
    downloads, but one model represents 79.68% of
    category demand in the original sample.

    **Proposed action:** Explore a focused publisher
    partnership around current forecasting models.

    **Success metric:** Qualified enterprise pilot adoption.

    **Validation required:** Concentration risk,
    competing deployment options, and model lifecycle.

    """)

    st.warning(
        "All recommendations are independent hypotheses. "
        "Experiments have not been conducted, and no "
        "commercial outcomes are claimed."
    )


st.divider()

st.caption(
    "Methodology: Public Hugging Face API metadata. "
    "Sample restricted to the 1,000 most-downloaded "
    "models. Downloads are not unique users. "
    "Publisher and deployment analyses use separate "
    "collection snapshots. Provider availability "
    "may change. No internal customer or revenue "
    "data was used."
)