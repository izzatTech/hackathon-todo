# Todo Console Application

A command-line todo application that allows users to add, view, update, delete, and mark tasks as complete/incomplete. The application uses in-memory storage for Phase I and follows SOLID principles with clear separation of concerns between data models, business logic, and user interface.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks in a formatted list
- Mark tasks as complete or incomplete
- Update task titles and descriptions
- Delete tasks
- Command-line interface with intuitive commands

## Requirements

- Python 3.9+
- click >= 8.0.0
- pytest >= 7.0.0
- rich >= 12.0.0

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python -m src.main
```

### Available Commands

- `add` - Add a new task
- `list` - List all tasks
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete
- `update <id>` - Update a task's title or description
- `delete <id>` - Delete a task
- `help` - Show help information
- `quit` or `exit` - Exit the application

### Example Usage

1. Add a task:
   ```
   > add
   Enter title: Buy groceries
   Enter description (optional): Milk, bread, eggs
   Task added successfully with ID: 1
   ```

2. List all tasks:
   ```
   > list
   # This will display a formatted table of all tasks
   ```

3. Mark a task as complete:
   ```
   > complete 1
   Task 1 marked as complete
   ```

## Architecture

The application follows a clear separation of concerns:

- `models.py`: Defines the Task data structure
- `task_manager.py`: Contains all business logic for task operations (CRUD)
- `display.py`: Handles formatting and output to the console
- `utils.py`: Contains helper functions for validation and other utilities
- `main.py`: Application entry point and main loop

## Development

Run tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=src
```

## License

[Specify license here]