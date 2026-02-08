# Implementation Plan: In-Memory Console Todo Application

**Branch**: `001-todo-crud` | **Date**: 2026-02-08 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-crud/spec.md`

## Summary

Build a Python 3.13+ console application for managing todo tasks in memory with 5 core CRUD operations: Add, View, Update, Delete, and Mark Complete/Incomplete. The application follows clean architecture with distinct layers (Models, Services, Repository, CLI) and emphasizes Test-Driven Development with no external dependencies beyond Python's standard library.

**Primary Requirement**: Demonstrate spec-driven agentic development workflow with full artifact preservation.

**Technical Approach**: Console menu-driven interface with in-memory storage using Python dataclasses for the Task model, service layer for business logic, repository pattern for storage abstraction, and CLI layer for user interaction.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory using Python list/dict data structures
**Testing**: pytest (for test framework, acceptable as dev dependency per constitution)
**Target Platform**: WSL 2 (Ubuntu 22.04), cross-platform compatible
**Project Type**: Single console application
**Performance Goals**: Handle 1000+ tasks without degradation, operations complete in <1 second
**Constraints**: No persistence (in-memory only), console interface only, no GUI
**Scale/Scope**: Single-user, 5 core features, demonstration project for evaluators

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Clean Architecture ✅ PASS
- **Requirement**: Distinct layers (Models, Services, Repository, CLI)
- **Implementation**:
  - `src/models/task.py` - Task dataclass with id, title, description, is_complete
  - `src/services/task_service.py` - Business logic for CRUD operations
  - `src/repository/task_repository.py` - In-memory storage abstraction
  - `src/cli/menu.py` - Console interface and user interaction
  - `src/main.py` - Application entry point
- **Status**: Architecture defined, each layer has single responsibility

### II. Test-First Development (MANDATORY) ✅ PASS
- **Requirement**: TDD with Red-Green-Refactor cycle
- **Implementation**:
  - Tests written before each component implementation
  - Test structure: tests/unit/ for models and services, tests/integration/ for full workflows
  - Each task in tasks.md includes explicit "write tests first" step
  - Tests must fail (Red) before implementation proceeds (Green)
- **Status**: TDD workflow enforced in task breakdown

### III. Simplicity and YAGNI ✅ PASS
- **Requirement**: Only 5 core features, no over-engineering
- **Implementation**:
  - Exactly 5 operations: Add, View, Update, Delete, Mark Complete/Incomplete
  - No search, filter, sort (except ID order), tags, priorities, or persistence
  - Direct implementations without unnecessary abstractions
  - Single Task entity, single service, single repository
- **Status**: Scope strictly limited to requirements

### IV. Console Interface Standards ✅ PASS
- **Requirement**: Text-based menu, clear prompts, status indicators
- **Implementation**:
  - Menu displays 6 options (5 operations + Exit)
  - Prompts guide user input for each operation
  - Status indicators: ○ (incomplete), ✓ (complete)
  - Error messages to stderr, success to stdout
- **Status**: Console-only design confirmed

### V. Python Best Practices ✅ PASS
- **Requirement**: Type hints, docstrings, PEP 8, dataclasses
- **Implementation**:
  - Type hints on all functions and class attributes
  - Google-style docstrings for all public APIs
  - Task model uses @dataclass decorator
  - Custom exceptions: TaskNotFoundException, InvalidTaskException
  - PEP 8 compliance enforced
- **Status**: Modern Python standards applied

### VI. Spec-Driven Development ✅ PASS
- **Requirement**: Full SDD workflow with artifact preservation
- **Implementation**:
  - Constitution → Spec → Plan → Tasks → Implementation
  - PHRs for every significant prompt
  - ADRs for architectural decisions (if any emerge)
  - All artifacts in specs/ and history/
- **Status**: SDD workflow being followed

**Constitution Check Result**: ✅ ALL GATES PASS - Ready to proceed with Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-crud/
├── spec.md              # Feature specification
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (technology choices and patterns)
├── data-model.md        # Phase 1 output (Task entity definition)
├── quickstart.md        # Phase 1 output (usage guide)
├── checklists/
│   └── requirements.md  # Spec validation checklist
└── contracts/
    └── cli-interface.md # Phase 1 output (CLI operation contracts)
```

### Source Code (repository root)

```text
src/
├── models/
│   ├── __init__.py
│   └── task.py              # Task dataclass (id, title, description, is_complete)
├── services/
│   ├── __init__.py
│   └── task_service.py      # Business logic (add, get, update, delete, toggle)
├── repository/
│   ├── __init__.py
│   └── task_repository.py   # In-memory storage (list-based with ID generation)
├── cli/
│   ├── __init__.py
│   ├── menu.py              # Main menu loop and user prompts
│   └── formatter.py         # Output formatting (status indicators, task display)
└── main.py                  # Entry point (creates dependencies, starts menu)

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task_model.py       # Task dataclass tests
│   ├── test_task_service.py     # Service layer tests (mocked repository)
│   └── test_task_repository.py  # Repository tests (in-memory operations)
└── integration/
    ├── __init__.py
    └── test_task_workflows.py   # End-to-end user story tests
```

**Structure Decision**: Single project structure chosen as this is a standalone console application with no separate frontend/backend. All source code under `src/` with clear layer separation. Tests mirror source structure under `tests/`.

## Complexity Tracking

No constitution violations - all principles satisfied. No complexity justification needed.

---

## Phase 0: Research & Technology Decisions

**Status**: ✅ COMPLETED

### Research Topics

1. **Python Testing Framework Selection**
   - **Decision**: pytest
   - **Rationale**:
     - Industry standard for Python testing
     - Simple syntax with powerful fixtures
     - Excellent support for parameterized tests
     - Built-in assertion introspection
     - Compatible with TDD workflow
   - **Alternatives Considered**:
     - unittest (standard library): More verbose, less intuitive
     - nose2: Less maintained, smaller community
   - **Note**: pytest is acceptable as development dependency (not runtime)

2. **In-Memory Storage Pattern**
   - **Decision**: Repository pattern with list-based storage and ID counter
   - **Rationale**:
     - Abstracts storage from business logic (Clean Architecture)
     - Easy to test with mocked repository
     - Simple ID generation with counter
     - List maintains insertion order (Python 3.7+)
   - **Implementation**:
     - `_tasks: list[Task]` - stores all tasks
     - `_next_id: int` - counter for ID generation
     - Methods: add, get_by_id, get_all, update, delete

3. **Error Handling Strategy**
   - **Decision**: Custom exception types with try-except in CLI layer
   - **Rationale**:
     - Service layer raises domain exceptions (TaskNotFoundException, InvalidTaskException)
     - CLI layer catches and displays user-friendly messages
     - Separates business rules from presentation
   - **Exception Hierarchy**:
     - `TaskNotFoundException(task_id: int)` - raised when ID not found
     - `InvalidTaskException(message: str)` - raised for validation failures (empty title, etc.)

4. **Console Input Validation**
   - **Decision**: Validation at CLI layer with retry prompts
   - **Rationale**:
     - Keep service layer focused on business logic
     - CLI handles all user input parsing and validation
     - Retry loops allow user to correct mistakes
   - **Validation Rules**:
     - Task ID: Must be positive integer
     - Title: Must be non-empty string
     - Description: Any string (including empty)

5. **Menu Design Pattern**
   - **Decision**: Numbered menu with input loop
   - **Rationale**:
     - Simple and intuitive for users
     - Easy to extend with new operations
     - Standard console application pattern
   - **Menu Structure**:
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

### Best Practices Applied

- **Type Hints**: Use Python 3.10+ union syntax (`int | None`) and from `__future__ import annotations`
- **Dataclasses**: Use `@dataclass` for Task model with `field(default=False)` for is_complete
- **Dependency Injection**: CLI receives service instance, service receives repository instance
- **Input/Output Separation**: Use `sys.stdout` and `sys.stderr` explicitly for testability
- **Docstrings**: Google style with Args, Returns, Raises sections
- **Constants**: Define menu options as module-level constants
- **Exit Handling**: Graceful exit with cleanup (if needed)

---

## Phase 1: Data Model & Contracts

**Status**: ✅ COMPLETED

### Data Model

See [data-model.md](./data-model.md) for complete entity definitions.

**Summary**:
- **Task Entity**: id (int), title (str), description (str), is_complete (bool)
- **Validation Rules**: Title non-empty, ID positive integer, description optional
- **State Transitions**: is_complete can toggle between True/False

### CLI Interface Contracts

See [contracts/cli-interface.md](./contracts/cli-interface.md) for complete operation specifications.

**Summary of 5 Core Operations**:
1. **Add Task**: Input title and description → Output new task with generated ID
2. **View Tasks**: No input → Output formatted list of all tasks with status
3. **Update Task**: Input ID, optional new title, optional new description → Output updated task
4. **Delete Task**: Input ID → Output confirmation message
5. **Mark Complete/Incomplete**: Input ID → Output updated task with new status

### User Guide

See [quickstart.md](./quickstart.md) for setup and usage instructions.

---

## Phase 2: Task Breakdown

Task breakdown generated in separate `/sp.tasks` command output: [tasks.md](./tasks.md)

**Expected Task Structure**:
- **Phase 1: Setup** - Project initialization, directory structure, pytest configuration
- **Phase 2: Foundational** - Task model, exceptions, repository interface
- **Phase 3-7: User Stories** - One phase per user story (P1-P5), each with TDD workflow
- **Phase 8: Polish** - Documentation, code review, final testing

Each user story phase follows TDD pattern:
1. Write tests for the feature (must fail)
2. Implement model/repository methods needed
3. Implement service methods
4. Implement CLI operations
5. Verify tests pass
6. Refactor if needed

---

## Re-evaluation: Constitution Check Post-Design

*Re-checking constitution compliance after completing design phase:*

### I. Clean Architecture ✅ PASS
- Models, Services, Repository, CLI layers clearly defined
- Dependencies flow inward (CLI → Service → Repository → Model)
- No layer violations in design

### II. Test-First Development ✅ PASS
- Test structure defined (unit + integration)
- TDD workflow enforced in task ordering
- Each feature includes "write tests first" requirement

### III. Simplicity and YAGNI ✅ PASS
- Exactly 5 operations, no extra features
- Repository uses simple list, no complex data structures
- Direct implementations, no over-abstraction

### IV. Console Interface Standards ✅ PASS
- Menu-based design confirmed
- Status indicators defined (○/✓)
- stdout/stderr separation planned

### V. Python Best Practices ✅ PASS
- Dataclass for Task model
- Type hints in all method signatures
- Custom exceptions defined
- pytest for testing

### VI. Spec-Driven Development ✅ PASS
- All design artifacts created (research.md, data-model.md, contracts/, quickstart.md)
- Full traceability from spec to design
- Ready for tasks.md generation

**Post-Design Result**: ✅ ALL GATES PASS - Ready for `/sp.tasks`

---

## Risk Analysis

### Low Risks
- **Risk**: UTF-8 character display issues in some terminals
  - **Mitigation**: Use ASCII-safe fallbacks for status indicators if needed
  - **Blast Radius**: Display only, no data loss

- **Risk**: User confusion with menu numbering
  - **Mitigation**: Clear menu labels, input validation with helpful errors
  - **Blast Radius**: User experience only

### No High Risks Identified
- Simple architecture with minimal dependencies
- No persistence means no data corruption risks
- No external integrations or network calls
- Well-understood technology stack (Python standard library)

---

## Next Steps

1. ✅ Spec created and validated
2. ✅ Plan created with architecture and design
3. ⏭️ Run `/sp.tasks` to generate task breakdown
4. ⏭️ Run `/sp.implement` to execute tasks with TDD workflow
5. ⏭️ Create ADRs if architectural decisions emerge during implementation
6. ⏭️ Generate final documentation (README.md with setup/usage)

---

## Architectural Decisions

No ADRs required at this stage. All decisions align with constitution principles and are straightforward:

- **Repository Pattern**: Required by Clean Architecture principle
- **pytest Selection**: Standard Python testing tool, minimal complexity
- **Dataclass Usage**: Required by Python Best Practices principle
- **Menu-Driven CLI**: Simplest approach for console interface principle

If significant tradeoffs emerge during implementation, ADRs will be created using `/sp.adr` command.
