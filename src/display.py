"""
Module: display.py
Purpose: Console output formatting for the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §User Experience
    - Plan: @specs/001-todo-console-app/plan.md §Module Breakdown
    - Task: T-007
"""

from typing import List
from rich.console import Console
from rich.table import Table
from rich.text import Text
from .models import Task


console = Console()


def display_tasks(tasks: List[Task]) -> None:
    """
    Display all tasks in a formatted table.

    Args:
        tasks: List of Task objects to display

    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-004
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-017
    """
    if not tasks:
        console.print("[bold]No tasks found.[/bold]")
        return

    table = Table(title="Your Tasks")
    table.add_column("ID", style="dim", width=5)
    table.add_column("Title", min_width=15)
    table.add_column("Status", width=10)
    table.add_column("Description", min_width=20)

    for task in tasks:
        status = "[green]✓ Complete[/green]" if task.completed else "[red]○ Incomplete[/red]"
        table.add_row(
            str(task.id),
            task.title,
            status,
            task.description
        )

    console.print(table)


def display_task(task: Task) -> None:
    """
    Display a single task with formatting.

    Args:
        task: Task object to display

    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-007
    """
    status = "Complete" if task.completed else "Incomplete"
    console.print(f"[bold]Task {task.id}:[/bold] {task.title}")
    console.print(f"[bold]Status:[/bold] {status}")
    if task.description:
        console.print(f"[bold]Description:[/bold] {task.description}")
    console.print(f"[bold]Created:[/bold] {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")


def display_message(message: str, message_type: str = "info") -> None:
    """
    Display a formatted message to the user.

    Args:
        message: Message text to display
        message_type: Type of message ('info', 'success', 'warning', 'error')

    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-007
    """
    if message_type == "success":
        console.print(f"[green]{message}[/green]")
    elif message_type == "warning":
        console.print(f"[yellow]{message}[/yellow]")
    elif message_type == "error":
        console.print(f"[red]{message}[/red]")
    else:  # info
        console.print(message)


def display_error(error: str) -> None:
    """
    Display an error message to the user.

    Args:
        error: Error message to display

    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-009
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-045
    """
    console.print(f"[red]Error: {error}[/red]")


def display_menu() -> None:
    """
    Display the main menu with available commands.

    References:
        - Constitution: @specs/constitution.md §User Experience
        - Task: T-012
    """
    menu_text = """
Available commands:
  add          - Add a new task
  list         - List all tasks
  complete     - Mark a task as complete (usage: complete <id>)
  incomplete   - Mark a task as incomplete (usage: incomplete <id>)
  update       - Update a task (usage: update <id>)
  delete       - Delete a task (usage: delete <id>)
  help         - Show detailed help information
  quit/exit    - Exit the application
    """
    console.print(menu_text)