import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

# Page config
st.set_page_config(page_title="Chennai Water Scarcity Dashboard", layout="wide")

# Title
st.title("🌊 Groundwater Level Prediction Dashboard")
st.markdown("This dashboard shows the predicted groundwater level (m bgl) for Chennai using meteorological, reservoir, and supply data.")

# Load Data
@st.cache_data
def load_data():
    return pd.read_csv('../data/predicted_groundwater.csv')

df = load_data()

# Sidebar Filters
st.sidebar.header("📅 Filter by Date")
df['Date'] = pd.to_datetime(df['Date'])
min_date = df['Date'].min().date()
max_date = df['Date'].max().date()

selected_range = st.sidebar.slider(
    "Select Date Range",
    min_value=min_date,
    max_value=max_date,
    value=(min_date, max_date)
)

# Filter Data
df = df[(df['Date'].dt.date >= selected_range[0]) & (df['Date'].dt.date <= selected_range[1])]

# Classify Groundwater Levels
def classify_level(level):
    if level < 3.0:
        return '🔴 Critical'
    elif level < 5.0:
        return '🟡 Moderate'
    else:
        return '🟢 Safe'

df['Level_Status'] = df['Predicted_Groundwater_Level'].apply(classify_level)

# Main Line Chart
st.subheader("📈 Predicted Groundwater Levels Over Time")
fig = px.line(df, x='Date', y='Predicted_Groundwater_Level', title="Predicted Groundwater Level (m bgl)", markers=True)
st.plotly_chart(fig, use_container_width=True)

# Gradient Colored Scatter Chart
st.subheader("🌀 Groundwater Levels with Severity Gradient")
fig2 = px.scatter(
    df,
    x='Date',
    y='Predicted_Groundwater_Level',
    color='Predicted_Groundwater_Level',
    color_continuous_scale='Viridis',
    title="Groundwater Levels Colored by Severity"
)
st.plotly_chart(fig2, use_container_width=True)

# Temperature vs Groundwater
st.subheader("🌦️ Temperature vs Groundwater Level")
if 'T2M' in df.columns and 'WaterSupplied_LPD' in df.columns:
    fig3 = px.scatter(
        df,
        x='T2M',
        y='Predicted_Groundwater_Level',
        title="Relationship between Temperature and Groundwater Level",
        color='Predicted_Groundwater_Level',
        size='WaterSupplied_LPD'
    )
    st.plotly_chart(fig3, use_container_width=True)

# Raw Data Table
with st.expander("🗂 View Raw Data"):
    st.dataframe(df)

# Download Button
st.download_button(
    label="📥 Download Filtered Data as CSV",
    data=df.to_csv(index=False),
    file_name="filtered_groundwater_data.csv",
    mime='text/csv'
)

# Insights Summary
with st.container():
    st.markdown("### 🔍 Insights Summary")
    st.write(f"- **Date Range:** {selected_range[0]} to {selected_range[1]}")
    st.write(f"- **Average Groundwater Level:** {df['Predicted_Groundwater_Level'].mean():.2f} m bgl")
    st.write(f"- **Groundwater Status Distribution:** {df['Level_Status'].value_counts().to_dict()}")

# Footer
st.markdown("---")
st.markdown("Made with ❤️ by Dharshana and Swetha Angelene | 3rd Year Project | Water Scarcity Prediction 🌱")
