import pandas as pd
import numpy as np
from src.data_cleaning import extract_data, transform_data
from unittest.mock import patch

# Tests that day, month, hour columns are created correctly
def test_datatime_features_created():
    data = pd.DataFrame({
        'ob_time': ['2019-12-20 04:00:00', '2019-01-04 00:00:00'],
        'visibility':[4000.0, 5000.0],
        'snow_depth': [0.0, 0.0]
    })

    clean_data = transform_data(data)

    assert 'ob_time' not in clean_data.columns
    assert clean_data['hour'].iloc[0] ==4
    assert clean_data['month'].iloc[0] ==12
    assert clean_data['month'].iloc[1] ==1
    assert clean_data['dayofyear'].iloc[1] ==4

# Tests that all na values are handled as expected
def test_na_handling():
    na_data = pd.DataFrame({
        'ob_time': ['2019-01-01 10:00', '2019-01-02 10:00', '2019-01-03 10:00', '2019-01-04 10:00'],
        'visibility': [5000.0, np.nan, 7000.0, 6000.0],
        'snow_depth': [np.nan, 5.0, 2.0,np.nan],
        'air_temperature': [10.0, 20.0, 30.0, np.nan],
    })

    clean_data = transform_data(na_data)

    assert len(clean_data) == 3
    assert clean_data['snow_depth'].iloc[0] == 0.0
    assert clean_data['snow_depth'].iloc[2] == 0.0

    assert clean_data['air_temperature'].iloc[2] ==20.0

    assert clean_data.isna().sum().sum() == 0


# Tests that the function sucessfully combines multiple files
@patch('src.data_cleaning.pd.read_csv')
def test_extract_data(mock_read_csv):
    mock_read_csv.side_effect = [
        pd.DataFrame({'visibility': [4000.0]}),
        pd.DataFrame({'visibility': [5000.0]})
    ]

    raw_data_df = extract_data(['fake_file1.csv', 'fake_file_2.csv'])

    assert len(raw_data_df) ==2
    assert mock_read_csv.call_count ==2

# Tests that the function handles mising files an returns None
@patch('src.data_cleaning.pd.read_csv')
def test_no_file(mock_read_csv):
    mock_read_csv.side_effect = FileNotFoundError

    raw_df = extract_data(['no_file.csv'])
    
    assert raw_df is None



