---
description: "Task list for Phase I In-Memory Python Console Todo App implementation"
---

# Tasks: Phase I – In-Memory Python Console Todo App

**Input**: Design documents from `/specs/1-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 Initialize Python project with pyproject.toml
- [X] T003 [P] Create src/models/, src/services/, src/cli/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task model in src/models/task.py
- [X] T005 Create TodoList entity in src/models/todo_list.py
- [X] T006 Create TodoService in src/services/todo_service.py
- [X] T007 Create main.py entry point
- [X] T008 Set up basic CLI interface in src/cli/interface.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list and view all their tasks

**Independent Test**: Can be fully tested by adding tasks via console commands and viewing the list of tasks, delivering the basic value proposition of a todo app.

### Implementation for User Story 1

- [X] T009 [P] [US1] Implement Task model with id, description, completed fields in src/models/task.py
- [X] T010 [US1] Implement TodoList model with add_task and list_tasks methods in src/models/todo_list.py
- [X] T011 [US1] Implement add_task and list_tasks methods in src/services/todo_service.py
- [X] T012 [US1] Create add_task functionality in src/cli/interface.py
- [X] T013 [US1] Create view_tasks functionality in src/cli/interface.py
- [X] T014 [US1] Integrate add_task and view_tasks in main.py CLI loop

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Complete Tasks (Priority: P2)

**Goal**: Enable users to update existing tasks and mark them as complete

**Independent Test**: Can be tested by adding tasks, updating their content or marking them as complete, and verifying the changes persist in the application.

### Implementation for User Story 2

- [X] T015 [US2] Implement update_task method in src/services/todo_service.py
- [X] T016 [US2] Implement mark_complete method in src/services/todo_service.py
- [X] T017 [US2] Create update_task functionality in src/cli/interface.py
- [X] T018 [US2] Create mark_complete functionality in src/cli/interface.py
- [X] T019 [US2] Integrate update_task and mark_complete in main.py CLI loop

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Enable users to delete tasks from their list

**Independent Test**: Can be tested by adding tasks, deleting specific tasks, and verifying they no longer appear in the list.

### Implementation for User Story 3

- [X] T020 [US3] Implement delete_task method in src/services/todo_service.py
- [X] T021 [US3] Create delete_task functionality in src/cli/interface.py
- [X] T022 [US3] Integrate delete_task in main.py CLI loop

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T023 [P] Add input validation and error handling across all components
- [X] T024 [P] Add documentation strings to all functions and classes
- [X] T025 Handle edge cases like invalid task IDs in all methods
- [X] T026 Improve user interface messaging and formatting
- [X] T027 Run quickstart validation to ensure everything works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before CLI interface
- CLI interface before main integration
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all foundational tasks together:
Task: "Create Task model in src/models/task.py"
Task: "Create TodoList entity in src/models/todo_list.py"
Task: "Create TodoService in src/services/todo_service.py"

# Launch all User Story 1 implementation tasks:
Task: "Implement TodoList model with add_task and list_tasks methods in src/models/todo_list.py"
Task: "Implement add_task and list_tasks methods in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence