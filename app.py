
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="AI Customer Feedback Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("data/dashboard/dashboard_reviews.csv")
    df["review_date"] = pd.to_datetime(df["review_date"])
    return df

df = load_data()
classified_df = df[df["churn_risk"].notna()].copy()

# Sidebar navigation
st.sidebar.title("📊 Analytics Dashboard")

page = st.sidebar.radio(
    "Navigate",
    [
        "Customer Experience Overview",
        "Churn Root-Cause Analysis"
    ]
)

# Filters
st.sidebar.divider()
st.sidebar.subheader("Dashboard Filters")

sentiments = sorted(classified_df["sentiment"].dropna().unique())
categories = sorted(classified_df["issue_category"].dropna().unique())

selected_sentiments = st.sidebar.multiselect(
    "Sentiment",
    sentiments,
    default=sentiments
)

selected_categories = st.sidebar.multiselect(
    "Complaint Category",
    categories,
    default=categories
)

filtered = classified_df[
    classified_df["sentiment"].isin(selected_sentiments)
    & classified_df["issue_category"].isin(selected_categories)
].copy()

# Page 1
if page == "Customer Experience Overview":

    st.title("Customer Experience Overview")
    st.caption("Understanding customer sentiment and feedback patterns")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Reviews", f"{len(df):,}")
    c2.metric("AI-Classified Reviews", f"{len(classified_df):,}")
    c3.metric(
        "Classification Coverage",
        f"{len(classified_df) / len(df) * 100:.2f}%"
    )
    c4.metric(
        "Negative Reviews",
        f"{(filtered['sentiment'] == 'Negative').sum():,}"
    )

    st.divider()
    st.subheader("Sentiment Analysis")

    col1, col2 = st.columns(2)

    with col1:
        sentiment_data = filtered["sentiment"].value_counts().reset_index()
        sentiment_data.columns = ["Sentiment", "Reviews"]

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Reviews",
            hole=0.45,
            title="Sentiment Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        category_data = (
            filtered.groupby("issue_category")
            .size()
            .reset_index(name="Reviews")
        )

        fig = px.bar(
            category_data,
            x="issue_category",
            y="Reviews",
            title="Reviews by Complaint Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Monthly Review Trends")

    monthly = (
        filtered.groupby("review_date")
        .size()
        .reset_index(name="Reviews")
    )

    monthly["Month"] = monthly["review_date"].dt.to_period("M").astype(str)

    monthly = (
        monthly.groupby("Month", as_index=False)["Reviews"]
        .sum()
        .sort_values("Month")
    )

    fig = px.line(
        monthly,
        x="Month",
        y="Reviews",
        markers=True,
        title="Monthly Classified Review Trend"
    )
    st.plotly_chart(fig, use_container_width=True)

# Page 2
else:

    st.title("Churn Root-Cause Analysis")
    st.caption("Identifying complaint patterns and AI-estimated churn risk")

    high = (filtered["churn_risk"] == "High").sum()
    medium = (filtered["churn_risk"] == "Medium").sum()
    low = (filtered["churn_risk"] == "Low").sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("High-Risk Reviews", f"{high:,}")
    c2.metric("Medium-Risk Reviews", f"{medium:,}")
    c3.metric("Low-Risk Reviews", f"{low:,}")
    c4.metric(
        "Average Urgency",
        f"{filtered['urgency_score'].mean():.2f}"
        if not filtered.empty else "N/A"
    )

    st.divider()
    st.subheader("Churn Risk Distribution")

    col1, col2 = st.columns(2)

    with col1:
        risk_data = filtered["churn_risk"].value_counts().reset_index()
        risk_data.columns = ["Risk Level", "Reviews"]

        fig = px.pie(
            risk_data,
            names="Risk Level",
            values="Reviews",
            hole=0.45,
            title="AI-Estimated Churn Risk"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        high_data = (
            filtered[filtered["churn_risk"] == "High"]
            .groupby("issue_category")
            .size()
            .reset_index(name="High-Risk Reviews")
        )

        fig = px.bar(
            high_data,
            x="issue_category",
            y="High-Risk Reviews",
            title="High-Risk Reviews by Complaint Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Urgency Analysis")

    urgency_data = (
        filtered.groupby("issue_category")["urgency_score"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        urgency_data,
        x="issue_category",
        y="urgency_score",
        title="Average AI Urgency by Complaint Category"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Churn risk is estimated from review language. "
        "It does not represent verified customer cancellations or actual churn."
    )

st.divider()
st.caption(
    "Data source: Swiggy Google Play reviews | "
    "AI classification coverage: 1,019 of 5,000 reviews (20.38%)."
)
