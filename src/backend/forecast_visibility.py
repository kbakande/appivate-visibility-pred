import pandas as pd
from .model import predict


def run_forecast(input_df: pd.DataFrame):

    predictions = predict(input_df)

    return predictions

