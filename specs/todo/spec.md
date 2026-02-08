# Phase I Todo Console Application Specification

## 1. Overview

This specification defines the functional and technical behavior of the Phase I Todo Console Application.

The system is a Python-based CLI application that manages todo tasks entirely in memory, following Spec-Driven Development.
All implementation must be generated using Claude Code based on this specification.

## 2. Actors

### User

- A human interacting via the command line
- Issues commands to manage todo tasks

## 3. Data Model

### Task Entity

Each task must have the following fields:

| Field | Type | Description |
|-------|------|-------------|
| id | int | Unique incremental identifier |
| title | str | Short task title |
| description | str | Optional task description |
| completed | bool | Completion status |

## 4. Application State

- Tasks are stored in an in-memory collection
- State is reset when the application exits
- No file system or database persistence is allowed

## 5. Functional Specifications

### 5.1 Add Task

**Command Behavior**

- Prompt user for:
  - Title (required)
  - Description (optional)
- Automatically assign a unique incremental ID
- Set completed = false by default

**Acceptance Criteria**

- [ ] Task appears in task list immediately
- [ ] Title cannot be empty
- [ ] Confirmation message is displayed

### 5.2 View Task List

**Command Behavior**

- Display all tasks in a readable list
- Each task must show:
  - ID
  - Title
  - Description (if provided)
  - Completion status indicator ([✓] or [ ])

**Acceptance Criteria**

- [ ] Empty list displays a friendly message
- [ ] Tasks are displayed in order of creation

### 5.3 Update Task

**Command Behavior**

- Prompt for task ID
- Allow updating:
  - Title
  - Description
- Fields may be skipped to keep existing values

**Acceptance Criteria**

- [ ] Invalid ID shows an error message
- [ ] Updated task reflects changes immediately

### 5.4 Delete Task

**Command Behavior**

- Prompt for task ID
- Remove task from memory

**Acceptance Criteria**

- [ ] Confirmation message shown on success
- [ ] Error shown if task ID does not exist

### 5.5 Mark Task as Complete / Incomplete

**Command Behavior**

- Prompt for task ID
- Toggle the completed status

**Acceptance Criteria**

- [ ] Status toggles correctly
- [ ] Updated status visible in task list
- [ ] Error shown if ID not found

## 6. CLI Interaction Flow

- Display a menu with numbered options:
  1. Add task
  2. View tasks
  3. Update task
  4. Delete task
  5. Toggle completion
  6. Exit
- User selects an option by number
- System executes corresponding action
- User is returned to the menu until exit

## 7. Error Handling

- Invalid menu choices must show helpful messages
- Non-numeric IDs must be handled safely
- Application must not crash on invalid input

## 8. Technical Constraints

- **Language**: Python 3.13+
- **Platform**: WSL 2 (Ubuntu 22.04)
- **Dependency management**: uv
- **No external libraries required**
- **No manual code edits allowed**

## 9. File & Module Responsibilities

| Module | Responsibility |
|--------|----------------|
| models | Task data definition |
| services | Task management logic |
| cli | User input/output |
| main.py | Application entry point |

## 10. Completion Criteria

This specification is complete when:

- [ ] All 5 basic todo features work as defined
- [ ] Behavior matches this document exactly
- [ ] Code is generated solely by Claude Code
- [ ] Project structure follows the defined layout

---
*Specification Version: 1.0.0*
*Last Updated: 2026-01-15*