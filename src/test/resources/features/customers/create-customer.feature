Feature: Customer API scenarios

  Background:
    * url 'http://localhost:8080/api/v1/customers'

  Scenario: Create a valid customer
    Given request
      """
      {
        "firstName": "John",
        "lastName": "Doe",
        "email": "john.doe@example.com",
        "phone": "9876543210",
        "city": "Nagpur",
        "state": "Maharashtra",
        "country": "India"
      }
      """
    When method post
    Then status 201
    And match response.id == '#number'
    And match response.email == 'john.doe@example.com'

  Scenario: Reject a missing email
    Given request
      """
      {
        "firstName": "Jane",
        "lastName": "Doe",
        "phone": "9876543210"
      }
      """
    When method post
    Then status 400
