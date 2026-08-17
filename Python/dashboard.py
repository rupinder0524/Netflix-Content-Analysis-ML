import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv("Dataset/netflix_titles.csv")
# Page title
st.title("Netflix Content Analysis & Recommendation System")
st.write("Explore Netflix movies and TV shows using Data Analysis and Machine Learning.")
# Basic statistics
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Titles", len(df))
with col2:
    st.metric("Movies", (df["type"] == "Movie").sum())
with col3:
    st.metric("TV Shows", (df["type"] == "TV Show").sum())
# Show dataset
st.subheader("Netflix Dataset")
st.dataframe(df.head(20))