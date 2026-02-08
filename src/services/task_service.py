"""Business logic for task operations."""

from __future__ import annotations
from typing import List
from src.models.task import Task
from src.models.exceptions import TaskNotFoundException, InvalidTaskException
from src.repository.task_repository import TaskRepository


class TaskService:
    """Service layer for task operations.

    Handles business logic and validation for task CRUD operations.
    """

    def __init__(self, repository: TaskRepository):
        """Initialize the service with a repository.

        Args:
            repository: TaskRepository instance for data storage.
        """
        self._repository = repository

    def add_task(self, title: str, description: str) -> Task:
        """Add a new task.

        Args:
            title: Task title (required, non-empty).
            description: Task description (optional, can be empty).

        Returns:
            Created task with generated ID.

        Raises:
            InvalidTaskException: If title is empty after stripping whitespace.
        """
        # Strip whitespace and validate title
        title = title.strip()
        if not title:
            raise InvalidTaskException("Title cannot be empty")

        # Create task with placeholder ID (repository will assign real ID)
        task = Task(
            id=0,
            title=title,
            description=description,
            is_complete=False
        )

        # Add to repository
        return self._repository.add(task)

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks in insertion order.
        """
        return self._repository.get_all()

    def get_task_by_id(self, task_id: int) -> Task:
        """Retrieve a task by its ID.

        Args:
            task_id: ID of the task to retrieve.

        Returns:
            Task with the specified ID.

        Raises:
            TaskNotFoundException: If task with given ID doesn't exist.
        """
        task = self._repository.get_by_id(task_id)
        if task is None:
            raise TaskNotFoundException(task_id)
        return task

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        """Update a task's title and/or description.

        Args:
            task_id: ID of the task to update.
            title: New title (optional, keeps current if None).
            description: New description (optional, keeps current if None).

        Returns:
            Updated task.

        Raises:
            TaskNotFoundException: If task with given ID doesn't exist.
            InvalidTaskException: If new title is empty.
        """
        # Get existing task
        task = self.get_task_by_id(task_id)

        # Update title if provided
        if title is not None:
            title = title.strip()
            if not title:
                raise InvalidTaskException("Title cannot be empty")
            task = Task(
                id=task.id,
                title=title,
                description=task.description,
                is_complete=task.is_complete
            )

        # Update description if provided
        if description is not None:
            task = Task(
                id=task.id,
                title=task.title,
                description=description,
                is_complete=task.is_complete
            )

        # Save updated task
        return self._repository.update(task)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: ID of the task to delete.

        Returns:
            True if task was deleted.

        Raises:
            TaskNotFoundException: If task with given ID doesn't exist.
        """
        # Verify task exists before deleting
        self.get_task_by_id(task_id)

        # Delete the task
        return self._repository.delete(task_id)

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: ID of the task to mark as complete.

        Returns:
            Updated task with is_complete=True.

        Raises:
            TaskNotFoundException: If task with given ID doesn't exist.
        """
        task = self.get_task_by_id(task_id)

        updated_task = Task(
            id=task.id,
            title=task.title,
            description=task.description,
            is_complete=True
        )

        return self._repository.update(updated_task)

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark as incomplete.

        Returns:
            Updated task with is_complete=False.

        Raises:
            TaskNotFoundException: If task with given ID doesn't exist.
        """
        task = self.get_task_by_id(task_id)

        updated_task = Task(
            id=task.id,
            title=task.title,
            description=task.description,
            is_complete=False
        )

        return self._repository.update(updated_task)
