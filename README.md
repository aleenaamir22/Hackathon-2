# In-Memory Console Todo Application

A command-line todo application built using spec-driven development with clean architecture principles.

## Features

- ✅ **Add Tasks**: Create tasks with title and description
- 📋 **View Tasks**: Display all tasks with status indicators (○ incomplete, ✓ complete)
- ✏️ **Update Tasks**: Modify task title and/or description
- 🗑️ **Delete Tasks**: Remove tasks from the list
- ☑️ **Mark Complete/Incomplete**: Toggle task completion status

## Requirements

- Python 3.13 or higher
- pytest (for running tests)

## Installation

### Using pip

```bash
cd phase-1
pip install -e .
pip install pytest pytest-cov  # For development/testing
```

### Using uv (recommended)

```bash
cd phase-1
uv sync
```

## Running the Application

```bash
python run_todo.py
```

**Note**: On Windows, if you see Unicode encoding errors with the status indicators (✓/○), ensure your terminal supports UTF-8:

```powershell
# In PowerShell
$OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
python run_todo.py
```

Or use Windows Terminal / WSL which has better UTF-8 support.

### Menu Options

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
0. Exit
```

## Usage Examples

### Adding a Task

```
Choose an option: 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread

✓ Task added successfully!

○ Task #1: Buy groceries
  Description: Milk, eggs, bread
```

### Viewing All Tasks

```
Choose an option: 2

=== All Tasks ===

○ Task #1: Buy groceries
  Description: Milk, eggs, bread

✓ Task #2: Call dentist
  Description: Schedule annual checkup

Total: 2 tasks (1 completed, 1 incomplete)
```

### Marking a Task Complete

```
Choose an option: 5

--- Mark Task Complete ---
Enter task ID to mark as complete: 1

✓ Task marked as complete!

Task #1: Buy groceries
Status: Complete ✓
```

## Running Tests

### All tests

```bash
pytest tests/
```

### With coverage report

```bash
pytest tests/ --cov=src --cov-report=html
```

View the coverage report by opening `htmlcov/index.html` in a browser.

### Test Results

- ✅ 41 total tests
- ✅ 100% coverage on models, repository, and exceptions
- ✅ 98% coverage on services
- ✅ All TDD requirements met

## Architecture

The application follows **Clean Architecture** principles with four distinct layers:

```
src/
├── models/          # Data models (Task) and exceptions
├── repository/      # In-memory data storage
├── services/        # Business logic (TaskService)
├── cli/             # User interface (menu, formatter)
└── main.py          # Application entry point
```

### Dependency Flow

```
CLI → Service → Repository → Model
```

Each layer depends only on inner layers, ensuring loose coupling and high testability.

## Key Features

- **In-Memory Storage**: Data exists only during runtime (no persistence)
- **UTF-8 Support**: Handles emoji and international characters
- **Unique Sequential IDs**: Auto-generated, never reused
- **Input Validation**: Clear error messages for invalid operations
- **Clean Error Handling**: Errors to stderr, success to stdout
- **Type Hints**: Full Python 3.13+ type annotations
- **Comprehensive Tests**: Unit and integration tests with high coverage

## Design Decisions

See the `specs/001-todo-crud/` directory for detailed design documentation:

- **spec.md**: Feature specification with user stories
- **plan.md**: Implementation plan and architecture
- **data-model.md**: Task entity definition
- **contracts/cli-interface.md**: CLI operation specifications
- **tasks.md**: Task breakdown and execution order
- **research.md**: Technology decisions and rationale

## Constitution

This project follows the principles defined in `.specify/memory/constitution.md`:

1. **Clean Architecture**: Distinct layers with single responsibilities
2. **Test-First Development**: TDD with Red-Green-Refactor cycle
3. **Simplicity and YAGNI**: Only required features, no over-engineering
4. **Console Interface Standards**: Text-based menu with clear prompts
5. **Python Best Practices**: Type hints, docstrings, PEP 8 compliance
6. **Spec-Driven Development**: Full SDD workflow with artifact preservation

## License

This is a demonstration project for evaluators reviewing agentic, spec-driven software development workflows using Claude Code and Spec-Kit Plus.

## Contributing

This project was built entirely through spec-driven agentic development with no manual coding. See the `history/prompts/` directory for the complete development history.
