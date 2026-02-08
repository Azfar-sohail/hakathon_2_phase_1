# Tasks: Phase I Todo Console Application

**Feature**: Todo CLI Application
**Branch**: `master` | **Date**: 2026-01-15
**Spec**: `specs/todo/spec.md`
**Plan**: `specs/todo/plan.md`

## Dependencies

```
Setup → Foundational → US1 → US2 → US3 → US4 → US5 → Polish
```

## Implementation Strategy

**MVP Scope**: User Story 1 (Add Task) - can be tested independently
**Delivery**: Incremental per user story, each story adds one complete operation
**Testing**: Test-driven development - tests written before implementation per story

## Phase 1: Setup

### Project Structure & Configuration

- [X] T001 Create project directory structure per implementation plan
  - Create `src/`, `src/models/`, `src/services/`, `src/cli/`
  - Create `tests/`, `tests/unit/`, `tests/integration/`, `tests/contract/`
  - Create `src/main.py` (empty application entry point)

- [X] T002 Create Python configuration files
  - Create `pyproject.toml` with Python 3.13+ specification
  - Create `uv.lock` for dependency management
  - No external dependencies required per constitution

- [X] T003 Create development environment files
  - Create `.gitignore` for Python (pycache, __pycache__, .env, etc.)
  - Create `README.md` with project overview
  - Verify WSL 2 compatibility setup

## Phase 2: Foundational (Blocking Prerequisites)

### Core Infrastructure (All User Stories)

- [X] T004 [P] Create Task entity model in `src/models/task.py`
  - Define Task dataclass/dict structure with fields: id, title, description, completed
  - Implement validation methods per data-model.md requirements

- [X] T005 [P] Create TaskService foundation in `src/services/task_service.py`
  - Initialize in-memory storage (list)
  - Implement ID auto-increment logic
  - Basic error handling framework

- [X] T006 [P] Create test infrastructure in `tests/unit/test_models.py`
  - Test Task creation with all field types
  - Test validation rules (title required, description optional, etc.)
  - Test ID assignment and uniqueness

## Phase 3: User Story 1 - Add Task [US1]

**Goal**: Add new tasks with title and optional description

### Tests for US1

- [X] T007 [P] [US1] Create unit tests for task creation in `tests/unit/test_services.py`
  - Test successful task creation returns task with ID
  - Test title validation (non-empty requirement)
  - Test description handling (optional, None/empty allowed)
  - Test completed=False by default
  - Test ID auto-increment behavior

### Implementation for US1

- [X] T008 [US1] Implement task creation method in `src/services/task_service.py`
  - Create `add_task(title, description=None)` method
  - Validate title (non-empty, max 500 chars)
  - Validate description (optional, max 2000 chars)
  - Auto-increment ID, set completed=False
  - Return created task

- [X] T009 [US1] Implement CLI add task interface in `src/cli/task_cli.py`
  - Create `add_task_cli()` function
  - Prompt for title with validation
  - Prompt for description (optional)
  - Call service layer, display confirmation message
  - Handle validation errors with user-friendly messages

- [X] T010 [US1] Create integration tests in `tests/integration/test_cli.py`
  - Test complete add task flow with simulated user input
  - Test validation error display
  - Test confirmation message display

## Phase 4: User Story 2 - View Task List [US2]

**Goal**: Display all tasks with completion status

### Tests for US2

- [ ] T011 [P] [US2] Create unit tests for task listing in `tests/unit/test_services.py`
  - Test empty task list returns empty list
  - Test non-empty list returns all tasks in order
  - Test task data completeness (all fields included)

### Implementation for US2

- [ ] T012 [US2] Implement task listing method in `src/services/task_service.py`
  - Create `get_all_tasks()` method
  - Return list of all tasks in creation order

- [ ] T013 [US2] Implement CLI view tasks interface in `src/cli/task_cli.py`
  - Create `view_tasks_cli()` function
  - Display formatted list with ID, title, description, status indicators
  - Handle empty list case with friendly message
  - Use [✓] for completed, [ ] for active tasks

- [ ] T014 [US2] Create integration tests in `tests/integration/test_cli.py`
  - Test viewing empty task list
  - Test viewing list with multiple tasks
  - Test status indicator display (✓ vs empty)

## Phase 5: User Story 3 - Update Task [US3]

**Goal**: Update task title and/or description

### Tests for US3

- [ ] T015 [P] [US3] Create unit tests for task updates in `tests/unit/test_services.py`
  - Test successful update of title only
  - Test successful update of description only
  - Test successful update of both fields
  - Test error on invalid task ID
  - Test handling of empty title (validation error)

### Implementation for US3

- [ ] T016 [US3] Implement task update method in `src/services/task_service.py`
  - Create `update_task(task_id, title=None, description=None)` method
  - Validate task ID exists
  - Validate new title if provided
  - Update only provided fields (keep existing if None)
  - Return updated task

- [ ] T017 [US3] Implement CLI update task interface in `src/cli/task_cli.py`
  - Create `update_task_cli()` function
  - Prompt for task ID with validation
  - Prompt for new title (empty to keep existing)
  - Prompt for new description (empty to keep existing)
  - Handle validation errors and display confirmation

- [ ] T018 [US3] Create integration tests in `tests/integration/test_cli.py`
  - Test complete update flow with various input combinations
  - Test invalid ID error handling
  - Test field preservation when input skipped

## Phase 6: User Story 4 - Delete Task [US4]

**Goal**: Remove tasks from memory

### Tests for US4

- [ ] T019 [P] [US4] Create unit tests for task deletion in `tests/unit/test_services.py`
  - Test successful deletion reduces task count
  - Test deleted task no longer appears in list
  - Test error on invalid task ID
  - Test deletion from empty list error

### Implementation for US4

- [ ] T020 [US4] Implement task deletion method in `src/services/task_service.py`
  - Create `delete_task(task_id)` method
  - Validate task ID exists
  - Remove task from storage
  - Return success indicator

- [ ] T021 [US4] Implement CLI delete task interface in `src/cli/task_cli.py`
  - Create `delete_task_cli()` function
  - Prompt for task ID with validation
  - Confirm deletion with user
  - Display success/error messages

- [ ] T022 [US4] Create integration tests in `tests/integration/test_cli.py`
  - Test complete deletion flow with confirmation
  - Test cancellation of deletion
  - Test invalid ID error handling

## Phase 7: User Story 5 - Toggle Task Completion [US5]

**Goal**: Toggle task completion status

### Tests for US5

- [ ] T023 [P] [US5] Create unit tests for task toggling in `tests/unit/test_services.py`
  - Test toggle from active to completed
  - Test toggle from completed to active
  - Test error on invalid task ID
  - Test status reflects correctly after toggle

### Implementation for US5

- [ ] T024 [US5] Implement task toggle method in `src/services/task_service.py`
  - Create `toggle_task(task_id)` method
  - Validate task ID exists
  - Toggle completed status (True↔False)
  - Return updated task

- [ ] T025 [US5] Implement CLI toggle task interface in `src/cli/task_cli.py`
  - Create `toggle_task_cli()` function
  - Prompt for task ID with validation
  - Call service layer toggle
  - Display new status in confirmation message

- [ ] T026 [US5] Create integration tests in `tests/integration/test_cli.py`
  - Test complete toggle flow from active→completed→active
  - Test invalid ID error handling
  - Test status display in confirmation message

## Phase 8: Application Integration

### Main Application Loop

- [ ] T027 [P] Implement main application loop in `src/main.py`
  - Create `main()` function with event loop
  - Display numbered menu (1-6) per specification
  - Route user choice to appropriate CLI function
  - Handle invalid menu choices with error message
  - Implement graceful exit (option 6)

- [ ] T028 [P] Create end-to-end integration tests in `tests/integration/test_main.py`
  - Test application startup and menu display
  - Test full workflow: Add → View → Update → Toggle → Delete → Exit
  - Test invalid menu choice handling
  - Test application termination

### CLI Menu Display

- [ ] T029 Implement menu display function in `src/cli/task_cli.py`
  - Create `display_menu()` function
  - Format menu exactly as specified
  - Ensure clear visual hierarchy

## Phase 9: Contract Testing & Validation

### Specification Compliance Testing

- [ ] T030 [P] Create contract tests in `tests/contract/test_contracts.py`
  - Test all CLI operations match specification behavior
  - Test error messages match specification format
  - Test acceptance criteria from spec.md are met
  - Test edge cases from data-model.md

### Final Validation

- [ ] T031 Run all tests and validate coverage
  - Unit tests pass (models, services)
  - Integration tests pass (cli, main)
  - Contract tests pass (spec compliance)
  - Manual testing confirms behavior matches spec

## Phase 10: Polish & Cross-Cutting Concerns

### Code Quality & Documentation

- [ ] T032 [P] Add docstrings and type hints per Python conventions
  - Add to all functions/methods in models, services, cli, main
  - Follow PEP 257 for docstrings
  - Add type hints where beneficial

- [ ] T033 [P] Create comprehensive README.md
  - Installation instructions (none - standard library only)
  - Usage instructions with examples
  - Feature overview
  - Architecture diagram

- [ ] T034 Final validation against constitution principles
  - Verify no external dependencies used
  - Verify all code generated from specs
  - Verify test-driven approach followed
  - Create final PHR for implementation session

---

## Task Summary

**Total Tasks**: 34
**User Story 1 (Add)**: 4 tasks (T007-T010)
**User Story 2 (View)**: 3 tasks (T011-T014)
**User Story 3 (Update)**: 4 tasks (T015-T018)
**User Story 4 (Delete)**: 4 tasks (T019-T022)
**User Story 5 (Toggle)**: 4 tasks (T023-T026)
**Integration/Polish**: 11 tasks (T001-T006, T027-T034)

**Parallel Opportunities**: 10 tasks marked [P] (can run concurrently when file-independent)

**MVP Scope**: User Story 1 (T007-T010) provides complete, testable add task functionality

**Testing Approach**: TDD - Each user story has test tasks before implementation tasks

---
*Tasks Version: 1.0.0*
*Generated: 2026-01-15*
*Status: Ready for implementation*