import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def train_model() -> RandomForestRegressor:

    # load dataset
    df = pd.read_csv("clean_data/hourly-weather-obs-2019-2020-2021.csv")

    # df["datetime"] = pd.date_range(
    #     start="2019-01-01 00:00:00", periods=len(df), freq="H"
    # )

    # df = df.set_index("datetime")

    # create lag features
    # df["vis_lag1"] = df["visibility"].shift(1)
    # df["vis_lag3"] = df["visibility"].shift(3)
    # df["vis_lag6"] = df["visibility"].shift(6)
    # df["vis_lag24"] = df["visibility"].shift(24)

    df = df.dropna()

    # define features and target
    X = df  # .drop(columns=["visibility"])
    y = df["visibility"]

    model = RandomForestRegressor(n_estimators=200,
                                  max_depth=15,
                                  random_state=42)

    model.fit(X, y)

    return model


model = train_model()


def predict(df: pd.DataFrame):
    col_df = pd.read_csv("clean_data/hourly-weather-obs-2019-2020-2021.csv")
    df = df[col_df.columns]
    # generate 24 hour forecast
    future_predictions = []

    # latest observation used to start forecast
    current_features = df.iloc[-1:].copy()

    for _ in range(24):
        pred = model.predict(current_features)[0]
        future_predictions.append(round(float(pred), 1))
    return future_predictions
