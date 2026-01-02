# Evolution of Todo - Phase I

A simple in-memory CLI todo application for tracking tasks.

## Features

- Add tasks with descriptions
- View all tasks with completion status
- Update task descriptions
- Delete tasks
- Mark tasks as complete/incomplete

## Installation

1. Ensure Python 3.11 or higher is installed:
```bash
python --version
```

2. Clone the repository:
```bash
git clone <repository-url>
cd evolution-of-todo
```

3. (Optional) Create a virtual environment:
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

4. No external dependencies required - uses Python standard library only

## Usage

Run the application:
```bash
python src/main.py
```

### Menu Options

1. **Add Task** - Create a new task
2. **View Tasks** - Display all tasks with status
3. **Update Task** - Modify a task's description
4. **Delete Task** - Remove a task
5. **Mark Complete/Incomplete** - Toggle task completion status
6. **Exit** - Close the application

### Example Session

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

Select an option (1-6): 2

Tasks:
1. [ ] Write project documentation

Select an option (1-6): 5
Enter task ID: 1
Task marked as complete

Select an option (1-6): 6
Goodbye!
```

## Important Notes

- **No Persistence**: All task data is lost when you exit the application
- **Single Session**: Each run starts with an empty task list
- **Sequential IDs**: Tasks are numbered 1, 2, 3... and renumbered after deletion

## Limitations

This is Phase I of the "Evolution of Todo" project with the following constraints:
- No file storage or database persistence
- No user authentication
- No multi-user support
- No task categories, tags, or priorities
- No due dates or reminders
- No undo/redo functionality

## Development

See [spec.md](specs/001-phase1-cli-todo/spec.md) for detailed requirements and acceptance criteria.

## License

[To be determined]
