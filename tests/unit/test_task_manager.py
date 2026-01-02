"""
Module: test_task_manager.py
Purpose: Unit tests for the task_manager module of the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Testing Strategy
    - Plan: @specs/001-todo-console-app/plan.md §Testing Strategy
    - Task: T-059
"""

import pytest
from datetime import datetime
from src.task_manager import TaskManager
from src.models import Task


def test_add_task_valid():
    """Test add_task with valid inputs."""
    tm = TaskManager()
    task = tm.add_task("Test Title", "Test Description")
    
    assert isinstance(task, Task)
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed is False
    assert isinstance(task.created_at, datetime)


def test_add_task_invalid_title():
    """Test add_task with invalid title."""
    tm = TaskManager()
    
    with pytest.raises(ValueError):
        tm.add_task("", "Test Description")  # Empty title
    
    with pytest.raises(ValueError):
        tm.add_task("   ", "Test Description")  # Whitespace only
    
    with pytest.raises(ValueError):
        tm.add_task("A" * 101, "Test Description")  # Title too long


def test_get_all_tasks_empty():
    """Test get_all_tasks with empty storage."""
    tm = TaskManager()
    tasks = tm.get_all_tasks()
    
    assert tasks == []


def test_get_all_tasks_with_data():
    """Test get_all_tasks with populated storage."""
    tm = TaskManager()
    tm.add_task("Task 1", "Description 1")
    tm.add_task("Task 2", "Description 2")
    
    tasks = tm.get_all_tasks()
    
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"


def test_get_task_existing():
    """Test get_task with existing task."""
    tm = TaskManager()
    added_task = tm.add_task("Test Task", "Test Description")
    
    retrieved_task = tm.get_task(added_task.id)
    
    assert retrieved_task is not None
    assert retrieved_task.id == added_task.id
    assert retrieved_task.title == added_task.title


def test_get_task_nonexistent():
    """Test get_task with non-existent task."""
    tm = TaskManager()
    
    retrieved_task = tm.get_task(999)
    
    assert retrieved_task is None


def test_update_task_valid():
    """Test update_task with valid inputs."""
    tm = TaskManager()
    task = tm.add_task("Original Title", "Original Description")
    
    result = tm.update_task(task.id, "New Title", "New Description")
    
    assert result is True
    updated_task = tm.get_task(task.id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_invalid():
    """Test update_task with invalid inputs."""
    tm = TaskManager()
    task = tm.add_task("Original Title", "Original Description")
    
    with pytest.raises(ValueError):
        tm.update_task(task.id, "A" * 101)  # Title too long


def test_update_task_nonexistent():
    """Test update_task with non-existent task."""
    tm = TaskManager()
    
    result = tm.update_task(999, "New Title")
    
    assert result is False


def test_delete_task_existing():
    """Test delete_task with existing task."""
    tm = TaskManager()
    task = tm.add_task("Test Task", "Test Description")
    
    result = tm.delete_task(task.id)
    
    assert result is True
    assert tm.get_task(task.id) is None


def test_delete_task_nonexistent():
    """Test delete_task with non-existent task."""
    tm = TaskManager()
    
    result = tm.delete_task(999)
    
    assert result is False


def test_toggle_task_status():
    """Test toggle_task_status functionality."""
    tm = TaskManager()
    task = tm.add_task("Test Task", "Test Description")
    
    # Initially should be False
    assert task.completed is False
    
    # Mark as complete
    result = tm.toggle_task_status(task.id, True)
    assert result is True
    
    updated_task = tm.get_task(task.id)
    assert updated_task.completed is True
    
    # Mark as incomplete
    result = tm.toggle_task_status(task.id, False)
    assert result is True
    
    updated_task = tm.get_task(task.id)
    assert updated_task.completed is False


def test_toggle_task_status_nonexistent():
    """Test toggle_task_status with non-existent task."""
    tm = TaskManager()
    
    result = tm.toggle_task_status(999, True)
    
    assert result is False