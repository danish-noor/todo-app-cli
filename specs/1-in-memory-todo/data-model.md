# Data Model for Phase I – In-Memory Python Console Todo App

## Task Entity

**Entity Name**: Task
**Description**: Represents a single todo item in the application

**Fields**:
- `id`: Integer (Unique identifier for the task, auto-generated)
- `description`: String (Text content of the task, required)
- `completed`: Boolean (Status indicating if the task is completed, default: False)

**Validation Rules**:
- Description cannot be empty or None
- ID must be unique within the todo list
- Completed status must be a boolean value

**State Transitions**:
- `incomplete` → `completed` (when user marks task as complete)
- `completed` → `incomplete` (when user marks task as incomplete)

## TodoList Entity

**Entity Name**: TodoList
**Description**: Collection of Task objects managed in memory

**Fields**:
- `tasks`: List of Task objects (the collection of all tasks)
- `next_id`: Integer (auto-incrementing counter for generating unique IDs)

**Operations**:
- Add a new task to the list
- Retrieve all tasks
- Retrieve a specific task by ID
- Update a task's description
- Update a task's completion status
- Remove a task from the list
- Check if a task exists by ID

**Validation Rules**:
- Task IDs must be unique within the list
- Cannot add a task with empty description
- Cannot update or delete a non-existent task