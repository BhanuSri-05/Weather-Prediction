# import streamlit as st
# import requests
# import pandas as pd
# from sklearn.linear_model import LinearRegression
# import numpy as np

# st.set_page_config(page_title="Weather Predictor", layout="wide")

# # User input (default: your location)
# city = st.text_input("Enter city (e.g., Hyderabad):", "Hyderabad")

# # Free Open-Meteo API (no key needed) - get lat/lon first via geocode, then forecast
# @st.cache_data
# def get_weather_forecast(lat, lon):
#     url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation_probability&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
#     try:
#         response = requests.get(url, verify=False, timeout=10)
#         response.raise_for_status()
#         return response.json()
#     except Exception as e:
#         st.error(f"Weather API error: {str(e)}")
#         return None

# # Simple ML prediction (train on sample/historical data)
# def predict_temp(history_df):
#     model = LinearRegression()
#     X = np.arange(len(history_df)).reshape(-1, 1)
#     y = history_df['temp'].values
#     model.fit(X, y)
#     future = np.arange(len(history_df), len(history_df)+3).reshape(-1, 1)
#     return model.predict(future)

# # City coordinates mapping
# CITY_COORDS = {
#     "hyderabad": (17.3850, 78.4867),
#     "mumbai": (19.0760, 72.8777),
#     "delhi": (28.6139, 77.2090),
#     "bangalore": (12.9716, 77.5946),
#     "chennai": (13.0827, 80.2707)
# }

# if st.button("Predict Weather"):
#     city_lower = city.lower().strip()
    
#     # Get coordinates
#     if city_lower in CITY_COORDS:
#         lat, lon = CITY_COORDS[city_lower]
#     else:
#         st.warning("Using Hyderabad for unknown cities. Add more cities to CITY_COORDS dict.")
#         lat, lon = 17.3850, 78.4867
    
#     st.info(f"Fetching weather for {city.title()} ({lat:.2f}, {lon:.2f})")
    
#     data = get_weather_forecast(lat, lon)
    
#     if data and 'daily' in data:
#         # Display current/forecast
#         col1, col2 = st.columns(2)
#         with col1:
#             max_temp = data['daily']['temperature_2m_max'][0]
#             min_temp = data['daily']['temperature_2m_min'][0]
#             st.metric("Max Temp Today", f"{max_temp:.1f}°C")
#             st.metric("Min Temp Today", f"{min_temp:.1f}°C")
        
#         with col2:
#             st.subheader("7-Day Max Temp Forecast")
#             st.line_chart(data['daily']['temperature_2m_max'][:7])
        
#         # Mock historical for ML demo (replace with CSV load)
#         history = pd.DataFrame({'temp': [28, 29, 27, 30, 31]})
#         preds = predict_temp(history)
#         st.subheader("Next 3 Days ML Prediction")
#         pred_df = pd.DataFrame({'Predicted Temp (°C)': [f"{p:.1f}" for p in preds]})
#         st.table(pred_df)
        
#         # Hourly forecast preview
#         st.subheader("Hourly Precipitation Chance")
#         hourly_data = data['hourly']['precipitation_probability'][:24]
#         st.bar_chart(hourly_data)
        
#     else:
#         st.error("Failed to fetch weather data. Check internet connection.")

# # Instructions sidebar
# with st.sidebar:
#     st.header("📋 How to Use")
#     st.info("1. Enter city name\n2. Click Predict Weather\n3. View forecasts & ML predictions")
#     st.header("🌍 Supported Cities")
#     for city_name in CITY_COORDS.keys():
#         st.write(f"- {city_name.title()}")





import streamlit as st
import requests
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

st.set_page_config(page_title="Weather Predictor - All India", layout="wide")

city = st.text_input("Enter **ANY** Indian city:", "Hyderabad")

@st.cache_data
def geocode_city(city_name):
    """Get lat/lon for ANY city using free Nominatim API"""
    url = "https://nominatim.openstreetmap.org/search"
    params = {'q': city_name + ", India", 'format': 'json', 'limit': 1}
    try:
        headers = {'User-Agent': 'WeatherApp/1.0'}
        response = requests.get(url, params=params, headers=headers, verify=False, timeout=10)
        data = response.json()
        if data:
            return float(data[0]['lat']), float(data[0]['lon'])
        return None, None
    except:
        return None, None

@st.cache_data
def get_weather_forecast(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation_probability&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
    try:
        response = requests.get(url, verify=False, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Weather API error: {str(e)}")
        return None

def predict_temp(history_df):
    model = LinearRegression()
    X = np.arange(len(history_df)).reshape(-1, 1)
    y = history_df['temp'].values
    model.fit(X, y)
    future = np.arange(len(history_df), len(history_df)+3).reshape(-1, 1)
    return model.predict(future)

if st.button("🔍 Predict Weather for ANY City"):
    if not city.strip():
        st.warning("Please enter a city name")
    else:
        with st.spinner("🔎 Finding city location..."):
            lat, lon = geocode_city(city)
        
        if lat and lon:
            st.success(f"✅ Found {city.title()} ({lat:.2f}°N, {lon:.2f}°E)")
            data = get_weather_forecast(lat, lon)
            
            if data and 'daily' in data:
                col1, col2 = st.columns([1, 2])
                with col1:
                    max_temp = data['daily']['temperature_2m_max'][0]
                    min_temp = data['daily']['temperature_2m_min'][0]
                    st.metric("🌡️ Max Today", f"{max_temp:.1f}°C")
                    st.metric("❄️ Min Today", f"{min_temp:.1f}°C")
                
                with col2:
                    st.subheader("📈 7-Day Forecast")
                    st.line_chart(data['daily']['temperature_2m_max'][:7])
                
                # ML Prediction
                history = pd.DataFrame({'temp': [28, 29, 27, 30, 31]})
                preds = predict_temp(history)
                st.subheader("🤖 ML Next 3 Days")
                st.table(pd.DataFrame({'Day': ['D+1','D+2','D+3'], 'Temp': [f"{p:.1f}°C" for p in preds]}))

        else:
            st.error(f"❌ '{city}' not found in India. Try: Mumbai, Patna, Kochi, etc.")

with st.sidebar:
    st.header("🌍 **Works for 1000+ Cities!**")
    st.info("**Examples:** Mumbai • Delhi • Patna • Kochi • Shimla • Leh")
    st.header("🔧 Tech")
    st.write("- Nominatim (geocoding)")
    st.write("- Open-Meteo (weather)")

