# Command Contracts: Todo CLI Application

## Console Interface

The CLI presents a menu-based interface with numbered options.

### Main Menu

```
=========================
      TODO LIST
=========================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Completion
6. Exit
=========================
Enter option (1-6):
```

### Commands

#### 1. Add Task

**Input Flow**:
```
Enter task title: <user input>
Enter task description: <user input>
```

**Success Output**:
```
Task added successfully! ID: <uuid>
```

**Error Cases**:
- Empty title: "Error: Title cannot be empty"
- Title too long: "Error: Title must be 100 characters or less"
- Description too long: "Error: Description must be 500 characters or less"

---

#### 2. View Tasks

**Display Format**:
```
=== TASK LIST ===

[ ] 1. Task Title
    Description: Task description goes here

[X] 2. Another Task
    Description: Another description

=== 2 tasks ===
```

**Empty State**:
```
=== TASK LIST ===

No tasks yet. Add one to get started!

=== 0 tasks ===
```

---

#### 3. Update Task

**Input Flow**:
```
Enter task ID: <uuid>
Enter new title (leave empty to keep current): <user input>
Enter new description (leave empty to keep current): <user input>
```

**Success Output**:
```
Task updated successfully!
```

**Error Cases**:
- Invalid UUID: "Error: Invalid task ID format"
- Task not found: "Error: Task not found"

---

#### 4. Delete Task

**Input Flow**:
```
Enter task ID: <uuid>
```

**Success Output**:
```
Task deleted successfully!
```

**Error Cases**:
- Invalid UUID: "Error: Invalid task ID format"
- Task not found: "Error: Task not found"

---

#### 5. Toggle Completion

**Input Flow**:
```
Enter task ID: <uuid>
```

**Success Output**:
```
Task marked as complete!
```
or
```
Task marked as incomplete!
```

**Error Cases**:
- Invalid UUID: "Error: Invalid task ID format"
- Task not found: "Error: Task not found"

---

#### 6. Exit

**Output**:
```
Goodbye!
```

## ANSI Color Scheme

| Element | Color Code | Usage |
|---------|------------|-------|
| Heading | Bold Blue | Menu headers, section titles |
| Complete Task | Green | [X] indicator, completed tasks |
| Incomplete Task | Yellow | [ ] indicator, incomplete tasks |
| Success | Green | Success messages |
| Error | Red | Error messages |
| Menu Option | Cyan | Numbered menu options |

## Symbol Usage

| Symbol | Meaning | Color |
|--------|---------|-------|
| [X] | Completed task | Green |
| [ ] | Incomplete task | Yellow |
| ✓ | Success confirmation | Green |
| ✗ | Error/Invalid | Red |
| ➜ | Prompt indicator | Cyan |
