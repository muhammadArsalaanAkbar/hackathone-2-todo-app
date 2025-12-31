"""
Utility functions for the Todo application.
Contains input validation, formatting, and other helper functions.
"""


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty or contain only whitespace.

    Args:
        title: The title to validate

    Returns:
        True if valid, False otherwise
    """
    return bool(title and title.strip())


def validate_task_id(task_id: str) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id: The ID string to validate

    Returns:
        True if valid, False otherwise
    """
    try:
        tid = int(task_id)
        return tid > 0
    except ValueError:
        return False


def get_valid_task_id(task_id_str: str) -> int:
    """
    Convert and validate a task ID string to an integer.

    Args:
        task_id_str: The ID string to convert

    Returns:
        The integer ID if valid

    Raises:
        ValueError: If the ID is not a valid positive integer
    """
    if not validate_task_id(task_id_str):
        raise ValueError("Task ID must be a positive integer")
    return int(task_id_str)


def format_confirmation_input(user_input: str) -> bool:
    """
    Format and validate confirmation input.

    Args:
        user_input: The user's confirmation response

    Returns:
        True for positive confirmation ('yes', 'y', etc.), False otherwise
    """
    normalized = user_input.lower().strip()
    return normalized in ['yes', 'y', 'true', '1', 'ok', 'confirm']


def format_menu_choice(user_input: str) -> int:
    """
    Validate and convert menu choice to integer.

    Args:
        user_input: The user's menu choice

    Returns:
        The integer choice if valid

    Raises:
        ValueError: If the choice is not a valid integer between 1-7
    """
    try:
        choice = int(user_input)
        if 1 <= choice <= 7:
            return choice
        else:
            raise ValueError("Menu choice must be between 1 and 7")
    except ValueError:
        if 'invalid literal' in str(ValueError):
            raise ValueError("Menu choice must be a number")
        else:
            raise


def safe_input(prompt: str) -> str:
    """
    Safely get input from the user, handling potential EOF or keyboard interrupts.

    Args:
        prompt: The prompt to display to the user

    Returns:
        The user's input string
    """
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\n\nApplication interrupted. Exiting...")
        exit(0)


def clear_screen():
    """
    Clear the console screen (platform independent).
    """
    import os
    os.system('cls' if os.name == 'nt' else 'clear')