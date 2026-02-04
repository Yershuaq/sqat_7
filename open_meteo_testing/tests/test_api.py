import requests
import pytest

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def test_1_current_weather():
    assert requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "current_weather": "true"}).status_code == 200

def test_2_daily_forecast():
    res = requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "daily": "temperature_2m_max"}).json()
    assert "daily" in res

def test_3_timezone_auto():
    assert requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "timezone": "auto"}).status_code == 200

def test_4_fahrenheit_unit():
    res = requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "temperature_unit": "fahrenheit", "current_weather": "true"}).json()
    assert res["current_weather_units"]["temperature"] == "°F"

def test_5_windspeed_unit():
    assert requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "wind_speed_unit": "ms"}).status_code == 200

def test_6_content_type_header():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 0}).headers["Content-Type"] == "application/json; charset=utf-8"

def test_7_past_days_range():
    assert requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "past_days": 2, "daily": "temperature_2m_max"}).status_code == 200

def test_8_json_structure():
    res = requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4}).json()
    assert all(k in res for k in ("latitude", "longitude", "generationtime_ms"))

def test_9_elevation_calculation():
    assert requests.get(BASE_URL, params={"latitude": 52.5, "longitude": 13.4, "elevation": "nan"}).status_code == 200

def test_10_accept_header():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 0}, headers={"Accept": "application/json"}).status_code == 200

def test_11_missing_longitude():
    assert requests.get(BASE_URL, params={"latitude": 52.5}).status_code == 400

def test_12_invalid_lat_type():
    assert requests.get(BASE_URL, params={"latitude": "string_here", "longitude": 13.4}).status_code == 400

def test_13_out_of_range_lat():
    assert requests.get(BASE_URL, params={"latitude": 150, "longitude": 13.4}).status_code == 400

def test_14_invalid_path():
    assert requests.get("https://api.open-meteo.com/v1/invalid_endpoint").status_code == 404

def test_15_unsupported_method_delete():
    assert requests.delete(BASE_URL).status_code in [400, 404, 405]

def test_16_invalid_date_format():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 0, "start_date": "invalid-date"}).status_code == 400

def test_17_zero_coords():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 0}).status_code == 200

def test_18_extreme_longitude_boundary():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 500}).status_code == 400

def test_19_max_longitude_valid():
    assert requests.get(BASE_URL, params={"latitude": 0, "longitude": 180}).status_code == 200

def test_20_large_payload_simulation():
    params = {"latitude": 0, "longitude": 0, "hourly": "temperature_2m,relative_humidity_2m,dew_point_2m,apparent_temperature,precipitation_probability,precipitation,rain,showers,snowfall,snow_depth"}
    assert requests.get(BASE_URL, params=params).status_code == 200