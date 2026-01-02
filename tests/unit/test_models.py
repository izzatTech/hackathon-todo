"""
Module: test_models.py
Purpose: Unit tests for the models module of the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Testing Strategy
    - Plan: @specs/001-todo-console-app/plan.md §Testing Strategy
    - Task: T-059
"""

import pytest
from datetime import datetime
from src.models import Task, validate_title, validate_description


def test_task_creation():
    """Test Task dataclass creation with valid inputs."""
    task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        completed=False,
        created_at=datetime.now()
    )
    
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False
    assert isinstance(task.created_at, datetime)


def test_validate_title_valid():
    """Test validate_title with valid inputs."""
    assert validate_title("Valid title") is True
    assert validate_title("A" * 100) is True  # Maximum length
    assert validate_title(" A title with spaces ") is True


def test_validate_title_invalid():
    """Test validate_title with invalid inputs."""
    assert validate_title("") is False  # Empty
    assert validate_title("   ") is False  # Whitespace only
    assert validate_title(None) is False  # None (will cause TypeError in actual usage)
    assert validate_title("A" * 101) is False  # Too long


def test_validate_description_valid():
    """Test validate_description with valid inputs."""
    assert validate_description("Valid description") is True
    assert validate_description("A" * 500) is True  # Maximum length
    assert validate_description("") is True  # Empty is valid
    assert validate_description(None) is True  # None is valid (optional)


def test_validate_description_invalid():
    """Test validate_description with invalid inputs."""
    assert validate_description("A" * 501) is False  # Too long