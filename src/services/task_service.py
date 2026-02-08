"""
Task Service

Handles all business logic for task management.
Follows the specification from specs/todo/spec.md and data-model.md
"""

from typing import List, Optional, Dict, Any
from src.models.task import Task


class TaskService:
    """
    Service class for managing todo tasks in memory.

    Provides CRUD operations with validation and error handling.
    Follows the specification requirements for all operations.
    """

    def __init__(self):
        """Initialize the TaskService with empty storage."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = None, completed: bool = False) -> Task:
        """
        Create a new task.

        Args:
            title: Task title (required, non-empty, max 500 chars)
            description: Optional task details (max 2000 chars)
            completed: Completion status (default: False)

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If title is invalid
        """
        # Create task with auto-incrementing ID
        task = Task(
            task_id=self._next_id,
            title=title,
            description=description,
            completed=completed
        )

        # Add to storage and increment ID
        self._tasks.append(task)
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in creation order.

        Returns:
            List[Task]: All tasks in the system
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find task by ID.

        Args:
            task_id: Task identifier

        Returns:
            Task: The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Update existing task.

        Args:
            task_id: Task identifier
            title: New title (optional)
            description: New description (optional)

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task_id not found or title invalid
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")

        # Update only provided fields
        task.update(title=title, description=description)
        return task

    def delete_task(self, task_id: int) -> Task:
        """
        Delete a task by ID.

        Args:
            task_id: Task identifier

        Returns:
            Task: The deleted task

        Raises:
            ValueError: If task_id not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")

        self._tasks.remove(task)
        return task

    def toggle_task(self, task_id: int) -> Task:
        """
        Toggle task completion status.

        Args:
            task_id: Task identifier

        Returns:
            Task: The toggled task

        Raises:
            ValueError: If task_id not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} not found")

        task.toggle_completed()
        return task

    def get_task_count(self) -> int:
        """
        Get the number of tasks in the system.

        Returns:
            int: Total number of tasks
        """
        return len(self._tasks)

    def get_completed_count(self) -> int:
        """
        Get the number of completed tasks.

        Returns:
            int: Number of completed tasks
        """
        return sum(1 for task in self._tasks if task.completed)

    def get_active_count(self) -> int:
        """
        Get the number of active (incomplete) tasks.

        Returns:
            int: Number of active tasks
        """
        return sum(1 for task in self._tasks if not task.completed)

    def clear_all_tasks(self) -> None:
        """
        Clear all tasks (useful for testing).
        """
        self._tasks.clear()
        self._next_id = 1

    def get_next_id(self) -> int:
        """
        Get the next ID that will be assigned.

        Returns:
            int: Next ID to be assigned
        """
        return self._next_id

    def __str__(self) -> str:
        """String representation."""
        return f"TaskService(tasks={len(self._tasks)}, next_id={self._next_id})"

    def __repr__(self) -> str:
        """Detailed representation."""
        return f"TaskService(tasks={self._tasks}, next_id={self._next_id})"