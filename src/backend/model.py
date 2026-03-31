import pandas as pd
from sklearn.ensemble import RandomForestRegressor


DATA_PATH = "clean_data/hourly-weather-obs-2019-2020-2021.csv"


def train_model():

    df = pd.read_csv(DATA_PATH)
    df = df.dropna()

    target = "visibility"

    features = [
        "wind_direction",
        "wind_speed",
        "cld_base_ht",
        "visibility",
        "msl_pressure",
        "air_temperature",
        "dewpoint",
        "wetb_temp",
        "rltv_hum",
        "stn_pres",
        "snow_depth",
        "hour",
        "month",
        "dayofyear",
    ]

    X_list = []
    y_list = []

    # create horizon training data
    for h in range(1, 25):

        df_features = df[features].copy()
        df_features["horizon"] = h

        target_future = df[target].shift(-h)

        valid_rows = target_future.dropna().index

        X_list.append(df_features.loc[valid_rows])
        y_list.append(target_future.loc[valid_rows])

    X = pd.concat(X_list, ignore_index=True)
    y = pd.concat(y_list, ignore_index=True)

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=20,
        min_samples_leaf=5,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X, y)

    return model, features


# train once when API starts
model, features = train_model()


def predict(df: pd.DataFrame):

    predictions = []

    for h in range(1, 25):

        input_row = df.copy()
        input_row["horizon"] = h

        input_row = input_row[features + ["horizon"]]

        pred = model.predict(input_row)[0]

        predictions.append(round(float(pred), 1))

    return predictions
