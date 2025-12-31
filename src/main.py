"""
Main application file for the Todo Console Application.
Implements the console menu and user interaction flow.
"""

from task_manager import TaskManager
from utils import (
    validate_task_title,
    get_valid_task_id,
    format_confirmation_input,
    format_menu_choice,
    safe_input
)


class TodoApp:
    """Main application class that handles the console interface."""

    def __init__(self):
        self.task_manager = TaskManager()

    def display_menu(self):
        """Display the main menu options."""
        print("\nTodo Application")
        print("================")
        print("1. View All Tasks")
        print("2. Create Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print()

    def handle_view_tasks(self):
        """Handle the view all tasks functionality."""
        print("\n--- View All Tasks ---")
        if not self.task_manager.has_tasks():
            print("No tasks available.")
        else:
            tasks = self.task_manager.get_all_tasks()
            for task in tasks:
                print(task)

    def handle_create_task(self):
        """Handle the create task functionality."""
        print("\n--- Create Task ---")
        try:
            title = safe_input("Enter task title: ")
            if not validate_task_title(title):
                print("Error: Task title cannot be empty or contain only whitespace")
                return

            description = safe_input("Enter task description (optional, press Enter to skip): ")

            task = self.task_manager.create_task(title, description)
            print(f"Task created successfully!")
            print(task)
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_update_task(self):
        """Handle the update task functionality."""
        print("\n--- Update Task ---")
        try:
            task_id_input = safe_input("Enter the task ID to update: ")
            task_id = get_valid_task_id(task_id_input)

            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"Current task: {task}")
            print("Leave input empty to keep current value.")

            new_title = safe_input(f"Enter new title (current: '{task.title}'): ")
            # Use current title if no new title is provided
            if new_title.strip() == "":
                new_title = task.title

            new_description = safe_input(f"Enter new description (current: '{task.description}'): ")
            # Use current description if no new description is provided
            if new_description.strip() == "":
                new_description = task.description

            success = self.task_manager.update_task(task_id, new_title, new_description)
            if success:
                updated_task = self.task_manager.get_task_by_id(task_id)
                print("Task updated successfully!")
                print(updated_task)
            else:
                print("Error: Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_delete_task(self):
        """Handle the delete task functionality."""
        print("\n--- Delete Task ---")
        try:
            task_id_input = safe_input("Enter the task ID to delete: ")
            task_id = get_valid_task_id(task_id_input)

            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"You are about to delete: {task}")
            confirmation = safe_input("Are you sure you want to delete this task? (yes/no): ")

            if format_confirmation_input(confirmation):
                success = self.task_manager.delete_task(task_id)
                if success:
                    print(f"Task {task_id} has been deleted successfully.")
                else:
                    print("Error: Failed to delete task.")
            else:
                print("Task deletion cancelled.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_mark_task_complete(self):
        """Handle marking a task as complete."""
        print("\n--- Mark Task Complete ---")
        try:
            task_id_input = safe_input("Enter the task ID to mark as complete: ")
            task_id = get_valid_task_id(task_id_input)

            success = self.task_manager.mark_task_complete(task_id)
            if success:
                task = self.task_manager.get_task_by_id(task_id)
                print("Task marked as complete!")
                print(task)
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_mark_task_incomplete(self):
        """Handle marking a task as incomplete."""
        print("\n--- Mark Task Incomplete ---")
        try:
            task_id_input = safe_input("Enter the task ID to mark as incomplete: ")
            task_id = get_valid_task_id(task_id_input)

            success = self.task_manager.mark_task_incomplete(task_id)
            if success:
                task = self.task_manager.get_task_by_id(task_id)
                print("Task marked as incomplete!")
                print(task)
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")

        while True:
            try:
                self.display_menu()
                choice_input = safe_input("Please select an option (1-7): ")

                try:
                    choice = format_menu_choice(choice_input)
                except ValueError as e:
                    print(f"Error: {e}")
                    continue

                if choice == 1:
                    self.handle_view_tasks()
                elif choice == 2:
                    self.handle_create_task()
                elif choice == 3:
                    self.handle_update_task()
                elif choice == 4:
                    self.handle_delete_task()
                elif choice == 5:
                    self.handle_mark_task_complete()
                elif choice == 6:
                    self.handle_mark_task_incomplete()
                elif choice == 7:
                    print("\nThank you for using the Todo application. Goodbye!")
                    break

                # Pause before showing menu again
                input("\nPress Enter to continue...")

            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Exiting...")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                print("Please try again.")


def main():
    """Entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()