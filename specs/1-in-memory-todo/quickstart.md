# Quickstart Guide: Phase I – In-Memory Python Console Todo App

## Prerequisites

- Python 3.13 or higher
- UV package manager (for environment management as specified in requirements)

## Setup Instructions

1. Clone or navigate to the project directory
2. Create a virtual environment using UV:
   ```bash
   uv venv
   ```
3. Activate the virtual environment:
   ```bash
   # On Windows
   .venv\Scripts\activate

   # On macOS/Linux
   source .venv/bin/activate
   ```
4. Navigate to the project root directory where `main.py` is located

## Running the Application

1. From the project root directory, run:
   ```bash
   python main.py
   ```

2. The application will start and display a menu with available options:
   - Add a new task
   - View all tasks
   - Update a task
   - Mark a task as complete
   - Delete a task
   - Exit the application

## Basic Usage

1. **Adding a task**: Select the "Add task" option and enter your task description when prompted.

2. **Viewing tasks**: Select the "View tasks" option to see all tasks with their completion status.

3. **Updating a task**: Select the "Update task" option, provide the task ID, and enter the new description.

4. **Marking complete**: Select the "Mark task complete" option and provide the task ID.

5. **Deleting a task**: Select the "Delete task" option and provide the task ID.

6. **Exiting**: Select the "Exit" option to quit the application (note: data will not persist as this is an in-memory application).

## Troubleshooting

- If you get a Python version error, ensure you have Python 3.13+ installed
- If the application doesn't start, verify you're running from the correct directory containing main.py
- All data is stored in-memory only and will be lost when the application exits