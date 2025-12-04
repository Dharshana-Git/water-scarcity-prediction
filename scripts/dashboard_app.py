import streamlit as st
import pandas as pd
import plotly.express as px
import requests
import joblib  # for loading the ML model
import pydeck as pdk
from datetime import date

# Page config
st.set_page_config(page_title="Chennai Water Scarcity Dashboard", layout="wide")

# Load your trained model from the correct directory
@st.cache_resource
def load_model():
    return joblib.load("../models/groundwater_model_xgb.pkl")  # ✅ Updated path

model = load_model()

# Navigation
page = st.sidebar.selectbox("Navigate", ["📊 Main Dashboard", "📍 Location Info", "🗞️ Water News", "🧮 Predict Scarcity"])

# Load Data
@st.cache_data
def load_data():
    return pd.read_csv('../data/predicted_groundwater.csv')

df = load_data()

if page == "📊 Main Dashboard":
    st.title("🌊 Groundwater Level Prediction Dashboard")
    st.markdown("This dashboard shows the predicted groundwater level (m bgl) for Chennai using meteorological, reservoir, and supply data.")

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

    df = df[(df['Date'].dt.date >= selected_range[0]) & (df['Date'].dt.date <= selected_range[1])]

    def classify_level(level):
        if level < 3.0:
            return '🔴 Critical'
        elif level < 5.0:
            return '🟡 Moderate'
        else:
            return '🟢 Safe'

    df['Level_Status'] = df['Predicted_Groundwater_Level'].apply(classify_level)

    st.subheader("📈 Predicted Groundwater Levels Over Time")
    fig = px.line(df, x='Date', y='Predicted_Groundwater_Level', title="Predicted Groundwater Level (m bgl)", markers=True)
    st.plotly_chart(fig, use_container_width=True)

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

    with st.expander("🗂 View Raw Data"):
        st.dataframe(df)

    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=df.to_csv(index=False),
        file_name="filtered_groundwater_data.csv",
        mime='text/csv'
    )

    with st.container():
        st.markdown("### 🔍 Insights Summary")
        st.write(f"- **Date Range:** {selected_range[0]} to {selected_range[1]}")
        st.write(f"- **Average Groundwater Level:** {df['Predicted_Groundwater_Level'].mean():.2f} m bgl")
        st.write(f"- **Groundwater Status Distribution:** {df['Level_Status'].value_counts().to_dict()}")

    st.markdown("---")
    st.markdown("Made with ❤️ by Dharshana and Swetha Angelene | 3rd Year Project | Water Scarcity Prediction 🌱")

elif page == "📍 Location Info":
    st.title("📍 Location Detection & Personalization")

    try:
        geo_key = "b657c5dd7cde73"
        res = requests.get(f"https://ipinfo.io/json?token={geo_key}")
        data = res.json()

        city = data.get("city", "Unknown")
        region = data.get("region", "Unknown")
        country = data.get("country", "Unknown")
        loc = data.get("loc", "0,0")  # Default if missing
        latitude, longitude = map(float, loc.split(','))

        st.markdown(f"### You are likely viewing from: **{city}**, {region}, {country}")
        st.write(f"- IP Address: {data.get('ip', 'N/A')}")
        st.write(f"- Coordinates: Latitude: `{latitude}`, Longitude: `{longitude}`")

        # Display map using pydeck
        st.pydeck_chart(pdk.Deck(
            initial_view_state=pdk.ViewState(
                latitude=latitude,
                longitude=longitude,
                zoom=10,
                pitch=0,
            ),
            layers=[
                pdk.Layer(
                    'ScatterplotLayer',
                    data=[{"position": [longitude, latitude]}],
                    get_position='position',
                    get_color='[200, 30, 0, 160]',
                    get_radius=1000,
                ),
            ],
        ))

    except Exception as e:
        st.error("⚠️ Unable to detect location. Please check your geolocation token or internet connection.")
        st.text(f"Error: {str(e)}")


elif page == "🗞️ Water News":
    st.title("🗞️ Latest News on Water Scarcity")
    try:
        news_key = "pub_d76c107974e04207968a3515c9d9385a"
        url = f"https://newsdata.io/api/1/news?apikey={news_key}&q=chennai+water+scarcity&country=in&language=en"
        response = requests.get(url)
        articles = response.json().get("results", [])

        if not articles:
            st.warning("No recent news found. Try again later.")
        else:
            for article in articles[:5]:
                title = article.get('title')
                link = article.get('link')
                desc = article.get('description', 'No description available.')
                if title and link:
                    st.subheader(title)
                    st.write(desc)
                    st.markdown(f"[Read More]({link})")
                    st.markdown("---")
    except Exception as e:
        st.error(f"⚠️ An error occurred while fetching news: {e}")

elif page == "🧮 Predict Scarcity":
    st.title("💡 Predict Groundwater Scarcity")
    st.markdown("Enter estimated future conditions to predict the groundwater level (m bgl).")

    col1, col2, col3 = st.columns(3)
    with col1:
        prectot = st.number_input("🌧️ Rainfall (mm)", min_value=0.0, max_value=1000.0)
        inflow = st.number_input("📥 Inflow (Mcft/day)", min_value=0.0, max_value=1000.0)
        rh2m = st.number_input("💧 Relative Humidity RH2M (%)", min_value=0.0, max_value=100.0)
    with col2:
        t2m = st.number_input("🌡️ Temperature T2M (°C)", min_value=0.0, max_value=50.0)
        t2m_min = st.number_input("🌡️ T2M Min (°C)", min_value=0.0, max_value=40.0)
        t2m_max = st.number_input("🌡️ T2M Max (°C)", min_value=0.0, max_value=60.0)
    with col3:
        outflow = st.number_input("📤 Outflow (Mcft/day)", min_value=0.0, max_value=1000.0)
        supply = st.number_input("🚰 Water Supplied (LPCD)", min_value=0.0, max_value=500.0)
        area = st.number_input("🗺️ Area Covered (%)", min_value=0.0, max_value=100.0)

    if st.button("🔍 Predict Scarcity Level"):
        try:
            temp_range = t2m_max - t2m_min
            net_flow = inflow - outflow

            input_data = pd.DataFrame({
                'PRECTOTCORR_SUM': [prectot],
                'RH2M': [rh2m],
                'T2M': [t2m],
                'T2M_MAX': [t2m_max],
                'T2M_MIN': [t2m_min],
                'INFLOW (Mcft/day)': [inflow],
                'OUTFLOW (Mcft/day)': [outflow],
                'Temp_Range': [temp_range],
                'Net_Reservoir_Flow': [net_flow]
            })

            prediction = model.predict(input_data)[0]
            st.success(f"✅ Predicted Groundwater Level: **{prediction:.2f} m bgl**")

            if prediction < 3.0:
                st.error("🔴 Critical Scarcity Level")
            elif prediction < 5.0:
                st.warning("🟡 Moderate Scarcity Level")
            else:
                st.success("🟢 Safe Groundwater Level")
        except Exception as e:
            st.error(f"⚠️ Error while predicting: {e}")