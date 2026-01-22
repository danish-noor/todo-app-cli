# Todo Application API Contract

## Overview
This contract defines the functional interfaces for the in-memory todo application. While this is a console application, the underlying service methods represent the functional contracts that the CLI interface will utilize.

## Service Methods

### TodoService

#### `add_task(description: str) -> int`
**Description**: Adds a new task to the todo list
**Parameters**:
- `description` (str): The description of the task to add
**Returns**:
- `int`: The ID of the newly created task
**Preconditions**:
- Description must not be empty or None
**Postconditions**:
- A new Task object is created with the provided description
- The task is added to the in-memory task list
- The task's completed status is initially False
- A unique ID is assigned to the task

#### `list_tasks() -> List[dict]`
**Description**: Retrieves all tasks in the todo list
**Returns**:
- `List[dict]`: A list of dictionaries representing all tasks with their properties (id, description, completed)
**Preconditions**: None
**Postconditions**: Returns a snapshot of all current tasks

#### `update_task(task_id: int, new_description: str) -> bool`
**Description**: Updates the description of an existing task
**Parameters**:
- `task_id` (int): The ID of the task to update
- `new_description` (str): The new description for the task
**Returns**:
- `bool`: True if the task was successfully updated, False if the task ID doesn't exist
**Preconditions**:
- The task with the given ID must exist
- The new description must not be empty or None
**Postconditions**:
- The task's description is updated to the new value

#### `mark_complete(task_id: int, completed: bool = True) -> bool`
**Description**: Marks a task as complete or incomplete
**Parameters**:
- `task_id` (int): The ID of the task to update
- `completed` (bool, optional): Whether the task is completed, defaults to True
**Returns**:
- `bool`: True if the task status was successfully updated, False if the task ID doesn't exist
**Preconditions**:
- The task with the given ID must exist
**Postconditions**:
- The task's completed status is updated to the specified value

#### `delete_task(task_id: int) -> bool`
**Description**: Removes a task from the todo list
**Parameters**:
- `task_id` (int): The ID of the task to delete
**Returns**:
- `bool`: True if the task was successfully deleted, False if the task ID doesn't exist
**Preconditions**:
- The task with the given ID must exist
**Postconditions**:
- The task is removed from the in-memory task list