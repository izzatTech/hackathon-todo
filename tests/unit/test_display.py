"""
Module: test_display.py
Purpose: Unit tests for the display module of the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Testing Strategy
    - Plan: @specs/001-todo-console-app/plan.md §Testing Strategy
    - Task: T-059
"""

from datetime import datetime
from io import StringIO
import sys
from unittest.mock import patch
from src.display import display_tasks, display_task, display_message, display_error
from src.models import Task


def test_display_tasks_empty():
    """Test display_tasks with empty list."""
    tasks = []
    
    # Capture stdout
    captured_output = StringIO()
    with patch('sys.stdout', new=captured_output):
        display_tasks(tasks)
    
    output = captured_output.getvalue()
    assert "No tasks found" in output


def test_display_tasks_with_data():
    """Test display_tasks with populated list."""
    task1 = Task(
        id=1,
        title="Task 1",
        description="Description 1",
        completed=False,
        created_at=datetime.now()
    )
    task2 = Task(
        id=2,
        title="Task 2",
        description="Description 2",
        completed=True,
        created_at=datetime.now()
    )
    tasks = [task1, task2]
    
    # Capture stdout
    captured_output = StringIO()
    with patch('sys.stdout', new=captured_output):
        display_tasks(tasks)
    
    output = captured_output.getvalue()
    assert "Task 1" in output
    assert "Task 2" in output
    assert "Incomplete" in output or "○" in output
    assert "Complete" in output or "✓" in output


def test_display_task():
    """Test display_task functionality."""
    task = Task(
        id=1,
        title="Test Task",
        description="Test Description",
        completed=False,
        created_at=datetime.now()
    )
    
    # Capture stdout
    captured_output = StringIO()
    with patch('sys.stdout', new=captured_output):
        display_task(task)
    
    output = captured_output.getvalue()
    assert "Task 1:" in output
    assert "Test Task" in output
    assert "Test Description" in output
    assert "Incomplete" in output


def test_display_message():
    """Test display_message functionality."""
    # Capture stdout
    captured_output = StringIO()
    with patch('sys.stdout', new=captured_output):
        display_message("Test message", "info")
    
    output = captured_output.getvalue()
    assert "Test message" in output


def test_display_error():
    """Test display_error functionality."""
    # Capture stdout
    captured_output = StringIO()
    with patch('sys.stdout', new=captured_output):
        display_error("Test error")
    
    output = captured_output.getvalue()
    assert "Error: Test error" in output