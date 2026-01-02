"""Task list display and formatting functions.

This module provides display logic per FR-003, FR-004, FR-012.
Reference: specs/001-phase1-cli-todo/contracts/api-contracts.md - Display functions
"""

from typing import List

from models.task import Task


def display_tasks(tasks: List[Task]) -> None:
    """Display all tasks in a numbered list with completion status.

    Args:
        tasks: List of Task objects to display

    Format:
        Each task displayed as "N. [X] description" or "N. [ ] description"
        where N is the 1-indexed task ID, [X] indicates complete, [ ] indicates incomplete

    Reference: FR-003, FR-004, FR-012 - Task list display with status
    """
    print("\nTasks:")
    for i, task in enumerate(tasks, start=1):
        status = "[X]" if task.completed else "[ ]"
        print(f"{i}. {status} {task.description}")
