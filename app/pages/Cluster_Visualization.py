import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🎯 DBSCAN Cluster Visualization")

df = pd.read_csv("artifacts/clustered_data.csv")

st.subheader("Income vs Spending Score")

fig = px.scatter(
    df,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    color="Cluster",
    size="Age",
    hover_data=["Age"]
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Age vs Spending Score")

fig = px.scatter(
    df,
    x="Age",
    y="Spending Score (1-100)",
    color="Cluster"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Cluster Distribution")

cluster_counts = (
    df["Cluster"]
    .value_counts()
    .reset_index()
)

cluster_counts.columns = ["Cluster", "Count"]

fig = px.bar(
    cluster_counts,
    x="Cluster",
    y="Count"
)

st.plotly_chart(fig, use_container_width=True)