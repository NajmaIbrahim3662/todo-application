"""Main entry point for Phase I CLI Todo Application.

This module provides the main application loop and entry point.
Reference: specs/001-phase1-cli-todo/contracts/api-contracts.md - Menu Interface Contract
"""

from services.task_manager import TaskManager
from cli.menu import (
    display_menu,
    get_user_menu_choice,
    handle_add_task,
    handle_view_tasks,
    handle_update_task,
    handle_delete_task,
    handle_toggle_task_status,
    handle_exit,
)


def main() -> None:
    """Main application loop with menu display and choice handling.

    Reference: FR-018 - Loop back to main menu after each operation
    """
    task_manager = TaskManager()

    while True:
        try:
            display_menu()
            choice = get_user_menu_choice()

            if choice == 1:
                handle_add_task(task_manager)
            elif choice == 2:
                handle_view_tasks(task_manager)
            elif choice == 3:
                handle_update_task(task_manager)
            elif choice == 4:
                handle_delete_task(task_manager)
            elif choice == 5:
                handle_toggle_task_status(task_manager)
            elif choice == 6:
                handle_exit()
                break  # Exit the loop
        except ValueError as e:
            # Validation errors from menu choice
            print(str(e))
        except Exception as e:
            # Graceful handling of unexpected errors
            print(f"An unexpected error occurred: {e}")
            print("Please try again or restart the application.")


if __name__ == "__main__":
    main()
