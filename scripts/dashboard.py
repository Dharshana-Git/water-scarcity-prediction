import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# Page Config
st.set_page_config(page_title="Chennai Water Scarcity Dashboard", layout="wide")

# Title
st.title("🌊 Groundwater Level Prediction Dashboard")
st.markdown("This dashboard shows the predicted groundwater level (m bgl) for Chennai using meteorological, reservoir, and supply data.")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv('../data/predicted_groundwater.csv')
    df['Date'] = pd.to_datetime(df['Date'])  # Ensure Date column is in datetime format
    return df

df = load_data()

# Sidebar Filter
st.sidebar.header("📅 Filter by Date")

min_date = df['Date'].min().date()
max_date = df['Date'].max().date()

selected_range = st.sidebar.slider(
    "Select Date Range",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date)
)

# Filter Data by Date
filtered_df = df[
    (df['Date'].dt.date >= selected_range[0]) & 
    (df['Date'].dt.date <= selected_range[1])
]

# Line Chart
st.subheader("📉 Predicted Groundwater Levels Over Time")
fig = px.line(
    filtered_df, 
    x='Date', 
    y='Predicted_Groundwater_Level', 
    title="Predicted Groundwater Level (m bgl)", 
    markers=True
)
st.plotly_chart(fig, use_container_width=True)

# Expandable Raw Data Section
with st.expander("🗂 View Raw Data"):
    st.dataframe(filtered_df)

# Footer
st.markdown("---")
st.markdown("Made with ❤️ by Dharshana and Swetha Angelene | 3rd Year Project | Water Scarcity Prediction 🌱")
