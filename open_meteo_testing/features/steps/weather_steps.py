from behave import given, when, then
import requests

BASE_URL = "https://api.open-meteo.com/v1/forecast"

# --- GIVEN ---
@given('the Open-Meteo API is available')
def step_impl(context):
    context.url = BASE_URL
    response = requests.get(BASE_URL, params={"latitude": 0, "longitude": 0})
    assert response.status_code == 200

@given('I set the temperature unit to "{unit}"')
def step_impl(context, unit):
    context.temp_unit = unit

@given('I provide an invalid latitude "{lat}"')
def step_impl(context, lat):
    context.invalid_lat = lat

# --- WHEN ---
@when('I request weather for latitude "{lat}" and longitude "{lon}"')
def step_impl(context, lat, lon):
    params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
    if hasattr(context, 'temp_unit'):
        params["temperature_unit"] = context.temp_unit
    context.response = requests.get(BASE_URL, params=params)

@when('I request weather with invalid latitude "{lat}" and valid longitude "{lon}"')
def step_impl(context, lat, lon):
    context.response = requests.get(BASE_URL, params={"latitude": lat, "longitude": lon})

@when('I request weather only with latitude "{lat}"')
def step_impl(context, lat):
    context.response = requests.get(BASE_URL, params={"latitude": lat})

@when('I use an invalid date "{date_str}"')
def step_impl(context, date_str):
    params = {"latitude": 0, "longitude": 0, "start_date": date_str}
    context.response = requests.get(BASE_URL, params=params)

@when('I attempt to use DELETE method')
def step_impl(context):
    context.response = requests.delete(BASE_URL)

# --- THEN ---
@then('the response status should be {status:d}')
def step_impl(context, status):
    assert context.response.status_code == status, f"Expected {status}, got {context.response.status_code}"

@then('the response should contain "{key}"')
def step_impl(context, key):
    assert key in context.response.json(), f"Key {key} not found"

@then('the error message should contain "{expected_msg}"')
def step_impl(context, expected_msg):
    error_text = context.response.text.lower()
    assert expected_msg.lower() in error_text, f"Expected '{expected_msg}' in '{error_text}'"

@then('the response unit for temperature should be "{expected_unit}"')
def step_impl(context, expected_unit):
    unit = context.response.json().get("current_weather_units", {}).get("temperature")
    assert unit == expected_unit

@then('the response header "{header_name}" should be "{expected_value}"')
def step_impl(context, header_name, expected_value):
    assert context.response.headers.get(header_name) == expected_value

@then('the response time should be less than {max_time:d} ms')
def step_impl(context, max_time):
    resp_time = context.response.elapsed.total_seconds() * 1000
    assert resp_time < max_time

@then('the response should contain the "{header_name}" header')
def step_impl(context, header_name):
    assert header_name.lower() in [k.lower() for k in context.response.headers.keys()]