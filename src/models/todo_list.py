"""
TodoList entity representing a collection of Task objects managed in memory.
"""

from typing import List, Optional
from .task import Task


class TodoList:
    """
    Collection of Task objects managed in memory.

    Attributes:
        tasks: List of Task objects
        _next_id: Internal counter for generating unique task IDs
    """

    def __init__(self):
        """Initialize an empty todo list with ID counter."""
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the todo list.

        Args:
            description: Text content of the new task

        Returns:
            The newly created Task object
        """
        task = Task(id=self._next_id, description=description, completed=False)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in the todo list.

        Returns:
            List of all Task objects in the list
        """
        return self.tasks.copy()  # Return a copy to prevent external modification

    def find_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: The ID of the task to find

        Returns:
            The Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update the description of an existing task.

        Args:
            task_id: The ID of the task to update
            new_description: The new description for the task

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if task:
            task.description = new_description
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            True if the task was found and marked complete, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if task:
            task.completed = True
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            True if the task was found and marked incomplete, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if task:
            task.completed = False
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the list.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        task = self.find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False