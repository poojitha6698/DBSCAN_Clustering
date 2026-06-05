import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Exploratory Data Analysis")

df = pd.read_csv("artifacts/clustered_data.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

st.subheader("Statistical Summary")
st.dataframe(df.describe())

# Age Distribution
st.subheader("Age Distribution")

fig = px.histogram(
    df,
    x="Age",
    nbins=20
)

st.plotly_chart(fig, use_container_width=True)

# Income Distribution
st.subheader("Income Distribution")

fig = px.histogram(
    df,
    x="Annual Income (k$)"
)

st.plotly_chart(fig, use_container_width=True)

# Spending Score Distribution
st.subheader("Spending Score Distribution")

fig = px.histogram(
    df,
    x="Spending Score (1-100)"
)

st.plotly_chart(fig, use_container_width=True)

# Gender Distribution
if "Gender" in df.columns:

    st.subheader("Gender Distribution")

    fig = px.pie(
        df,
        names="Gender"
    )

    st.plotly_chart(fig, use_container_width=True)

# Correlation Heatmap

st.subheader("Correlation Matrix")

numeric_df = df.select_dtypes(include="number")

fig = px.imshow(
    numeric_df.corr(),
    text_auto=True
)

st.plotly_chart(fig, use_container_width=True)