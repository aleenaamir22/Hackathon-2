"""Integration tests for task workflows."""

from __future__ import annotations

import pytest
from src.models.task import Task
from src.models.exceptions import TaskNotFoundException, InvalidTaskException
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService


class TestAddTaskWorkflow:
    """Integration tests for adding tasks."""

    def test_add_task_workflow(self):
        """Test complete workflow of adding a task."""
        # Setup
        repo = TaskRepository()
        service = TaskService(repo)

        # Add task
        task = service.add_task("Buy groceries", "Milk, eggs, bread, coffee")

        # Verify task was added
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread, coffee"
        assert task.is_complete is False

        # Verify task can be retrieved
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task.id

    def test_add_multiple_tasks_workflow(self):
        """Test adding multiple tasks in sequence."""
        repo = TaskRepository()
        service = TaskService(repo)

        # Add three tasks
        task1 = service.add_task("Task 1", "Description 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3", "")

        # Verify all tasks were added with correct IDs
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 3
        assert all_tasks[0].id == 1
        assert all_tasks[1].id == 2
        assert all_tasks[2].id == 3
        assert all_tasks[2].description == ""

    def test_add_task_with_empty_title_fails(self):
        """Test that adding task with empty title fails gracefully."""
        repo = TaskRepository()
        service = TaskService(repo)

        with pytest.raises(InvalidTaskException):
            service.add_task("", "This should fail")

        # Verify no task was added
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 0
