"""
Task model representing a single todo item.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo task with id, description, and completion status.

    Attributes:
        id: Unique identifier for the task
        description: Text content of the task
        completed: Boolean indicating if the task is completed
    """
    id: int
    description: str
    completed: bool = False

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "X" if self.completed else "O"
        return f"[{status}] {self.id}: {self.description}"