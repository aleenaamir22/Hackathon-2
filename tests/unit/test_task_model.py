"""Unit tests for Task model."""

from __future__ import annotations

import pytest
from src.models.task import Task


class TestTaskModel:
    """Tests for Task dataclass."""

    def test_task_creation_with_all_fields(self):
        """Test creating a task with all fields specified."""
        task = Task(
            id=1,
            title="Buy groceries",
            description="Milk, eggs, bread",
            is_complete=False
        )

        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Milk, eggs, bread"
        assert task.is_complete is False

    def test_task_creation_with_default_is_complete(self):
        """Test that is_complete defaults to False."""
        task = Task(
            id=2,
            title="Call dentist",
            description="Schedule annual checkup"
        )

        assert task.is_complete is False

    def test_task_creation_with_empty_description(self):
        """Test creating a task with empty description."""
        task = Task(
            id=3,
            title="Review code",
            description=""
        )

        assert task.title == "Review code"
        assert task.description == ""
        assert task.is_complete is False

    def test_task_with_complete_status(self):
        """Test creating a completed task."""
        task = Task(
            id=4,
            title="Completed task",
            description="This is done",
            is_complete=True
        )

        assert task.is_complete is True

    def test_task_equality(self):
        """Test that two tasks with same values are equal."""
        task1 = Task(id=1, title="Task", description="Desc", is_complete=False)
        task2 = Task(id=1, title="Task", description="Desc", is_complete=False)

        assert task1 == task2

    def test_task_inequality(self):
        """Test that tasks with different IDs are not equal."""
        task1 = Task(id=1, title="Task", description="Desc", is_complete=False)
        task2 = Task(id=2, title="Task", description="Desc", is_complete=False)

        assert task1 != task2

    def test_task_repr(self):
        """Test task string representation."""
        task = Task(id=1, title="Test", description="Desc", is_complete=False)
        repr_str = repr(task)

        assert "Task" in repr_str
        assert "id=1" in repr_str
        assert "title='Test'" in repr_str

    def test_task_with_utf8_characters(self):
        """Test task with UTF-8 characters (emoji, international)."""
        task = Task(
            id=5,
            title="学习中文 📚",
            description="Practice characters and tones",
            is_complete=False
        )

        assert task.title == "学习中文 📚"
        assert task.description == "Practice characters and tones"

    def test_task_with_long_title(self):
        """Test task with very long title."""
        long_title = "A" * 1000
        task = Task(
            id=6,
            title=long_title,
            description="Test",
            is_complete=False
        )

        assert len(task.title) == 1000
        assert task.title == long_title

    def test_task_with_long_description(self):
        """Test task with very long description."""
        long_desc = "B" * 10000
        task = Task(
            id=7,
            title="Test",
            description=long_desc,
            is_complete=False
        )

        assert len(task.description) == 10000
        assert task.description == long_desc
