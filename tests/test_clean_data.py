import pandas as pd
import numpy as np
from src.data_cleaning import extract_data, transform_data, validate_data
from unittest.mock import patch
import pytest


# Tests that day, month, hour columns are created correctly
def test_datatime_features_created():
    data = pd.DataFrame(
        {
            "ob_time": ["2019-12-20 04:00:00", "2019-01-04 00:00:00"],
            "visibility": [4000.0, 5000.0],
            "snow_depth": [0.0, 0.0],
        }
    )

    clean_data = transform_data(data)

    assert "ob_time" not in clean_data.columns
    assert clean_data["hour"].iloc[0] == 4
    assert clean_data["month"].iloc[0] == 12
    assert clean_data["month"].iloc[1] == 1
    assert clean_data["dayofyear"].iloc[1] == 4


# Tests that all na values are handled as expected
def test_na_handling():
    na_data = pd.DataFrame(
        {
            "ob_time": [
                "2019-01-01 10:00",
                "2019-01-02 10:00",
                "2019-01-03 10:00",
                "2019-01-04 10:00",
            ],
            "visibility": [5000.0, np.nan, 7000.0, 6000.0],
            "snow_depth": [np.nan, 5.0, 2.0, np.nan],
            "air_temperature": [10.0, 20.0, 30.0, np.nan],
        }
    )

    clean_data = transform_data(na_data)

    assert len(clean_data) == 3
    assert clean_data["snow_depth"].iloc[0] == 0.0
    assert clean_data["snow_depth"].iloc[2] == 0.0

    assert clean_data["air_temperature"].iloc[2] == 20.0

    assert clean_data.isna().sum().sum() == 0


# Tests that the function sucessfully combines multiple files
@patch("src.data_cleaning.pd.read_csv")
def test_extract_data(mock_read_csv):
    mock_read_csv.side_effect = [
        pd.DataFrame({"visibility": [4000.0]}),
        pd.DataFrame({"visibility": [5000.0]}),
    ]

    raw_data_df = extract_data(["fake_file1.csv", "fake_file_2.csv"])

    assert len(raw_data_df) == 2
    assert mock_read_csv.call_count == 2


# Tests that the function handles mising files an returns None
@patch("src.data_cleaning.pd.read_csv")
def test_no_file(mock_read_csv):
    mock_read_csv.side_effect = FileNotFoundError

    raw_df = extract_data(["no_file.csv"])

    assert raw_df is None


# tests for when there are missing columns
def test_validate_columns():
    wrong_columns = pd.DataFrame(
        {"ob_time": ["2019-01-01- 09:00"], "wind_direction": [180.0]}
    )

    with pytest.raises(ValueError):
        validate_data(wrong_columns)


# tests for incorrect negatives
def test_validation_negatives():
    negative_data = pd.DataFrame(
        {
            "ob_time": ["2019-01-01- 09:00"],
            "wind_direction": [180.0],
            "wind_speed": [-10.0],
            "cld_base_ht": [1000.0],
            "visibility": [5000.0],
            "msl_pressure": [1014.0],
            "air_temperature": [15.0],
            "dewpoint": [10.0],
            "wetb_temp": [12.0],
            "rltv_hum": [80.0],
            "stn_pres": [1000.0],
            "snow_depth": [0.0],
        }
    )

    with pytest.raises(ValueError):
        validate_data(negative_data)


# tests for correct columns


def test_validate_columns_correct():

    good_data = pd.DataFrame(
        {
            "ob_time": ["2019-01-01- 09:00"],
            "wind_direction": [180.0],
            "wind_speed": [10.0],
            "cld_base_ht": [1000.0],
            "visibility": [5000.0],
            "msl_pressure": [1014.0],
            "air_temperature": [15.0],
            "dewpoint": [10.0],
            "wetb_temp": [12.0],
            "rltv_hum": [80.0],
            "stn_pres": [1000.0],
            "snow_depth": [0.0],
        }
    )

    result = validate_data(good_data)

    assert result is True


# tests script handles random string dates well
def test_incorrect_date():
    bad_date_data = pd.DataFrame(
        {
            "ob_time": ["2019-01-01- 09:00", "hjabciacj"],
            "wind_direction": [180.0, 170.0],
            "wind_speed": [10.0, 11.0],
            "cld_base_ht": [1000.0, 1200.0],
            "visibility": [5000.0, 4000.0],
            "msl_pressure": [1014.0, 1200.0],
            "air_temperature": [15.0, 14.0],
            "dewpoint": [10.0, 6.0],
            "wetb_temp": [12.0, 8.0],
            "rltv_hum": [80.0, 55.0],
            "stn_pres": [1000.0, 1001.0],
            "snow_depth": [0.0, 2.0],
        }
    )

    clean_data = transform_data(bad_date_data)

    assert len(clean_data) == 1

    assert clean_data["hour"].iloc[0] == 9
