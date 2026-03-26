from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from model import predict

app = FastAPI()


class ModelFeatures(BaseModel):
    visibility: float = 0.0
    wind_direction: float = 0.0
    wind_speed: float = 0.0
    cld_base_ht: float = 0.0
    msl_pressure: float = 0.0
    air_temperature: float = 0.0
    dewpoint: float = 0.0
    wetb_temp: float = 0.0
    rltv_hum: float = 0.0
    stn_pres: float = 0.0
    snow_depth: float = 0.0
    hour: float = 0.0
    month: float = 0.0
    dayofyear: float = 0.0


@app.get("/")
def root():
    return {"message": "API is running"}


@app.get("/health")
def health():
    return {"message": "API is healthy!"}


@app.post("/predict")
def create_item(Model: ModelFeatures):
    keys = Model.model_json_schema()["properties"].keys()
    vals = {}

    for key in keys:
        vals[key] = [getattr(Model, key)]

    df = pd.DataFrame.from_dict(vals)
    return predict(df)
