# Data Model: Todo Application

**Date**: 2026-01-15
**Feature**: Phase I Todo Console Application
**Status**: Complete - Entity design finalized

## Entity Definitions

### Task Entity

The core data entity representing a single todo item.

**Fields:**

| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| id | int | Yes | Unique, incremental | Auto-generated unique identifier |
| title | str | Yes | Non-empty string | Task description (max 500 chars) |
| description | str | No | Optional string | Additional details (max 2000 chars) |
| completed | bool | Yes | Default: False | Completion status |

**Validation Rules:**
- `id`: Must be positive integer, auto-incremented
- `title`: Must be non-empty string, stripped of whitespace
- `description`: Can be None/empty string, stripped of whitespace
- `completed`: Boolean, defaults to False on creation

## State Management

### Application State

**Storage Location**: Memory (RAM only)
**Data Structure**: List of Task dictionaries
**Lifetime**: Resets when application exits
**Concurrent Access**: Single-user, sequential operations

### State Transitions

```
[Initial State: Empty List]
       ↓
[Add Task] → [List with 1+ Tasks]
       ↓
[Update Task] → [Modified Task in List]
       ↓
[Delete Task] → [Reduced List]
       ↓
[Toggle Status] → [Updated completion flag]
       ↓
[Exit] → [State Lost - No Persistence]
```

## Data Flow

### Input Processing

```
User Input → CLI Layer → Validation → Service Layer → Storage
```

### Output Processing

```
Storage → Service Layer → Formatting → CLI Layer → Display
```

## Entity Relationships

**Single Entity Model**: One Task entity type
**Relationships**: None (single-user, simple application)
**Dependencies**: None (independent task items)

## Validation Logic

### Task Creation Validation

1. **Title validation**:
   - Must be non-empty after stripping whitespace
   - Cannot be None or empty string
   - Maximum length: 500 characters

2. **Description validation**:
   - Optional field
   - Can be None or empty string
   - Maximum length: 2000 characters
   - Strip whitespace if provided

3. **ID assignment**:
   - Auto-increment from 1
   - Unique within session
   - No reuse of deleted IDs

### Task Update Validation

1. **ID validation**:
   - Must exist in current task list
   - Must be positive integer
   - Error if not found

2. **Field updates**:
   - Title: Same validation as creation
   - Description: Same validation as creation
   - Skip field to retain existing value

### Task Deletion Validation

1. **ID validation**:
   - Must exist in current task list
   - Error if not found

### Task Toggle Validation

1. **ID validation**:
   - Must exist in current task list
   - Error if not found

## Data Persistence

**Scope**: Session-only (in-memory)
**Persistence**: None (data lost on exit)
**Backup**: Not applicable
**Migration**: Not applicable

## Performance Considerations

### Expected Scale

- **Typical usage**: 1-50 tasks
- **Maximum tested**: 1000 tasks
- **Growth pattern**: Linear with usage

### Operations Complexity

| Operation | Complexity | Notes |
|-----------|------------|-------|
| Create | O(1) | Append to list |
| Read (list) | O(n) | Iterate all tasks |
| Read (by ID) | O(1) | Index lookup |
| Update | O(1) | Direct index access |
| Delete | O(n) | List removal |
| Toggle | O(1) | Direct index access |

### Memory Usage

- **Per task**: ~200-500 bytes (depending on string lengths)
- **100 tasks**: ~20-50 KB
- **1000 tasks**: ~200-500 KB
- **Impact**: Negligible for CLI application

## Error States

### Validation Errors

| Error Condition | Response |
|-----------------|----------|
| Empty title | "Error: Title cannot be empty" |
| Invalid ID | "Error: Task with ID {id} not found" |
| Invalid menu choice | "Error: Please enter a number 1-6" |
| Non-numeric ID input | "Error: Please enter a valid number" |

### Edge Cases

| Edge Case | Handling |
|-----------|----------|
| Empty task list | Display "No tasks available" |
| All tasks completed | Display with completion indicators |
| Delete from empty list | "Error: No tasks to delete" |
| Toggle on empty list | "Error: No tasks to modify" |

## Schema Evolution

**Current Phase**: Phase I (initial)
**Future Considerations**:
- Phase II: Add due dates, priorities
- Phase III: Add categories/tags
- Phase IV: Add user assignment (multi-user)

**Migration Strategy**: Not applicable for Phase I (no persistence)

---
*Data Model Version: 1.0.0*
*Last Updated: 2026-01-15*