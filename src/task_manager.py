"""
Module: task_manager.py
Purpose: Business logic for task operations in the Todo Console Application
References:
    - Spec: @specs/001-todo-console-app/spec.md §Requirements
    - Plan: @specs/001-todo-console-app/plan.md §Module Breakdown
    - Task: T-005, T-006
"""

from typing import Dict, List, Optional
from datetime import datetime
from .models import Task, validate_title, validate_description


# In-memory storage structure
tasks: Dict[int, Task] = {}
next_id: int = 1


class TaskManager:
    """
    Contains all business logic for task operations (CRUD). Manages the in-memory storage.
    """
    
    def __init__(self):
        """
        Initialize the TaskManager with empty task storage.
        """
        global tasks, next_id
        self.tasks = tasks
        self.next_id = next_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates a new task and adds it to storage.

        Args:
            title: Task title (1-100 chars, required)
            description: Task description (0-500 chars, optional)

        Returns:
            The created Task object

        Raises:
            ValueError: If title is empty or too long

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-001, §FR-002, §FR-008
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-009
        """
        global next_id

        if not validate_title(title):
            raise ValueError("Title must be 1-100 characters and not empty")

        if not validate_description(description):
            raise ValueError("Description must be 0-500 characters")

        task_id = next_id
        next_id += 1

        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip() if description else "",
            completed=False,
            created_at=datetime.now()
        )

        self.tasks[task_id] = task
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks from storage.

        Returns:
            List of all Task objects, sorted by ID

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-004
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-016
        """
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a specific task by ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            Task object if found, None otherwise

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-004
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-008
        """
        return self.tasks.get(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates an existing task's title or description.

        Args:
            task_id: Unique identifier of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update was successful, False otherwise

        Raises:
            ValueError: If new title is invalid

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-006, §FR-008
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-030
        """
        if task_id not in self.tasks:
            return False
        
        task = self.tasks[task_id]
        
        # Update title if provided
        if title is not None:
            if not validate_title(title):
                raise ValueError("Title must be 1-100 characters and not empty")
            task.title = title.strip()
        
        # Update description if provided
        if description is not None:
            if not validate_description(description):
                raise ValueError("Description must be 0-500 characters")
            task.description = description.strip() if description else ""
        
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task from storage.

        Args:
            task_id: Unique identifier of the task to delete

        Returns:
            True if deletion was successful, False otherwise

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-007
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-037
        """
        if task_id not in self.tasks:
            return False
        
        del self.tasks[task_id]
        return True

    def toggle_task_status(self, task_id: int, completed: bool) -> bool:
        """
        Changes the completion status of a task.

        Args:
            task_id: Unique identifier of the task
            completed: New completion status (True for complete, False for incomplete)

        Returns:
            True if status change was successful, False otherwise

        References:
            - Spec: @specs/001-todo-console-app/spec.md §FR-005
            - Constitution: @specs/constitution.md §Technical Excellence
            - Task: T-022
        """
        if task_id not in self.tasks:
            return False
        
        task = self.tasks[task_id]
        task.completed = completed
        return True