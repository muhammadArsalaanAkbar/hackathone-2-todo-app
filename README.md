# Todo Console Application

A Phase 1 hackathon deliverable: an in-memory, console-based Python todo application built using Spec-Driven Development.

## Features

- **Create Tasks**: Add new tasks with titles and optional descriptions
- **View Tasks**: Display all tasks with their status
- **Update Tasks**: Modify existing task titles and descriptions
- **Delete Tasks**: Remove tasks by ID
- **Mark Complete/Incomplete**: Toggle task completion status
- **Menu-Driven Interface**: Easy-to-use console menu system

## Project Structure

```
todo-app/
├── src/
│   ├── main.py          # Main application with console interface
│   ├── task_manager.py  # Task management and data model
│   └── utils.py         # Utility functions for validation and formatting
├── specs/               # Feature specifications
├── test_todo_app.py     # Test suite
├── README.md           # This file
├── Constitution.md     # Project constitution
└── CLAUDE.md           # Claude Code instructions
```

## Setup and Installation

1. Ensure you have Python 3.x installed on your system
2. Clone or download this repository
3. Navigate to the project directory
4. Run the application using:
   ```bash
   python src/main.py
   ```

## Usage

The application provides a numbered menu system:

1. **View All Tasks**: Display all tasks in the system
2. **Create Task**: Add a new task with title and optional description
3. **Update Task**: Modify an existing task's title or description
4. **Delete Task**: Remove a task by ID (with confirmation)
5. **Mark Task Complete**: Mark a task as complete
6. **Mark Task Incomplete**: Mark a task as incomplete
7. **Exit**: Quit the application

### Example Workflow

1. Run `python src/main.py`
2. Select option 2 to create a task
3. Enter a title like "Buy groceries"
4. Optionally enter a description like "Milk, bread, eggs"
5. Return to the main menu and select option 1 to view tasks
6. Continue using the menu to manage your tasks

## Technical Details

- **Storage**: In-memory only (no persistence)
- **Architecture**: Separated concerns (UI, business logic, utilities)
- **Data Model**: Each task has ID, title, description, completion status, and creation timestamp
- **Validation**: Input validation for all user inputs
- **Error Handling**: Graceful error handling without exposing stack traces

## Testing

A comprehensive test suite is available in `test_todo_app.py`. Run it with:
```bash
python test_todo_app.py
```

## Development Approach

This application was built using Spec-Driven Development, where all code was generated based on detailed specifications in the `specs/` directory. No manual coding was performed; all Python code was generated using Claude Code based on written specifications."# hackathone-2-todo-app" 
