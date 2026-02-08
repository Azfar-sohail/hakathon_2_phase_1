"""
Unit Tests for Task Service

Tests the TaskService according to specification requirements.
Follows test-driven development approach for User Story 1 (Add Task).
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService
from src.models.task import Task


def test_add_task_success():
    """Test successful task creation."""
    service = TaskService()

    # Add first task
    task1 = service.add_task("Buy groceries", "Milk, eggs, bread")

    assert task1.id == 1
    assert task1.title == "Buy groceries"
    assert task1.description == "Milk, eggs, bread"
    assert task1.completed is False

    # Add second task
    task2 = service.add_task("Read book", "Clean Code")
    assert task2.id == 2
    assert task2.title == "Read book"
    assert task2.description == "Clean Code"
    assert task2.completed is False

    print("[PASS] Add task success")


def test_add_task_title_validation():
    """Test title validation during task creation."""
    service = TaskService()

    # Valid titles should work
    service.add_task("Valid title", "Description")
    service.add_task("  Title with spaces  ", "Description")
    service.add_task("A", "Single character")

    # Empty title should fail
    try:
        service.add_task("", "Description")
        assert False, "Should have raised ValueError for empty title"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    # Whitespace-only title should fail
    try:
        service.add_task("   ", "Description")
        assert False, "Should have raised ValueError for whitespace title"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    # Too long title should fail
    try:
        service.add_task("X" * 501, "Description")
        assert False, "Should have raised ValueError for long title"
    except ValueError as e:
        assert "500 characters" in str(e)

    print("[PASS] Title validation")


def test_add_task_description_validation():
    """Test description validation during task creation."""
    service = TaskService()

    # Valid descriptions should work
    task1 = service.add_task("Task", "Valid description")
    assert task1.description == "Valid description"

    # None description should work (becomes empty string)
    task2 = service.add_task("Task", None)
    assert task2.description == ""

    # Empty description should work
    task3 = service.add_task("Task", "")
    assert task3.description == ""

    # Whitespace description should work (becomes empty)
    task4 = service.add_task("Task", "   ")
    assert task4.description == ""

    # Too long description should fail
    try:
        service.add_task("Task", "X" * 2001)
        assert False, "Should have raised ValueError for long description"
    except ValueError as e:
        assert "2000 characters" in str(e)

    print("[PASS] Description validation")


def test_add_task_id_assignment():
    """Test that IDs are auto-assigned correctly."""
    service = TaskService()

    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")
    task3 = service.add_task("Task 3")

    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3

    # Verify IDs are unique
    ids = [task1.id, task2.id, task3.id]
    assert len(set(ids)) == 3  # All unique

    print("[PASS] ID assignment")


def test_add_task_completion_status():
    """Test that new tasks are not completed by default."""
    service = TaskService()

    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2", "Description")
    task3 = service.add_task("Task 3", completed=True)  # Explicitly set

    assert task1.completed is False
    assert task2.completed is False
    assert task3.completed is True  # This should respect the parameter

    print("[PASS] Completion status")


def test_add_task_persistence():
    """Test that added tasks are persisted in service."""
    service = TaskService()

    # Add multiple tasks
    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")
    task3 = service.add_task("Task 3")

    # Verify tasks are stored
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 3
    assert task1 in all_tasks
    assert task2 in all_tasks
    assert task3 in all_tasks

    print("[PASS] Task persistence")


def test_add_task_immediate_availability():
    """Test that task appears in list immediately after creation."""
    service = TaskService()

    # Initially empty
    assert len(service.get_all_tasks()) == 0

    # Add task
    task = service.add_task("New task")

    # Immediately available
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 1
    assert all_tasks[0].id == task.id
    assert all_tasks[0].title == task.title

    print("[PASS] Immediate availability")


def test_add_task_confirmation_message():
    """Test that task creation returns appropriate confirmation data."""
    service = TaskService()

    task = service.add_task("Buy groceries", "Milk, eggs, bread")

    # Verify task data for confirmation
    assert task.id is not None
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.completed is False

    # Verify string representation for user feedback
    task_str = str(task)
    assert "Buy groceries" in task_str
    assert "ID: 1" in task_str

    print("[PASS] Confirmation message")


def test_service_count_methods():
    """Test service counting methods."""
    service = TaskService()

    # Empty service
    assert service.get_task_count() == 0
    assert service.get_completed_count() == 0
    assert service.get_active_count() == 0

    # Add active tasks
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")

    assert service.get_task_count() == 3
    assert service.get_completed_count() == 0
    assert service.get_active_count() == 3

    # Complete one task
    service.toggle_task(1)

    assert service.get_task_count() == 3
    assert service.get_completed_count() == 1
    assert service.get_active_count() == 2

    # Complete another
    service.toggle_task(2)

    assert service.get_task_count() == 3
    assert service.get_completed_count() == 2
    assert service.get_active_count() == 1

    print("[PASS] Service count methods")


def test_service_clear_all():
    """Test clearing all tasks (useful for testing)."""
    service = TaskService()

    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")

    assert service.get_task_count() == 3

    service.clear_all_tasks()

    assert service.get_task_count() == 0
    assert service.get_next_id() == 1  # Should reset

    # Can add tasks again starting from ID 1
    new_task = service.add_task("New task")
    assert new_task.id == 1

    print("[PASS] Clear all tasks")


def run_all_tests():
    """Run all unit tests for the Task Service."""
    print("Running Task Service Unit Tests...")
    print("=" * 50)

    test_add_task_success()
    test_add_task_title_validation()
    test_add_task_description_validation()
    test_add_task_id_assignment()
    test_add_task_completion_status()
    test_add_task_persistence()
    test_add_task_immediate_availability()
    test_add_task_confirmation_message()
    test_service_count_methods()
    test_service_clear_all()

    print("=" * 50)
    print("[SUCCESS] All Task service unit tests passed!")


if __name__ == "__main__":
    run_all_tests()