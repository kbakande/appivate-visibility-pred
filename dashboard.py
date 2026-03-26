import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Visibility Forecast")
st.title("Visibility Forecaster")

st.markdown("Enter the current Weather Conditions: ")

col1 ,col2, col3 = st.columns(3)
with col1:
    hour = st.number_input("Current Hour (0-23)")
    month =st.number_input("Current Month (0-12)")
    dayofyear =st.number_input("Day of the year (1-365)")
    visibility = st.number_input("Current Visibility ()")
    
  

with col2:
    
    air_temperature = st.number_input("Air Temperature (degrees c)")
    dewpoint = st.number_input("Dewpoint (degreees c)")
    wetb_temp = st.number_input("Wet Bulb Temperature (degrees c)")
    rltv_hum = st.number_input("Relative Humidity (degrees c)")
    snow_depth = st.number_input("Snow Depth (cm)")
    

with col3:
    wind_direction = st.number_input("Wind Direction (degrees)")
    wind_speed = st.number_input("Wind Speed (knots)")
    cld_base_ht = st.number_input("Cloud Base Height (ft)")
    msl_pressure = st.number_input("MSL Pressure (hPa)")
    stn_pres = st.number_input("Station Pressure (hPa)")
    
    

st.divider()

if st.button("24hr Forecast", type="primary"):

    payload = {
        "visibility": visibility,
        "wind_direction": wind_direction,
        "wind_speed":wind_speed,
        "cld_base_ht":cld_base_ht,
        "msl_pressure":msl_pressure,
        "air_temperature":air_temperature,
        "dewpoint": dewpoint,
        "wetb_temp": wetb_temp,
        "rltv_hum": rltv_hum,
        "stn_pres":stn_pres,
        "snow_depth":snow_depth,
        "hour":hour,
        "month": month,
        "dayofyear":dayofyear,
    }

    # response = requests.post("", json = payload)

    # forecast_values = response.json()
    st.divider()
    # example visualisation
    forecast_values = [1,2,3,4,5,6,7]
    if forecast_values:
        df = pd.DataFrame(forecast_values)

        st.line_chart(forecast_values)

        st.table(df)
