"""
Module: main.py
Purpose: Application entry point and main loop for the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §User Experience
    - Plan: @specs/001-todo-console-app/plan.md §Module Breakdown
    - Task: T-010
"""

from typing import Optional
from .task_manager import TaskManager
from .display import display_message, display_error, display_menu
from .utils import parse_command


def main() -> None:
    """
    Main entry point for the Todo Console Application.
    
    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-010
    """
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands or 'quit' to exit.")
    
    task_manager = TaskManager()
    
    while True:
        try:
            user_input = input("\nEnter command: ").strip()
            if not user_input:
                continue
                
            command, args = parse_command(user_input)
            
            if command in ['quit', 'exit']:
                print("Goodbye!")
                break
            elif command == 'help':
                display_help()
            else:
                handle_command(command, args, task_manager)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            display_error(f"An unexpected error occurred: {str(e)}")


def display_help() -> None:
    """
    Display help information for available commands.
    
    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-051
    """
    help_text = """
Available commands:
  add          - Add a new task
  list         - List all tasks
  complete     - Mark a task as complete (usage: complete <id>)
  incomplete   - Mark a task as incomplete (usage: incomplete <id>)
  update       - Update a task (usage: update <id>)
  delete       - Delete a task (usage: delete <id>)
  help         - Show this help message
  quit/exit    - Exit the application
    """
    display_message(help_text, "info")


def handle_command(command: str, args: list, task_manager: TaskManager) -> None:
    """
    Route commands to appropriate functions.

    Args:
        command: The command to handle
        args: Arguments for the command
        task_manager: TaskManager instance to use

    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-010, T-011
    """
    # This function will be expanded as we implement more features
    if command == "add":
        handle_add_command(task_manager)
    elif command == "list":
        handle_list_command(task_manager)
    elif command == "complete":
        handle_complete_command(args, task_manager)
    elif command == "incomplete":
        handle_incomplete_command(args, task_manager)
    elif command == "update":
        handle_update_command(args, task_manager)
    elif command == "delete":
        handle_delete_command(args, task_manager)
    else:
        display_error(f"Unknown command: {command}. Type 'help' for available commands.")


def handle_add_command(task_manager: TaskManager) -> None:
    """
    Handle the add command to create a new task.

    Args:
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-1
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-011
    """
    title = get_user_input("Enter title: ").strip()

    if not title:
        display_error("Title cannot be empty. Task not added.")
        return

    description = get_user_input("Enter description (optional): ").strip()

    try:
        task = task_manager.add_task(title, description)
        display_message(f"Task added successfully with ID: {task.id}", "success")
    except ValueError as e:
        display_error(f"Error adding task: {str(e)}")


def handle_list_command(task_manager: TaskManager) -> None:
    """
    Handle the list command to display all tasks.

    Args:
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-2
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-018
    """
    tasks = task_manager.get_all_tasks()
    from .display import display_tasks

    if not tasks:
        display_message("No tasks found.", "info")
    else:
        display_tasks(tasks)


def handle_complete_command(args: list, task_manager: TaskManager) -> None:
    """
    Handle the complete command to mark a task as complete.

    Args:
        args: Arguments for the command (task ID)
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-3
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-023
    """
    if not args:
        display_error("Please provide a task ID. Usage: complete <id>")
        return

    task_id_str = args[0]

    # Validate task ID
    from .utils import validate_task_id
    if not validate_task_id(task_id_str):
        display_error("Invalid task ID. Please provide a positive integer.")
        return

    task_id = int(task_id_str)

    # Toggle task status to complete
    success = task_manager.toggle_task_status(task_id, True)

    if success:
        display_message(f"Task {task_id} marked as complete.", "success")
    else:
        display_error(f"Task with ID {task_id} not found.")


def handle_incomplete_command(args: list, task_manager: TaskManager) -> None:
    """
    Handle the incomplete command to mark a task as incomplete.

    Args:
        args: Arguments for the command (task ID)
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-3
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-024
    """
    if not args:
        display_error("Please provide a task ID. Usage: incomplete <id>")
        return

    task_id_str = args[0]

    # Validate task ID
    from .utils import validate_task_id
    if not validate_task_id(task_id_str):
        display_error("Invalid task ID. Please provide a positive integer.")
        return

    task_id = int(task_id_str)

    # Toggle task status to incomplete
    success = task_manager.toggle_task_status(task_id, False)

    if success:
        display_message(f"Task {task_id} marked as incomplete.", "success")
    else:
        display_error(f"Task with ID {task_id} not found.")


def handle_update_command(args: list, task_manager: TaskManager) -> None:
    """
    Handle the update command to update a task's title or description.

    Args:
        args: Arguments for the command (task ID)
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-4
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-031
    """
    if not args:
        display_error("Please provide a task ID. Usage: update <id>")
        return

    task_id_str = args[0]

    # Validate task ID
    from .utils import validate_task_id
    if not validate_task_id(task_id_str):
        display_error("Invalid task ID. Please provide a positive integer.")
        return

    task_id = int(task_id_str)

    # Get current task to show existing values
    current_task = task_manager.get_task(task_id)
    if not current_task:
        display_error(f"Task with ID {task_id} not found.")
        return

    # Get new title (or keep current if empty input)
    new_title = get_user_input(f"Enter new title (current: '{current_task.title}', leave blank to keep current): ").strip()
    if new_title == "":
        new_title = None  # Keep current title
    elif new_title == current_task.title:
        new_title = None  # Keep current title if same input

    # Get new description (or keep current if empty input)
    new_description = get_user_input(f"Enter new description (current: '{current_task.description}', leave blank to keep current): ").strip()
    if new_description == "":
        new_description = None  # Keep current description
    elif new_description == current_task.description:
        new_description = None  # Keep current description if same input

    try:
        # Update the task
        success = task_manager.update_task(task_id, new_title, new_description)

        if success:
            display_message(f"Task {task_id} updated successfully.", "success")
        else:
            display_error(f"Failed to update task {task_id}.")
    except ValueError as e:
        display_error(f"Error updating task: {str(e)}")


def handle_delete_command(args: list, task_manager: TaskManager) -> None:
    """
    Handle the delete command to remove a task.

    Args:
        args: Arguments for the command (task ID)
        task_manager: TaskManager instance to use

    References:
        - Spec: @specs/001-todo-console-app/spec.md §US-5
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-038
    """
    if not args:
        display_error("Please provide a task ID. Usage: delete <id>")
        return

    task_id_str = args[0]

    # Validate task ID
    from .utils import validate_task_id
    if not validate_task_id(task_id_str):
        display_error("Invalid task ID. Please provide a positive integer.")
        return

    task_id = int(task_id_str)

    # Delete the task
    success = task_manager.delete_task(task_id)

    if success:
        display_message(f"Task {task_id} deleted successfully.", "success")
    else:
        display_error(f"Task with ID {task_id} not found.")


def get_user_input(prompt: str) -> str:
    """
    Get input from the user with a prompt.

    Args:
        prompt: The prompt to display to the user

    Returns:
        The user's input string

    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-010
    """
    return input(prompt).strip()


if __name__ == "__main__":
    main()