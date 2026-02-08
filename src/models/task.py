"""
Task Entity Model

Defines the Task data structure with validation rules.
Follows the specification from specs/todo/data-model.md
"""


class Task:
    """
    Task entity representing a single todo item.

    Attributes:
        id (int): Unique incremental identifier
        title (str): Task description (required, non-empty, max 500 chars)
        description (str): Additional details (optional, max 2000 chars)
        completed (bool): Completion status (default: False)
    """

    def __init__(self, task_id: int, title: str, description: str = None, completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id: Unique identifier (auto-incremented by service)
            title: Task title (must be non-empty)
            description: Optional task details
            completed: Completion status (default: False)

        Raises:
            ValueError: If title is empty or invalid
        """
        self.id = self._validate_id(task_id)
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.completed = self._validate_completed(completed)

    @staticmethod
    def _validate_id(task_id: int) -> int:
        """Validate task ID."""
        if not isinstance(task_id, int):
            raise TypeError("Task ID must be an integer")
        if task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        return task_id

    @staticmethod
    def _validate_title(title: str) -> str:
        """Validate task title."""
        if not isinstance(title, str):
            raise TypeError("Title must be a string")
        stripped_title = title.strip()
        if not stripped_title:
            raise ValueError("Title cannot be empty")
        if len(stripped_title) > 500:
            raise ValueError("Title cannot exceed 500 characters")
        return stripped_title

    @staticmethod
    def _validate_description(description: str) -> str:
        """Validate task description."""
        if description is None:
            return ""
        if not isinstance(description, str):
            raise TypeError("Description must be a string")
        stripped_desc = description.strip()
        if len(stripped_desc) > 2000:
            raise ValueError("Description cannot exceed 2000 characters")
        return stripped_desc

    @staticmethod
    def _validate_completed(completed: bool) -> bool:
        """Validate completion status."""
        if not isinstance(completed, bool):
            raise TypeError("Completed status must be a boolean")
        return completed

    def to_dict(self) -> dict:
        """
        Convert Task to dictionary representation.

        Returns:
            dict: Dictionary with all task fields
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        Create Task from dictionary.

        Args:
            data: Dictionary with task fields

        Returns:
            Task: New Task instance
        """
        return cls(
            task_id=data['id'],
            title=data['title'],
            description=data.get('description'),
            completed=data.get('completed', False)
        )

    def update(self, title: str = None, description: str = None) -> 'Task':
        """
        Update task fields.

        Args:
            title: New title (optional)
            description: New description (optional)

        Returns:
            Task: Self (for method chaining)
        """
        if title is not None:
            self.title = self._validate_title(title)
        if description is not None:
            self.description = self._validate_description(description)
        return self

    def toggle_completed(self) -> 'Task':
        """
        Toggle completion status.

        Returns:
            Task: Self (for method chaining)
        """
        self.completed = not self.completed
        return self

    def __str__(self) -> str:
        """String representation for debugging."""
        status = "[✓]" if self.completed else "[ ]"
        desc = f" | {self.description}" if self.description else ""
        return f"ID: {self.id} | {status} {self.title}{desc}"

    def __repr__(self) -> str:
        """Detailed representation for debugging."""
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def __eq__(self, other) -> bool:
        """Equality comparison based on ID."""
        if not isinstance(other, Task):
            return False
        return self.id == other.id

    def __hash__(self) -> int:
        """Hash based on ID for use in sets/dicts."""
        return hash(self.id)