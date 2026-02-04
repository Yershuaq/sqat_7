Feature: API Headers and Metadata Validation

  Scenario: Verify Content-Type header
    Given the Open-Meteo API is available
    When I request weather for latitude "52.52" and longitude "13.41"
    Then the response header "Content-Type" should be "application/json; charset=utf-8"

  Scenario: Verify response time for performance
    Given the Open-Meteo API is available
    When I request weather for latitude "52.52" and longitude "13.41"
    Then the response time should be less than 1500 ms

  Scenario: Verify Date header presence
    Given the Open-Meteo API is available
    When I request weather for latitude "52.52" and longitude "13.41"
    Then the response should contain the "Date" header