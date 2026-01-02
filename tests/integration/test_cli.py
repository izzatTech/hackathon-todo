"""
Module: test_cli.py
Purpose: Integration tests for the CLI of the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Testing Strategy
    - Plan: @specs/001-todo-console-app/plan.md §Testing Strategy
    - Task: T-059
"""

from datetime import datetime
from io import StringIO
import sys
from unittest.mock import patch, MagicMock
from src.main import handle_command, handle_add_command, handle_list_command
from src.task_manager import TaskManager


def test_add_and_list_integration():
    """Test adding a task and then listing it."""
    task_manager = TaskManager()
    
    # Mock user input for add command
    with patch('src.main.get_user_input', side_effect=['Test Task', 'Test Description']):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            handle_add_command(task_manager)
            output = fake_out.getvalue()
            assert "Task added successfully" in output
    
    # Now list the tasks
    with patch('sys.stdout', new=StringIO()) as fake_out:
        handle_list_command(task_manager)
        output = fake_out.getvalue()
        assert "Test Task" in output
        assert "Test Description" in output


def test_complete_task_integration():
    """Test adding and then completing a task."""
    task_manager = TaskManager()
    
    # Add a task first
    task = task_manager.add_task("Test Task", "Test Description")
    
    # Mock command parsing to simulate 'complete 1'
    with patch('sys.stdout', new=StringIO()) as fake_out:
        handle_command("complete", ["1"], task_manager)
        output = fake_out.getvalue()
        assert "marked as complete" in output
    
    # Verify the task is now complete
    updated_task = task_manager.get_task(task.id)
    assert updated_task.completed is True


def test_update_task_integration():
    """Test adding and then updating a task."""
    task_manager = TaskManager()
    
    # Add a task first
    task = task_manager.add_task("Original Title", "Original Description")
    
    # Mock user input for update command
    with patch('src.main.get_user_input', side_effect=['New Title', 'New Description']):
        with patch('sys.stdout', new=StringIO()) as fake_out:
            from src.main import handle_update_command
            handle_update_command(["1"], task_manager)
            output = fake_out.getvalue()
            assert "updated successfully" in output
    
    # Verify the task was updated
    updated_task = task_manager.get_task(task.id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_delete_task_integration():
    """Test adding and then deleting a task."""
    task_manager = TaskManager()
    
    # Add a task first
    task = task_manager.add_task("Test Task", "Test Description")
    
    # Verify task exists
    assert task_manager.get_task(task.id) is not None
    
    # Delete the task
    with patch('sys.stdout', new=StringIO()) as fake_out:
        from src.main import handle_delete_command
        handle_delete_command(["1"], task_manager)
        output = fake_out.getvalue()
        assert "deleted successfully" in output
    
    # Verify task no longer exists
    assert task_manager.get_task(task.id) is None