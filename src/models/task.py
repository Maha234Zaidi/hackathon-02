"""Task entity with validation rules."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (UUID4)
        title: Short task description (1-100 chars, required)
        description: Detailed task information (0-500 chars, optional)
        completed: Completion status (default: False)
        created_at: Timestamp when task was created
    """

    title: str
    description: str = ""
    completed: bool = False
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self) -> None:
        """Validate fields after initialization."""
        self.title = self._validate_title(self.title)
        self.description = self._validate_description(self.description)

    @staticmethod
    def _validate_title(title: str) -> str:
        """Validate and clean title."""
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Title cannot be empty")
        if len(cleaned) > 100:
            raise ValueError("Title must be 100 characters or less")
        return cleaned

    @staticmethod
    def _validate_description(description: str) -> str:
        """Validate and clean description."""
        cleaned = description.strip()
        if len(cleaned) > 500:
            raise ValueError("Description must be 500 characters or less")
        return cleaned

    def __str__(self) -> str:
        """String representation for display."""
        status = "[X]" if self.completed else "[ ]"
        return f"{status} {self.title}"

    def __repr__(self) -> str:
        """Detailed representation for debugging."""
        return (
            f"Task(id={self.id!r}, title={self.title!r}, "
            f"description={self.description!r}, completed={self.completed})"
        )
