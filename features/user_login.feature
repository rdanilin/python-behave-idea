Feature: User Login
  As a user
  I want to log into the system
  So that I can access my account

  Scenario: Successful login with valid credentials
    Given I am on the login page
    When I enter username "testuser" and password "password123"
    And I click the login button
    Then I should be logged in successfully
    And I should see the welcome message "Welcome, testuser!"

  Scenario: Failed login with invalid password
    Given I am on the login page
    When I enter username "testuser" and password "wrongpassword"
    And I click the login button
    Then I should see an error message "Invalid credentials"

  Scenario: Failed login with invalid username
    Given I am on the login page
    When I enter username "nonexistent" and password "password123"
    And I click the login button
    Then I should see an error message "Invalid credentials"

  Scenario: Login with empty credentials
    Given I am on the login page
    When I enter username "" and password ""
    And I click the login button
    Then I should see an error message "Username and password are required"
