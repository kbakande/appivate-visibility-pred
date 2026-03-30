import streamlit as st
import requests
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Visibility Forecast", layout="centered")

tab1,tab2 = st.tabs(["Homepage", "Visibility Forecaster"])

with tab1:
    st.title("DWF - Project - Achlys")


    col_left, col_right = st.columns(2)

    with col_left:

        st.subheader("Project Scope")
        st.write("This system provides 24 hour visibility forecasting for flight operations at RAF Brize Norton, by using Machine Learning models trained" \
        " on historical data we aim to improve operational safety and efficiency.")

    with col_right:
        st.subheader("How to Use")
        st.write()



with tab2:
    st.title("Visibility Forecaster")

    st.markdown("Enter the current Weather Conditions: ")

    col_1, col_2 = st.columns(2)

    with col_1:
        input_date = st.date_input("Date", datetime.now())

    with col_2:
        input_time = st.time_input("Time", datetime.now())

    current_date_and_time = datetime.combine(input_date, input_time)

    visibility = st.number_input("Current Visibility (dm)")

    col1, col2 = st.columns(2)
    with col1:

        air_temperature = st.number_input("Air Temperature (degrees c)")
        dewpoint = st.number_input("Dewpoint (degreees c)")
        wetb_temp = st.number_input("Wet Bulb Temperature (degrees c)")
        rltv_hum = st.number_input("Relative Humidity (degrees c)")
        snow_depth = st.number_input("Snow Depth (cm)")


    with col2:
        wind_direction = st.number_input("Wind Direction (degrees)")
        wind_speed = st.number_input("Wind Speed (knots)")
        cld_base_ht = st.number_input("Cloud Base Height (ft)")
        msl_pressure = st.number_input("MSL Pressure (hPa)")
        stn_pres = st.number_input("Station Pressure (hPa)")


    st.divider()

    if st.button("24hr Forecast", type="primary"):
        hour = current_date_and_time.hour
        month = current_date_and_time.month
        dayofyear = current_date_and_time.timetuple().tm_yday

        payload = {
            "visibility": visibility,
            "wind_direction": wind_direction,
            "wind_speed": wind_speed,
            "cld_base_ht": cld_base_ht,
            "msl_pressure": msl_pressure,
            "air_temperature": air_temperature,
            "dewpoint": dewpoint,
            "wetb_temp": wetb_temp,
            "rltv_hum": rltv_hum,
            "stn_pres": stn_pres,
            "snow_depth": snow_depth,
            "hour": hour,
            "month": month,
            "dayofyear": dayofyear,
        }

        response = requests.post("http://api:5000/predict", json=payload)

        forecast_values = response.json()

        st.divider()
        # example visualisation

        future_times = []
        for i in range(1, 25):
            next_hour = current_date_and_time + pd.Timedelta(hours=i)
            future_times.append(next_hour.strftime("%Y-%m-%d %H:00"))

        # forecast_values = [
        #     216.762987,
        #     489.481090,
        #     935.225046,
        #     1249.618147,
        #     1387.148002,
        #     2000.000000,
        #     2100.837462,
        #     2563.827372,
        #     2703.726813,
        #     3000.092826,
        #     3000.278171,
        #     3432.83762,
        #     3874.637362,
        #     4000.000,
        #     4100.73672,
        #     3673.627293,
        #     3783.637282,
        #     3783.637282,
        #     3673.627293,
        #     4100.73672,
        #     4000.000,
        #     4000.000,
        #     3874.637362,
        #     3432.83762,
        # ]

        if forecast_values:

            df = pd.DataFrame({
                "Time": future_times,
                "Visibility": forecast_values
                })

            st.markdown("Forecasted Visibility Trend")
            st.line_chart(
                df.set_index("Time"),
                color="#4B006E",
                x_label="Forecast Time",
                y_label="Visibility (dm)",
            )


            def highlight_safety_warning(row):
                val = row["Visibility"]
                if val < 550:
                    return ['background-color: #ff4b4b; color: white']* len(row)
                else:
                    return['']*len(row)
            
            highlighted_df = df.style.apply(highlight_safety_warning, axis=1)
                

            st.markdown("Hourly Predicted data")
            st.dataframe(highlighted_df, hide_index=True)
