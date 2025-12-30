Feature: Calculator Operations
  As a user
  I want to perform basic calculator operations
  So that I can calculate mathematical expressions

  Background:
    Given I have a calculator

  Scenario: Addition of two numbers
    When I add 5 and 3
    Then the result should be 8

  Scenario: Subtraction of two numbers
    When I subtract 10 from 15
    Then the result should be 5

  Scenario: Multiplication of two numbers
    When I multiply 4 by 7
    Then the result should be 28

  Scenario: Division of two numbers
    When I divide 20 by 4
    Then the result should be 5

  Scenario Outline: Multiple calculations
    When I <operation> <number1> and <number2>
    Then the result should be <result>

    Examples:
      | operation | number1 | number2 | result |
      | add       | 10      | 5       | 15     |
      | subtract  | 20      | 8       | 12     |
      | multiply  | 6       | 7       | 42     |
      | divide    | 50      | 5       | 10     |
