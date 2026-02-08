# Quickstart Guide: In-Memory Console Todo Application

**Feature**: 001-todo-crud | **Date**: 2026-02-08 | **Phase**: 1 (Design)

## Overview

This guide provides setup instructions and usage examples for the In-Memory Console Todo Application. The application is a command-line tool for managing tasks with Add, View, Update, Delete, and Mark Complete/Incomplete operations.

**Important**: All data is stored in memory only. Tasks will be lost when the application exits.

---

## Prerequisites

### System Requirements

- **Operating System**: Windows with WSL 2 (Ubuntu 22.04), macOS, or Linux
- **Python**: Version 3.13 or higher
- **Package Manager**: UV (recommended) or pip
- **Terminal**: Any terminal with UTF-8 support

### Check Python Version

```bash
python --version
# Should show: Python 3.13.0 or higher
```

If Python 3.13+ is not installed, install it via:
- **Ubuntu/WSL**: `sudo apt update && sudo apt install python3.13`
- **macOS**: `brew install python@3.13`
- **Windows**: Download from [python.org](https://www.python.org/)

### Install UV (Recommended)

UV is a fast Python package manager. Install it with:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Alternatively, use pip (standard Python package manager):
```bash
pip install uv
```

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd phase-1
```

### 2. Verify Project Structure

```bash
ls -la
# Should see: src/, tests/, specs/, .specify/, CLAUDE.md, README.md
```

### 3. Install Dependencies

**Using UV** (recommended):
```bash
uv sync
```

This installs:
- pytest (development dependency for testing)
- No runtime dependencies (application uses Python standard library only)

**Using pip**:
```bash
pip install -e .
pip install pytest  # For development/testing
```

### 4. Verify Installation

Run tests to ensure everything is set up correctly:

```bash
pytest tests/
```

Expected output:
```
============================= test session starts ==============================
...
collected X items

tests/unit/test_task_model.py ........                                    [...]
tests/unit/test_task_service.py ........                                  [...]
tests/integration/test_task_workflows.py ........                         [...]

============================== X passed in 0.XXs ===============================
```

---

## Running the Application

### Start the Application

**From project root**:
```bash
python src/main.py
```

**Using UV**:
```bash
uv run python src/main.py
```

**Expected Output**:
```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
0. Exit

Choose an option:
```

---

## Usage Examples

### Example 1: Add a New Task

**Steps**:
1. Select option `1` (Add Task)
2. Enter title: `Buy groceries`
3. Enter description: `Milk, eggs, bread, coffee`

**Output**:
```
Enter task title: Buy groceries
Enter task description (optional, press Enter to skip): Milk, eggs, bread, coffee

✓ Task added successfully!

Task #1: Buy groceries
Description: Milk, eggs, bread, coffee
Status: Incomplete

Press Enter to continue...
```

### Example 2: View All Tasks

**Steps**:
1. Select option `2` (View Tasks)

**Output**:
```
=== All Tasks ===

○ Task #1: Buy groceries
  Description: Milk, eggs, bread, coffee

○ Task #2: Call dentist
  Description: Schedule annual checkup

✓ Task #3: Review pull request
  Description: Check code quality and tests

Total: 3 tasks (1 completed, 2 incomplete)

Press Enter to continue...
```

### Example 3: Mark Task Complete

**Steps**:
1. Select option `5` (Mark Task Complete)
2. Enter task ID: `1`

**Output**:
```
Enter task ID to mark as complete: 1

✓ Task marked as complete!

Task #1: Buy groceries
Status: Complete ✓

Press Enter to continue...
```

### Example 4: Update Task

**Steps**:
1. Select option `3` (Update Task)
2. Enter task ID: `2`
3. Select option `1` (Update title only)
4. Enter new title: `Call dentist - urgent`

**Output**:
```
Enter task ID to update: 2

Current task:
  Task #2: Call dentist
  Description: Schedule annual checkup
  Status: Incomplete

Update options:
1. Update title only
2. Update description only
3. Update both title and description
0. Cancel

Choose an option: 1

Enter new title (leave blank to keep current): Call dentist - urgent

✓ Task updated successfully!

Task #2: Call dentist - urgent
Description: Schedule annual checkup
Status: Incomplete

Press Enter to continue...
```

### Example 5: Delete Task

**Steps**:
1. Select option `4` (Delete Task)
2. Enter task ID: `3`
3. Confirm deletion: `y`

**Output**:
```
Enter task ID to delete: 3

Task #3: Review pull request
Description: Check code quality and tests

Are you sure you want to delete this task? (y/n): y

✓ Task deleted successfully!

Task #3 has been removed.

Press Enter to continue...
```

### Example 6: Mark Task Incomplete

**Steps**:
1. Select option `6` (Mark Task Incomplete)
2. Enter task ID: `1`

**Output**:
```
Enter task ID to mark as incomplete: 1

✓ Task marked as incomplete!

Task #1: Buy groceries
Status: Incomplete ○

Press Enter to continue...
```

### Example 7: Exit Application

**Steps**:
1. Select option `0` (Exit)

**Output**:
```
Thank you for using Todo Application!

Goodbye!
```

---

## Error Handling Examples

### Error: Empty Title

**Scenario**: Try to add task without title

```
Enter task title:
✗ Error: Title cannot be empty

Press Enter to continue...
```

### Error: Invalid Task ID

**Scenario**: Try to update non-existent task

```
Enter task ID to update: 999
✗ Error: Task with ID 999 not found

Press Enter to continue...
```

### Error: Invalid Menu Choice

**Scenario**: Enter invalid menu option

```
Choose an option: 9
Invalid choice. Please enter a number between 0 and 6.

Choose an option:
```

### Error: Invalid ID Format

**Scenario**: Enter non-numeric ID

```
Enter task ID to delete: abc
Invalid ID format. Please enter a number.

Enter task ID to delete:
```

---

## Keyboard Shortcuts

### Ctrl+C (Exit)

Press `Ctrl+C` at any time to exit the application gracefully:

```
^C
Operation cancelled. Exiting application.

Thank you for using Todo Application!
Goodbye!
```

### Enter Key

- At pause prompts: Continue to main menu
- At description prompt: Skip description (accept empty)
- At confirmation prompt: Re-prompt (not a valid y/n)

---

## Common Workflows

### Workflow 1: Daily Task Management

1. **Start application**: `python src/main.py`
2. **Add today's tasks**: Use option 1 to add multiple tasks
3. **View task list**: Use option 2 to see all tasks
4. **Complete tasks**: Use option 5 as you finish each task
5. **Review remaining tasks**: Use option 2 to see what's left
6. **Exit**: Use option 0 when done

### Workflow 2: Task Editing

1. **View tasks**: Option 2 to see all tasks and IDs
2. **Update task**: Option 3, enter ID, choose what to update
3. **Verify change**: Option 2 to confirm update

### Workflow 3: Task Cleanup

1. **View completed tasks**: Option 2 to see completed tasks (✓)
2. **Delete completed tasks**: Option 4 for each completed task ID
3. **Confirm list**: Option 2 to verify deletions

---

## Tips & Best Practices

### Task Organization

- **Use descriptive titles**: Make titles short but clear (e.g., "Buy groceries" not "Shop")
- **Add details in description**: Use description for specifics (what to buy, why it's needed)
- **Mark complete immediately**: Update status right after finishing to track progress
- **Delete old tasks**: Remove completed tasks you no longer need to review

### Input Tips

- **Press Enter to skip description**: If task title is self-explanatory
- **Use UTF-8 characters**: Emoji and international characters are supported (📚, 中文, etc.)
- **Confirm before delete**: Always review task details before confirming deletion
- **Use Ctrl+C to exit quickly**: No need to return to menu first

### Performance

- **Application handles 1000+ tasks**: No performance degradation expected
- **Operations complete in <1 second**: Fast response times even with many tasks
- **In-memory only**: No disk I/O delays

### Limitations

- **No persistence**: All tasks lost on exit (intentional design)
- **Single user**: No concurrent access or multi-user support
- **No undo**: Deleted tasks cannot be recovered
- **No search**: View all tasks only (no filtering)

---

## Troubleshooting

### Application Won't Start

**Problem**: `python src/main.py` fails with "No module named..."

**Solution**:
```bash
# Ensure you're in project root
pwd  # Should show .../phase-1

# Reinstall dependencies
uv sync
# or
pip install -e .
```

### Tests Fail

**Problem**: `pytest` shows failures

**Solution**:
```bash
# Clean Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Reinstall and re-test
uv sync
pytest tests/ -v
```

### UTF-8 Characters Display Incorrectly

**Problem**: Status indicators (○, ✓) show as boxes or question marks

**Solution**:
```bash
# Check terminal encoding
echo $LANG  # Should include UTF-8

# Set UTF-8 encoding (Linux/macOS)
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8

# Restart application
python src/main.py
```

### Python Version Too Old

**Problem**: Application requires Python 3.13+

**Solution**:
```bash
# Check current version
python --version

# Install Python 3.13 (Ubuntu/WSL)
sudo apt update
sudo apt install python3.13

# Use python3.13 explicitly
python3.13 src/main.py
```

---

## Development & Testing

### Run Tests

**All tests**:
```bash
pytest tests/
```

**Specific test file**:
```bash
pytest tests/unit/test_task_service.py
```

**With verbose output**:
```bash
pytest tests/ -v
```

**With coverage report**:
```bash
pytest tests/ --cov=src --cov-report=html
# View coverage: open htmlcov/index.html
```

### Code Quality

**Check PEP 8 compliance**:
```bash
# Using flake8 (if installed)
flake8 src/ tests/

# Using black (if installed)
black --check src/ tests/
```

**Type checking**:
```bash
# Using mypy (if installed)
mypy src/
```

---

## Next Steps

After getting familiar with the application:

1. **Review architecture**: See `specs/001-todo-crud/plan.md` for design details
2. **Read data model**: See `specs/001-todo-crud/data-model.md` for Task entity
3. **Explore source code**: Navigate `src/` directory to understand implementation
4. **Run tests**: Use `pytest` to see test coverage and examples

---

## Support & Documentation

- **Constitution**: `.specify/memory/constitution.md` - Project principles
- **Specification**: `specs/001-todo-crud/spec.md` - Feature requirements
- **Implementation Plan**: `specs/001-todo-crud/plan.md` - Architecture decisions
- **CLI Contracts**: `specs/001-todo-crud/contracts/cli-interface.md` - Detailed operation specs

For issues or questions, see repository documentation or submit an issue on GitHub.

---

**Enjoy using the Todo Application!** 📝✨
