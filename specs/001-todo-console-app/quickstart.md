# Quickstart Guide: Todo Console Application - Phase I

## Prerequisites
- Python 3.9 or higher
- pip package manager

## Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies:
   ```bash
   pip install click pytest rich
   ```

## Running the Application
1. Navigate to the project root directory
2. Run the application:
   ```bash
   python src/main.py
   ```

## Available Commands
- `add` - Add a new task
- `list` - List all tasks
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete
- `update <id>` - Update a task's title or description
- `delete <id>` - Delete a task
- `help` - Show help information
- `quit` or `exit` - Exit the application

## Example Usage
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
   ID  | Title          | Status      | Description
   ----|----------------|-------------|----------------------
   1   | Buy groceries  | Incomplete  | Milk, bread, eggs
   ```

3. Mark a task as complete:
   ```
   > complete 1
   Task 1 marked as complete
   ```

4. Update a task:
   ```
   > update 1
   Enter new title (leave blank to keep current): Buy groceries and cook dinner
   Enter new description (leave blank to keep current): Milk, bread, eggs, chicken
   Task updated successfully
   ```

5. Delete a task:
   ```
   > delete 1
   Task 1 deleted successfully
   ```

## Development
1. Run tests:
   ```bash
   pytest
   ```

2. Run tests with coverage:
   ```bash
   pytest --cov=src
   ```

## Troubleshooting
- If you get import errors, ensure you have installed the required dependencies: `pip install click pytest rich`
- If the application doesn't start, check that you're running Python 3.9 or higher: `python --version`