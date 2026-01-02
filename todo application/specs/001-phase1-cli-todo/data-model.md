# Data Model: Phase I CLI Todo Application

**Created**: 2025-12-31
**Feature**: Phase I CLI Todo Application

## Entity: Task

### Fields

| Field | Type | Description | Constraints | Validation Rules |
|--------|------|-------------|--------------|------------------|
| `description` | `str` | The text content describing what needs to be done | Must be non-empty after trimming whitespace | - Cannot be empty string<br>- Cannot be whitespace-only<br>- Must support unicode characters<br>- No arbitrary length limit |
| `status` | `bool` | Completion status of the task | Must be either `True` (complete) or `False` (incomplete) | - Default: `False` (incomplete)<br>- Only two valid states |
| `id` | `int` | Sequential identifier for user-facing operations | Must be positive integer starting from 1 | - Auto-assigned<br>- Renumbered after deletion<br>- Not stored with Task object (derived from position in list) |

### Relationships

None - Task is a standalone entity for Phase I.

### State Transitions

```
                    ┌─────────────┐
                    │   New      │
                    │   Task     │
                    │ (Incomplete)│
                    └──────┬──────┘
                           │
                    ┌────────┴────────┐
                    │                 │
              ┌─────▼─────┐   ┌──────▼──────┐
              │   Mark     │   │    Update    │
              │ Complete   │   │  Description │
              └─────┬─────┘   └──────┬──────┘
                    │                 │
              ┌─────▼─────┐   ┌──────▼──────┐
              │  Mark      │   │   Delete    │
              │ Incomplete │   │             │
              └─────┬─────┘   └──────────────┘
                    │
              ┌───────▼─────────┐
              │  Mark Complete    │
              │ (Toggle back)    │
              └──────────────────┘
```

**Transition Rules:**
- New tasks are always created with status `False` (incomplete) per FR-031
- Status can be toggled between `True` and `False` per FR-007
- Description can be updated without changing status
- Delete removes task from memory entirely

### Validation Rules

**Description Validation:**
1. Must be non-empty after `strip()` operation (FR-002)
2. Must not be whitespace-only (FR-002, FR-010)
3. Must support unicode characters (FR-027)
4. Must support alphanumeric and special characters (FR-026)

**ID Validation:**
1. Must be positive integer (FR-029)
2. Must be within valid range (1 to number of tasks)
3. Non-numeric input triggers error (FR-020)

**Status Validation:**
1. Must be boolean `True` or `False` (FR-030)
2. New tasks default to `False` (FR-031)

### Invariants

1. **Empty description never stored**: Task objects are only created with valid descriptions
2. **Status always boolean**: Task status is always either complete or incomplete
3. **IDs are 1-indexed**: User-facing IDs start from 1, not 0

### Implementation Notes

**Task Storage:**
- Tasks stored in Python list: `List[Task]`
- List order determines display order
- User-facing ID = list index + 1

**Data Class Representation:**
```python
from dataclasses import dataclass

@dataclass
class Task:
    description: str
    completed: bool = False
```

**Validation Example:**
```python
def validate_description(description: str) -> str:
    """Validate and normalize task description."""
    if not description or not description.strip():
        raise ValueError("Task description cannot be empty")
    return description.strip()
```

**Renumbering:**
- Implicit due to list structure - no explicit renumbering operation needed
- After deletion, remaining tasks shift positions, changing their displayed IDs
- Matches FR-011 requirement for sequential renumbering
