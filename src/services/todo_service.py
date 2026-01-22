"""
Business logic for todo operations.
"""

from typing import List, Optional
import sys
import os

# Add the src directory to the path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from models.todo_list import TodoList
from models.task import Task


class TodoService:
    """
    Business logic layer for todo operations.

    Handles all operations related to tasks including adding, viewing, updating,
    completing, and deleting tasks.
    """

    def __init__(self):
        """Initialize the service with an empty todo list."""
        self.todo_list = TodoList()

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the todo list.

        Args:
            description: The description of the new task

        Returns:
            The created Task object
        """
        if not description.strip():
            raise ValueError("Task description cannot be empty")

        return self.todo_list.add_task(description.strip())

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the todo list.

        Returns:
            List of all Task objects
        """
        return self.todo_list.list_tasks()

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            True if the task was updated, False if task was not found
        """
        if not new_description.strip():
            raise ValueError("Task description cannot be empty")

        return self.todo_list.update_task(task_id, new_description.strip())

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True if the task was marked complete, False if task was not found
        """
        return self.todo_list.mark_complete(task_id)

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            True if the task was marked incomplete, False if task was not found
        """
        return self.todo_list.mark_incomplete(task_id)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the list.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if task was not found
        """
        return self.todo_list.delete_task(task_id)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self.todo_list.find_task_by_id(task_id)