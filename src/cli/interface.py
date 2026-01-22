"""
Console interface and menu system for the todo application.
"""

from typing import Optional
import sys
import os

# Add the src directory to the path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from services.todo_service import TodoService


class TodoCLIInterface:
    """
    Console interface for interacting with the todo application.

    Provides methods for all user-facing operations like adding, viewing, updating,
    completing, and deleting tasks.
    """

    def __init__(self, todo_service: TodoService):
        """
        Initialize the CLI interface with a todo service.

        Args:
            todo_service: The service to handle business logic
        """
        self.todo_service = todo_service

    def display_menu(self) -> None:
        """Display the main menu options to the user."""
        print("\n" + "="*50)
        print("           TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Mark Task Complete")
        print("5. Mark Task Incomplete")
        print("6. Delete Task")
        print("7. Exit")
        print("-"*50)

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-7): ").strip()
            return choice
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            return "7"  # Return exit choice
        except EOFError:
            print("\n\nGoodbye!")
            return "7"  # Return exit choice

    def add_task(self) -> None:
        """Handle adding a new task."""
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("Error: Task description cannot be empty.")
                return

            task = self.todo_service.add_task(description)
            print(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_tasks(self) -> None:
        """Handle displaying all tasks."""
        tasks = self.todo_service.list_tasks()

        if not tasks:
            print("\nNo tasks found.")
        else:
            print(f"\nTotal tasks: {len(tasks)}")
            print("-" * 60)
            for task in tasks:
                print(task)

    def update_task(self) -> None:
        """Handle updating a task."""
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.todo_service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            new_description = input(f"Enter new description for task {task_id}: ").strip()
            if not new_description:
                print("Error: Task description cannot be empty.")
                return

            if self.todo_service.update_task(task_id, new_description):
                print(f"Task {task_id} updated successfully!")
            else:
                print(f"Error: Could not update task {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_complete(self) -> None:
        """Handle marking a task as complete."""
        try:
            task_id_str = input("Enter task ID to mark complete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            if self.todo_service.mark_complete(task_id):
                print(f"Task {task_id} marked as complete!")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_incomplete(self) -> None:
        """Handle marking a task as incomplete."""
        try:
            task_id_str = input("Enter task ID to mark incomplete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            if self.todo_service.mark_incomplete(task_id):
                print(f"Task {task_id} marked as incomplete!")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self) -> None:
        """Handle deleting a task."""
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            if self.todo_service.delete_task(task_id):
                print(f"Task {task_id} deleted successfully!")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def handle_choice(self, choice: str) -> bool:
        """
        Handle the user's menu choice.

        Args:
            choice: The user's menu choice

        Returns:
            True if the application should continue, False to exit
        """
        if choice == "1":
            self.add_task()
        elif choice == "2":
            self.view_tasks()
        elif choice == "3":
            self.update_task()
        elif choice == "4":
            self.mark_complete()
        elif choice == "5":
            self.mark_incomplete()
        elif choice == "6":
            self.delete_task()
        elif choice == "7":
            print("Thank you for using the Todo Application!")
            return False
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")

        return True