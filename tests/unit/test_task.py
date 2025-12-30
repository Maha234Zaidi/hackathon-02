"""Unit tests for Task dataclass."""

import unittest
from uuid import uuid4

from src.models.task import Task


class TestTask(unittest.TestCase):
    """Test cases for Task entity."""

    def test_create_task_with_defaults(self):
        """Test creating task with default values."""
        task = Task(title="Test task")
        self.assertIsNotNone(task.id)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)
        self.assertIsNotNone(task.created_at)

    def test_create_task_with_all_fields(self):
        """Test creating task with all fields."""
        task = Task(
            title="Full task",
            description="Task description",
            completed=True
        )
        self.assertEqual(task.title, "Full task")
        self.assertEqual(task.description, "Task description")
        self.assertTrue(task.completed)

    def test_title_validation_empty(self):
        """Test that empty title raises ValueError."""
        with self.assertRaises(ValueError) as ctx:
            Task(title="")
        self.assertIn("empty", str(ctx.exception).lower())

    def test_title_validation_whitespace_only(self):
        """Test that whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(title="   ")

    def test_title_validation_max_length(self):
        """Test title max length of 100 characters."""
        long_title = "x" * 101
        with self.assertRaises(ValueError) as ctx:
            Task(title=long_title)
        self.assertIn("100", str(ctx.exception))

    def test_title_stripped(self):
        """Test that title is stripped of whitespace."""
        task = Task(title="  trimmed title  ")
        self.assertEqual(task.title, "trimmed title")

    def test_description_validation_max_length(self):
        """Test description max length of 500 characters."""
        long_desc = "x" * 501
        with self.assertRaises(ValueError) as ctx:
            Task(title="test", description=long_desc)
        self.assertIn("500", str(ctx.exception))

    def test_description_stripped(self):
        """Test that description is stripped of whitespace."""
        task = Task(title="test", description="  trimmed desc  ")
        self.assertEqual(task.description, "trimmed desc")

    def test_description_optional(self):
        """Test that description is optional."""
        task = Task(title="test")
        self.assertEqual(task.description, "")

    def test_str_representation(self):
        """Test string representation for incomplete task."""
        task = Task(title="My task", completed=False)
        self.assertEqual(str(task), "[ ] My task")

    def test_str_representation_completed(self):
        """Test string representation for completed task."""
        task = Task(title="My task", completed=True)
        self.assertEqual(str(task), "[X] My task")

    def test_repr_contains_fields(self):
        """Test repr contains all fields."""
        task = Task(title="repr test", description="desc")
        repr_str = repr(task)
        self.assertIn("repr test", repr_str)
        self.assertIn("desc", repr_str)

    def test_custom_uuid(self):
        """Test that custom UUID can be provided."""
        custom_id = uuid4()
        task = Task(title="test", id=custom_id)
        self.assertEqual(task.id, custom_id)

    def test_custom_created_at(self):
        """Test that custom created_at can be provided."""
        custom_time = datetime.now()
        task = Task(title="test", created_at=custom_time)
        self.assertEqual(task.created_at, custom_time)

    def test_equality(self):
        """Test task equality based on all fields."""
        id1 = uuid4()
        now = datetime.now()
        task1 = Task(id=id1, title="test", description="desc", completed=False, created_at=now)
        task2 = Task(id=id1, title="test", description="desc", completed=False, created_at=now)
        self.assertEqual(task1, task2)

    def test_inequality(self):
        """Test task inequality with different fields."""
        task1 = Task(title="test1")
        task2 = Task(title="test2")
        self.assertNotEqual(task1, task2)


from datetime import datetime
