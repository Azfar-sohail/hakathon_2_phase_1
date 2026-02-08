"""
Integration Tests for CLI Interface

Tests the complete user flows for User Story 1 (Add Task).
These tests simulate user input and verify output behavior.
"""

import sys
import os
import io
from contextlib import redirect_stdout, redirect_stderr

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.cli.task_cli import add_task_cli, view_tasks_cli
from src.services.task_service import TaskService


def capture_output(func, *args, **kwargs):
    """Capture stdout and stderr from a function call."""
    stdout_capture = io.StringIO()
    stderr_capture = io.StringIO()

    try:
        with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
            func(*args, **kwargs)
    except SystemExit:
        pass  # Some CLI functions might call sys.exit

    return stdout_capture.getvalue(), stderr_capture.getvalue()


def mock_input_generator(inputs):
    """Create a mock input function that returns predefined inputs."""
    inputs_iter = iter(inputs)

    def mock_input(prompt=""):
        print(prompt, end="")
        try:
            return next(inputs_iter)
        except StopIteration:
            return ""

    return mock_input


def test_add_task_cli_success():
    """Test successful task addition via CLI."""
    service = TaskService()

    # Mock user inputs: title, description (optional)
    inputs = ["Buy groceries", "Milk, eggs, bread"]

    # Replace input function temporarily
    original_input = __builtins__.input
    __builtins__.input = mock_input_generator(inputs)

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Verify output contains success message and task details
    assert "✅ Task added successfully" in stdout
    assert "ID: 1" in stdout
    assert "Buy groceries" in stdout
    assert "Milk, eggs, bread" in stdout
    assert "[ ] Active" in stdout  # Task should be active

    # Verify task was actually created in service
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Buy groceries"
    assert tasks[0].description == "Milk, eggs, bread"

    print("[PASS] Add task CLI success")


def test_add_task_cli_empty_title():
    """Test CLI validation for empty title."""
    service = TaskService()

    # Mock user inputs: empty title, then valid title
    inputs = ["", "Valid title", ""]

    original_input = __builtins__.input
    __builtins__.input = mock_input_generator(inputs)

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Should show error for empty title
    assert "❌ Error: Title cannot be empty" in stdout

    # Task should not be created with empty title
    tasks = service.get_all_tasks()
    assert len(tasks) == 1  # Only the second call succeeded
    assert tasks[0].title == "Valid title"

    print("[PASS] Add task CLI empty title validation")


def test_add_task_cli_optional_description():
    """Test CLI with optional description (empty input)."""
    service = TaskService()

    # Mock user inputs: title, empty description
    inputs = ["Simple task", ""]

    original_input = __builtins__.input
    __builtins__.input = mock_input_generator(inputs)

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Should succeed
    assert "✅ Task added successfully" in stdout
    assert "Simple task" in stdout

    # Task should have empty description
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Simple task"
    assert tasks[0].description == ""

    print("[PASS] Add task CLI optional description")


def test_view_tasks_cli_empty():
    """Test viewing empty task list via CLI."""
    service = TaskService()

    stdout, stderr = capture_output(view_tasks_cli, service)

    # Should show friendly message for empty list
    assert "No tasks available" in stdout or "no tasks" in stdout.lower()

    print("[PASS] View tasks CLI empty list")


def test_view_tasks_cli_with_tasks():
    """Test viewing task list with multiple tasks via CLI."""
    service = TaskService()

    # Add some tasks
    service.add_task("Task 1", "Description 1")
    service.add_task("Task 2", "Description 2")
    task3 = service.add_task("Task 3", "Description 3")
    service.toggle_task(task3.id)  # Complete one task

    stdout, stderr = capture_output(view_tasks_cli, service)

    # Should display all tasks
    assert "Task 1" in stdout
    assert "Task 2" in stdout
    assert "Task 3" in stdout
    assert "Description 1" in stdout
    assert "Description 2" in stdout
    assert "Description 3" in stdout

    # Should show status indicators
    assert "[ ]" in stdout  # Active tasks
    assert "[✓]" in stdout  # Completed task

    # Should show summary
    assert "3 total" in stdout or "Total: 3" in stdout.lower()

    print("[PASS] View tasks CLI with tasks")


def test_add_task_cli_long_title_validation():
    """Test CLI validation for too-long title."""
    service = TaskService()

    # Mock user inputs: too long title, then valid title
    long_title = "X" * 501
    inputs = [long_title, "Valid title", ""]

    original_input = __builtins__.input
    __builtins__.input = mock_input_generator(inputs)

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Should show error for long title
    assert "❌ Error: Title cannot exceed 500 characters" in stdout

    # Only the valid task should be created
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Valid title"

    print("[PASS] Add task CLI long title validation")


def test_add_task_cli_keyboard_interrupt():
    """Test CLI handling of keyboard interrupt."""
    service = TaskService()

    def mock_input_interrupt(prompt=""):
        raise KeyboardInterrupt()

    original_input = __builtins__.input
    __builtins__.input = mock_input_interrupt

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Should show cancellation message
    assert "❌ Operation cancelled" in stdout

    # No task should be created
    tasks = service.get_all_tasks()
    assert len(tasks) == 0

    print("[PASS] Add task CLI keyboard interrupt")


def test_add_task_cli_confirmation_format():
    """Test that CLI confirmation shows all required information."""
    service = TaskService()

    inputs = ["Test Task", "Test Description"]

    original_input = __builtins__.input
    __builtins__.input = mock_input_generator(inputs)

    try:
        stdout, stderr = capture_output(add_task_cli, service)
    finally:
        __builtins__.input = original_input

    # Verify confirmation includes all required fields
    assert "✅ Task added successfully (ID: 1)" in stdout
    assert "Title: Test Task" in stdout
    assert "Description: Test Description" in stdout
    assert "[ ] Active" in stdout

    print("[PASS] Add task CLI confirmation format")


def run_all_tests():
    """Run all CLI integration tests."""
    print("Running CLI Integration Tests...")
    print("=" * 50)

    test_add_task_cli_success()
    test_add_task_cli_empty_title()
    test_add_task_cli_optional_description()
    test_view_tasks_cli_empty()
    test_view_tasks_cli_with_tasks()
    test_add_task_cli_long_title_validation()
    test_add_task_cli_keyboard_interrupt()
    test_add_task_cli_confirmation_format()

    print("=" * 50)
    print("[SUCCESS] All CLI integration tests passed!")


if __name__ == "__main__":
    run_all_tests()