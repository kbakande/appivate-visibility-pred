import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import altair as alt

st.set_page_config(page_title="Project Achlys", layout="centered", page_icon="assets/Appivate_pageicon.png")

col_logo, col_title = st.columns([1,2])

with col_logo:
    st.image("assets/Appivate_alt.png", width=500)
tab1,tab2, tab3 = st.tabs(["Homepage", "Forecast", "Model Performance"])

with tab1:
    st.markdown("<h1 style='text-align: center; color: white;'>DWF - PROJECT ACHLYS</h1>", unsafe_allow_html=True, width="stretch")
    st.image("assets/Appivate_logo.png")



    st.markdown("<h2 style='text-align: center; color: white;'>Project Scope</h2>", unsafe_allow_html=True, width="stretch")

    st.markdown("<h4 style='text-align: center; color: white;'>This system provides 24 hour visibility forecasting for flight operations at RAF Brize Norton," \
    " by using Machine Learning models trained on historical data we aim to improve operational safety and efficiency.</h4>", unsafe_allow_html=True, width="stretch")
    st.divider()

    st.markdown("<h3 style='text-align: center; color: white;'>How to Use:</h3>", unsafe_allow_html=True, width="stretch")
    st.write("""
                        1. Nagivate to the 'Forecast' Tab
                        2. Enter the current weather conditions
                        3. Click the 'Run Forecast' Button to generate  24hr forecast of visibility
                        4. View graph and review any cautionary (orange) or minimum (red) values in the data table""")
    



with tab2:
    st.markdown("<h1 style='text-align: center; color: white;'>Visibility Forecaster</h1>", unsafe_allow_html=True, width="stretch")

    st.markdown("Enter the Current Weather Conditions: ")

    col_1, col_2 = st.columns(2)

    with col_1:
        input_date = st.date_input("Date", datetime.now())

    with col_2:
        input_time = st.time_input("Time", datetime.now())

    current_date_and_time = datetime.combine(input_date, input_time)

    visibility = st.number_input("Current Visibility (decametres)")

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

    if st.button("Run Forecast", type="primary"):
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
        try: 
            response = requests.post("http://api:5000/predict", json=payload, timeout=5)

            if response.status_code == 200:

                forecast_values = response.json()

                st.divider()
                # example visualisation

                future_times = []
                for i in range(1, 25):
                    next_hour = current_date_and_time + pd.Timedelta(hours=i)
                    future_times.append(next_hour.strftime("%d %b %H:00"))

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
        # the actual plot of visibilities
                    vis_values = alt.Chart(df).encode(
                        x = alt.X('Time:N', title = "Forecast Time (Next 24 Hours)", sort=None),
                        y=alt.Y("Visibility:Q", title = "Visibility (decametres)", scale = alt.Scale(domainMin=0))
                    )

                    visibility_line = vis_values.mark_line(color="#00d4ff", strokeWidth=3)
                    caution_line = alt.Chart(pd.DataFrame({'y': [1000]})).mark_rule(
                        color='orange',
                        strokeDash=[5,5],
                    ).encode(y='y:Q')
        # plotting caution line at y=1000
                    caution_label = alt.Chart(pd.DataFrame({'y': [1000]})).mark_text(
                        align='left',
                        baseline='bottom',
                        dx=5,
                        text="Caution (1000)",
                        color='orange'

                    ).encode(y='y:Q', x=alt.value(0))
        # plotting min line at y=550
                    min_line = alt.Chart(pd.DataFrame({'y': [550]})).mark_rule(
                        color='red',
                        size=2
                    ).encode(y='y:Q')

                    min_label = alt.Chart(pd.DataFrame({'y': [550]})).mark_text(
                        align='left',
                        baseline='bottom',
                        dx=5,
                        text="Landing Minimum (550)",
                        color='red'

                    ).encode(y='y:Q', x=alt.value(0))

                    st.altair_chart(visibility_line + caution_line + caution_label + min_line + min_label, use_container_width=True)
                    
                
        # highlights table values for caution or min
                    def highlight_safety_warning(row):
                        val = row["Visibility"]
                        if val < 550:
                            return ['background-color: #ff4b4b; color: white']* len(row)
                        elif val < 1000:
                            return ['background-color: #ffa500; color: black']* len(row)
                        else:
                            return['']*len(row)
                    
                    highlighted_df = df.style.apply(highlight_safety_warning, axis=1)
                        

                    st.markdown("Hourly Predicted data")
                    st.dataframe(highlighted_df, hide_index=True)
            else: st.error(f"API error ({response.status_code}): {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Connection Refused, cannot reach the model API. Check that FastApi is running correctly")
        except requests.exceptions.Timeout:
            st.error("Timeout Error - The API took too long to respond")
        except Exception as e:
            st.error(f"Unexpected Error Occured {e}")    
with tab3:
    st.markdown("<h1 style='text-align: center; color: white;'>Model Metrics</h1>", unsafe_allow_html=True, width="stretch")
    st.write("These predictions are being pulled from a Random Forest Machine Learning Model." \
    " This works by creating multiple decision trees then combining the decisions for more accurate results.")
   
    st.subheader("Model $R^2$ Score:")
    st.write("$R^2$ measures how well a model fits observed data, " \
    "representing the proportion of variance in visibility explained by the independent variables.")
    st.write("Current Model $R^2$ Score:")
    st.markdown("<h1 style='text-align: center; color: red;'>0.857</h1>", unsafe_allow_html=True)

    st.divider()
    st.subheader("Mean Absolute Error:")
    st.write("MAE shows, on average, how the predicted visibility is off by.")
    st.write("Current Model MAE:")
    st.markdown("<h1 style='text-align: center; color: red;'>357.38</h1>", unsafe_allow_html=True)

    st.divider()
    st.subheader("Root Mean Squared Error:")
    st.write("RMSE squares the errors before averaging, which penalises large errors, making it sensitive to outliers.")
    st.write("RMSE Scores here")

