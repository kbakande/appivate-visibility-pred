import pandas as pd
import boto3
import joblib

# S3 configuration
BUCKET_NAME = "achlys-model-bucket"
MODEL_KEY = "visibility_model.joblib"
LOCAL_MODEL_PATH = "visibility_model.joblib"


# features used during training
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


def load_model():

    s3 = boto3.client("s3")

    # download model from S3
    s3.download_file(
        BUCKET_NAME,
        MODEL_KEY,
        LOCAL_MODEL_PATH
    )

    # load model with joblib
    model = joblib.load(LOCAL_MODEL_PATH)

    return model


# load model once when API starts
model = load_model()
print('modelll hass runnnnnn')
print(model)
print('after modelll printtt')

def predict(df: pd.DataFrame):

    predictions = []

    for h in range(1, 25):

        input_row = df.copy()
        input_row["horizon"] = h

        input_row = input_row[features + ["horizon"]]

        pred = model.predict(input_row)[0]

        predictions.append(round(float(pred), 1))

    return predictions
