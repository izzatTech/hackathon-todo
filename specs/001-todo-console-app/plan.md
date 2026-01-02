# Implementation Plan: Todo Console Application - Phase I

**Branch**: `001-todo-console-app` | **Date**: 2026-01-02 | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a command-line todo application that allows users to add, view, update, delete, and mark tasks as complete/incomplete. The application will use in-memory storage for Phase I and follow SOLID principles with clear separation of concerns between data models, business logic, and user interface.

## Technical Context

**Language/Version**: Python 3.9+
**Primary Dependencies**: click for CLI, pytest for testing, rich for enhanced console output
**Storage**: In-memory dictionary (Phase I requirement)
**Testing**: pytest with 80%+ code coverage
**Target Platform**: Windows, macOS, and Linux
**Project Type**: Console application (single project)
**Performance Goals**: Sub-200ms response times for all operations
**Constraints**: <200ms p95 response time, <100MB memory, console interface only
**Scale/Scope**: Up to 100 tasks in memory, single user

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Code quality: All functions will include type hints and Google-style docstrings
- ✅ Architecture: Following SOLID principles with separation of concerns
- ✅ Error handling: Comprehensive with specific exception types
- ✅ Testing: Following TDD with 80%+ coverage requirement
- ✅ Performance: Ensuring sub-200ms response times
- ✅ Technology: Using only approved libraries (click, pytest, rich)
- ✅ User Experience: Intuitive CLI with friendly error messages
- ✅ Security: Input sanitization and limited error exposure

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-console-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py           # Entry point, CLI loop
├── task_manager.py   # TaskManager class, CRUD operations
├── models.py         # Task dataclass
├── display.py        # Console output formatting
└── utils.py          # Input validation, helpers

tests/
├── unit/
│   ├── test_models.py
│   ├── test_task_manager.py
│   └── test_display.py
└── integration/
    └── test_cli.py

requirements.txt
README.md
```

**Structure Decision**: Single project structure chosen to keep the console application simple and focused. The src/ directory contains all application code with clear separation of concerns between models, business logic, display, and utilities. Tests are organized by type (unit vs integration) to ensure comprehensive coverage.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
|           |            |                                     |

## Architecture Overview

```
+------------------+
|   User (CLI)     |
+--------+---------+
         |
         v
+--------+---------+
|   Main Loop      |
| (main.py)        |
+--------+---------+
         |
         v
+--------+---------+
|  Task Manager    |
| (Business Logic) |
+--------+---------+
         |
         v
+--------+---------+
|   Data Store     |
|  (Dictionary)    |
+------------------+
```

- **Main Loop (main.py)**: Handles user input, command parsing, and routing to appropriate functions. Provides the CLI interface.
- **Task Manager (task_manager.py)**: Contains all business logic for task operations (CRUD). Manages the in-memory storage.
- **Data Store**: Simple dictionary-based storage for tasks during the application session.
- **Models (models.py)**: Defines the Task data structure.
- **Display (display.py)**: Handles formatting and output to the console.
- **Utils (utils.py)**: Contains helper functions for validation and other utilities.

## Module Breakdown

#### src/main.py
**Purpose:** Application entry point and main loop
**Responsibilities:**
- Display menu
- Parse user commands
- Route to TaskManager
- Handle display formatting

**Functions:**
- `main() -> None` - Entry point
- `display_menu() -> None` - Show commands
- `handle_command(cmd: str) -> None` - Route commands
- `get_user_input(prompt: str) -> str` - Input helper

**Dependencies:** TaskManager, display

#### src/task_manager.py
**Purpose:** Business logic for task operations
**Responsibilities:**
- Create, read, update, delete tasks
- Manage in-memory storage
- Handle task state transitions

**Functions:**
- `add_task(title: str, description: str = "") -> Task` - Add new task
- `get_all_tasks() -> List[Task]` - Get all tasks
- `get_task(task_id: int) -> Optional[Task]` - Get specific task
- `update_task(task_id: int, title: str = None, description: str = None) -> bool` - Update task
- `delete_task(task_id: int) -> bool` - Delete task
- `toggle_task_status(task_id: int, completed: bool) -> bool` - Mark complete/incomplete

**Dependencies:** models

#### src/models.py
**Purpose:** Task data structure definition
**Responsibilities:**
- Define Task dataclass
- Include validation logic
- Handle serialization

**Functions:**
- `validate_title(title: str) -> bool` - Validate task title
- `validate_description(description: str) -> bool` - Validate task description

**Dependencies:** datetime, dataclasses

#### src/display.py
**Purpose:** Console output formatting
**Responsibilities:**
- Format task lists for display
- Show success/error messages
- Handle console output styling

**Functions:**
- `display_tasks(tasks: List[Task]) -> None` - Display all tasks
- `display_task(task: Task) -> None` - Display single task
- `display_message(message: str, message_type: str = "info") -> None` - Show messages
- `display_error(error: str) -> None` - Show error messages

**Dependencies:** rich (for enhanced console output)

#### src/utils.py
**Purpose:** Utility functions
**Responsibilities:**
- Input validation
- Helper functions
- Error handling utilities

**Functions:**
- `validate_task_id(task_id: str) -> bool` - Validate task ID input
- `parse_command(user_input: str) -> tuple` - Parse user commands
- `is_valid_title(title: str) -> bool` - Check if title is valid

**Dependencies:** None

## Data Structures

#### Task Model
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime
    
    # Validation logic in models.py
    # Serialization handled by dataclass
```

#### Storage
```python
# In-memory storage structure
tasks: Dict[int, Task] = {}
next_id: int = 1
```

## Function Signatures

#### src/task_manager.py
```python
def add_task(title: str, description: str = "") -> Task:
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
    """
    pass

def get_all_tasks() -> List[Task]:
    """
    Retrieves all tasks from storage.
    
    Returns:
        List of all Task objects, sorted by ID
        
    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-004
        - Constitution: @specs/constitution.md §Technical Excellence
    """
    pass

def get_task(task_id: int) -> Optional[Task]:
    """
    Retrieves a specific task by ID.
    
    Args:
        task_id: Unique identifier of the task
        
    Returns:
        Task object if found, None otherwise
        
    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-004
        - Constitution: @specs/constitution.md §Technical Excellence
    """
    pass

def update_task(task_id: int, title: str = None, description: str = None) -> bool:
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
    """
    pass

def delete_task(task_id: int) -> bool:
    """
    Removes a task from storage.
    
    Args:
        task_id: Unique identifier of the task to delete
        
    Returns:
        True if deletion was successful, False otherwise
        
    References:
        - Spec: @specs/001-todo-console-app/spec.md §FR-007
        - Constitution: @specs/constitution.md §Technical Excellence
    """
    pass

def toggle_task_status(task_id: int, completed: bool) -> bool:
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
    """
    pass
```

#### src/models.py
```python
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
    """
    pass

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
    """
    pass
```

## Implementation Sequence

Phase 1: Core Infrastructure
[ ] Task model (models.py)
[ ] Storage initialization (task_manager.py)

Phase 2: CRUD Operations
[ ] add_task()
[ ] get_all_tasks()
[ ] get_task()
[ ] update_task()
[ ] delete_task()
[ ] toggle_task_status()

Phase 3: User Interface
[ ] Main loop (main.py)
[ ] Display functions (display.py)
[ ] Input validation (utils.py)

Phase 4: Polish
[ ] Error messages
[ ] Help text
[ ] Edge cases

## Error Handling Strategy

- **ValueError**: Raised when invalid input is provided (e.g., empty title)
  - Where caught: In model validation functions and task manager methods
  - How handled: Caught in main loop and displayed to user with explanation
  - Example: "Error: Task title cannot be empty"

- **KeyError**: Raised when trying to access a non-existent task
  - Where caught: In task manager methods when accessing tasks by ID
  - How handled: Caught in main loop and displayed to user with explanation
  - Example: "Error: Task with ID 5 does not exist"

- **TypeError**: Raised when incorrect types are passed to functions
  - Where caught: In function type hints validation (runtime with additional checks)
  - How handled: Caught and converted to user-friendly error message
  - Example: "Error: Invalid input format"

## Testing Strategy

#### Unit Tests (tests/unit/)

**test_models.py:**
- Test Task dataclass creation with valid/invalid inputs
- Test validate_title() with various inputs (empty, too long, valid)
- Test validate_description() with various inputs (empty, too long, valid)

**test_task_manager.py:**
- Test add_task() with valid/invalid inputs
- Test get_all_tasks() with empty and populated storage
- Test get_task() with existing and non-existent IDs
- Test update_task() with valid/invalid inputs
- Test delete_task() with existing and non-existent IDs
- Test toggle_task_status() with existing and non-existent IDs

**test_display.py:**
- Test display_tasks() with various task lists
- Test display_task() with different task states
- Test display_message() with different message types
- Test display_error() with various error messages

#### Integration Tests (tests/integration/)

**test_cli.py:**
- Test end-to-end user flows (add, list, update, delete, complete)
- Test error handling in CLI context
- Test edge cases like invalid commands, non-existent task IDs

## Dependencies & Imports

```python
# Standard library only (Phase I)
from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List, Optional
import sys
import os
```

```python
# Approved external libraries
import click  # For CLI
from rich.console import Console  # For enhanced console output
from rich.table import Table  # For displaying task tables
```

## Integration Points

- **Main Loop → Task Manager**: Commands from main loop are routed to appropriate TaskManager methods
- **Task Manager → Models**: TaskManager uses Task dataclass and validation functions
- **Main Loop → Display**: Results from TaskManager operations are formatted using display functions
- **Main Loop → Utils**: Input validation and parsing happens through utility functions
- **Shared State**: TaskManager maintains the in-memory task storage that all operations access
- **Error Propagation**: Errors from lower layers (models, task manager) are caught and handled in main loop for user display