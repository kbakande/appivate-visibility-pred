from streamlit.testing.v1 import AppTest
import pytest
from unittest.mock import patch
import requests
from datetime import date, time


def test_app_runs():
    at = AppTest.from_file("../src/frontend/dashboard.py")

    at.run()
    assert not at.exception
    assert "DWF - PROJECT ACHLYS" in at.markdown[0].value

def test_visibility_input():
    at = AppTest.from_file("../src/frontend/dashboard.py")
    
    at.run()

    at.number_input[0].set_value(1000).run()

    assert at.number_input[0].value == 1000

@patch('requests.post')   
def test_forecast_button(mock_post):
    mock_response = mock_post.return_value
    mock_response.status_code = 200
    mock_response.json.return_value = [1000]*24

    at = AppTest.from_file("../src/frontend/dashboard.py")
    
    at.run()

    at.button[0].click().run()

    mock_post.assert_called_once()

    assert len(at.dataframe[0].value) == 24
    assert len(at.dataframe) == 1

# @patch('requests.post')
# def test_datetime_formatting(mock_post):
#     mock_response = mock_post.return_value
#     mock_response.status_code = 200
#     mock_response.json.return_value = [1000]*24

#     at = AppTest.from_file("../src/frontend/dashboard.py")
    
#     at.run()

#     test_date = date(1997,12,20)
#     test_time = time(3,40)

#     at.date_input[0].set_value(test_date).run()
#     at.time_input[0].set_value(test_time).run()

#     at.button[0].click().run()

#     kwargs = mock_post.call_args[1]

#     payload = kwargs['json']

#     assert payload['month'] == 12
#     assert payload ['hour'] == 3
#     assert payload['dayofyear'] == 354

@patch('requests.post')
def test_timout_error(mock_post):
    mock_post.side_effect = requests.exceptions.Timeout("too long to respond")

    at = AppTest.from_file("../src/frontend/dashboard.py")
    at.run()

    at.button[0].click().run()
    assert len(at.error) > 0
    assert "Timeout Error - The API took too long to respond" in at.error[0].value

@patch('requests.post')
def test_connection_error(mock_post):
    mock_post.side_effect = requests.exceptions.ConnectionError("no connection")

    at = AppTest.from_file("../src/frontend/dashboard.py")
    at.run()

    at.button[0].click().run()
    assert len(at.error) > 0
    assert "Connection Refused, cannot reach the model API. Check that FastApi is running correctly" in at.error[0].value


@patch('requests.post')
def test_unexpected_error(mock_post):
    mock_post.side_effect = Exception

    at = AppTest.from_file("../src/frontend/dashboard.py")
    at.run()

    at.button[0].click().run()

    assert len(at.error) > 0
    assert "Unexpected Error" in at.error[0].value














    



