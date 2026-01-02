"""Task data model for Phase I CLI Todo Application.

This module defines the Task entity with validation logic per FR-002, FR-010.
Reference: specs/001-phase1-cli-todo/data-model.md
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single task item in the todo list.

    Attributes:
        description: The text content describing what needs to be done.
            Must be non-empty after trimming whitespace.
        completed: Whether the task is complete (True) or incomplete (False).
            Defaults to False (incomplete) per FR-031.

    Validation:
        - Description cannot be empty or whitespace-only (FR-002, FR-010)
        - Status must be boolean (FR-030)

    Reference: specs/001-phase1-cli-todo/data-model.md - Task Entity
    """

    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task data after initialization.

        Raises:
            ValueError: If description is empty or whitespace-only (FR-002, FR-010)
        """
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
