Feature: Approval submit

  Scenario: Approver submits an approval successfully
    Given approval "A-1001" is waiting for review
    And user "U-2001" is the assigned approver
    When the user submits approval comment "approved"
    Then approval "A-1001" becomes "approved"
    And the page shows "approval submitted"
