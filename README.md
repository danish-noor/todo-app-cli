# Multi-Phase Todo Application

This is a production-grade Todo system that evolves incrementally from a simple in-memory Python console application into an AI-powered, cloud-native platform, while maintaining clean architecture, scalability, and learning clarity at each phase.

## Phase I – In-Memory Console App

The first phase is a console-based todo application built with Python that stores all data in memory. It supports all 5 basic features:

- Add tasks
- View all tasks
- Update task descriptions
- Mark tasks as complete/incomplete
- Delete tasks

### Features

- Clean separation of concerns (models, services, CLI interface)
- In-memory storage (no persistence)
- Console-based interaction
- Input validation and error handling
- Task management with unique IDs
- Completion status tracking

### Project Structure

```
src/
├── models/
│   ├── task.py          # Task model definition
│   └── todo_list.py     # TodoList entity
├── services/
│   └── todo_service.py  # Business logic for todo operations
├── cli/
│   └── interface.py     # Console interface and menu system
└── main.py              # Application entry point and CLI loop
```

### How to Run

1. Clone the repository
2. Navigate to the project directory
3. Run: `python run_todo.py`

### Testing

A test script is provided to validate all functionality:
- Run: `python test_todo.py`

## Architecture

The application follows clean architecture principles:

- **Models**: Define data structures and basic operations
- **Services**: Handle business logic and operations
- **CLI Interface**: Manage user interaction
- **Main**: Coordinate the application flow

## Development Approach

This project uses Spec-Driven Development (SDD) methodology with:
- Feature specifications in `specs/`
- Implementation plans in `specs/`
- Task breakdowns in `specs/`
- Prompt History Records in `history/prompts/`
- Architecture Decision Records in `history/adr/`