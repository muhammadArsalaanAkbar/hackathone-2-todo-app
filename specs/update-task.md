# Update Task Feature Specification

## Overview
The application must allow users to update existing tasks by specifying the task ID and providing new values for title, description, or both.

## Requirements

### 1. Updateable Properties
Users must be able to update the following properties of a task:
- **Title**: The task title (required, cannot be empty)
- **Description**: The task description (optional, can be empty)

### 2. User Interface
- The application must provide a clear menu option to update a task
- The user must be prompted to enter the task ID to update
- The user must be prompted to enter the new title (or press Enter to keep current)
- The user must be prompted to enter the new description (or press Enter to keep current)
- After successful update, display confirmation message with updated task details

### 3. Input Validation
- Task ID must be a valid number corresponding to an existing task
- If ID is invalid or doesn't exist, show error message and return to main menu
- New title must not be empty or contain only whitespace (if provided)
- If title is empty or whitespace, show error message and re-prompt
- Description can be empty (user can press Enter to keep current value)

### 4. Update Process
- User specifies the task ID to update
- User can choose to update title, description, or both
- If user presses Enter without providing a new value, keep the current value
- Only specified fields should be updated; other fields remain unchanged

### 5. Success Response
- Upon successful update, display a confirmation message
- Show the updated task details including ID, title, description, and completion status

### 6. Error Handling
- If the user enters an invalid task ID, display error message: "Task with ID [X] not found."
- If the user enters invalid input for title, display a clear error message
- The application must not crash on invalid input
- The user must be returned to the main menu after error

### 7. User Flow
1. User selects "Update Task" from the main menu
2. User is prompted to enter the task ID to update
3. Application validates the ID exists
4. User is prompted to enter new title (or Enter to keep current)
5. User is prompted to enter new description (or Enter to keep current)
6. System validates input
7. System updates the task with provided values
8. System displays confirmation with updated task details
9. User returns to main menu

### 8. Business Rules
- The task ID cannot be changed (it's auto-assigned and unique)
- The completion status should not be changed through the update task feature (use separate feature)
- Only the title and description should be modifiable through this interface
- The original task properties should be preserved unless explicitly changed