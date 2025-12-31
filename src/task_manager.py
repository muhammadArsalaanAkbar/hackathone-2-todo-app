"""
Task management module for the Todo application.
Handles all task-related operations like create, read, update, delete, and status changes.
"""

from datetime import datetime
from typing import Dict, List, Optional


class Task:
    """Represents a single task in the todo application."""

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()

    def to_dict(self) -> Dict:
        """Convert task to dictionary representation."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat()
        }

    def __str__(self) -> str:
        """String representation of the task."""
        status = "Complete" if self.completed else "Incomplete"
        return f"[{self.id}] {self.title} - {self.description or 'No description'} - [{status}]"


class TaskManager:
    """Manages all tasks in the application."""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task with a unique ID."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or contain only whitespace")

        task = Task(self.next_id, title.strip(), description.strip())
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks, sorted by ID."""
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return self.tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Update a task's title and/or description."""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            if title.strip():
                task.title = title.strip()
            else:
                raise ValueError("Task title cannot be empty or contain only whitespace")

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete."""
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete."""
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False

    def toggle_task_status(self, task_id: int) -> Optional[bool]:
        """Toggle a task's completion status."""
        task = self.get_task_by_id(task_id)
        if task:
            task.completed = not task.completed
            return task.completed
        return None

    def has_tasks(self) -> bool:
        """Check if there are any tasks."""
        return len(self.tasks) > 0