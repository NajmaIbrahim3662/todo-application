"""Menu display and user input handling functions.

This module provides CLI interface functions per FR-013, FR-014, FR-015.
Reference: specs/001-phase1-cli-todo/contracts/api-contracts.md - Menu Interface Contract
"""

from typing import Callable, Dict, Any

from services.task_manager import TaskManager
from cli.validators import validate_task_id, validate_description
from cli.display import display_tasks as display_tasks_func


def display_menu() -> None:
    """Display the main menu with 6 options.

    Reference: FR-013, FR-014 - Menu-based interface
    """
    print("\n=== Todo Application ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print()


def get_user_menu_choice() -> int:
    """Get and validate user's menu choice.

    Returns:
        int: Valid menu choice (1-6)

    Raises:
        ValueError: If input is not a valid option (1-6)

    Reference: FR-015, FR-020 - Menu input validation
    """
    choice_str = input("Select an option (1-6): ").strip()

    try:
        choice = int(choice_str)
    except ValueError:
        raise ValueError("Error: Invalid option. Please enter a number between 1 and 6.")

    if choice < 1 or choice > 6:
        raise ValueError("Error: Invalid option. Please enter a number between 1 and 6.")

    return choice


def get_task_id_input(task_manager: TaskManager) -> int:
    """Get and validate task ID from user.

    Args:
        task_manager: TaskManager instance to get current task count

    Returns:
        int: Validated task ID

    Raises:
        ValueError: If input is not a valid task ID

    Reference: FR-015, FR-008, FR-009 - Task ID input
    """
    task_count = len(task_manager.list_tasks())
    task_id_str = input("Enter task ID: ").strip()
    return validate_task_id(task_id_str, task_count)


def get_task_description_input() -> str:
    """Get and validate task description from user.

    Returns:
        str: Validated task description

    Raises:
        ValueError: If description is empty or whitespace-only

    Reference: FR-015, FR-010 - Task description input
    """
    description = input("Enter task description: ")
    return validate_description(description)


def handle_add_task(task_manager: TaskManager) -> None:
    """Handle Add Task operation.

    Args:
        task_manager: TaskManager instance

    Reference: OP-001 - Add Task operation
    """
    try:
        description = get_task_description_input()
        task_manager.add_task(description)
        print(f"Task added: {description}")
    except ValueError as e:
        print(str(e))


def handle_view_tasks(task_manager: TaskManager) -> None:
    """Handle View Tasks operation.

    Args:
        task_manager: TaskManager instance

    Reference: OP-002 - View Tasks operation
    """
    tasks = task_manager.list_tasks()
    if not tasks:
        print("No tasks found")
    else:
        display_tasks_func(tasks)


def handle_update_task(task_manager: TaskManager) -> None:
    """Handle Update Task operation.

    Args:
        task_manager: TaskManager instance

    Reference: OP-003 - Update Task operation
    """
    try:
        task_id = get_task_id_input(task_manager)
        new_description = get_task_description_input()
        task_manager.update_task(task_id, new_description)
        print(f"Task updated: {new_description}")
    except (ValueError, IndexError) as e:
        print(str(e))


def handle_delete_task(task_manager: TaskManager) -> None:
    """Handle Delete Task operation.

    Args:
        task_manager: TaskManager instance

    Reference: OP-004 - Delete Task operation
    """
    try:
        task_id = get_task_id_input(task_manager)
        task_manager.delete_task(task_id)
        print("Task deleted")
    except (ValueError, IndexError) as e:
        print(str(e))


def handle_toggle_task_status(task_manager: TaskManager) -> None:
    """Handle Mark Complete/Incomplete operation.

    Args:
        task_manager: TaskManager instance

    Reference: OP-005 - Mark Complete/Incomplete operation
    """
    try:
        task_id = get_task_id_input(task_manager)
        task = task_manager.toggle_task_status(task_id)
        if task.completed:
            print("Task marked as complete")
        else:
            print("Task marked as incomplete")
    except (ValueError, IndexError) as e:
        print(str(e))


def handle_exit() -> None:
    """Handle Exit operation.

    Reference: OP-006 - Exit Application operation
    """
    print("Goodbye!")
