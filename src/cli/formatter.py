"""Output formatting for CLI."""

from __future__ import annotations
from typing import List
from src.models.task import Task


class Formatter:
    """Formatter for task display."""

    @staticmethod
    def format_task(task: Task, show_description: bool = True) -> str:
        """Format a single task for display.

        Args:
            task: Task to format.
            show_description: Whether to include description.

        Returns:
            Formatted task string.
        """
        status = "✓" if task.is_complete else "○"
        description = task.description if task.description else "No description"

        if show_description:
            return f"{status} Task #{task.id}: {task.title}\n  Description: {description}"
        else:
            return f"{status} Task #{task.id}: {task.title}"

    @staticmethod
    def format_task_list(tasks: List[Task]) -> str:
        """Format a list of tasks for display.

        Args:
            tasks: List of tasks to format.

        Returns:
            Formatted task list string.
        """
        if not tasks:
            return "No tasks found. Add your first task to get started!"

        lines = ["=== All Tasks ===\n"]

        for task in tasks:
            lines.append(Formatter.format_task(task))
            lines.append("")  # Blank line between tasks

        # Count completed and incomplete
        completed = sum(1 for task in tasks if task.is_complete)
        incomplete = len(tasks) - completed

        lines.append(f"Total: {len(tasks)} tasks ({completed} completed, {incomplete} incomplete)")

        return "\n".join(lines)
