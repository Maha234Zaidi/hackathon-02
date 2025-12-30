# Quickstart: Todo CLI Application

## Prerequisites

- Python 3.13 or higher
- No external dependencies required

## Installation

```bash
# Clone the repository
git clone <repo-url>
cd phase-01

# No pip install needed - uses standard library only
```

## Running the Application

```bash
python src/cli.py
```

## Usage Guide

### Adding Tasks

1. Select option `1` from the main menu
2. Enter a title when prompted
3. Enter a description (optional)
4. Task is created with a unique ID

### Viewing Tasks

1. Select option `2` from the main menu
2. All tasks display with completion status
3. Completed tasks show `[X]`, incomplete show `[ ]`

### Updating Tasks

1. Select option `3` from the main menu
2. Enter the task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

### Deleting Tasks

1. Select option `4` from the main menu
2. Enter the task ID to delete
3. Task is permanently removed

### Toggling Completion

1. Select option `5` from the main menu
2. Enter the task ID to toggle
3. Task completion status flips

### Exiting

Select option `6` to exit the application.

## Example Session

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
Enter option (1-6): 1

Enter task title: Buy groceries
Enter task description: Milk, eggs, bread

Task added successfully! ID: 12345678-1234-1234-1234-123456789abc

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
Enter option (1-6): 2

=== TASK LIST ===

[ ] 1. Buy groceries
    Description: Milk, eggs, bread

=== 1 task ===

Enter option (1-6): 5

Enter task ID: 12345678-1234-1234-1234-123456789abc

Task marked as complete!

Enter option (1-6): 2

=== TASK LIST ===

[X] 1. Buy groceries
    Description: Milk, eggs, bread

=== 1 task ===
```

## Troubleshooting

**"Python not found"**: Install Python 3.13 from python.org

**Colors not displaying**: Ensure your terminal supports ANSI escape codes (most modern terminals do)

**Input not registering**: Press Enter after each input
