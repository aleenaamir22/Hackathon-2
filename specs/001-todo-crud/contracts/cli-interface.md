# CLI Interface Contracts: In-Memory Console Todo Application

**Feature**: 001-todo-crud | **Date**: 2026-02-08 | **Phase**: 1 (Design)

## Overview

This document defines the CLI interface contracts for all operations in the todo application. Each operation specifies inputs, outputs, error handling, and interaction flows.

---

## Menu Interface

**Initial Display** (on application start and after each operation):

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

**Input**: Numeric choice (0-6)
**Output**: Selected operation screen or exit

**Error Handling**:
- Invalid input (non-numeric, out of range): Display error message and re-prompt
  - Error: "Invalid choice. Please enter a number between 0 and 6."
  - Action: Loop back to menu prompt

---

## Operation 1: Add Task

**User Story**: P1 - Add New Tasks

### Input Sequence

**Step 1: Title Prompt**
```
Enter task title: _
```

**User Input**: String (any characters)
**Validation**:
- Strip leading/trailing whitespace
- Check if empty after stripping
- If empty: Display error "Title cannot be empty" and re-prompt
- If valid: Accept title and proceed to Step 2

**Step 2: Description Prompt**
```
Enter task description (optional, press Enter to skip): _
```

**User Input**: String (any characters, including empty)
**Validation**: None (any string acceptable, including empty)

### Processing

1. Service validates title (non-empty)
2. Repository generates next sequential ID
3. Task created with is_complete=False
4. Task added to in-memory storage

### Output (Success)

```
✓ Task added successfully!

Task #[ID]: [TITLE]
Description: [DESCRIPTION or "No description"]
Status: Incomplete

Press Enter to continue...
```

**Example**:
```
✓ Task added successfully!

Task #1: Buy groceries
Description: Milk, eggs, bread
Status: Incomplete

Press Enter to continue...
```

### Output (Error)

**Title Empty**:
```
✗ Error: Title cannot be empty

Press Enter to continue...
```

**System Error** (unlikely):
```
✗ Error: Failed to add task - [error message]

Press Enter to continue...
```

### Success Criteria

- Task appears in View Tasks list
- Task has unique, sequential ID
- Task is marked as incomplete
- Title and description stored correctly

---

## Operation 2: View Tasks

**User Story**: P2 - View All Tasks

### Input Sequence

No input required (operation executes immediately)

### Processing

1. Repository retrieves all tasks
2. Tasks sorted by ID (insertion order)
3. Format each task for display

### Output (Tasks Exist)

```
=== All Tasks ===

[STATUS] Task #[ID]: [TITLE]
         Description: [DESCRIPTION or "No description"]

[STATUS] Task #[ID]: [TITLE]
         Description: [DESCRIPTION or "No description"]

...

Total: [N] tasks ([X] completed, [Y] incomplete)

Press Enter to continue...
```

**Status Symbols**:
- `○` = Incomplete
- `✓` = Complete

**Example**:
```
=== All Tasks ===

○ Task #1: Buy groceries
  Description: Milk, eggs, bread

✓ Task #2: Call dentist
  Description: Schedule annual checkup

○ Task #3: Review code
  Description: No description

Total: 3 tasks (1 completed, 2 incomplete)

Press Enter to continue...
```

### Output (No Tasks)

```
=== All Tasks ===

No tasks found. Add your first task to get started!

Press Enter to continue...
```

### Success Criteria

- All tasks displayed with correct status indicators
- Tasks appear in ID order
- Counts accurate (total, completed, incomplete)
- Empty list handled gracefully

---

## Operation 3: Update Task

**User Story**: P4 - Update Task Details

### Input Sequence

**Step 1: ID Prompt**
```
Enter task ID to update: _
```

**User Input**: String (expected numeric)
**Validation**:
- Must be numeric (positive integer)
- If non-numeric: Display error "Invalid ID format. Please enter a number" and re-prompt
- If valid: Proceed to Step 2

**Step 2: Display Current Task**
```
Current task:
  Task #[ID]: [TITLE]
  Description: [DESCRIPTION or "No description"]
  Status: [Complete/Incomplete]

Update options:
1. Update title only
2. Update description only
3. Update both title and description
0. Cancel

Choose an option: _
```

**User Input**: Numeric choice (0-3)
**Validation**: Must be 0-3, re-prompt if invalid

**Step 3a: Update Title** (if option 1 or 3 selected)
```
Enter new title (leave blank to keep current): _
```

**User Input**: String
**Validation**:
- If blank: Keep current title
- If non-empty: Validate non-empty after strip, update title

**Step 3b: Update Description** (if option 2 or 3 selected)
```
Enter new description (leave blank to keep current): _
```

**User Input**: String
**Validation**: None (any string acceptable, blank = keep current)

### Processing

1. Service validates task ID (exists)
2. Service validates new title (if provided, non-empty)
3. Repository updates task fields
4. Task returned with updated values

### Output (Success)

```
✓ Task updated successfully!

Task #[ID]: [UPDATED_TITLE]
Description: [UPDATED_DESCRIPTION or "No description"]
Status: [Complete/Incomplete]

Press Enter to continue...
```

### Output (Error)

**Task Not Found**:
```
✗ Error: Task with ID [ID] not found

Press Enter to continue...
```

**Invalid Title**:
```
✗ Error: Title cannot be empty

Press Enter to continue...
```

**Cancelled**:
```
Update cancelled.

Press Enter to continue...
```

### Success Criteria

- Updated fields reflected in View Tasks
- Unchanged fields remain the same
- ID and completion status unchanged

---

## Operation 4: Delete Task

**User Story**: P5 - Delete Tasks

### Input Sequence

**Step 1: ID Prompt**
```
Enter task ID to delete: _
```

**User Input**: String (expected numeric)
**Validation**:
- Must be numeric (positive integer)
- If non-numeric: Display error "Invalid ID format. Please enter a number" and re-prompt
- If valid: Proceed to Step 2

**Step 2: Confirmation Prompt**
```
Task #[ID]: [TITLE]
Description: [DESCRIPTION or "No description"]

Are you sure you want to delete this task? (y/n): _
```

**User Input**: String (y/n, case-insensitive)
**Validation**:
- Accept: y, Y, yes, Yes, YES
- Reject: n, N, no, No, NO
- Invalid: Re-prompt "Please enter 'y' or 'n'"

### Processing

1. Service validates task ID (exists)
2. Display task details for confirmation
3. If confirmed: Repository removes task from list
4. If cancelled: No changes made

### Output (Success)

```
✓ Task deleted successfully!

Task #[ID] has been removed.

Press Enter to continue...
```

### Output (Cancelled)

```
Deletion cancelled.

Press Enter to continue...
```

### Output (Error)

**Task Not Found**:
```
✗ Error: Task with ID [ID] not found

Press Enter to continue...
```

### Success Criteria

- Task no longer appears in View Tasks
- ID not reused for new tasks
- Remaining tasks unaffected

---

## Operation 5: Mark Task Complete

**User Story**: P3 - Mark Tasks Complete/Incomplete

### Input Sequence

**Step 1: ID Prompt**
```
Enter task ID to mark as complete: _
```

**User Input**: String (expected numeric)
**Validation**:
- Must be numeric (positive integer)
- If non-numeric: Display error "Invalid ID format. Please enter a number" and re-prompt
- If valid: Proceed to processing

### Processing

1. Service validates task ID (exists)
2. Service retrieves task
3. Service sets is_complete = True
4. Repository updates task

### Output (Success)

```
✓ Task marked as complete!

Task #[ID]: [TITLE]
Status: Complete ✓

Press Enter to continue...
```

### Output (Already Complete)

```
ℹ Task #[ID] is already complete.

Press Enter to continue...
```

### Output (Error)

**Task Not Found**:
```
✗ Error: Task with ID [ID] not found

Press Enter to continue...
```

### Success Criteria

- Task displays with ✓ indicator in View Tasks
- is_complete = True in data model
- Task can be marked incomplete again

---

## Operation 6: Mark Task Incomplete

**User Story**: P3 - Mark Tasks Complete/Incomplete

### Input Sequence

**Step 1: ID Prompt**
```
Enter task ID to mark as incomplete: _
```

**User Input**: String (expected numeric)
**Validation**:
- Must be numeric (positive integer)
- If non-numeric: Display error "Invalid ID format. Please enter a number" and re-prompt
- If valid: Proceed to processing

### Processing

1. Service validates task ID (exists)
2. Service retrieves task
3. Service sets is_complete = False
4. Repository updates task

### Output (Success)

```
✓ Task marked as incomplete!

Task #[ID]: [TITLE]
Status: Incomplete ○

Press Enter to continue...
```

### Output (Already Incomplete)

```
ℹ Task #[ID] is already incomplete.

Press Enter to continue...
```

### Output (Error)

**Task Not Found**:
```
✗ Error: Task with ID [ID] not found

Press Enter to continue...
```

### Success Criteria

- Task displays with ○ indicator in View Tasks
- is_complete = False in data model
- Task can be marked complete again

---

## Operation 0: Exit

### Input Sequence

No additional input (selected from main menu)

### Processing

1. Display exit message
2. Clean up resources (if any)
3. Terminate application with exit code 0

### Output

```
Thank you for using Todo Application!

Goodbye!
```

**Exit Behavior**:
- All in-memory data is lost (intentional, no persistence)
- No confirmation required
- Graceful termination

### Success Criteria

- Application exits cleanly
- No error messages or crashes
- Terminal returns to normal prompt

---

## Error Handling Patterns

### Input Validation Errors

**Format**: Display error message, re-prompt for input

**Examples**:
- "Invalid choice. Please enter a number between 0 and 6."
- "Invalid ID format. Please enter a number."
- "Please enter 'y' or 'n'."

**Retry**: Loop until valid input received

### Business Logic Errors

**Format**: Display error message, return to main menu

**Examples**:
- "Task with ID [ID] not found"
- "Title cannot be empty"

**Retry**: Return to main menu (user can retry operation)

### System Errors (Unlikely)

**Format**: Display generic error message, return to main menu

**Example**:
- "An unexpected error occurred. Please try again."

**Retry**: Return to main menu (user can retry operation)

---

## Output Formatting Standards

### Status Indicators

- `✓` = Complete (green if terminal supports color)
- `○` = Incomplete (default color)
- `✗` = Error (red if terminal supports color)
- `ℹ` = Info (blue if terminal supports color)

### Task Display Format

```
[STATUS] Task #[ID]: [TITLE]
         Description: [DESCRIPTION or "No description"]
```

**Notes**:
- Indent description for readability
- Use "No description" placeholder for empty descriptions
- Consistent spacing between fields

### Message Types

- **Success**: `✓ [Action] successfully!`
- **Error**: `✗ Error: [Message]`
- **Info**: `ℹ [Message]`
- **Confirmation**: `Are you sure...? (y/n):`

### Output Streams

- **stdout**: All successful operations, task displays, prompts
- **stderr**: Error messages only

---

## Keyboard Shortcuts & Special Inputs

### Ctrl+C (KeyboardInterrupt)

**Behavior**: Graceful exit with message

**Output**:
```
^C
Operation cancelled. Exiting application.

Thank you for using Todo Application!
Goodbye!
```

**Exit Code**: 0 (graceful exit)

### EOF (Ctrl+D on Unix, Ctrl+Z on Windows)

**Behavior**: Same as Ctrl+C (graceful exit)

**Output**: Same exit message as Ctrl+C

### Enter Key (Empty Input)

**Behavior**: Context-dependent
- Description prompt: Accept empty description
- Other prompts: Re-prompt for input (except where explicitly allowed)

---

## Testing Considerations

### CLI Integration Tests

**Test Scenarios**:
1. Add task with valid title and description
2. Add task with empty description
3. Add task with empty title (should error)
4. View tasks with multiple tasks
5. View tasks with no tasks
6. Update task title only
7. Update task description only
8. Update both title and description
9. Delete task with confirmation
10. Delete task cancelled
11. Mark incomplete task complete
12. Mark complete task incomplete
13. Invalid ID input (non-numeric)
14. Non-existent ID input
15. Exit application

### Edge Cases

- Very long title (1000+ characters)
- Very long description (10000+ characters)
- UTF-8 characters (emoji, international)
- Rapid operations (stress test)
- All tasks deleted (empty list handling)

---

## Accessibility Considerations

### Terminal Compatibility

- **ASCII-safe fallbacks**: If terminal doesn't support UTF-8, use ASCII alternatives (*, [ ], x, i)
- **Screen reader friendly**: Clear, descriptive text output
- **No color dependence**: Status communicated by symbols, not just color

### User Experience

- **Clear prompts**: Every input has descriptive prompt
- **Confirmation for destructive actions**: Delete requires y/n confirmation
- **Error recovery**: All errors allow retry without restarting application
- **Progress feedback**: Success/error messages confirm action completion
