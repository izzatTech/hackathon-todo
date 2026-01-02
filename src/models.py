"""
Module: models.py
Purpose: Defines the Task data model for the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Data Model
    - Plan: @specs/001-todo-console-app/plan.md §Data Structures
    - Task: T-004
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with attributes: ID (unique identifier), 
    Title (required string), Description (optional string), Status (boolean - 
    complete/incomplete), CreatedAt (timestamp).
    
    Attributes:
        id: Unique identifier for the task, auto-generated
        title: Task title, required, 1-100 characters
        description: Task description, optional, 0-500 characters
        completed: Completion status, default False
        created_at: Timestamp when task was created
    """
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime


def validate_title(title: str) -> bool:
    """
    Validates that a task title meets requirements.

    Args:
        title: Title to validate

    Returns:
        True if title is valid, False otherwise

    Requirements:
        - Length between 1 and 100 characters
        - Not empty or whitespace only

    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-008
        - Constitution: @specs/constitution.md §Technical Excellence
        - Task: T-004
    """
    if not title or not title.strip():
        return False
    if len(title.strip()) < 1 or len(title.strip()) > 100:
        return False
    return True


def validate_description(description: str) -> bool:
    """
    Validates that a task description meets requirements.

    Args:
        description: Description to validate

    Returns:
        True if description is valid, False otherwise

    Requirements:
        - Length between 0 and 500 characters

    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-001
        - Constitution: @specs/constitution.md §Technical Excellence
        - Task: T-004
    """
    if description is None:
        return True  # Description is optional
    if len(description) > 500:
        return False
    return True