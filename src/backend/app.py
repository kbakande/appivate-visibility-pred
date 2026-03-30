from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from .forecast_visibility import run_forecast

app = FastAPI()


class ModelFeatures(BaseModel):
    visibility: float
    wind_direction: float
    wind_speed: float
    cld_base_ht: float
    msl_pressure: float
    air_temperature: float
    dewpoint: float
    wetb_temp: float
    rltv_hum: float
    stn_pres: float
    snow_depth: float
    hour: float
    month: float
    dayofyear: float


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
    return run_forecast(df)
