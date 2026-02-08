# Research & Technology Decisions: In-Memory Console Todo Application

**Feature**: 001-todo-crud | **Date**: 2026-02-08 | **Phase**: 0 (Research)

## Overview

This document captures research findings and technology decisions for the In-Memory Console Todo Application. All decisions align with constitutional principles and feature requirements.

---

## 1. Python Testing Framework Selection

### Context
Need a testing framework that supports TDD workflow (Red-Green-Refactor) and integrates well with Python 3.13+. Constitution mandates Test-First Development with unit and integration testing.

### Options Evaluated

| Framework | Pros | Cons | Verdict |
|-----------|------|------|---------|
| **pytest** | Industry standard, simple syntax, powerful fixtures, excellent assertion introspection, large ecosystem | Requires installation (dev dependency) | ✅ **SELECTED** |
| **unittest** | Built into Python standard library, no installation needed | Verbose syntax (self.assertEqual), less intuitive, more boilerplate | ❌ Rejected |
| **nose2** | Plugin-based architecture | Less actively maintained, smaller community, declining adoption | ❌ Rejected |

### Decision
**Use pytest as the testing framework.**

### Rationale
- pytest is the de facto standard for Python testing with excellent TDD support
- Simple, Pythonic syntax reduces test boilerplate
- Powerful fixtures enable clean test setup/teardown
- Built-in assertion introspection provides clear failure messages
- Parameterized tests simplify testing multiple scenarios
- Acceptable as development dependency (not runtime) per constitution

### Implementation Notes
- Install via: `pip install pytest` (or `uv add --dev pytest`)
- Tests run with: `pytest tests/`
- Configuration in `pyproject.toml` or `pytest.ini`
- Use fixtures for repository and service mocking

---

## 2. In-Memory Storage Pattern

### Context
Application requires in-memory storage for tasks with unique ID generation, CRUD operations, and no persistence. Must support Clean Architecture's repository pattern.

### Options Evaluated

| Pattern | Pros | Cons | Verdict |
|---------|------|------|---------|
| **List with ID counter** | Simple, maintains insertion order, straightforward ID generation | Linear search for get_by_id (O(n)), but acceptable for 1000 tasks | ✅ **SELECTED** |
| **Dictionary (id → task)** | O(1) lookup by ID | Requires separate ID counter, no natural ordering | ❌ Rejected (added complexity) |
| **OrderedDict** | Combines dict benefits with ordering | Deprecated in favor of regular dict (Python 3.7+), unnecessary | ❌ Rejected (over-engineering) |

### Decision
**Use repository pattern with list-based storage and integer ID counter.**

### Rationale
- Simplest implementation that meets requirements (YAGNI principle)
- List maintains insertion order naturally (Python 3.7+ guarantee)
- ID counter ensures unique, sequential IDs
- O(n) lookup acceptable for target scale (1000 tasks)
- Clean separation of storage from business logic
- Easy to test and mock

### Implementation Details

**Data Structures**:
```python
class TaskRepository:
    _tasks: list[Task]  # All tasks in insertion order
    _next_id: int       # Counter for ID generation (starts at 1)
```

**Methods**:
- `add(task: Task) -> Task`: Assign ID from counter, append to list, increment counter
- `get_by_id(task_id: int) -> Task | None`: Linear search through list
- `get_all() -> list[Task]`: Return copy of list
- `update(task: Task) -> Task`: Find by ID, replace in place
- `delete(task_id: int) -> bool`: Find by ID, remove from list

**ID Generation Strategy**: Start at 1, increment on each add, never reuse IDs (even after deletion)

---

## 3. Error Handling Strategy

### Context
Need clear error handling for invalid operations (non-existent IDs, empty titles, invalid input). Must separate business logic errors from presentation layer handling.

### Options Evaluated

| Approach | Pros | Cons | Verdict |
|----------|------|------|---------|
| **Custom exceptions with CLI catch** | Clean separation of concerns, domain-specific errors, testable | Requires defining exception classes | ✅ **SELECTED** |
| **Return None/Error codes** | No exception overhead | Mixes error handling with business logic, less Pythonic | ❌ Rejected |
| **Validation in service layer only** | Centralized validation | CLI layer still needs to handle service exceptions | ❌ Insufficient |

### Decision
**Use custom exception types raised by service layer, caught and handled by CLI layer.**

### Rationale
- Exceptions are Pythonic way to handle errors
- Service layer focuses on business rules and validation
- CLI layer translates exceptions to user-friendly messages
- Clear separation of concerns (Clean Architecture)
- Testable: can assert exceptions in unit tests

### Exception Hierarchy

**Base Exception**:
```python
class TodoException(Exception):
    """Base exception for todo application."""
    pass
```

**Domain Exceptions**:
```python
class TaskNotFoundException(TodoException):
    """Raised when a task ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")

class InvalidTaskException(TodoException):
    """Raised when task data is invalid."""
    pass
```

**When Raised**:
- `TaskNotFoundException`: get_by_id, update, delete, mark_complete/incomplete operations with non-existent ID
- `InvalidTaskException`: Creating or updating task with empty title

**CLI Handling**:
```python
try:
    service.some_operation()
except TaskNotFoundException as e:
    print(f"Error: {e}", file=sys.stderr)
except InvalidTaskException as e:
    print(f"Error: {e}", file=sys.stderr)
```

---

## 4. Console Input Validation

### Context
CLI must validate user input (menu choices, task IDs, titles) and provide clear feedback for invalid input.

### Options Evaluated

| Approach | Pros | Cons | Verdict |
|----------|------|------|---------|
| **CLI layer validation with retry** | Keeps service layer clean, user-friendly | More code in CLI layer | ✅ **SELECTED** |
| **Service layer validation only** | Centralized | Less user-friendly (exceptions for format errors) | ❌ Rejected |
| **Input library (prompt_toolkit)** | Advanced features (autocomplete, validation) | External dependency, over-engineering | ❌ Rejected |

### Decision
**Validate all user input in CLI layer with retry prompts.**

### Rationale
- Service layer focuses on business logic and validation rules (empty title, etc.)
- CLI layer handles input parsing and format validation (numeric IDs, valid menu choices)
- Retry loops allow users to correct mistakes without restarting
- No external dependencies (uses standard `input()`)
- Clear separation: CLI validates format, service validates business rules

### Validation Rules

**Menu Choices**:
- Input: String from user
- Validation: Must be numeric and in valid range (0-6)
- Error: "Invalid choice. Please enter a number between 0 and 6."
- Retry: Yes, loop until valid

**Task IDs**:
- Input: String from user
- Validation: Must be numeric and positive integer
- Error: "Invalid ID format. Please enter a positive number."
- Retry: Yes, loop until valid (or service raises TaskNotFoundException)

**Task Titles**:
- Input: String from user (strip whitespace)
- Validation: Non-empty after stripping (delegated to service)
- Error: Service raises InvalidTaskException with "Title cannot be empty"
- Retry: Yes, prompt again

**Task Descriptions**:
- Input: String from user
- Validation: Any string acceptable (including empty)
- Error: None
- Retry: Not needed

---

## 5. Menu Design Pattern

### Context
Console application needs intuitive menu interface for 5 operations (Add, View, Update, Delete, Mark Complete/Incomplete) plus Exit.

### Options Evaluated

| Pattern | Pros | Cons | Verdict |
|---------|------|------|---------|
| **Numbered menu with loop** | Simple, intuitive, standard console pattern | Basic (no arrow key navigation) | ✅ **SELECTED** |
| **Command-based (type "add", "view", etc.)** | Flexible, Unix-like | More typing, typo-prone | ❌ Rejected |
| **Single-letter shortcuts (a, v, u, d, c)** | Fast for power users | Less discoverable, conflicts (c for complete?) | ❌ Rejected |

### Decision
**Use numbered menu with input loop and numeric selection.**

### Rationale
- Most intuitive for users unfamiliar with console apps
- Clear mapping: number → action
- Easy to extend with new operations
- Standard pattern in console applications
- No advanced terminal libraries needed

### Menu Structure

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

**Menu Flow**:
1. Display menu
2. Get user input
3. Validate input (0-6)
4. Execute corresponding operation
5. Display result/error
6. Return to menu (unless option 0 selected)

**Exit Handling**:
- Option 0: Exit application gracefully
- Ctrl+C (KeyboardInterrupt): Catch and exit gracefully with message
- No cleanup needed (in-memory, no resources to release)

---

## 6. Type Hinting Strategy

### Context
Constitution requires type hints for all function signatures and class attributes. Python 3.13+ supports modern type hint syntax.

### Options Evaluated

| Approach | Pros | Cons | Verdict |
|----------|------|------|---------|
| **Python 3.10+ union syntax with annotations** | Modern, readable (`int \| None`), PEP 604 | Requires `from __future__ import annotations` | ✅ **SELECTED** |
| **typing module Union** | Compatible with older Python | Verbose (`Union[int, None]`) | ❌ Rejected (unnecessary for 3.13+) |
| **Optional type** | Clear intent for nullable | Still verbose, redundant with union | ❌ Rejected |

### Decision
**Use Python 3.10+ union syntax (`|`) with `from __future__ import annotations`.**

### Rationale
- Target platform is Python 3.13+ (constitution requirement)
- Union syntax (`int | None`) is more readable than `Optional[int]` or `Union[int, None]`
- PEP 604 (union syntax) is standard in Python 3.10+
- `from __future__ import annotations` enables forward references
- Consistent with modern Python practices

### Implementation Examples

```python
from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    is_complete: bool = False

class TaskRepository:
    def get_by_id(self, task_id: int) -> Task | None:
        ...

    def get_all(self) -> list[Task]:
        ...

class TaskService:
    def add_task(self, title: str, description: str) -> Task:
        ...

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        ...
```

---

## 7. Dependency Injection Pattern

### Context
Clean Architecture requires decoupling layers. Service depends on repository, CLI depends on service.

### Options Evaluated

| Approach | Pros | Cons | Verdict |
|----------|------|------|---------|
| **Constructor injection** | Explicit dependencies, easy to test and mock | More verbose | ✅ **SELECTED** |
| **Dependency injection framework** | Automatic wiring | External dependency, over-engineering | ❌ Rejected |
| **Global singleton** | Simple | Tight coupling, hard to test | ❌ Rejected |

### Decision
**Use constructor injection for all dependencies.**

### Rationale
- Explicit dependencies make code self-documenting
- Easy to test with mocked dependencies
- No framework needed (follows YAGNI principle)
- Standard Python pattern
- Supports Clean Architecture's dependency rule

### Implementation Pattern

```python
# main.py
def main():
    repository = TaskRepository()
    service = TaskService(repository)
    menu = TodoMenu(service)
    menu.run()

# task_service.py
class TaskService:
    def __init__(self, repository: TaskRepository):
        self._repository = repository

# menu.py
class TodoMenu:
    def __init__(self, service: TaskService):
        self._service = service
```

**Testing with Mocks**:
```python
# test_task_service.py
def test_add_task():
    mock_repo = Mock(spec=TaskRepository)
    service = TaskService(mock_repo)
    # Test service logic with mocked repository
```

---

## Summary of Technology Stack

| Component | Technology | Justification |
|-----------|-----------|---------------|
| **Language** | Python 3.13+ | Constitution requirement |
| **Testing** | pytest | Industry standard, TDD-friendly |
| **Storage** | List + ID counter | Simplest pattern, meets requirements |
| **Error Handling** | Custom exceptions | Pythonic, Clean Architecture |
| **Input Validation** | CLI layer with retry | User-friendly, separation of concerns |
| **Menu Pattern** | Numbered selection | Intuitive, standard console pattern |
| **Type Hints** | Union syntax (`\|`) | Modern Python 3.10+ standard |
| **Dependency Injection** | Constructor injection | Explicit, testable, no framework |
| **Docstrings** | Google style | Readable, standard format |
| **Dependencies** | Python stdlib + pytest (dev) | Minimal, no runtime dependencies |

---

## Best Practices Checklist

- ✅ Type hints on all functions and classes
- ✅ Google-style docstrings for public APIs
- ✅ PEP 8 compliance
- ✅ Dataclass for Task model
- ✅ Custom exceptions for domain errors
- ✅ Repository pattern for storage abstraction
- ✅ Constructor injection for dependencies
- ✅ CLI validation separate from business logic
- ✅ stdout for output, stderr for errors
- ✅ Graceful exit handling (Ctrl+C)

---

## Open Questions / Future Considerations

**None at this stage.** All research topics resolved with clear decisions. Implementation can proceed.

If new questions emerge during implementation:
1. Document decision in this file
2. Create ADR if architecturally significant
3. Update plan.md if approach changes
