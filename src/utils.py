"""
Module: utils.py
Purpose: Utility functions for the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §User Experience
    - Plan: @specs/001-todo-console-app/plan.md §Module Breakdown
    - Task: T-008
"""

import re
from typing import Tuple


def validate_task_id(task_id: str) -> bool:
    """
    Validate that a task ID is a positive integer.

    Args:
        task_id: String representation of task ID to validate

    Returns:
        True if task ID is valid, False otherwise

    References:
        - Constitution: @specs/constitution.md §Security & Privacy
        - Task: T-008
    """
    try:
        task_id_int = int(task_id)
        return task_id_int > 0
    except ValueError:
        return False


def parse_command(user_input: str) -> Tuple[str, list]:
    """
    Parse user command input into command and arguments.

    Args:
        user_input: Raw user input string

    Returns:
        Tuple of (command, arguments list)

    References:
        - Constitution: @specs/constitution.md §Security & Privacy
        - Task: T-008
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    
    command = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []
    
    return command, args


def is_valid_title(title: str) -> bool:
    """
    Check if a title is valid according to requirements.

    Args:
        title: Title string to validate

    Returns:
        True if title is valid, False otherwise

    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-008
        - Constitution: @specs/constitution.md §Security & Privacy
        - Task: T-008
    """
    # Check for minimum and maximum length
    if len(title) < 1 or len(title) > 100:
        return False
    
    # Check if title is not just whitespace
    if not title.strip():
        return False
    
    return True