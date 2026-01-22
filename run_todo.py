"""
Simple runner for the todo application.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.todo_service import TodoService
from cli.interface import TodoCLIInterface


def main():
    """
    Main application entry point.

    Initializes the services and runs the CLI loop.
    """
    print("Welcome to the Todo Application!")
    print("This is an in-memory console-based todo app.")

    # Initialize services
    todo_service = TodoService()
    cli_interface = TodoCLIInterface(todo_service)

    # Run the main application loop
    running = True
    while running:
        cli_interface.display_menu()
        choice = cli_interface.get_user_choice()
        running = cli_interface.handle_choice(choice)


if __name__ == "__main__":
    main()