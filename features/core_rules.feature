Feature: Core practice quiz rules

  Scenario: Select ten published questions only
    Given a bank with ten published questions and two draft questions
    When I generate a quiz of ten questions
    Then the quiz contains ten questions
    And every selected question is published

  Scenario: Generated quiz contains no duplicates
    Given a bank with fifteen published questions
    When I generate a quiz of ten questions
    Then the quiz contains ten questions
    And every selected question is unique

  Scenario: Insufficient questions do not create a full quiz
    Given a bank with four published questions
    When I generate a quiz of ten questions
    Then the quiz contains four questions

  Scenario: Calculate a percentage score
    Given seven correct answers out of ten
    When I calculate the score
    Then the score is seventy percent

  Scenario: Zero-question quiz has a safe score
    Given zero correct answers out of zero
    When I calculate the score
    Then the score is zero percent
