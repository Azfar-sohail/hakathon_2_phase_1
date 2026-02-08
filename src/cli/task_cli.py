"""
Task CLI Interface

Provides command-line interface for todo operations.
Follows the CLI contract specification from specs/todo/contracts/cli-interface.md
"""

import sys
import os

# Add src directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.task_service import TaskService


def display_menu():
    """Display the main menu with numbered options."""
    print("\n=== Todo Application ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Toggle completion")
    print("6. Exit")
    print("=======================")


def add_task_cli(service: TaskService) -> None:
    """
    CLI interface for adding a new task.

    Args:
        service: TaskService instance for business logic
    """
    print("\n--- Add New Task ---")

    # Get title with validation
    while True:
        try:
            title = input("Enter task title: ").strip()
            # Try to validate without creating to catch errors early
            if not title:
                print("❌ Error: Title cannot be empty")
                continue
            if len(title) > 500:
                print("❌ Error: Title cannot exceed 500 characters")
                continue
            break
        except KeyboardInterrupt:
            print("\n❌ Operation cancelled")
            return
        except Exception as e:
            print(f"❌ Error: {e}")
            return

    # Get description (optional)
    try:
        description = input("Enter task description (optional): ").strip()
        if not description:
            description = None  # Let service handle None → ""
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Create the task
    try:
        task = service.add_task(title=title, description=description)

        # Display confirmation
        print(f"✅ Task added successfully (ID: {task.id})")
        print(f"   Title: {task.title}")
        if task.description:
            print(f"   Description: {task.description}")
        print(f"   Status: {'[✓] Completed' if task.completed else '[ ] Active'}")

    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error: Unexpected error occurred: {e}")


def view_tasks_cli(service: TaskService) -> None:
    """
    CLI interface for viewing all tasks.

    Args:
        service: TaskService instance for business logic
    """
    print("\n--- Your Tasks ---")

    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks available. Add your first task!")
        return

    for task in tasks:
        # Format status indicator
        status = "[✓]" if task.completed else "[ ]"

        # Build display string
        display_str = f"ID: {task.id} | {status} {task.title}"

        # Add description if present
        if task.description:
            display_str += f" | {task.description}"

        print(display_str)

    # Show summary
    total = len(tasks)
    completed = sum(1 for t in tasks if t.completed)
    active = total - completed

    print(f"\nSummary: {total} total, {completed} completed, {active} active")


def update_task_cli(service: TaskService) -> None:
    """
    CLI interface for updating a task.

    Args:
        service: TaskService instance for business logic
    """
    print("\n--- Update Task ---")

    # Get task ID
    try:
        id_input = input("Enter task ID to update: ").strip()
        if not id_input:
            print("❌ Error: Task ID is required")
            return

        task_id = int(id_input)
    except ValueError:
        print("❌ Error: Please enter a valid number")
        return
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Check if task exists
    task = service.get_task_by_id(task_id)
    if task is None:
        print(f"❌ Error: Task with ID {task_id} not found")
        return

    print(f"Current task: {task}")

    # Get new title (optional)
    try:
        new_title = input("Enter new title (press Enter to keep current): ").strip()
        if not new_title:
            new_title = None
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Get new description (optional)
    try:
        new_description = input("Enter new description (press Enter to keep current): ").strip()
        if not new_description:
            new_description = None
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Update the task
    try:
        updated_task = service.update_task(task_id, title=new_title, description=new_description)
        print(f"✅ Task updated successfully (ID: {updated_task.id})")
        print(f"   New title: {updated_task.title}")
        print(f"   New description: {updated_task.description}")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error: Unexpected error occurred: {e}")


def delete_task_cli(service: TaskService) -> None:
    """
    CLI interface for deleting a task.

    Args:
        service: TaskService instance for business logic
    """
    print("\n--- Delete Task ---")

    # Get task ID
    try:
        id_input = input("Enter task ID to delete: ").strip()
        if not id_input:
            print("❌ Error: Task ID is required")
            return

        task_id = int(id_input)
    except ValueError:
        print("❌ Error: Please enter a valid number")
        return
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Check if task exists
    task = service.get_task_by_id(task_id)
    if task is None:
        print(f"❌ Error: Task with ID {task_id} not found")
        return

    print(f"Current task: {task}")

    # Confirm deletion
    try:
        confirm = input(f"Are you sure you want to delete task ID {task_id}? (y/n): ").strip().lower()
        if confirm != 'y':
            print("❌ Delete cancelled")
            return
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Delete the task
    try:
        deleted_task = service.delete_task(task_id)
        print(f"✅ Task deleted successfully (ID: {deleted_task.id})")
        print(f"   Title: {deleted_task.title}")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error: Unexpected error occurred: {e}")


def toggle_task_cli(service: TaskService) -> None:
    """
    CLI interface for toggling task completion status.

    Args:
        service: TaskService instance for business logic
    """
    print("\n--- Toggle Task Completion ---")

    # Get task ID
    try:
        id_input = input("Enter task ID to toggle: ").strip()
        if not id_input:
            print("❌ Error: Task ID is required")
            return

        task_id = int(id_input)
    except ValueError:
        print("❌ Error: Please enter a valid number")
        return
    except KeyboardInterrupt:
        print("\n❌ Operation cancelled")
        return

    # Check if task exists
    task = service.get_task_by_id(task_id)
    if task is None:
        print(f"❌ Error: Task with ID {task_id} not found")
        return

    # Toggle the task
    try:
        updated_task = service.toggle_task(task_id)

        # Determine new status message
        if updated_task.completed:
            status_msg = "Now [✓] Complete"
        else:
            status_msg = "Now [ ] Active"

        print(f"✅ Task status updated (ID: {updated_task.id}) - {status_msg}")
        print(f"   Title: {updated_task.title}")
    except ValueError as e:
        print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Error: Unexpected error occurred: {e}")


def exit_cli() -> None:
    """CLI interface for exiting the application."""
    print("\nGoodbye! 👋")
    sys.exit(0)


def main_loop() -> None:
    """
    Main CLI event loop.

    Displays menu and routes user choices to appropriate handlers.
    Runs until user chooses to exit.
    """
    service = TaskService()

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-6): ").strip()
        except KeyboardInterrupt:
            print("\nGoodbye! :)")
            break
        except EOFError:
            print("\nGoodbye! :)")
            break

        # Route to appropriate handler
        if choice == "1":
            add_task_cli(service)
        elif choice == "2":
            view_tasks_cli(service)
        elif choice == "3":
            update_task_cli(service)
        elif choice == "4":
            delete_task_cli(service)
        elif choice == "5":
            toggle_task_cli(service)
        elif choice == "6":
            exit_cli()
        else:
            print(f"❌ Error: Please enter a number between 1 and 6")

        # Add a small pause for readability (optional)
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main_loop()