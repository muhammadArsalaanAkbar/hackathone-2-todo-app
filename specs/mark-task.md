# Mark Task Complete/Incomplete Feature Specification

## Overview
The application must allow users to toggle the completion status of existing tasks by specifying the task ID.

## Requirements

### 1. Functionality
- The application must provide options to mark a task as complete or incomplete
- Alternatively, provide a toggle function that switches the current status
- The completion status is a boolean value (True for complete, False for incomplete)

### 2. User Interface
- The application must provide clear menu options to mark tasks as complete or incomplete
- Options could be:
  - "Mark Task Complete"
  - "Mark Task Incomplete"
  - Or a single "Toggle Task Status" option
- The user must be prompted to enter the task ID to modify
- After successful status change, display confirmation message with updated task details

### 3. Input Validation
- Task ID must be a valid number corresponding to an existing task
- If ID is invalid or doesn't exist, show error message and return to main menu
- The application must handle invalid input gracefully

### 4. Status Change Process
- User specifies the task ID to update
- User selects whether to mark complete or incomplete (or toggles)
- The system updates only the completion status field
- Other task properties remain unchanged

### 5. Toggle Option (Alternative Approach)
- If implementing toggle functionality:
  - If task is currently incomplete, change to complete
  - If task is currently complete, change to incomplete
  - Display the new status after the change

### 6. Success Response
- Upon successful status change, display a confirmation message
- Show the updated task details including ID, title, description, and new completion status

### 7. Error Handling
- If the user enters an invalid task ID, display error message: "Task with ID [X] not found."
- The application must not crash on invalid input
- The user must be returned to the main menu after error
- Handle edge cases where the status might already be in the desired state

### 8. User Flow (Option 1 - Separate Actions)
1. User selects "Mark Task Complete" or "Mark Task Incomplete" from the main menu
2. User is prompted to enter the task ID to modify
3. Application validates the ID exists
4. System updates the completion status to the selected state
5. System displays confirmation with updated task details
6. User returns to main menu

### 9. User Flow (Option 2 - Toggle)
1. User selects "Toggle Task Status" from the main menu
2. User is prompted to enter the task ID to modify
3. Application validates the ID exists
4. System toggles the current completion status
5. System displays confirmation with updated task details
6. User returns to main menu

### 10. Business Rules
- Only the completion status field should be modified through this feature
- All other task properties should remain unchanged
- The status change should be immediately reflected in all task views
- The application should handle status changes for all valid tasks correctly