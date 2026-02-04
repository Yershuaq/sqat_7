Feature: Weather Forecast API

  Scenario: Get current weather for London
    Given the Open-Meteo API is available
    When I request weather for latitude "51.5" and longitude "-0.12"
    Then the response status should be 200
    And the response should contain "current_weather"

  Scenario: Get forecast in Fahrenheit
    Given I set the temperature unit to "fahrenheit"
    When I request weather for latitude "40.71" and longitude "-74.00"
    Then the response unit for temperature should be "°F"

  Scenario: Get forecast for Tokyo with auto timezone
    Given the Open-Meteo API is available
    When I request weather for latitude "35.68" and longitude "139.69"
    Then the response status should be 200
    And the response should contain "timezone"

  Scenario: Get forecast with elevation parameter
    Given the Open-Meteo API is available
    When I request weather for latitude "48.85" and longitude "2.35"
    Then the response status should be 200
    And the response should contain "elevation"