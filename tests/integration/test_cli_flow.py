"""Integration tests for CLI flow."""

import io
import sys
import unittest
from unittest.mock import patch

from src.services.task_store import TaskStore
from src.ui.display import render_task_list
from src.ui.menu import Menu


class TestCLIFlow(unittest.TestCase):
    """Integration tests for complete CLI workflows."""

    def test_add_and_view_flow(self):
        """Test complete add task -> view tasks flow."""
        store = TaskStore()

        # Add a task
        task_id = store.add_task("Buy groceries", "Milk, eggs, bread")
        self.assertIsNotNone(task_id)

        # View tasks
        tasks = store.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Buy groceries")
        self.assertEqual(tasks[0].description, "Milk, eggs, bread")
        self.assertFalse(tasks[0].completed)

    def test_add_multiple_and_view(self):
        """Test adding multiple tasks and viewing all."""
        store = TaskStore()

        store.add_task("Task 1", "Description 1")
        store.add_task("Task 2", "Description 2")
        store.add_task("Task 3", "Description 3")

        tasks = store.list_tasks()
        self.assertEqual(len(tasks), 3)

    def test_toggle_completion_flow(self):
        """Test adding task, viewing, toggling, viewing again."""
        store = TaskStore()

        # Add task
        task_id = store.add_task("Test task")
        task = store.get_task(task_id)
        self.assertFalse(task.completed)

        # Toggle to complete
        store.toggle_task(task_id)
        task = store.get_task(task_id)
        self.assertTrue(task.completed)

        # Toggle back to incomplete
        store.toggle_task(task_id)
        task = store.get_task(task_id)
        self.assertFalse(task.completed)

    def test_update_flow(self):
        """Test update task flow."""
        store = TaskStore()

        task_id = store.add_task("Original title", "Original desc")

        # Update
        store.update_task(task_id, title="New title", description="New desc")

        task = store.get_task(task_id)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "New desc")

    def test_update_partial(self):
        """Test partial update (only title)."""
        store = TaskStore()

        task_id = store.add_task("Original", "Original desc")

        # Update only title
        store.update_task(task_id, title="New title")

        task = store.get_task(task_id)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "Original desc")

    def test_delete_flow(self):
        """Test delete task flow."""
        store = TaskStore()

        id1 = store.add_task("Task 1")
        id2 = store.add_task("Task 2")

        self.assertEqual(store.count(), 2)

        # Delete first task
        store.delete_task(id1)

        self.assertEqual(store.count(), 1)
        self.assertIsNone(store.get_task(id1))
        self.assertIsNotNone(store.get_task(id2))

    def test_render_task_list_empty(self):
        """Test rendering empty task list."""
        store = TaskStore()
        output = render_task_list(store.list_tasks())
        self.assertIn("No tasks yet", output)

    def test_render_task_list_with_tasks(self):
        """Test rendering task list with tasks."""
        store = TaskStore()
        store.add_task("Test task", "Test description")

        output = render_task_list(store.list_tasks())
        self.assertIn("Test task", output)
        self.assertIn("Test description", output)
        self.assertIn("[ ]", output)

    def test_render_completed_task(self):
        """Test rendering completed task."""
        store = TaskStore()
        task_id = store.add_task("Done task")
        store.toggle_task(task_id)

        output = render_task_list(store.list_tasks())
        self.assertIn("[X]", output)
        self.assertIn("Done task", output)

    def test_error_handling_invalid_uuid(self):
        """Test error handling for invalid UUID."""
        from src.cli import is_valid_uuid

        self.assertFalse(is_valid_uuid("not-a-uuid"))
        self.assertFalse(is_valid_uuid(""))
        self.assertFalse(is_valid_uuid("123"))

    def test_error_handling_valid_uuid(self):
        """Test validation passes for valid UUID."""
        from src.cli import is_valid_uuid

        valid_uuid = "12345678-1234-1234-1234-123456789abc"
        self.assertTrue(is_valid_uuid(valid_uuid))

    def test_full_user_workflow(self):
        """Test complete user workflow simulation."""
        store = TaskStore()

        # Add 3 tasks
        id1 = store.add_task("Learn Python", "Study dataclasses")
        id2 = store.add_task("Build todo app", "Use spec-driven development")
        id3 = store.add_task("Write tests", "Unit and integration tests")

        # View all
        tasks = store.list_tasks()
        self.assertEqual(len(tasks), 3)

        # Complete first task
        store.toggle_task(id1)
        self.assertTrue(store.get_task(id1).completed)

        # Update second task
        store.update_task(id2, title="Build Todo CLI")

        # Delete third task
        store.delete_task(id3)

        # Final state
        final_tasks = store.list_tasks()
        self.assertEqual(len(final_tasks), 2)

        # Check completion status
        self.assertTrue(final_tasks[0].completed)
        self.assertFalse(final_tasks[1].completed)

        # Check title update
        self.assertEqual(final_tasks[1].title, "Build Todo CLI")


class TestMenuInteraction(unittest.TestCase):
    """Test menu interaction patterns."""

    def test_menu_prompt_strips_input(self):
        """Test that menu prompt strips whitespace."""
        with patch("builtins.input", return_value="  test input  "):
            result = Menu.prompt("Enter: ")
        self.assertEqual(result, "test input")

    def test_menu_prompt_empty_returns_empty(self):
        """Test that empty input returns empty string."""
        with patch("builtins.input", return_value=""):
            result = Menu.prompt("Enter: ")
        self.assertEqual(result, "")


if __name__ == "__main__":
    unittest.main()
