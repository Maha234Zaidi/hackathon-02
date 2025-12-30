"""Task list rendering and formatting."""

from typing import List

from src.models.task import Task
from src.ui.colors import (
    BLUE,
    CYAN,
    DIM,
    GREEN,
    RESET,
    YELLOW,
    colored,
)


def render_task_list(tasks: List[Task]) -> str:
    """Render task list with color-coded status.

    Args:
        tasks: List of Task objects

    Returns:
        Formatted string representation
    """
    lines = []
    lines.append(colored("=" * 44, BLUE))
    lines.append(colored(f"      TASK LIST", BLUE))
    lines.append(colored("=" * 44, BLUE))
    lines.append("")

    if not tasks:
        lines.append(colored("No tasks yet. Add one to get started!", CYAN))
        lines.append("")
        lines.append(colored(f"=== 0 tasks ===", BLUE))
        lines.append(colored("=" * 44, BLUE))
        return "\n".join(lines)

    for i, task in enumerate(tasks, start=1):
        # Color based on completion status
        if task.completed:
            status = colored("[X]", GREEN)
            title = colored(task.title, GREEN)
            desc_label = colored("Description:", DIM + GREEN)
        else:
            status = colored("[ ]", YELLOW)
            title = colored(task.title, YELLOW)
            desc_label = colored("Description:", DIM + YELLOW)

        lines.append(f"{status} {i}. {title}")
        if task.description:
            lines.append(f"    {desc_label} {task.description}")
        lines.append("")

    lines.append(colored(f"=== {len(tasks)} task(s) ===", BLUE))
    lines.append(colored("=" * 44, BLUE))

    return "\n".join(lines)


def render_menu() -> str:
    """Render main menu.

    Returns:
        Formatted menu string
    """
    lines = []
    lines.append(colored("=" * 44, BLUE))
    lines.append(colored("      TODO LIST", BLUE))
    lines.append(colored("=" * 44, BLUE))
    lines.append(colored("1. Add Task", CYAN))
    lines.append(colored("2. View Tasks", CYAN))
    lines.append(colored("3. Update Task", CYAN))
    lines.append(colored("4. Delete Task", CYAN))
    lines.append(colored("5. Toggle Completion", CYAN))
    lines.append(colored("6. Exit", CYAN))
    lines.append(colored("=" * 44, BLUE))
    lines.append(colored("Enter option (1-6): ", YELLOW))
    return "\n".join(lines)
