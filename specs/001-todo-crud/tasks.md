---

description: "Task list for In-Memory Console Todo Application"
---

# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `/specs/001-todo-crud/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-interface.md

**Tests**: This project follows Test-Driven Development (TDD) as mandated by the constitution. All tests MUST be written BEFORE implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure (src/, tests/, src/models/, src/services/, src/repository/, src/cli/)
- [X] T002 [P] Create __init__.py files in src/, src/models/, src/services/, src/repository/, src/cli/
- [X] T003 [P] Create __init__.py files in tests/, tests/unit/, tests/integration/
- [X] T004 [P] Create pyproject.toml with Python 3.13+ requirement and pytest dev dependency
- [X] T005 [P] Create .gitignore for Python (__pycache__, *.pyc, .pytest_cache, htmlcov/)

**Checkpoint**: ✅ Project structure ready - can begin foundational implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Custom Exceptions (Shared by All Stories)

- [X] T006 [P] Create custom exception classes in src/models/exceptions.py (TaskNotFoundException, InvalidTaskException)

### Task Model (Required by All Stories)

- [X] T007 Write unit tests for Task model in tests/unit/test_task_model.py (creation, validation, dataclass behavior)
- [X] T008 Implement Task dataclass in src/models/task.py (id, title, description, is_complete fields with type hints)

### Task Repository (Required by All Stories)

- [X] T009 Write unit tests for TaskRepository in tests/unit/test_task_repository.py (add, get_by_id, get_all, update, delete, ID generation)
- [X] T010 Implement TaskRepository in src/repository/task_repository.py (list-based storage with _next_id counter)

**Checkpoint**: ✅ Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with title and description, creating the core value of the application

**Independent Test**: Launch app, select "Add Task", enter title and description, verify task appears with unique ID and incomplete status

### Tests for User Story 1 (TDD - Red Phase)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T011 [P] [US1] Write integration test for adding task in tests/integration/test_task_workflows.py (test_add_task_workflow)
- [X] T012 [P] [US1] Write service tests for add_task in tests/unit/test_task_service.py (valid title/description, empty title error, empty description allowed)

### Implementation for User Story 1 (Green Phase)

- [X] T013 [US1] Implement TaskService.add_task() method in src/services/task_service.py (validate title, call repository, return task)
- [X] T014 [US1] Implement CLI add_task operation in src/cli/menu.py (prompt for title, prompt for description, call service, display result)
- [X] T015 [US1] Implement basic menu structure in src/cli/menu.py (display menu, get user choice, call add_task, loop)
- [X] T016 [US1] Create main.py entry point (instantiate repository, service, menu; start application)

### Verification & Refactoring

- [X] T017 [US1] Run all tests and verify they pass (pytest tests/)
- [X] T018 [US1] Manual test: Add tasks with various titles and descriptions, verify ID generation

**Checkpoint**: ✅ At this point, User Story 1 (Add Tasks) is fully functional and testable independently. This is the MVP!

---

## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Enable users to see all their tasks with status indicators

**Independent Test**: Add multiple tasks with different statuses, select "View Tasks", verify all tasks displayed with correct status indicators (○/✓)

### Tests for User Story 2 (TDD - Red Phase)

- [ ] T019 [P] [US2] Write integration test for viewing tasks in tests/integration/test_task_workflows.py (test_view_tasks_workflow, test_view_empty_list)
- [ ] T020 [P] [US2] Write service tests for get_all_tasks in tests/unit/test_task_service.py (multiple tasks, empty list)

### Implementation for User Story 2 (Green Phase)

- [ ] T021 [US2] Implement TaskService.get_all_tasks() method in src/services/task_service.py (call repository.get_all())
- [ ] T022 [US2] Implement Formatter.format_task() in src/cli/formatter.py (format single task with status indicator ○/✓)
- [ ] T023 [US2] Implement Formatter.format_task_list() in src/cli/formatter.py (format all tasks, handle empty list, show counts)
- [ ] T024 [US2] Implement CLI view_tasks operation in src/cli/menu.py (call service, format output, display to user)
- [ ] T025 [US2] Add "View Tasks" option (2) to menu in src/cli/menu.py

### Verification & Refactoring

- [ ] T026 [US2] Run all tests and verify they pass (pytest tests/)
- [ ] T027 [US2] Manual test: View tasks with mixed statuses, verify formatting and status indicators

**Checkpoint**: At this point, User Stories 1 AND 2 work independently. Users can add and view tasks.

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P3)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Add tasks, mark them complete, verify ✓ indicator, mark them incomplete again, verify ○ indicator

### Tests for User Story 3 (TDD - Red Phase)

- [ ] T028 [P] [US3] Write integration tests for marking tasks in tests/integration/test_task_workflows.py (test_mark_complete, test_mark_incomplete, test_toggle_status)
- [ ] T029 [P] [US3] Write service tests for mark_complete/mark_incomplete in tests/unit/test_task_service.py (valid ID, non-existent ID error, already complete/incomplete)

### Implementation for User Story 3 (Green Phase)

- [ ] T030 [US3] Implement TaskService.mark_complete() in src/services/task_service.py (get task, set is_complete=True, update repository)
- [ ] T031 [US3] Implement TaskService.mark_incomplete() in src/services/task_service.py (get task, set is_complete=False, update repository)
- [ ] T032 [US3] Implement CLI mark_complete operation in src/cli/menu.py (prompt for ID, validate numeric, call service, handle errors)
- [ ] T033 [US3] Implement CLI mark_incomplete operation in src/cli/menu.py (prompt for ID, validate numeric, call service, handle errors)
- [ ] T034 [US3] Add "Mark Task Complete" (option 5) and "Mark Task Incomplete" (option 6) to menu in src/cli/menu.py

### Verification & Refactoring

- [ ] T035 [US3] Run all tests and verify they pass (pytest tests/)
- [ ] T036 [US3] Manual test: Mark tasks complete and incomplete, verify status changes in view

**Checkpoint**: User Stories 1, 2, AND 3 are now independently functional

---

## Phase 6: User Story 4 - Update Task Details (Priority: P4)

**Goal**: Enable users to modify task title and/or description

**Independent Test**: Create task, select "Update Task", modify title/description, verify changes in view

### Tests for User Story 4 (TDD - Red Phase)

- [ ] T037 [P] [US4] Write integration tests for updating tasks in tests/integration/test_task_workflows.py (test_update_both, test_update_title_only, test_update_description_only)
- [ ] T038 [P] [US4] Write service tests for update_task in tests/unit/test_task_service.py (update both fields, update one field, empty title error, non-existent ID error)

### Implementation for User Story 4 (Green Phase)

- [ ] T039 [US4] Implement TaskService.update_task() in src/services/task_service.py (get task, validate title if provided, update fields, save to repository)
- [ ] T040 [US4] Implement TaskService.get_task_by_id() in src/services/task_service.py (call repository, raise TaskNotFoundException if not found)
- [ ] T041 [US4] Implement CLI update_task operation in src/cli/menu.py (prompt for ID, display current task, prompt for update choice, get new values, call service)
- [ ] T042 [US4] Add "Update Task" (option 3) to menu in src/cli/menu.py

### Verification & Refactoring

- [ ] T043 [US4] Run all tests and verify they pass (pytest tests/)
- [ ] T044 [US4] Manual test: Update title only, description only, and both fields; verify changes

**Checkpoint**: User Stories 1-4 are all independently functional

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P5)

**Goal**: Enable users to remove tasks from the list

**Independent Test**: Create tasks, delete specific task by ID, verify it no longer appears in list

### Tests for User Story 5 (TDD - Red Phase)

- [ ] T045 [P] [US5] Write integration tests for deleting tasks in tests/integration/test_task_workflows.py (test_delete_task, test_delete_last_task, test_delete_non_existent)
- [ ] T046 [P] [US5] Write service tests for delete_task in tests/unit/test_task_service.py (valid ID, non-existent ID error, verify task removed)

### Implementation for User Story 5 (Green Phase)

- [ ] T047 [US5] Implement TaskService.delete_task() in src/services/task_service.py (verify task exists, call repository.delete(), return success)
- [ ] T048 [US5] Implement CLI delete_task operation in src/cli/menu.py (prompt for ID, display task, confirm deletion y/n, call service)
- [ ] T049 [US5] Add "Delete Task" (option 4) to menu in src/cli/menu.py

### Verification & Refactoring

- [ ] T050 [US5] Run all tests and verify they pass (pytest tests/)
- [ ] T051 [US5] Manual test: Delete tasks, cancel deletion, verify ID gaps are acceptable

**Checkpoint**: All 5 user stories are now independently functional and tested

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements affecting multiple user stories

### Error Handling & Input Validation

- [ ] T052 [P] Implement input validation helper in src/cli/menu.py (validate_numeric_input, validate_non_empty)
- [ ] T053 [P] Add Ctrl+C handler (KeyboardInterrupt) for graceful exit in src/cli/menu.py
- [ ] T054 [P] Ensure all error messages go to stderr and success messages to stdout in src/cli/menu.py

### Exit & Menu Polish

- [ ] T055 [P] Implement "Exit" option (0) in src/cli/menu.py (display goodbye message, exit cleanly)
- [ ] T056 [P] Add "Press Enter to continue" prompts after each operation in src/cli/menu.py

### Documentation

- [ ] T057 [P] Add docstrings to all public methods in src/services/task_service.py (Google style)
- [ ] T058 [P] Add docstrings to all public methods in src/repository/task_repository.py (Google style)
- [ ] T059 [P] Add docstrings to all public methods in src/cli/menu.py and src/cli/formatter.py (Google style)

### Final Testing & Validation

- [ ] T060 Run full test suite with coverage (pytest tests/ --cov=src)
- [ ] T061 Verify test coverage exceeds 80% for services and models
- [ ] T062 Run manual test scenarios from quickstart.md (all 7 usage examples)
- [ ] T063 Test edge cases: UTF-8 characters, long titles, 1000+ tasks
- [ ] T064 Verify PEP 8 compliance (run flake8 or black --check if available)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if multiple developers)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1 - Add Tasks)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2 - View Tasks)**: Can start after Foundational (Phase 2) - Independently testable (uses add from US1 for test setup)
- **User Story 3 (P3 - Mark Complete/Incomplete)**: Can start after Foundational (Phase 2) - Independently testable
- **User Story 4 (P4 - Update Tasks)**: Can start after Foundational (Phase 2) - Independently testable
- **User Story 5 (P5 - Delete Tasks)**: Can start after Foundational (Phase 2) - Independently testable

### Within Each User Story (TDD Workflow)

1. **Red Phase**: Write tests first, ensure they FAIL
2. **Green Phase**: Implement code to make tests pass
3. **Refactor Phase**: Clean up code while keeping tests passing
4. **Verification**: Manual testing and edge case validation

### Parallel Opportunities

**Phase 1 (Setup)**:
- All tasks marked [P] can run in parallel (T002-T005)

**Phase 2 (Foundational)**:
- T006 can run parallel with T007-T010
- T007-T008 (Task model) can run in parallel with T009-T010 (Repository) once T006 is complete

**Phase 3-7 (User Stories)**:
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Within each story: Test tasks marked [P] can run in parallel
- Implementation tasks must follow test completion (TDD)

**Phase 8 (Polish)**:
- All tasks marked [P] can run in parallel (T052-T059)

---

## Parallel Example: User Story 1 (Add Tasks)

```bash
# Red Phase - Launch tests in parallel:
Task T011: "Write integration test for adding task in tests/integration/test_task_workflows.py"
Task T012: "Write service tests for add_task in tests/unit/test_task_service.py"

# Green Phase - Must run sequentially (dependencies):
Task T013: "Implement TaskService.add_task()" (depends on T012 passing)
Task T014: "Implement CLI add_task operation" (depends on T013)
Task T015: "Implement menu structure" (depends on T014)
Task T016: "Create main.py entry point" (depends on T015)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T010) - CRITICAL BLOCKER
3. Complete Phase 3: User Story 1 (T011-T018)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Demo to stakeholders - working todo app that can add tasks!

**MVP Deliverable**: Application that can add tasks with title/description and assign unique IDs

### Incremental Delivery

1. **Foundation**: Setup + Foundational → Basic structure ready
2. **Increment 1 (MVP)**: Add User Story 1 → Can add tasks (demo!)
3. **Increment 2**: Add User Story 2 → Can add and view tasks (demo!)
4. **Increment 3**: Add User Story 3 → Can add, view, and mark complete (demo!)
5. **Increment 4**: Add User Story 4 → Can add, view, mark complete, and update (demo!)
6. **Increment 5**: Add User Story 5 → Full CRUD application (demo!)
7. **Final**: Add Polish → Production-ready application

Each increment is independently testable and deployable.

### Parallel Team Strategy

With multiple developers working simultaneously:

1. **All developers together**: Complete Setup + Foundational (T001-T010)
2. **Split by user story** once Foundational is done:
   - Developer A: User Story 1 (T011-T018)
   - Developer B: User Story 2 (T019-T027)
   - Developer C: User Story 3 (T028-T036)
   - Developer D: User Story 4 (T037-T044)
   - Developer E: User Story 5 (T045-T051)
3. **Reconvene for Polish**: All developers on Phase 8 (T052-T064)

Stories complete and integrate independently with minimal conflicts.

---

## Task Count Summary

- **Phase 1 (Setup)**: 5 tasks
- **Phase 2 (Foundational)**: 5 tasks (BLOCKING)
- **Phase 3 (User Story 1 - Add Tasks)**: 8 tasks
- **Phase 4 (User Story 2 - View Tasks)**: 9 tasks
- **Phase 5 (User Story 3 - Mark Complete/Incomplete)**: 9 tasks
- **Phase 6 (User Story 4 - Update Tasks)**: 8 tasks
- **Phase 7 (User Story 5 - Delete Tasks)**: 7 tasks
- **Phase 8 (Polish)**: 13 tasks

**Total**: 64 tasks

**Parallel Opportunities**: 21 tasks marked [P] can run in parallel
**Sequential Tasks**: 43 tasks must run in order due to dependencies

---

## TDD Workflow Enforcement

**CRITICAL**: Constitution mandates Test-First Development (Principle II)

### Red-Green-Refactor Cycle

For each user story:
1. **Red**: Write tests (T011-T012, T019-T020, T028-T029, T037-T038, T045-T046)
2. **Verify Red**: Run `pytest tests/` - tests MUST FAIL
3. **Green**: Implement code (T013-T016, T021-T025, T030-T034, T039-T042, T047-T049)
4. **Verify Green**: Run `pytest tests/` - tests MUST PASS
5. **Refactor**: Clean up code (T017-T018, T026-T027, T035-T036, T043-T044, T050-T051)
6. **Verify Refactor**: Run `pytest tests/` - tests still PASS

### Test Verification Commands

**Run all tests**:
```bash
pytest tests/
```

**Run specific test file**:
```bash
pytest tests/unit/test_task_service.py
pytest tests/integration/test_task_workflows.py
```

**Run with coverage**:
```bash
pytest tests/ --cov=src --cov-report=html
```

**Verify test failure (Red phase)**:
```bash
pytest tests/unit/test_task_service.py::test_add_task
# Should see: FAILED (expected during Red phase)
```

**Verify test success (Green phase)**:
```bash
pytest tests/unit/test_task_service.py::test_add_task
# Should see: PASSED (required before moving on)
```

---

## Notes

- [P] tasks = different files, no dependencies (can run in parallel)
- [Story] label maps task to specific user story for traceability (US1-US5)
- Each user story is independently completable and testable
- Verify tests fail (Red) before implementing
- Verify tests pass (Green) before marking task complete
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Acceptance Criteria

Each task is complete when:
1. Code written and committed
2. Tests pass (if TDD phase)
3. Docstrings added (if implementation phase)
4. Type hints present (if implementation phase)
5. PEP 8 compliant
6. Manual verification successful (if verification phase)

---

## Risk Mitigation

- **UTF-8 display issues**: Test early with emoji in titles (Task T063)
- **ID generation edge cases**: Test with 1000+ tasks (Task T063)
- **Menu confusion**: Clear labels and validation (Task T052)
- **Test coverage**: Track with coverage tool (Task T060-T061)

---

**Ready for Implementation**: Run `/sp.implement` to execute tasks with TDD workflow
