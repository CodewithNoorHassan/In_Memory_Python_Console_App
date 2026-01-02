# In-Memory Python Console Todo App

A simple, menu-driven console application for managing todo tasks entirely in memory.

## Features

- Add new tasks with unique IDs
- List all tasks with completion status
- Update task descriptions by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- All data stored in memory (no persistence)

## Requirements

- Python 3.13+
- UV package manager (optional, for environment management)

## Setup

### Using UV (recommended)

1. Install UV if you haven't already:
   ```bash
   pip install uv
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

### Using standard Python

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Usage

Run the application:

```bash
cd src
python main.py
```

The application provides a menu-driven interface:

1. **Add new task** - Enter a description to create a new task
2. **List all tasks** - View all tasks with their IDs and completion status
3. **Update task by ID** - Modify an existing task's description
4. **Delete task by ID** - Remove a task (with confirmation)
5. **Mark task as complete/incomplete** - Toggle a task's completion status
6. **Exit** - Quit the application

## Project Structure

```
.
├── src/
│   ├── main.py              # Application entry point
│   └── task_manager.py      # Core task logic
├── specs/                   # Feature specifications
├── specs/history/           # Previous spec iterations
├── sp.constitution.md       # Project constitution
├── CLAUDE.md               # Claude Code instructions
└── README.md               # This file
```

## Architecture

The application follows a modular design:

- `TaskManager` class handles all core task operations
- `Task` class represents individual tasks with ID, description, and completion status
- `main.py` provides the user interface and application flow

## Error Handling

- Invalid task IDs are handled gracefully with appropriate error messages
- Input validation prevents crashes from invalid user input
- Confirmation prompts prevent accidental deletions

## Limitations

- Data is stored only in memory and will be lost when the application exits
- No file persistence or database integration
- Console-based interface only