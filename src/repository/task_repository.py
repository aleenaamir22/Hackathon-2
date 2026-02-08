"""In-memory task repository."""

from __future__ import annotations
from typing import List
from src.models.task import Task


class TaskRepository:
    """Repository for managing tasks in memory.

    Uses a list for storage with sequential ID generation.
    """

    def __init__(self):
        """Initialize the repository with empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Add a new task to the repository.

        Args:
            task: Task to add (ID will be auto-generated).

        Returns:
            Task with generated ID assigned.
        """
        new_task = Task(
            id=self._next_id,
            title=task.title,
            description=task.description,
            is_complete=task.is_complete
        )
        self._tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_by_id(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: ID of the task to retrieve.

        Returns:
            Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks in insertion order.
        """
        return self._tasks.copy()

    def update(self, task: Task) -> Task | None:
        """Update an existing task.

        Args:
            task: Task with updated fields (ID must match existing task).

        Returns:
            Updated task if found, None otherwise.
        """
        for i, existing_task in enumerate(self._tasks):
            if existing_task.id == task.id:
                self._tasks[i] = task
                return task
        return None

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: ID of the task to delete.

        Returns:
            True if task was deleted, False if not found.
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False
