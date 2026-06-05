import streamlit as st

st.set_page_config(
    page_title="DBSCAN Customer Segmentation",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Segmentation Using DBSCAN")

st.markdown("""
### Project Overview

This project uses DBSCAN clustering to segment customers based on:

- Age
- Annual Income
- Spending Score

### ML Pipeline

✔ Data Ingestion

✔ Data Transformation

✔ DBSCAN Clustering

✔ Cluster Visualization

✔ EDA Dashboard

✔ Streamlit Deployment
""")