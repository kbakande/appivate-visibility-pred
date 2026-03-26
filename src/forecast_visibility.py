import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def run_forecast():

    # load dataset
    df = pd.read_csv("clean_data/hourly-weather-obs-2019-2020-2021.csv")

    df["datetime"] = pd.date_range(
        start="2019-01-01 00:00:00",
        periods=len(df),
        freq="H"
    )

    df = df.set_index("datetime")

    # create lag features
    df["vis_lag1"] = df["visibility"].shift(1)
    df["vis_lag3"] = df["visibility"].shift(3)
    df["vis_lag6"] = df["visibility"].shift(6)
    df["vis_lag24"] = df["visibility"].shift(24)

    df = df.dropna()

    # define features and target
    X = df.drop(columns=["visibility"])
    y = df["visibility"]

    # train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        shuffle=False
    )

    # train model
    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=15,
        random_state=42
    )

    model.fit(X_train, y_train)

    # evaluate model
    y_pred_test = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    r2 = r2_score(y_test, y_pred_test)

    print("Model Performance")
    print("-----------------")
    print(f"MAE:  {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R²:   {r2:.3f}")

    # generate 24 hour forecast
    future_predictions = []

    # latest observation used to start forecast
    current_features = X.iloc[-1:].copy()

    for _ in range(24):

        pred = model.predict(current_features)[0]

        future_predictions.append(round(float(pred), 1))

        # update lag features (simulate time moving forward)
        current_features["vis_lag24"] = current_features["vis_lag6"]
        current_features["vis_lag6"] = current_features["vis_lag3"]
        current_features["vis_lag3"] = current_features["vis_lag1"]
        current_features["vis_lag1"] = pred

    # current time
    now = pd.Timestamp.now().floor("H").to_pydatetime()

    # timestamps for next 24 hours
    future_times = pd.date_range(
        start=now + pd.Timedelta(hours=1),
        periods=24,
        freq="H"
    )

    # build forecast dataframe
    forecast_df = pd.DataFrame(
        {"predicted_visibility": future_predictions},
        index=future_times
    )

    # last 24 hours observations
    recent_actual = df["visibility"].iloc[-24:].copy()

    recent_actual.index = pd.date_range(
        end=now,
        periods=24,
        freq="H"
    )

    print(forecast_df.head())

    # plot results
    plt.figure(figsize=(12, 6))

    plt.plot(recent_actual.index, recent_actual.to_numpy(), label="Actual Visibility")

    plt.plot(
        forecast_df.index,
        forecast_df["predicted_visibility"],
        label="Predicted Visibility",
        color="orange"
    )

    plt.axvline(mdates.date2num(now), linestyle="--", color="black", label="Forecast Start")  # type: ignore

    plt.axhline(1000, linestyle="--", color="orange", label="1000m caution")
    plt.axhline(550, linestyle="--", color="red", label="550m landing minimum")

    plt.xlim(recent_actual.index[0], forecast_df.index[-1])

    plt.title("Visibility Forecast (Next 24 Hours)")
    plt.xlabel("Time")
    plt.ylabel("Visibility")

    plt.legend()
    plt.show()

    # return forecast values for API usage
    return future_predictions


if __name__ == "__main__":
    run_forecast()