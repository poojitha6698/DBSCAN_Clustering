import streamlit as st
import pandas as pd

st.title("🔍 Customer Explorer")

df = pd.read_csv("artifacts/clustered_data.csv")

cluster = st.selectbox(
    "Select Cluster",
    sorted(df["Cluster"].unique())
)

filtered_df = df[df["Cluster"] == cluster]

st.write(
    f"Customers in Cluster {cluster}"
)

st.dataframe(filtered_df)