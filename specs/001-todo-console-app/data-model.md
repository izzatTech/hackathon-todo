# Data Model: Todo Console Application - Phase I

## Task Entity

### Attributes
- **id** (int): Unique identifier for the task, auto-generated
- **title** (str): Task title, required, 1-100 characters
- **description** (str): Task description, optional, 0-500 characters
- **completed** (bool): Completion status, default False
- **created_at** (datetime): Timestamp when task was created

### Validation Rules
- **id**: Must be a positive integer, unique across all tasks
- **title**: 
  - Required (not None or empty after stripping whitespace)
  - Length between 1 and 100 characters (inclusive)
  - Cannot contain only whitespace
- **description**: 
  - Optional (can be None or empty)
  - Length between 0 and 500 characters (inclusive)
- **completed**: Must be a boolean value
- **created_at**: Must be a valid datetime object

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete

## Storage Model

### In-Memory Dictionary
- **Structure**: `tasks: Dict[int, Task] = {}`
- **Key**: Task ID (integer)
- **Value**: Task object
- **Access**: O(1) lookup by ID

### ID Generation
- **Structure**: `next_id: int = 1`
- **Mechanism**: Incremental integer starting from 1
- **Assignment**: New tasks receive the current `next_id` value, then `next_id` is incremented

## Relationships
- No relationships in Phase I (single entity model)
- Future phases may introduce relationships (e.g., tags, categories, dependencies)