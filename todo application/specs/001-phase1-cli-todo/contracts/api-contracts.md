# API Contracts: Phase I CLI Todo Application

**Created**: 2025-12-31
**Feature**: Phase I CLI Todo Application

**Note**: This document defines CLI operation contracts. Not a web API - these are user-facing operations through the console interface.

## Operation Contracts

### OP-001: Add Task

**Purpose**: Create a new task with a user-provided description

**Input**:
- `description` (str): User-provided task description
  - Constraints: Non-empty after trimming whitespace
  - Validation: Must pass description validation rules

**Output**:
- Success: Confirmation message "Task added: [description]"
- Error: "Error: Task description cannot be empty"

**Side Effects**:
- Appends new Task object to in-memory task list
- Task status defaults to incomplete

**Error Cases**:
- Empty or whitespace-only description
- Input read failure (unlikely with standard input)

**Reference Requirements**: FR-001, FR-002, FR-031

---

### OP-002: View Tasks

**Purpose**: Display all tasks in a numbered list with completion status

**Input**:
- None (triggered by menu selection)

**Output**:
- Success (tasks exist):
  ```
  Tasks:
  1. [ ] Task one description
  2. [X] Task two description
  3. [ ] Task three description
  ```
  - `[ ]` indicates incomplete task
  - `[X]` indicates complete task

- Success (no tasks): "No tasks found"

**Side Effects**:
- None (read-only operation)

**Error Cases**:
- None (always succeeds)

**Reference Requirements**: FR-003, FR-004, FR-012

---

### OP-003: Update Task

**Purpose**: Modify an existing task's description

**Input**:
- `task_id` (int): Sequential identifier of task to update
  - Constraints: Must be valid task ID (1 to number of tasks)
  - Validation: Numeric, within valid range

- `new_description` (str): New description for the task
  - Constraints: Non-empty after trimming whitespace
  - Validation: Must pass description validation rules

**Output**:
- Success: "Task updated: [new description]"
- Error (invalid ID): "Error: Invalid task ID"
- Error (empty description): "Error: Task description cannot be empty"

**Side Effects**:
- Modifies description field of Task object at position (task_id - 1)
- Task status remains unchanged

**Error Cases**:
- Invalid task ID (not numeric or out of range)
- Empty or whitespace-only new description

**Reference Requirements**: FR-005, FR-008, FR-009, FR-010

---

### OP-004: Delete Task

**Purpose**: Remove a task from the task list

**Input**:
- `task_id` (int): Sequential identifier of task to delete
  - Constraints: Must be valid task ID (1 to number of tasks)
  - Validation: Numeric, within valid range

**Output**:
- Success: "Task deleted"
- Error: "Error: Invalid task ID"

**Side Effects**:
- Removes Task object from task list at position (task_id - 1)
- Remaining tasks automatically renumbered (implicit due to list structure)

**Error Cases**:
- Invalid task ID (not numeric or out of range)

**Reference Requirements**: FR-006, FR-008, FR-009, FR-011

---

### OP-005: Mark Task Complete/Incomplete

**Purpose**: Toggle the completion status of a task

**Input**:
- `task_id` (int): Sequential identifier of task to toggle
  - Constraints: Must be valid task ID (1 to number of tasks)
  - Validation: Numeric, within valid range

**Output**:
- Success (incomplete → complete): "Task marked as complete"
- Success (complete → incomplete): "Task marked as incomplete"
- Error: "Error: Invalid task ID"

**Side Effects**:
- Flips the `status` field of Task object at position (task_id - 1)
- `True` becomes `False`, `False` becomes `True`

**Error Cases**:
- Invalid task ID (not numeric or out of range)

**Reference Requirements**: FR-007, FR-008, FR-009

---

### OP-006: Exit Application

**Purpose**: Terminate the application session

**Input**:
- None (triggered by menu selection)

**Output**:
- Success: "Goodbye!" (or similar farewell message)

**Side Effects**:
- Terminates main menu loop
- All in-memory task data is lost (per spec FR-022)
- Application exits

**Error Cases**:
- None

**Reference Requirements**: FR-019, FR-022

---

## Menu Interface Contract

### Main Menu Display

**Format**:
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
Select an option (1-6):
```

**Behavior**:
- Menu displayed after each operation completion (FR-018)
- Accepts numeric input 1-6
- Invalid input displays error and redisplays menu
- Option 6 terminates application loop

**Input Prompts**:

| Operation | Prompt | Expected Input |
|-----------|---------|----------------|
| Add Task | "Enter task description: " | Non-empty string |
| Update Task | "Enter task ID: " | Numeric (valid task ID) |
| Update Task | "Enter new description: " | Non-empty string |
| Delete Task | "Enter task ID to delete: " | Numeric (valid task ID) |
| Mark Complete/Incomplete | "Enter task ID: " | Numeric (valid task ID) |

**Error Messages**:

| Error Condition | Message |
|----------------|---------|
| Invalid menu option | "Error: Invalid option. Please enter a number between 1 and 6." |
| Invalid task ID (non-numeric) | "Error: Invalid task ID. Please enter a number." |
| Invalid task ID (out of range) | "Error: Invalid task ID. Task not found." |
| Empty task description | "Error: Task description cannot be empty." |

**Reference Requirements**: FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-020

---

## Data Validation Contract

### Validation Functions

**`validate_task_id(user_input: str) -> int`**
- Input: User-provided string for task ID
- Output: Integer task ID
- Validation:
  1. Must be numeric (can be converted to int)
  2. Must be positive (> 0)
  3. Must be ≤ current task count
- Throws: ValueError with specific message for each validation failure

**`validate_description(user_input: str) -> str`**
- Input: User-provided string for task description
- Output: Trimmed task description
- Validation:
  1. Must not be None or empty
  2. Must not be whitespace-only (after strip())
  3. Must pass any additional rules from FR-026, FR-027
- Throws: ValueError with message "Task description cannot be empty"

**Reference Requirements**: FR-002, FR-010, FR-020, FR-026, FR-027
