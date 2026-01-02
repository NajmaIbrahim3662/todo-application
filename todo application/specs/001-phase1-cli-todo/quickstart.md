# Quickstart: Phase I CLI Todo Application

**Created**: 2025-12-31
**Feature**: Phase I CLI Todo Application

## Prerequisites

- Python 3.11 or higher installed
- Terminal/command-line interface access

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd evolution-of-todo
```

2. Create virtual environment (recommended):
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. No external dependencies required - uses Python standard library only

## Running the Application

```bash
python src/main.py
```

## Basic Workflow

### Step 1: Add Tasks

When prompted, select option `1` (Add Task) and enter a task description:

```
Select an option (1-6): 1
Enter task description: Buy groceries
Task added: Buy groceries
```

Add multiple tasks:
```
Select an option (1-6): 1
Enter task description: Clean kitchen
Task added: Clean kitchen
```

### Step 2: View Tasks

Select option `2` (View Tasks) to see your task list:

```
Select an option (1-6): 2
Tasks:
1. [ ] Buy groceries
2. [ ] Clean kitchen
```

Tasks are displayed with:
- Sequential number (task ID)
- `[ ]` for incomplete tasks
- `[X]` for complete tasks

### Step 3: Mark Tasks Complete

Select option `5` (Mark Complete/Incomplete) and provide the task ID:

```
Select an option (1-6): 5
Enter task ID: 1
Task marked as complete
```

View tasks again to see updated status:
```
Select an option (1-6): 2
Tasks:
1. [X] Buy groceries
2. [ ] Clean kitchen
```

### Step 4: Update a Task

Select option `3` (Update Task) and provide the task ID and new description:

```
Select an option (1-6): 3
Enter task ID: 2
Enter new description: Clean kitchen and bathroom
Task updated: Clean kitchen and bathroom
```

### Step 5: Delete a Task

Select option `4` (Delete Task) and provide the task ID:

```
Select an option (1-6): 4
Enter task ID to delete: 1
Task deleted
```

Remaining tasks are automatically renumbered:
```
Select an option (1-6): 2
Tasks:
1. [ ] Clean kitchen and bathroom
```

### Step 6: Exit Application

Select option `6` (Exit) to close the application:

```
Select an option (1-6): 6
Goodbye!
```

**Important**: All task data is lost when you exit. Tasks are stored in memory only (per Phase I constraints).

## Common Tasks

### Toggle Task Status

You can mark a complete task as incomplete by using option 5 again:

```
Select an option (1-6): 5
Enter task ID: 1
Task marked as incomplete
```

### Handle Invalid Input

The application will display clear error messages for invalid input:

```
Select an option (1-6): 9
Error: Invalid option. Please enter a number between 1 and 6.
```

```
Select an option (1-6): 3
Enter task ID: 5
Error: Invalid task ID. Task not found.
```

```
Select an option (1-6): 1
Enter task description:
Error: Task description cannot be empty.
```

### Work with Empty Task List

If you have no tasks, viewing will show:

```
Select an option (1-6): 2
No tasks found
```

## Menu Options Summary

| Option | Action | Description |
|--------|---------|-------------|
| 1 | Add Task | Create a new task with a description |
| 2 | View Tasks | Display all tasks with their completion status |
| 3 | Update Task | Modify an existing task's description |
| 4 | Delete Task | Remove a task from the list |
| 5 | Mark Complete/Incomplete | Toggle a task's completion status |
| 6 | Exit | Close the application (data is not saved) |

## Limitations

- **No persistence**: Tasks are lost when the application exits
- **Single session**: Cannot save or load previous sessions
- **Single user**: No multi-user support
- **No categories/tags**: All tasks are in a single list
- **No due dates**: Only track completion status

## Tips

- Task IDs are sequential and renumbered after deletion
- Use the View Tasks option (2) frequently to check IDs
- All input is trimmed automatically (leading/trailing whitespace removed)
- The application supports unicode characters and special characters in descriptions
- Press Enter without input triggers "empty" validation error

## Getting Help

If you encounter issues:
1. Verify Python version: `python --version` (must be 3.11+)
2. Ensure you're in the correct directory
3. Review the error messages - they guide you to correct input
4. Check the specification document for detailed requirements: `specs/001-phase1-cli-todo/spec.md`

## Example Complete Session

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
Select an option (1-6): 1
Enter task description: Write project documentation
Task added: Write project documentation

Select an option (1-6): 1
Enter task description: Review pull request
Task added: Review pull request

Select an option (1-6): 2
Tasks:
1. [ ] Write project documentation
2. [ ] Review pull request

Select an option (1-6): 5
Enter task ID: 1
Task marked as complete

Select an option (1-6): 2
Tasks:
1. [X] Write project documentation
2. [ ] Review pull request

Select an option (1-6): 3
Enter task ID: 2
Enter new description: Review and merge pull request
Task updated: Review and merge pull request

Select an option (1-6): 6
Goodbye!
```

(Note: All tasks are now lost since application exited)
