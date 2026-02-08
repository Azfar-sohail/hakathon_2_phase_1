"""
Unit Tests for Task Model

Tests the Task entity according to specification requirements.
Follows test-driven development approach.
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.task import Task


def test_task_creation_with_valid_data():
    """Test creating a task with valid data."""
    task = Task(task_id=1, title="Buy groceries", description="Milk, eggs, bread")

    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.completed is False

    print("[PASS] Task creation with valid data")


def test_task_creation_minimal_data():
    """Test creating a task with minimal required data."""
    task = Task(task_id=2, title="Simple task")

    assert task.id == 2
    assert task.title == "Simple task"
    assert task.description == ""
    assert task.completed is False

    print("[PASS] Task creation with minimal data")


def test_task_title_validation():
    """Test title validation rules."""
    # Valid titles
    Task(task_id=1, title="Normal title")
    Task(task_id=2, title="  Title with spaces  ")  # Should be stripped
    Task(task_id=3, title="A")  # Single character

    # Invalid titles
    try:
        Task(task_id=4, title="")
        assert False, "Should have raised ValueError for empty title"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    try:
        Task(task_id=5, title="   ")
        assert False, "Should have raised ValueError for whitespace-only title"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    try:
        Task(task_id=6, title="X" * 501)  # Too long
        assert False, "Should have raised ValueError for long title"
    except ValueError as e:
        assert "500 characters" in str(e)

    print("[PASS] Title validation")


def test_task_description_validation():
    """Test description validation rules."""
    # Valid descriptions
    task1 = Task(task_id=1, title="Task", description="Valid description")
    assert task1.description == "Valid description"

    task2 = Task(task_id=2, title="Task", description=None)
    assert task2.description == ""

    task3 = Task(task_id=3, title="Task", description="")
    assert task3.description == ""

    task4 = Task(task_id=4, title="Task", description="  ")
    assert task4.description == ""

    # Long description (should be valid up to 2000 chars)
    long_desc = "X" * 2000
    task5 = Task(task_id=5, title="Task", description=long_desc)
    assert task5.description == long_desc

    # Too long description
    try:
        Task(task_id=6, title="Task", description="X" * 2001)
        assert False, "Should have raised ValueError for long description"
    except ValueError as e:
        assert "2000 characters" in str(e)

    print("[PASS] Description validation")


def test_task_id_validation():
    """Test ID validation rules."""
    # Valid IDs
    Task(task_id=1, title="Task 1")
    Task(task_id=100, title="Task 100")

    # Invalid IDs
    try:
        Task(task_id=0, title="Task")
        assert False, "Should have raised ValueError for zero ID"
    except ValueError as e:
        assert "positive integer" in str(e)

    try:
        Task(task_id=-1, title="Task")
        assert False, "Should have raised ValueError for negative ID"
    except ValueError as e:
        assert "positive integer" in str(e)

    try:
        Task(task_id="1", title="Task")  # String instead of int
        assert False, "Should have raised TypeError for string ID"
    except TypeError as e:
        assert "integer" in str(e)

    print("[PASS] ID validation - PASS")


def test_task_completed_validation():
    """Test completed field validation."""
    # Valid completed values
    task1 = Task(task_id=1, title="Task", completed=True)
    assert task1.completed is True

    task2 = Task(task_id=2, title="Task", completed=False)
    assert task2.completed is False

    task3 = Task(task_id=3, title="Task")  # Default
    assert task3.completed is False

    # Invalid completed value
    try:
        Task(task_id=4, title="Task", completed="true")  # String instead of bool
        assert False, "Should have raised TypeError for string completed"
    except TypeError as e:
        assert "boolean" in str(e)

    print("[PASS] Completed validation - PASS")


def test_task_update():
    """Test task update functionality."""
    task = Task(task_id=1, title="Original", description="Original description")

    # Update title only
    task.update(title="Updated title")
    assert task.title == "Updated title"
    assert task.description == "Original description"

    # Update description only
    task.update(description="Updated description")
    assert task.title == "Updated title"
    assert task.description == "Updated description"

    # Update both
    task.update(title="Final title", description="Final description")
    assert task.title == "Final title"
    assert task.description == "Final description"

    # Update with empty strings (should be allowed for description)
    task.update(description="")
    assert task.description == ""

    print("[PASS] Task update - PASS")


def test_task_toggle_completed():
    """Test toggling completion status."""
    task = Task(task_id=1, title="Task")

    # Initially not completed
    assert task.completed is False

    # Toggle to completed
    task.toggle_completed()
    assert task.completed is True

    # Toggle back to active
    task.toggle_completed()
    assert task.completed is False

    # Toggle multiple times
    for _ in range(5):
        task.toggle_completed()

    # After odd number of toggles, should be completed
    assert task.completed is True

    print("[PASS] Task toggle completed - PASS")


def test_task_to_dict():
    """Test conversion to dictionary."""
    task = Task(task_id=1, title="Buy groceries", description="Milk", completed=True)
    task_dict = task.to_dict()

    assert task_dict['id'] == 1
    assert task_dict['title'] == "Buy groceries"
    assert task_dict['description'] == "Milk"
    assert task_dict['completed'] is True

    print("[PASS] Task to dict - PASS")


def test_task_from_dict():
    """Test creation from dictionary."""
    data = {
        'id': 1,
        'title': 'Buy groceries',
        'description': 'Milk, eggs, bread',
        'completed': False
    }

    task = Task.from_dict(data)

    assert task.id == 1
    assert task.title == "Buy groceries"
    assert task.description == "Milk, eggs, bread"
    assert task.completed is False

    print("[PASS] Task from dict - PASS")


def test_task_str_representation():
    """Test string representation."""
    task1 = Task(task_id=1, title="Buy groceries", completed=False)
    str1 = str(task1)
    assert "ID: 1" in str1
    assert "[ ]" in str1
    assert "Buy groceries" in str1

    task2 = Task(task_id=2, title="Read book", description="Clean Code", completed=True)
    str2 = str(task2)
    assert "ID: 2" in str2
    assert "[✓]" in str2
    assert "Read book" in str2
    assert "Clean Code" in str2

    print("[PASS] Task string representation - PASS")


def test_task_equality():
    """Test task equality comparison."""
    task1 = Task(task_id=1, title="Task 1")
    task2 = Task(task_id=1, title="Task 1")  # Same ID, different object
    task3 = Task(task_id=2, title="Task 2")

    assert task1 == task2  # Same ID
    assert task1 != task3  # Different ID
    assert task1 != "not a task"  # Different type

    print("[PASS] Task equality - PASS")


def run_all_tests():
    """Run all unit tests for the Task model."""
    print("Running Task Model Unit Tests...")
    print("=" * 50)

    test_task_creation_with_valid_data()
    test_task_creation_minimal_data()
    test_task_title_validation()
    test_task_description_validation()
    test_task_id_validation()
    test_task_completed_validation()
    test_task_update()
    test_task_toggle_completed()
    test_task_to_dict()
    test_task_from_dict()
    test_task_str_representation()
    test_task_equality()

    print("=" * 50)
    print("[SUCCESS] All Task model unit tests passed!")


if __name__ == "__main__":
    run_all_tests()