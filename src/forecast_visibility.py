import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def run_forecast(input_df):

    # load dataset
    df = pd.read_csv("clean_data/hourly-weather-obs-2019-2020-2021.csv")

    df["datetime"] = pd.date_range(
        start="2019-01-01 00:00:00",
        periods=len(df),
        freq="h"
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

    # get last visibility observations from dataset
    vis_lag1 = df["visibility"].iloc[-1]
    vis_lag3 = df["visibility"].iloc[-3]
    vis_lag6 = df["visibility"].iloc[-6]
    vis_lag24 = df["visibility"].iloc[-24]
    
    # add lag values to the input features
    current_features = input_df.copy()
    
    current_features["vis_lag1"] = vis_lag1
    current_features["vis_lag3"] = vis_lag3
    current_features["vis_lag6"] = vis_lag6
    current_features["vis_lag24"] = vis_lag24

    for _ in range(24):

        pred = model.predict(current_features)[0]

        future_predictions.append(round(float(pred), 1))

        # update lag features (simulate time moving forward)
        current_features["vis_lag24"] = current_features["vis_lag6"]
        current_features["vis_lag6"] = current_features["vis_lag3"]
        current_features["vis_lag3"] = current_features["vis_lag1"]
        current_features["vis_lag1"] = pred

    return future_predictions