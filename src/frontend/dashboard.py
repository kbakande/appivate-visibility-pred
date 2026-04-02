import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import altair as alt
from pathlib import Path

current_dir = Path(__file__).parent
assets_dir = current_dir/"assets"
st.set_page_config(page_title="Project Achlys", layout="wide", page_icon=str(assets_dir/"Appivate_pageicon.png"))

padding_left, main_col, paddinf_right = st.columns([1,8,1])

with main_col:

    col_logo, col_empty = st.columns([1,4])

    with col_logo:
        st.image(str(assets_dir/"Appivate_alt.png"), width='stretch')

    tab1,tab2, tab3 = st.tabs(["Homepage", "Forecast", "Model Performance"])

    with tab1:
        st.markdown("<h1 style='text-align: center;'>DWF - PROJECT ACHLYS</h1>", unsafe_allow_html=True, width="stretch")

        empty_col, centre_logo, empty_col_2 = st.columns([1,2,1])

        with centre_logo:
            st.image(str(assets_dir/"Appivate_logo.png"), width='stretch')



        st.markdown("<h2 style='text-align: center;'>Project Scope</h2>", unsafe_allow_html=True, width="stretch")

        st.markdown("<h4 style='text-align: center;'>This system provides 24 hour visibility forecasting for flight operations at RAF Brize Norton," \
        " by using Machine Learning models trained on historical data we aim to improve operational safety and efficiency.</h4>", unsafe_allow_html=True, width="stretch")
        st.divider()

        st.markdown("<h3 style='text-align: center;'>How to Use:</h3>", unsafe_allow_html=True)

        st.markdown("""
        <div style='display: flex; justify-content: center;'>
            <div style='text-align: left;'>
                <ol>
                    <li>Navigate to the 'Forecast' Tab</li>
                    <li>Enter the current weather conditions</li>
                    <li>Click the 'Run Forecast' Button to generate  24hr forecast of visibility</li>
                    <li>View graph and review any cautionary (orange) or minimum (red) values in the data table</li>
                </ol>
            </div>
        </div>
        """, unsafe_allow_html=True)
        



    with tab2:
        st.markdown("<h1 style='text-align: center;'>Visibility Forecaster</h1>", unsafe_allow_html=True, width="stretch")

        st.markdown("Enter the Current Weather Conditions: ")

        col_1, col_2 = st.columns(2)

        with col_1:
            input_date = st.date_input("Date", datetime.now())

        with col_2:
            input_time = st.time_input("Time", datetime.now())

        current_date_and_time = datetime.combine(input_date, input_time)

        visibility = st.number_input("Current Visibility (decametres)", min_value=0.0)

        col1, col2 = st.columns(2)
        with col1:

            air_temperature = st.number_input("Air Temperature (degrees c)")
            dewpoint = st.number_input("Dewpoint (degrees c)")
            wetb_temp = st.number_input("Wet Bulb Temperature (degrees c)")
            rltv_hum = st.number_input("Relative Humidity (%)", min_value=0.0, max_value=100.0)
            snow_depth = st.number_input("Snow Depth (cm)", min_value=0.0)


        with col2:
            wind_direction = st.number_input("Wind Direction (degrees)", min_value=0.0, max_value=360.0)
            wind_speed = st.number_input("Wind Speed (knots)", min_value=0.0)
            cld_base_ht = st.number_input("Cloud Base Height (decametres)", min_value=0.0)
            msl_pressure = st.number_input("MSL Pressure (hPa)", min_value=0.0)
            stn_pres = st.number_input("Station Pressure (hPa)", min_value=0.0)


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
                response = requests.post("http://172.17.0.1:8000/predict", json=payload, timeout=5)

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

                        st.markdown("### Forecasted Visibility Trend")
            # the actual plot of visibilities
                        vis_values = alt.Chart(df).encode(
                            x = alt.X('Time:N', title = "Forecast Time (Next 24 Hours)", sort=None, 
                                      axis=alt.Axis(labelAngle=-45)),
                            y=alt.Y("Visibility:Q", title = "Visibility (decametres)", scale = alt.Scale(domainMin=0),
                                    axis=alt.Axis(gridColor='#172a45')),
                            tooltip=[alt.Tooltip('Time:N', title='Time'),
                                     alt.Tooltip('Visibility:Q', title='Visibility (decameters)')]
                        )

                        visibility_line = vis_values.mark_line(color="#00d4ff", strokeWidth=3)
                        visibility_points = vis_values.mark_circle(
                            color="#e6f1ff",
                            size=60,
                            opacity=0.5,
                        )
                        caution_line = alt.Chart(pd.DataFrame({'y': [1000]})).mark_rule(
                            color='#ffa500',
                            strokeDash=[5,5],
                            strokeWidth=2
                        ).encode(y='y:Q')
            # plotting caution line at y=1000
                        caution_label = alt.Chart(pd.DataFrame({'y': [1000]})).mark_text(
                            align='left',
                            baseline='bottom',
                            dx=5,
                            dy=-5,
                            text="Caution (1000)",
                            color='#ffa500',
                            fontWeight='bold'

                        ).encode(y='y:Q', x=alt.value(0))
            # plotting min line at y=550
                        min_line = alt.Chart(pd.DataFrame({'y': [550]})).mark_rule(
                            color='#ff4b4b',
                            strokeDash=[5,5],
                            size=2,
                        ).encode(y='y:Q')

                        min_label = alt.Chart(pd.DataFrame({'y': [550]})).mark_text(
                            align='left',
                            baseline='bottom',
                            dx=5,
                            dy=-5,
                            text="Landing Minimum (550)",
                            color='#ff4b4b',
                            fontWeight='bold'

                        ).encode(y='y:Q', x=alt.value(0))

                        st.altair_chart(visibility_line + visibility_points + caution_line + caution_label + min_line + min_label, use_container_width=True)
                        
                    
            # highlights table values for caution or min
                        def highlight_safety_warning(row):
                            val = row["Visibility"]
                            if val < 550:
                                return ['background-color: #ff4b4b; color: white']* len(row)
                            elif val < 1000:
                                return ['background-color: #ffa500; color: black']* len(row)
                            else:
                                return['']*len(row)
                        
                        highlighted_df = df.style.apply(highlight_safety_warning, axis=1).format({"Visibility": "{:.2f}"})
            
                            

                        st.markdown("### Hourly Predicted data")
                        st.dataframe(highlighted_df, hide_index=True, width='stretch')
                else: st.error(f"API error ({response.status_code}): {response.text}")
            except requests.exceptions.ConnectionError:
                st.error("Connection Refused, cannot reach the model API. Check that FastApi is running correctly")
            except requests.exceptions.Timeout:
                st.error("Timeout Error - The API took too long to respond")
            except Exception as e:
                st.error(f"Unexpected Error Occured {e}")    
    with tab3:
        st.markdown("<h1 style='text-align: center;'>Model Metrics</h1>", unsafe_allow_html=True)
        st.markdown("<h1 style='text-align: center; font-size: 1.5rem;'>These predictions are being pulled from a Random Forest Machine Learning Model." \
        " This works by creating multiple decision trees then combining the decisions for more accurate results.</h1>", unsafe_allow_html=True)
    
        st.subheader("Model $R^2$ Score:")
        st.write("$R^2$ measures how well a model fits observed data, " \
        "representing the proportion of variance in visibility explained by the independent variables.")
        st.write("Current Model $R^2$ Score:")
        st.markdown("<h1 style='text-align: center; color: #ff4b4b; font-size: 4rem; margin-top: -20px;'>0.857</h1>", unsafe_allow_html=True)

        st.divider()
        st.subheader("Mean Absolute Error:")
        st.write("MAE shows, on average, how much the predicted visibility is off by.")
        st.write("Current Model MAE:")
        st.markdown("<h1 style='text-align: center; color: #ff4b4b; font-size: 4rem; margin-top: -20px;'>357.38</h1>", unsafe_allow_html=True)

        # st.divider()
        # st.subheader("Root Mean Squared Error:")
        # st.write("RMSE squares the errors before averaging, which penalises large errors, making it sensitive to outliers.")
        # st.write("RMSE Scores here")

