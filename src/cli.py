#!/usr/bin/env python3
"""Todo CLI Application - Main entry point."""

import sys
from typing import Optional
from uuid import UUID

from src.models.task import Task
from src.services.task_store import TaskStore
from src.ui.colors import error, success
from src.ui.display import render_task_list
from src.ui.menu import Menu


def is_valid_uuid(value: str) -> bool:
    """Check if value is a valid UUID.

    Args:
        value: String to check

    Returns:
        True if valid UUID, False otherwise
    """
    try:
        UUID(value)
        return True
    except ValueError:
        return False


def run_add_task(task_store: TaskStore) -> None:
    """Handle Add Task flow.

    Args:
        task_store: TaskStore instance
    """
    title = Menu.prompt("Enter task title: ")
    description = Menu.prompt("Enter task description (optional): ")

    try:
        task_id = task_store.add_task(title, description)
        Menu.show_success(f"Task added successfully! ID: {task_id}")
    except ValueError as e:
        Menu.show_error(str(e))


def run_view_tasks(task_store: TaskStore) -> None:
    """Handle View Tasks flow.

    Args:
        task_store: TaskStore instance
    """
    tasks = task_store.list_tasks()
    print(render_task_list(tasks))


def run_update_task(task_store: TaskStore) -> None:
    """Handle Update Task flow.

    Args:
        task_store: TaskStore instance
    """
    task_id_str = Menu.prompt("Enter task ID: ")

    if not is_valid_uuid(task_id_str):
        Menu.show_error("Invalid task ID format")
        return

    task_id = UUID(task_id_str)
    task = task_store.get_task(task_id)

    if task is None:
        Menu.show_error("Task not found")
        return

    new_title = Menu.prompt("Enter new title (leave empty to keep current): ")
    new_desc = Menu.prompt("Enter new description (leave empty to keep current): ")

    # Use None for empty strings to indicate "keep current"
    title = new_title if new_title else None
    description = new_desc if new_desc else None

    if task_store.update_task(task_id, title=title, description=description):
        Menu.show_success("Task updated successfully!")
    else:
        Menu.show_error("Failed to update task")


def run_delete_task(task_store: TaskStore) -> None:
    """Handle Delete Task flow.

    Args:
        task_store: TaskStore instance
    """
    task_id_str = Menu.prompt("Enter task ID: ")

    if not is_valid_uuid(task_id_str):
        Menu.show_error("Invalid task ID format")
        return

    task_id = UUID(task_id_str)

    if task_store.delete_task(task_id):
        Menu.show_success("Task deleted successfully!")
    else:
        Menu.show_error("Task not found")


def run_toggle_task(task_store: TaskStore) -> None:
    """Handle Toggle Completion flow.

    Args:
        task_store: TaskStore instance
    """
    task_id_str = Menu.prompt("Enter task ID: ")

    if not is_valid_uuid(task_id_str):
        Menu.show_error("Invalid task ID format")
        return

    task_id = UUID(task_id_str)
    task = task_store.get_task(task_id)

    if task is None:
        Menu.show_error("Task not found")
        return

    if task_store.toggle_task(task_id):
        if task.completed:
            Menu.show_success("Task marked as incomplete!")
        else:
            Menu.show_success("Task marked as complete!")
    else:
        Menu.show_error("Failed to toggle task")


def main() -> None:
    """Main application loop."""
    task_store = TaskStore()

    while True:
        try:
            Menu.display()
            choice = Menu.get_choice()

            if choice is None:
                Menu.show_invalid_choice()
                continue

            if choice == 1:
                run_add_task(task_store)
            elif choice == 2:
                run_view_tasks(task_store)
            elif choice == 3:
                run_update_task(task_store)
            elif choice == 4:
                run_delete_task(task_store)
            elif choice == 5:
                run_toggle_task(task_store)
            elif choice == 6:
                Menu.confirm_exit()
                break

        except KeyboardInterrupt:
            print("\n")
            Menu.confirm_exit()
            break


if __name__ == "__main__":
    main()
