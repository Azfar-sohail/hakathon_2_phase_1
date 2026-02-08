# CLI Interface Contract

**Date**: 2026-01-15
**Feature**: Phase I Todo Console Application
**Type**: Command-Line Interface Specification

## Interface Overview

The CLI interface provides a numbered menu system for user interaction with the todo application. All user interactions happen through text-based prompts and responses.

## Menu Structure

### Main Menu

```
=== Todo Application ===
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Toggle completion
6. Exit
=======================
Enter your choice (1-6):
```

## Command Specifications

### 1. Add Task

**Command ID**: 1
**Action**: Create a new task

**User Prompts:**
```
Enter task title: [user input]
Enter task description (optional): [user input]
```

**Input Validation:**
- Title: Required, non-empty, max 500 chars
- Description: Optional, max 2000 chars

**Success Response:**
```
✅ Task added successfully (ID: {id})
```

**Error Responses:**
```
❌ Error: Title cannot be empty
```

**Contract Tests:**
- [ ] Accepts valid title and description
- [ ] Rejects empty title
- [ ] Assigns unique incremental ID
- [ ] Sets completed=False by default
- [ ] Displays confirmation message

### 2. View Tasks

**Command ID**: 2
**Action**: Display all tasks

**Output Format:**
```
=== Your Tasks ===
ID: 1 | [✓] Buy groceries | Milk, eggs, bread
ID: 2 | [ ] Call dentist | Schedule cleaning appointment
ID: 3 | [✓] Read book | Finish "Clean Code"
==================
```

**Status Indicators:**
- `[✓]` = Completed task
- `[ ]` = Active task

**Edge Cases:**
- Empty list: `No tasks available. Add your first task!`

**Contract Tests:**
- [ ] Displays all tasks with correct formatting
- [ ] Shows completion status correctly
- [ ] Handles empty list gracefully
- [ ] Maintains creation order
- [ ] Shows descriptions when present

### 3. Update Task

**Command ID**: 3
**Action**: Modify existing task

**User Prompts:**
```
Enter task ID to update: [user input]
Enter new title (press Enter to keep current): [user input]
Enter new description (press Enter to keep current): [user input]
```

**Input Validation:**
- Task ID: Must exist, numeric
- Title: If provided, non-empty, max 500 chars
- Description: If provided, max 2000 chars
- Empty input = keep existing value

**Success Response:**
```
✅ Task updated successfully (ID: {id})
```

**Error Responses:**
```
❌ Error: Task with ID {id} not found
❌ Error: Please enter a valid number
```

**Contract Tests:**
- [ ] Updates title when provided
- [ ] Updates description when provided
- [ ] Retains existing values when input is empty
- [ ] Rejects invalid task ID
- [ ] Handles non-numeric input gracefully

### 4. Delete Task

**Command ID**: 4
**Action**: Remove existing task

**User Prompts:**
```
Enter task ID to delete: [user input]
```

**Input Validation:**
- Task ID: Must exist, numeric

**Confirmation:**
```
Are you sure you want to delete task ID {id}? (y/n): [user input]
```

**Success Response:**
```
✅ Task deleted successfully (ID: {id})
```

**Error Responses:**
```
❌ Error: Task with ID {id} not found
❌ Error: Please enter a valid number
❌ Delete cancelled
```

**Contract Tests:**
- [ ] Deletes task when confirmed
- [ ] Cancels when user says no
- [ ] Rejects invalid task ID
- [ ] Handles non-numeric input gracefully

### 5. Toggle Completion

**Command ID**: 5
**Action**: Toggle task completion status

**User Prompts:**
```
Enter task ID to toggle: [user input]
```

**Input Validation:**
- Task ID: Must exist, numeric

**Success Response:**
```
✅ Task status updated (ID: {id}) - Now [✓] Complete
✅ Task status updated (ID: {id}) - Now [ ] Active
```

**Error Responses:**
```
❌ Error: Task with ID {id} not found
❌ Error: Please enter a valid number
```

**Contract Tests:**
- [ ] Toggles from active to complete
- [ ] Toggles from complete to active
- [ ] Rejects invalid task ID
- [ ] Handles non-numeric input gracefully
- [ ] Displays new status in response

### 6. Exit

**Command ID**: 6
**Action**: Terminate application

**Response:**
```
Goodbye! 👋
```

**Contract Tests:**
- [ ] Terminates application gracefully
- [ ] Displays exit message

## Error Handling Contract

### Invalid Menu Choice

**Input**: Any value not in 1-6
**Response**:
```
❌ Error: Please enter a number between 1 and 6
```

### Non-Numeric Input

**Input**: Non-numeric text for ID prompts
**Response**:
```
❌ Error: Please enter a valid number
```

### General Error Format

All error messages follow the pattern:
```
❌ Error: [descriptive message]
```

## Input Validation Contract

### Required Fields

- All ID inputs must be numeric
- Title must be non-empty when provided
- All inputs are stripped of leading/trailing whitespace

### Optional Fields

- Task description can be empty
- Update fields can be skipped (empty input = keep existing)

### Maximum Lengths

- Title: 500 characters
- Description: 2000 characters

## State Management Contract

### Session Behavior

- No data persists between runs
- Application starts with empty task list
- All data lost on exit

### Data Consistency

- IDs are unique within session
- IDs are sequential starting from 1
- Deleted IDs are not reused

## User Experience Contract

### Response Time

- All operations complete within 1 second
- No artificial delays or animations

### Clarity

- All messages are clear and actionable
- Success messages confirm action taken
- Error messages explain what went wrong

### Consistency

- All prompts follow same format
- All responses use same emoji/color scheme
- All errors follow same pattern

## Integration Test Scenarios

### Scenario 1: Full Workflow
1. Add task → Success
2. View tasks → Task appears
3. Update task → Changes reflected
4. Toggle status → Status changes
5. Delete task → Task removed
6. Exit → Application terminates

### Scenario 2: Error Recovery
1. Invalid menu choice → Error shown, menu redisplayed
2. Invalid ID → Error shown, prompt repeats
3. Empty title → Error shown, re-prompt for title

### Scenario 3: Edge Cases
1. Delete from empty list → Appropriate error
2. Update non-existent ID → Error shown
3. Toggle on empty list → Error shown

---
*Contract Version: 1.0.0*
*Last Updated: 2026-01-15*