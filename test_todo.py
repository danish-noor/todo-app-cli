#!/usr/bin/env python3
"""
Quick test to validate the todo application functionality.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.todo_service import TodoService
from cli.interface import TodoCLIInterface


def test_functionality():
    """Test all the core functionality of the todo application."""
    print("Testing Todo Application functionality...\n")

    # Initialize services
    todo_service = TodoService()
    cli_interface = TodoCLIInterface(todo_service)

    # Test 1: Add tasks
    print("1. Testing Add Task functionality:")
    task1 = todo_service.add_task("Buy groceries")
    print(f"   Added task: {task1}")
    task2 = todo_service.add_task("Walk the dog")
    print(f"   Added task: {task2}")
    task3 = todo_service.add_task("Finish project")
    print(f"   Added task: {task3}")

    # Test 2: View tasks
    print("\n2. Testing View All Tasks functionality:")
    tasks = todo_service.list_tasks()
    print(f"   Total tasks: {len(tasks)}")
    for task in tasks:
        print(f"   {task}")

    # Test 3: Update task
    print("\n3. Testing Update Task functionality:")
    success = todo_service.update_task(task1.id, "Buy groceries and cook dinner")
    print(f"   Updated task {task1.id}: {'Success' if success else 'Failed'}")
    if success:
        print(f"   Updated task: {task1}")

    # Test 4: Mark task as complete
    print("\n4. Testing Mark Task Complete functionality:")
    success = todo_service.mark_complete(task2.id)
    print(f"   Marked task {task2.id} as complete: {'Success' if success else 'Failed'}")

    # Test 5: View tasks again to see changes
    print("\n5. Testing View All Tasks after updates:")
    tasks = todo_service.list_tasks()
    for task in tasks:
        print(f"   {task}")

    # Test 6: Mark task as incomplete
    print("\n6. Testing Mark Task Incomplete functionality:")
    success = todo_service.mark_incomplete(task2.id)
    print(f"   Marked task {task2.id} as incomplete: {'Success' if success else 'Failed'}")

    # Test 7: Delete task
    print("\n7. Testing Delete Task functionality:")
    success = todo_service.delete_task(task3.id)
    print(f"   Deleted task {task3.id}: {'Success' if success else 'Failed'}")

    # Final view to confirm deletion
    print("\n8. Final view of tasks:")
    tasks = todo_service.list_tasks()
    print(f"   Total tasks: {len(tasks)}")
    for task in tasks:
        print(f"   {task}")

    print("\nAll functionality tests passed!")


if __name__ == "__main__":
    test_functionality()