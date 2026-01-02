"""TaskManager class for in-memory task storage and operations.

This module implements the core task management logic per FR-001 through FR-007.
Reference: specs/001-phase1-cli-todo/contracts/api-contracts.md - Operation Contracts
"""

from typing import List

from models.task import Task
from cli.validators import validate_description


class TaskManager:
    """Manages in-memory storage and operations for tasks.

    This class provides CRUD operations for tasks stored in a Python list.
    Task IDs are 1-indexed for user-friendly interface, mapping directly to
    display order (enumerate(start=1)).

    Reference: FR-021, FR-022 - In-memory storage, lost on exit
    """

    def __init__(self) -> None:
        """Initialize TaskManager with empty task list.

        Reference: FR-025 - Start with empty task list
        """
        self.tasks: List[Task] = []

    def add_task(self, description: str) -> Task:
        """Add a new task to the task list.

        Args:
            description: The task description (validated before calling)

        Returns:
            Task: The created task with description and default status (incomplete)

        Reference: OP-001 - Add Task operation
        """
        task = Task(description=description, completed=False)
        self.tasks.append(task)
        return task

    def list_tasks(self) -> List[Task]:
        """Get all tasks in the task list.

        Returns:
            List[Task]: All tasks in order of creation

        Reference: OP-002 - View Tasks operation
        """
        return self.tasks

    def update_task(self, task_id: int, new_description: str) -> Task:
        """Update a task's description.

        Args:
            task_id: 1-indexed task identifier (validated before calling)
            new_description: The new description (validated before calling)

        Returns:
            Task: The updated task

        Raises:
            IndexError: If task_id is out of range (should not happen with validation)

        Reference: OP-003 - Update Task operation
        """
        task = self.tasks[task_id - 1]  # Convert 1-indexed to 0-indexed
        task.description = new_description
        return task

    def delete_task(self, task_id: int) -> None:
        """Delete a task from the task list.

        Args:
            task_id: 1-indexed task identifier (validated before calling)

        Raises:
            IndexError: If task_id is out of range (should not happen with validation)

        Reference: OP-004 - Delete Task operation
        """
        del self.tasks[task_id - 1]  # Convert 1-indexed to 0-indexed
        # Remaining tasks automatically renumbered due to list structure

    def toggle_task_status(self, task_id: int) -> Task:
        """Toggle a task's completion status.

        Args:
            task_id: 1-indexed task identifier (validated before calling)

        Returns:
            Task: The task with toggled status

        Raises:
            IndexError: If task_id is out of range (should not happen with validation)

        Reference: OP-005 - Mark Complete/Incomplete operation
        """
        task = self.tasks[task_id - 1]  # Convert 1-indexed to 0-indexed
        task.completed = not task.completed
        return task
