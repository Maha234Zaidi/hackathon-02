"""Unit tests for TaskStore."""

import unittest
from uuid import UUID, uuid4

from src.services.task_store import TaskStore


class TestTaskStore(unittest.TestCase):
    """Test cases for TaskStore."""

    def setUp(self):
        """Set up test fixtures."""
        self.store = TaskStore()

    def test_add_task_returns_uuid(self):
        """Test that add_task returns a UUID."""
        task_id = self.store.add_task("Test task")
        self.assertIsInstance(task_id, UUID)

    def test_add_task_stores_task(self):
        """Test that added task can be retrieved."""
        task_id = self.store.add_task("Test task", "Description")
        task = self.store.get_task(task_id)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Description")

    def test_add_task_default_status_incomplete(self):
        """Test that new tasks default to incomplete."""
        task_id = self.store.add_task("Test task")
        task = self.store.get_task(task_id)
        self.assertFalse(task.completed)

    def test_get_task_not_found(self):
        """Test get_task returns None for non-existent ID."""
        fake_id = uuid4()
        result = self.store.get_task(fake_id)
        self.assertIsNone(result)

    def test_list_tasks_empty(self):
        """Test list_tasks returns empty list for new store."""
        tasks = self.store.list_tasks()
        self.assertEqual(tasks, [])

    def test_list_tasks_returns_all(self):
        """Test list_tasks returns all tasks."""
        id1 = self.store.add_task("Task 1")
        id2 = self.store.add_task("Task 2")
        tasks = self.store.list_tasks()
        self.assertEqual(len(tasks), 2)
        task_ids = [t.id for t in tasks]
        self.assertIn(id1, task_ids)
        self.assertIn(id2, task_ids)

    def test_list_tasks_creation_order(self):
        """Test that list_tasks returns tasks in creation order."""
        id1 = self.store.add_task("First")
        id2 = self.store.add_task("Second")
        id3 = self.store.add_task("Third")
        tasks = self.store.list_tasks()
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, id1)
        self.assertEqual(tasks[1].id, id2)
        self.assertEqual(tasks[2].id, id3)

    def test_update_task_title(self):
        """Test updating task title."""
        task_id = self.store.add_task("Original title")
        result = self.store.update_task(task_id, title="New title")
        self.assertTrue(result)
        task = self.store.get_task(task_id)
        self.assertEqual(task.title, "New title")

    def test_update_task_description(self):
        """Test updating task description."""
        task_id = self.store.add_task("Test task")
        result = self.store.update_task(task_id, description="New desc")
        self.assertTrue(result)
        task = self.store.get_task(task_id)
        self.assertEqual(task.description, "New desc")

    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        task_id = self.store.add_task("Original")
        result = self.store.update_task(task_id, title="New", description="Desc")
        self.assertTrue(result)
        task = self.store.get_task(task_id)
        self.assertEqual(task.title, "New")
        self.assertEqual(task.description, "Desc")

    def test_update_task_not_found(self):
        """Test updating non-existent task returns False."""
        fake_id = uuid4()
        result = self.store.update_task(fake_id, title="New title")
        self.assertFalse(result)

    def test_update_task_partial(self):
        """Test updating with None fields keeps current values."""
        task_id = self.store.add_task("Original", "Original desc")
        self.store.update_task(task_id, title="New title")
        task = self.store.get_task(task_id)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "Original desc")

    def test_delete_task(self):
        """Test deleting task."""
        task_id = self.store.add_task("To delete")
        result = self.store.delete_task(task_id)
        self.assertTrue(result)
        self.assertIsNone(self.store.get_task(task_id))
        self.assertEqual(self.store.count(), 0)

    def test_delete_task_not_found(self):
        """Test deleting non-existent task returns False."""
        fake_id = uuid4()
        result = self.store.delete_task(fake_id)
        self.assertFalse(result)

    def test_toggle_task_incomplete_to_complete(self):
        """Test toggling incomplete task to complete."""
        task_id = self.store.add_task("Test task")
        result = self.store.toggle_task(task_id)
        self.assertTrue(result)
        task = self.store.get_task(task_id)
        self.assertTrue(task.completed)

    def test_toggle_task_complete_to_incomplete(self):
        """Test toggling complete task to incomplete."""
        task_id = self.store.add_task("Test task")
        self.store.toggle_task(task_id)  # Make complete
        result = self.store.toggle_task(task_id)  # Toggle again
        self.assertTrue(result)
        task = self.store.get_task(task_id)
        self.assertFalse(task.completed)

    def test_toggle_task_not_found(self):
        """Test toggling non-existent task returns False."""
        fake_id = uuid4()
        result = self.store.toggle_task(fake_id)
        self.assertFalse(result)

    def test_count_empty(self):
        """Test count returns 0 for empty store."""
        self.assertEqual(self.store.count(), 0)

    def test_count_with_tasks(self):
        """Test count returns correct number."""
        self.store.add_task("Task 1")
        self.store.add_task("Task 2")
        self.store.add_task("Task 3")
        self.assertEqual(self.store.count(), 3)

    def test_count_after_delete(self):
        """Test count decreases after delete."""
        id1 = self.store.add_task("Task 1")
        self.store.add_task("Task 2")
        self.store.delete_task(id1)
        self.assertEqual(self.store.count(), 1)

    def test_deterministic_behavior(self):
        """Test that operations are deterministic."""
        store = TaskStore()
        task_id = store.add_task("Test task", "Description")

        # Retrieve multiple times
        task1 = store.get_task(task_id)
        task2 = store.get_task(task_id)
        tasks_list = store.list_tasks()

        self.assertEqual(task1, task2)
        self.assertEqual(len(tasks_list), 1)
        self.assertEqual(tasks_list[0], task1)

    def test_multiple_operations(self):
        """Test sequence of multiple operations."""
        id1 = self.store.add_task("Task 1")
        id2 = self.store.add_task("Task 2")
        id3 = self.store.add_task("Task 3")

        self.assertEqual(self.store.count(), 3)

        # Toggle first task
        self.store.toggle_task(id1)
        self.assertTrue(self.store.get_task(id1).completed)

        # Update second task
        self.store.update_task(id2, title="Updated Task 2")
        self.assertEqual(self.store.get_task(id2).title, "Updated Task 2")

        # Delete third task
        self.store.delete_task(id3)
        self.assertIsNone(self.store.get_task(id3))
        self.assertEqual(self.store.count(), 2)
