Feature: Error Handling

  Scenario: Request with invalid coordinates
    Given the Open-Meteo API is available
    When I request weather with invalid latitude "100.5" and valid longitude "0"
    Then the response status should be 400
    And the error message should contain "must be in range"

  Scenario: Request with missing longitude
    Given the Open-Meteo API is available
    When I request weather only with latitude "52.5"
    Then the response status should be 400
    And the error message should contain "longitude"

  Scenario: Request with invalid date format
    Given the Open-Meteo API is available
    When I request weather for latitude "0" and longitude "0"
    And I use an invalid date "2023-13-45"
    Then the response status should be 400

  Scenario: Unsupported HTTP method DELETE
    Given the Open-Meteo API is available
    When I attempt to use DELETE method
    Then the response status should be 404