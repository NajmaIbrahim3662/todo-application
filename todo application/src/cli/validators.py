"""Input validation functions for CLI operations.

This module provides validation logic for user inputs per FR-002, FR-010, FR-020.
Reference: specs/001-phase1-cli-todo/contracts/api-contracts.md - Data Validation Contract
"""


def validate_task_id(user_input: str, task_count: int) -> int:
    """Validate and convert user input to a task ID.

    Args:
        user_input: String input from user (e.g., "1", "5")
        task_count: Current number of tasks (valid IDs are 1 to task_count)

    Returns:
        int: Validated task ID (positive integer within valid range)

    Raises:
        ValueError: If input is not a valid numeric value
        ValueError: If ID is not within valid range (1 to task_count)

    Reference: FR-020, FR-008 - Task ID validation
    """
    try:
        task_id = int(user_input)
    except ValueError:
        raise ValueError("Invalid task ID. Please enter a number.")

    if task_id <= 0:
        raise ValueError("Invalid task ID. Task not found.")

    if task_id > task_count:
        raise ValueError("Invalid task ID. Task not found.")

    return task_id


def validate_description(user_input: str) -> str:
    """Validate and normalize task description input.

    Args:
        user_input: Raw string input from user

    Returns:
        str: Trimmed task description

    Raises:
        ValueError: If description is empty or whitespace-only (FR-002, FR-010)

    Reference: FR-002, FR-010 - Description validation
    """
    trimmed = user_input.strip()

    if not trimmed:
        raise ValueError("Task description cannot be empty")

    return trimmed
