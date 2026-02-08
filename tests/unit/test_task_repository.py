"""Unit tests for TaskRepository."""

from __future__ import annotations

import pytest
from src.models.task import Task
from src.repository.task_repository import TaskRepository


class TestTaskRepository:
    """Tests for TaskRepository in-memory storage."""

    def test_add_task_generates_id(self):
        """Test that adding a task generates a unique ID."""
        repo = TaskRepository()
        task = Task(id=0, title="Test", description="Desc", is_complete=False)

        added_task = repo.add(task)

        assert added_task.id == 1
        assert added_task.title == "Test"
        assert added_task.description == "Desc"

    def test_add_multiple_tasks_increments_id(self):
        """Test that IDs increment sequentially."""
        repo = TaskRepository()
        task1 = Task(id=0, title="Task 1", description="", is_complete=False)
        task2 = Task(id=0, title="Task 2", description="", is_complete=False)
        task3 = Task(id=0, title="Task 3", description="", is_complete=False)

        added1 = repo.add(task1)
        added2 = repo.add(task2)
        added3 = repo.add(task3)

        assert added1.id == 1
        assert added2.id == 2
        assert added3.id == 3

    def test_get_by_id_returns_task(self):
        """Test retrieving a task by ID."""
        repo = TaskRepository()
        task = Task(id=0, title="Find me", description="Test", is_complete=False)
        added = repo.add(task)

        found = repo.get_by_id(added.id)

        assert found is not None
        assert found.id == added.id
        assert found.title == "Find me"

    def test_get_by_id_returns_none_for_nonexistent(self):
        """Test that get_by_id returns None for non-existent ID."""
        repo = TaskRepository()

        result = repo.get_by_id(999)

        assert result is None

    def test_get_all_returns_empty_list_initially(self):
        """Test that get_all returns empty list when no tasks exist."""
        repo = TaskRepository()

        tasks = repo.get_all()

        assert tasks == []

    def test_get_all_returns_all_tasks(self):
        """Test that get_all returns all added tasks."""
        repo = TaskRepository()
        task1 = Task(id=0, title="Task 1", description="", is_complete=False)
        task2 = Task(id=0, title="Task 2", description="", is_complete=False)
        task3 = Task(id=0, title="Task 3", description="", is_complete=False)

        repo.add(task1)
        repo.add(task2)
        repo.add(task3)

        tasks = repo.get_all()

        assert len(tasks) == 3
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"
        assert tasks[2].title == "Task 3"

    def test_get_all_preserves_insertion_order(self):
        """Test that tasks are returned in insertion order (by ID)."""
        repo = TaskRepository()
        for i in range(5):
            task = Task(id=0, title=f"Task {i}", description="", is_complete=False)
            repo.add(task)

        tasks = repo.get_all()

        for i, task in enumerate(tasks):
            assert task.id == i + 1

    def test_update_task_modifies_existing(self):
        """Test updating a task's fields."""
        repo = TaskRepository()
        task = Task(id=0, title="Original", description="Old", is_complete=False)
        added = repo.add(task)

        updated_task = Task(
            id=added.id,
            title="Updated",
            description="New",
            is_complete=True
        )
        result = repo.update(updated_task)

        assert result is not None
        assert result.title == "Updated"
        assert result.description == "New"
        assert result.is_complete is True

        # Verify the update persisted
        found = repo.get_by_id(added.id)
        assert found.title == "Updated"

    def test_update_returns_none_for_nonexistent(self):
        """Test that update returns None for non-existent task."""
        repo = TaskRepository()
        task = Task(id=999, title="Ghost", description="", is_complete=False)

        result = repo.update(task)

        assert result is None

    def test_delete_removes_task(self):
        """Test that delete removes a task."""
        repo = TaskRepository()
        task = Task(id=0, title="Delete me", description="", is_complete=False)
        added = repo.add(task)

        result = repo.delete(added.id)

        assert result is True
        assert repo.get_by_id(added.id) is None
        assert len(repo.get_all()) == 0

    def test_delete_returns_false_for_nonexistent(self):
        """Test that delete returns False for non-existent ID."""
        repo = TaskRepository()

        result = repo.delete(999)

        assert result is False

    def test_delete_maintains_other_tasks(self):
        """Test that deleting one task doesn't affect others."""
        repo = TaskRepository()
        task1 = Task(id=0, title="Keep 1", description="", is_complete=False)
        task2 = Task(id=0, title="Delete", description="", is_complete=False)
        task3 = Task(id=0, title="Keep 2", description="", is_complete=False)

        added1 = repo.add(task1)
        added2 = repo.add(task2)
        added3 = repo.add(task3)

        repo.delete(added2.id)

        tasks = repo.get_all()
        assert len(tasks) == 2
        assert tasks[0].title == "Keep 1"
        assert tasks[1].title == "Keep 2"

    def test_id_gaps_after_deletion(self):
        """Test that ID gaps are acceptable after deletion."""
        repo = TaskRepository()
        for i in range(5):
            task = Task(id=0, title=f"Task {i}", description="", is_complete=False)
            repo.add(task)

        repo.delete(2)
        repo.delete(4)

        tasks = repo.get_all()
        ids = [task.id for task in tasks]
        assert ids == [1, 3, 5]  # IDs 2 and 4 deleted

    def test_id_never_reused_after_deletion(self):
        """Test that deleted IDs are never reused."""
        repo = TaskRepository()
        task1 = Task(id=0, title="Task 1", description="", is_complete=False)
        added1 = repo.add(task1)
        assert added1.id == 1

        repo.delete(1)

        task2 = Task(id=0, title="Task 2", description="", is_complete=False)
        added2 = repo.add(task2)
        assert added2.id == 2  # Not reusing ID 1

    def test_large_number_of_tasks(self):
        """Test repository with 1000+ tasks."""
        repo = TaskRepository()

        for i in range(1000):
            task = Task(id=0, title=f"Task {i}", description="", is_complete=False)
            repo.add(task)

        tasks = repo.get_all()
        assert len(tasks) == 1000

        # Verify retrieval still works
        task_500 = repo.get_by_id(500)
        assert task_500 is not None
        assert task_500.id == 500
