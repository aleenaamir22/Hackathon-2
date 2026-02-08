"""Custom exceptions for the todo application."""

from __future__ import annotations


class TodoException(Exception):
    """Base exception for todo application."""
    pass


class TaskNotFoundException(TodoException):
    """Raised when a task with the specified ID is not found.

    Attributes:
        task_id: The ID that was not found.
    """

    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskException(TodoException):
    """Raised when task data is invalid.

    Attributes:
        message: Description of the validation failure.
    """

    def __init__(self, message: str):
        super().__init__(message)
