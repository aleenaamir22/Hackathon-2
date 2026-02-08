"""Command-line interface menu system."""

from __future__ import annotations
import sys
from src.services.task_service import TaskService
from src.models.exceptions import TaskNotFoundException, InvalidTaskException
from src.cli.formatter import Formatter


class TodoMenu:
    """Main menu interface for the todo application."""

    def __init__(self, service: TaskService):
        """Initialize the menu with a task service.

        Args:
            service: TaskService instance for business logic.
        """
        self._service = service
        self._formatter = Formatter()

    def run(self):
        """Run the main menu loop."""
        print("Welcome to Todo Application!")
        print()

        while True:
            try:
                self._display_menu()
                choice = input("Choose an option: ").strip()

                if choice == "0":
                    self._exit()
                    break
                elif choice == "1":
                    self._add_task()
                elif choice == "2":
                    self._view_tasks()
                elif choice == "3":
                    self._update_task()
                elif choice == "4":
                    self._delete_task()
                elif choice == "5":
                    self._mark_complete()
                elif choice == "6":
                    self._mark_incomplete()
                else:
                    print("Invalid choice. Please enter a number between 0 and 6.", file=sys.stderr)
                    print()

            except KeyboardInterrupt:
                print("\n\nOperation cancelled. Exiting application.")
                self._exit()
                break
            except Exception as e:
                print(f"\nUnexpected error: {e}", file=sys.stderr)
                print()

    def _display_menu(self):
        """Display the main menu."""
        print("=== Todo Application ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("0. Exit")
        print()

    def _add_task(self):
        """Handle adding a new task."""
        print("\n--- Add Task ---")

        # Get title
        while True:
            title = input("Enter task title: ").strip()
            if title:
                break
            print("Title cannot be empty. Please try again.", file=sys.stderr)

        # Get description (optional)
        description = input("Enter task description (optional, press Enter to skip): ")

        try:
            task = self._service.add_task(title, description)
            print(f"\n✓ Task added successfully!\n")
            print(self._formatter.format_task(task))
            print()
            self._pause()
        except InvalidTaskException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()

    def _view_tasks(self):
        """Handle viewing all tasks."""
        print()
        tasks = self._service.get_all_tasks()
        print(self._formatter.format_task_list(tasks))
        print()
        self._pause()

    def _update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")

        # Get task ID
        task_id = self._get_task_id("Enter task ID to update: ")
        if task_id is None:
            return

        try:
            # Display current task
            task = self._service.get_task_by_id(task_id)
            print(f"\nCurrent task:")
            print(self._formatter.format_task(task))
            print()

            # Get update choice
            print("Update options:")
            print("1. Update title only")
            print("2. Update description only")
            print("3. Update both title and description")
            print("0. Cancel")
            print()

            choice = input("Choose an option: ").strip()

            if choice == "0":
                print("Update cancelled.")
                print()
                self._pause()
                return

            new_title = None
            new_description = None

            if choice in ["1", "3"]:
                new_title = input("Enter new title (leave blank to keep current): ").strip()
                if not new_title:
                    new_title = None

            if choice in ["2", "3"]:
                new_description = input("Enter new description (leave blank to keep current): ")
                if new_description == "":
                    new_description = None

            if new_title is None and new_description is None:
                print("No changes made.")
                print()
                self._pause()
                return

            updated_task = self._service.update_task(task_id, new_title, new_description)
            print(f"\n✓ Task updated successfully!\n")
            print(self._formatter.format_task(updated_task))
            print()
            self._pause()

        except TaskNotFoundException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()
        except InvalidTaskException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()

    def _delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")

        # Get task ID
        task_id = self._get_task_id("Enter task ID to delete: ")
        if task_id is None:
            return

        try:
            # Display task for confirmation
            task = self._service.get_task_by_id(task_id)
            print()
            print(self._formatter.format_task(task))
            print()

            # Confirm deletion
            confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()

            if confirm in ["y", "yes"]:
                self._service.delete_task(task_id)
                print(f"\n✓ Task deleted successfully!")
                print(f"\nTask #{task_id} has been removed.")
                print()
            else:
                print("\nDeletion cancelled.")
                print()

            self._pause()

        except TaskNotFoundException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()

    def _mark_complete(self):
        """Handle marking a task as complete."""
        print("\n--- Mark Task Complete ---")

        task_id = self._get_task_id("Enter task ID to mark as complete: ")
        if task_id is None:
            return

        try:
            task = self._service.mark_complete(task_id)
            print(f"\n✓ Task marked as complete!\n")
            print(f"Task #{task.id}: {task.title}")
            print("Status: Complete ✓")
            print()
            self._pause()

        except TaskNotFoundException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()

    def _mark_incomplete(self):
        """Handle marking a task as incomplete."""
        print("\n--- Mark Task Incomplete ---")

        task_id = self._get_task_id("Enter task ID to mark as incomplete: ")
        if task_id is None:
            return

        try:
            task = self._service.mark_incomplete(task_id)
            print(f"\n✓ Task marked as incomplete!\n")
            print(f"Task #{task.id}: {task.title}")
            print("Status: Incomplete ○")
            print()
            self._pause()

        except TaskNotFoundException as e:
            print(f"\n✗ Error: {e}", file=sys.stderr)
            print()
            self._pause()

    def _get_task_id(self, prompt: str) -> int | None:
        """Get a valid task ID from user input.

        Args:
            prompt: Prompt to display.

        Returns:
            Task ID if valid, None if cancelled.
        """
        while True:
            id_input = input(prompt).strip()

            if not id_input:
                print("Operation cancelled.")
                print()
                self._pause()
                return None

            try:
                task_id = int(id_input)
                if task_id > 0:
                    return task_id
                else:
                    print("Invalid ID. Please enter a positive number.", file=sys.stderr)
            except ValueError:
                print("Invalid ID format. Please enter a number.", file=sys.stderr)

    def _exit(self):
        """Handle application exit."""
        print("\nThank you for using Todo Application!")
        print("Goodbye!")

    def _pause(self):
        """Pause for user to read output."""
        input("Press Enter to continue...")
        print()
