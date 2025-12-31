"""
Test script to validate all functionality of the Todo application.
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from task_manager import TaskManager
from utils import validate_task_title, validate_task_id, get_valid_task_id, format_confirmation_input, format_menu_choice


def test_task_manager():
    print("Testing Task Manager functionality...")

    tm = TaskManager()

    # Test creating tasks
    print("\n1. Testing task creation...")
    task1 = tm.create_task("Test Task 1", "Description for task 1")
    print(f"Created task: {task1}")
    assert task1.title == "Test Task 1"
    assert task1.description == "Description for task 1"
    assert task1.completed == False
    print("PASS: Task creation works")

    task2 = tm.create_task("Test Task 2")
    print(f"Created task: {task2}")
    assert task2.title == "Test Task 2"
    assert task2.description == ""
    print("PASS: Task creation with empty description works")

    # Test getting all tasks
    print("\n2. Testing get all tasks...")
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    print("PASS: Get all tasks works")

    # Test getting task by ID
    print("\n3. Testing get task by ID...")
    retrieved_task = tm.get_task_by_id(1)
    assert retrieved_task is not None
    assert retrieved_task.title == "Test Task 1"
    print("PASS: Get task by ID works")

    # Test updating tasks
    print("\n4. Testing update task...")
    success = tm.update_task(1, "Updated Task 1", "Updated description")
    assert success == True
    updated_task = tm.get_task_by_id(1)
    assert updated_task.title == "Updated Task 1"
    assert updated_task.description == "Updated description"
    print("PASS: Update task works")

    # Test marking tasks complete/incomplete
    print("\n5. Testing mark task complete/incomplete...")
    assert tm.mark_task_complete(1) == True
    task = tm.get_task_by_id(1)
    assert task.completed == True
    print("PASS: Mark task complete works")

    assert tm.mark_task_incomplete(1) == True
    task = tm.get_task_by_id(1)
    assert task.completed == False
    print("PASS: Mark task incomplete works")

    # Test toggle status
    print("\n6. Testing toggle task status...")
    initial_status = task.completed
    new_status = tm.toggle_task_status(1)
    assert new_status != initial_status
    task = tm.get_task_by_id(1)
    assert task.completed == (not initial_status)
    print("PASS: Toggle task status works")

    # Test deleting task
    print("\n7. Testing delete task...")
    assert tm.has_tasks() == True
    success = tm.delete_task(1)
    assert success == True
    assert tm.get_task_by_id(1) == None
    assert len(tm.get_all_tasks()) == 1
    print("PASS: Delete task works")

    print("\nPASSED: All Task Manager tests passed!")


def test_utils():
    print("\nTesting utility functions...")

    # Test title validation
    print("\n8. Testing title validation...")
    assert validate_task_title("Valid title") == True
    assert validate_task_title("  ") == False
    assert validate_task_title("") == False
    assert validate_task_title("   Valid title with spaces   ") == True
    print("PASS: Title validation works")

    # Test ID validation
    print("\n9. Testing ID validation...")
    assert validate_task_id("1") == True
    assert validate_task_id("0") == False
    assert validate_task_id("-1") == False
    assert validate_task_id("abc") == False
    assert validate_task_id("1.5") == False
    print("PASS: ID validation works")

    # Test getting valid task ID
    print("\n10. Testing get valid task ID...")
    assert get_valid_task_id("5") == 5
    try:
        get_valid_task_id("abc")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected
    print("PASS: Get valid task ID works")

    # Test confirmation input formatting
    print("\n11. Testing confirmation input...")
    assert format_confirmation_input("yes") == True
    assert format_confirmation_input("YES") == True
    assert format_confirmation_input("y") == True
    assert format_confirmation_input("Y") == True
    assert format_confirmation_input("no") == False
    assert format_confirmation_input("n") == False
    assert format_confirmation_input("maybe") == False
    print("PASS: Confirmation input works")

    # Test menu choice formatting
    print("\n12. Testing menu choice...")
    assert format_menu_choice("1") == 1
    assert format_menu_choice("7") == 7
    try:
        format_menu_choice("8")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected
    try:
        format_menu_choice("abc")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected
    print("PASS: Menu choice works")

    print("\nPASSED: All utility function tests passed!")


if __name__ == "__main__":
    test_task_manager()
    test_utils()
    print("\nPASSED: All tests passed! The Todo application functionality is working correctly.")