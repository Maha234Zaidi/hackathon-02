"""In-memory task storage and CRUD operations."""

from datetime import datetime
from typing import Dict, List, Optional
from uuid import UUID

from src.models.task import Task


class TaskStore:
    """Manages in-memory collection of Task entities.

    Provides CRUD operations for task management.
    All operations are atomic and deterministic.
    """

    def __init__(self) -> None:
        """Initialize empty task store."""
        self._tasks: Dict[UUID, Task] = {}
        self._creation_order: List[UUID] = []

    def add_task(self, title: str, description: str = "") -> UUID:
        """Create a new task and add to store.

        Args:
            title: Task title (1-100 chars)
            description: Optional task description (0-500 chars)

        Returns:
            UUID of the created task

        Raises:
            ValueError: If title is invalid
        """
        task = Task(title=title, description=description)
        self._tasks[task.id] = task
        self._creation_order.append(task.id)
        return task.id

    def get_task(self, task_id: UUID) -> Optional[Task]:
        """Retrieve task by ID.

        Args:
            task_id: UUID of task to retrieve

        Returns:
            Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def list_tasks(self) -> List[Task]:
        """Return all tasks in creation order.

        Returns:
            List of all tasks
        """
        return [self._tasks[tid] for tid in self._creation_order if tid in self._tasks]

    def update_task(
        self, task_id: UUID, title: Optional[str] = None, description: Optional[str] = None
    ) -> bool:
        """Update task title and/or description.

        Args:
            task_id: UUID of task to update
            title: New title (if provided, must be valid)
            description: New description (if provided, must be valid)

        Returns:
            True if task was updated, False if not found
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        if title is not None:
            task.title = Task._validate_title(title)
        if description is not None:
            task.description = Task._validate_description(description)
        return True

    def delete_task(self, task_id: UUID) -> bool:
        """Remove task from store.

        Args:
            task_id: UUID of task to delete

        Returns:
            True if task was deleted, False if not found
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        if task_id in self._creation_order:
            self._creation_order.remove(task_id)
        return True

    def toggle_task(self, task_id: UUID) -> bool:
        """Toggle task completion status.

        Args:
            task_id: UUID of task to toggle

        Returns:
            True if task was toggled, False if not found
        """
        task = self._tasks.get(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True

    def count(self) -> int:
        """Return total number of tasks.

        Returns:
            Count of tasks in store
        """
        return len(self._tasks)
