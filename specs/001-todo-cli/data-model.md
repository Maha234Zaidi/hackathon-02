# Data Model: Todo CLI Application

## Entities

### Task

Represents a single todo item in the system.

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Required, unique | Primary identifier (UUID4) |
| title | str | Required, 1-100 chars | Short task description |
| description | str | Optional, 0-500 chars | Detailed task information |
| completed | bool | Required, default=False | Completion status |

### TaskStore

Manages in-memory collection of Task entities.

| Field/Method | Type | Description |
|--------------|------|-------------|
| _tasks | dict[UUID, Task] | Internal storage mapping ID to Task |
| add_task(title, description) | UUID | Creates task, returns ID |
| get_task(id) | Task \| None | Retrieves task by ID |
| list_tasks() | List[Task] | Returns all tasks (creation order) |
| update_task(id, title, description) | bool | Updates task fields |
| delete_task(id) | bool | Removes task from store |
| toggle_task(id) | bool | Flips completion status |

## Validation Rules

### Title Validation
- Must not be empty (after strip)
- Maximum 100 characters
- Leading/trailing whitespace stripped

### Description Validation
- Optional field
- Maximum 500 characters
- Leading/trailing whitespace stripped

### ID Validation
- Must be valid UUID4 format
- Must exist in task store for operations

## State Transitions

```
incomplete --toggle--> complete
complete --toggle--> incomplete
```

## Relationships

- TaskStore owns zero-to-many Tasks
- Each Task belongs to exactly one TaskStore
- Tasks are independent (no parent/child relationships)
