"""Unit tests for TaskService."""

from __future__ import annotations

import pytest
from unittest.mock import Mock
from src.models.task import Task
from src.models.exceptions import TaskNotFoundException, InvalidTaskException
from src.services.task_service import TaskService
from src.repository.task_repository import TaskRepository


class TestTaskServiceAddTask:
    """Tests for TaskService.add_task() method."""

    def test_add_task_with_valid_title_and_description(self):
        """Test adding a task with valid title and description."""
        repo = TaskRepository()
        service = TaskService(repo)

        task = service.add_task("Buy groceries", "Milk, eggs, bread")

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.is_complete is False

    def test_add_task_with_empty_description(self):
        """Test adding a task with empty description."""
        repo = TaskRepository()
        service = TaskService(repo)

        task = service.add_task("Call dentist", "")

        assert task.title == "Call dentist"
        assert task.description == ""
        assert task.is_complete is False

    def test_add_task_strips_whitespace_from_title(self):
        """Test that title whitespace is stripped."""
        repo = TaskRepository()
        service = TaskService(repo)

        task = service.add_task("  Review code  ", "Check tests")

        assert task.title == "Review code"

    def test_add_task_with_empty_title_raises_exception(self):
        """Test that empty title raises InvalidTaskException."""
        repo = TaskRepository()
        service = TaskService(repo)

        with pytest.raises(InvalidTaskException) as exc_info:
            service.add_task("", "Some description")

        assert "Title cannot be empty" in str(exc_info.value)

    def test_add_task_with_whitespace_only_title_raises_exception(self):
        """Test that whitespace-only title raises InvalidTaskException."""
        repo = TaskRepository()
        service = TaskService(repo)

        with pytest.raises(InvalidTaskException) as exc_info:
            service.add_task("   ", "Some description")

        assert "Title cannot be empty" in str(exc_info.value)

    def test_add_multiple_tasks_increments_id(self):
        """Test that adding multiple tasks increments IDs."""
        repo = TaskRepository()
        service = TaskService(repo)

        task1 = service.add_task("Task 1", "")
        task2 = service.add_task("Task 2", "")
        task3 = service.add_task("Task 3", "")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_with_utf8_characters(self):
        """Test adding task with UTF-8 characters."""
        repo = TaskRepository()
        service = TaskService(repo)

        task = service.add_task("学习中文 📚", "Practice daily")

        assert task.title == "学习中文 📚"
        assert task.description == "Practice daily"
