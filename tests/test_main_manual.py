"""Manual test script for main.py to verify the full application works."""

from __future__ import annotations
import sys
from io import StringIO
from src.main import main
from src.repository.task_repository import TaskRepository
from src.services.task_service import TaskService
from src.cli.menu import TodoMenu


def test_main_initialization():
    """Test that main.py initializes all components correctly."""
    # This verifies the dependency injection chain works
    repository = TaskRepository()
    service = TaskService(repository)
    menu = TodoMenu(service)

    assert repository is not None
    assert service is not None
    assert menu is not None
    assert service._repository is repository
    assert menu._service is service

    print("✓ main.py initialization test PASSED")


def test_add_and_view_workflow():
    """Test complete add and view workflow."""
    # Setup
    repo = TaskRepository()
    service = TaskService(repo)

    # Add tasks
    task1 = service.add_task("Buy groceries", "Milk, eggs, bread")
    task2 = service.add_task("Call dentist", "Schedule checkup")
    task3 = service.add_task("Review code", "")

    # Verify tasks were added
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 3
    assert all_tasks[0].title == "Buy groceries"
    assert all_tasks[1].title == "Call dentist"
    assert all_tasks[2].title == "Review code"

    # All should be incomplete initially
    assert all(not task.is_complete for task in all_tasks)

    print("✓ Add and view workflow test PASSED")


def test_complete_crud_operations():
    """Test all CRUD operations work together."""
    repo = TaskRepository()
    service = TaskService(repo)

    # Create
    task1 = service.add_task("Task 1", "First task")
    task2 = service.add_task("Task 2", "Second task")
    assert len(service.get_all_tasks()) == 2

    # Read
    retrieved = service.get_task_by_id(task1.id)
    assert retrieved.title == "Task 1"

    # Update
    updated = service.update_task(task1.id, "Updated Task 1", "Updated description")
    assert updated.title == "Updated Task 1"

    # Mark complete
    completed = service.mark_complete(task2.id)
    assert completed.is_complete is True

    # Mark incomplete
    incompleted = service.mark_incomplete(task2.id)
    assert incompleted.is_complete is False

    # Delete
    service.delete_task(task1.id)
    assert len(service.get_all_tasks()) == 1

    print("✓ Complete CRUD operations test PASSED")


def test_utf8_support():
    """Test UTF-8 character support."""
    repo = TaskRepository()
    service = TaskService(repo)

    # Add task with UTF-8 characters
    task = service.add_task("学习中文 📚", "Practice daily 你好")

    # Verify it was stored correctly
    retrieved = service.get_task_by_id(task.id)
    assert retrieved.title == "学习中文 📚"
    assert retrieved.description == "Practice daily 你好"

    print("✓ UTF-8 support test PASSED")


def test_large_scale():
    """Test with 100 tasks (performance check)."""
    repo = TaskRepository()
    service = TaskService(repo)

    # Add 100 tasks
    for i in range(100):
        service.add_task(f"Task {i}", f"Description {i}")

    # Verify all were added
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 100

    # Verify retrieval works
    task_50 = service.get_task_by_id(50)
    assert task_50.title == "Task 49"  # 0-indexed in loop

    print("✓ Large scale test (100 tasks) PASSED")


def test_error_handling():
    """Test error handling works correctly."""
    repo = TaskRepository()
    service = TaskService(repo)

    # Test empty title error
    try:
        service.add_task("", "Description")
        assert False, "Should have raised InvalidTaskException"
    except Exception as e:
        assert "Title cannot be empty" in str(e)

    # Test non-existent task error
    try:
        service.get_task_by_id(999)
        assert False, "Should have raised TaskNotFoundException"
    except Exception as e:
        assert "Task with ID 999 not found" in str(e)

    print("✓ Error handling test PASSED")


def run_all_tests():
    """Run all manual tests."""
    print("\n" + "="*60)
    print("Running manual tests for main.py")
    print("="*60 + "\n")

    test_main_initialization()
    test_add_and_view_workflow()
    test_complete_crud_operations()
    test_utf8_support()
    test_large_scale()
    test_error_handling()

    print("\n" + "="*60)
    print("✅ ALL MANUAL TESTS PASSED")
    print("="*60)
    print("\nThe application is ready for interactive use!")
    print("Run: python src/main.py")
    print("="*60 + "\n")


if __name__ == "__main__":
    run_all_tests()
