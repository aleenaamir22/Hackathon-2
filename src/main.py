"""Main entry point for the todo application."""

from __future__ import annotations
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService
from src.cli.menu import TodoMenu


def main():
    """Initialize and run the todo application."""
    # Create dependencies with dependency injection
    repository = TaskRepository()
    service = TaskService(repository)
    menu = TodoMenu(service)

    # Start the application
    menu.run()


if __name__ == "__main__":
    main()
