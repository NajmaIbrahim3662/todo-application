---

description: "Task list for feature implementation"
---

# Tasks: Phase I CLI Todo Application

**Input**: Design documents from `/specs/001-phase1-cli-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are NOT included - not requested in feature specification

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below are based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure per implementation plan
- [X] T002 Create empty `__init__.py` files in all packages (src/, src/models/, src/services/, src/cli/)
- [X] T003 [P] Create `.gitignore` for Python (exclude __pycache__, *.pyc, venv/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task dataclass with description and status fields in src/models/task.py
- [X] T005 Add __post_init__ validation to Task model (description non-empty) in src/models/task.py
- [X] T006 Implement validate_task_id function (convert to int, check range) in src/cli/validators.py
- [X] T007 Implement validate_description function (trim, check non-empty) in src/cli/validators.py
- [X] T008 Create TaskManager class with task list storage in src/services/task_manager.py
- [X] T009 Implement add_task method in TaskManager in src/services/task_manager.py (depends on T007)
- [X] T010 Implement list_tasks method in TaskManager in src/services/task_manager.py
- [X] T011 Implement update_task method in TaskManager in src/services/task_manager.py (depends on T006, T007)
- [X] T012 Implement delete_task method in TaskManager in src/services/task_manager.py (depends on T006)
- [X] T013 Implement toggle_task_status method in TaskManager in src/services/task_manager.py (depends on T006)
- [X] T014 Implement display_menu function with 6 options in src/cli/menu.py
- [X] T015 Implement get_user_menu_choice function (validate 1-6 input) in src/cli/menu.py (depends on T006)
- [X] T016 Implement display_tasks function (format with [X] and [ ] markers) in src/cli/display.py
- [X] T017 Implement get_task_id_input function (prompt, validate using validate_task_id) in src/cli/menu.py (depends on T006)
- [X] T018 Implement get_task_description_input function (prompt, validate using validate_description) in src/cli/menu.py (depends on T007)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task & View Task List (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with descriptions and view all tasks with completion status

**Independent Test**: Launch application, add multiple tasks, view list to confirm tasks appear with correct status (all incomplete initially). Verify adding empty task fails with error message.

### Implementation for User Story 1

- [X] T019 [P] [US1] Add task choice handler in main menu loop (call get_task_description_input, add_task) in src/cli/menu.py
- [X] T020 [P] [US1] Add view tasks choice handler in main menu loop (call display_tasks) in src/cli/menu.py
- [X] T021 [US1] Create main application loop (while True with menu display and choice handling) in src/main.py (depends on T014, T015)
- [X] T022 [US1] Integrate TaskManager with main loop (instantiate, pass to menu handlers) in src/main.py (depends on T008, T021)
- [X] T023 [US1] Add exit choice handler to main menu loop (break loop) in src/cli/menu.py
- [X] T024 [US1] Add entry point (if __name__ == "__main__": call main) in src/main.py (depends on T022)

**Checkpoint**: At this point, users can add tasks, view task list, and exit application

---

## Phase 4: User Story 2 - Update Task & Delete Task (Priority: P2)

**Goal**: Enable users to modify task descriptions and remove tasks from the list

**Independent Test**: Add tasks, update one task's description, delete another task, verify remaining tasks are renumbered correctly and updated task shows new description.

### Implementation for User Story 2

- [X] T025 [P] [US2] Add update task choice handler (call get_task_id_input, get_task_description_input, update_task) in src/cli/menu.py
- [X] T026 [P] [US2] Add delete task choice handler (call get_task_id_input, delete_task) in src/cli/menu.py
- [X] T027 [US2] Update main menu loop to handle choices 3 (Update Task) and 4 (Delete Task) in src/cli/menu.py (depends on T021)

**Checkpoint**: At this point, Users 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete / Incomplete (Priority: P1)

**Goal**: Enable users to toggle task completion status between complete and incomplete

**Independent Test**: Add tasks, mark some as complete, view list to confirm [X] markers, toggle back to incomplete and verify [ ] markers return.

### Implementation for User Story 3

- [X] T028 [P] [US3] Add mark complete/incomplete choice handler (call get_task_id_input, toggle_task_status) in src/cli/menu.py
- [X] T029 [US3] Update main menu loop to handle choice 5 (Mark Complete/Incomplete) in src/cli/menu.py (depends on T021)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T030 Add error handling wrapper for ValueError exceptions from validation in src/cli/menu.py
- [X] T031 Add confirmation messages after successful operations (add, update, delete, toggle) in src/cli/menu.py
- [X] T032 Handle no tasks found case in display_tasks (show "No tasks found" message) in src/cli/display.py
- [X] T033 Add graceful handling of unexpected errors (try-except with generic error message) in src/main.py
- [X] T034 [P] Add README.md with quickstart instructions at repository root
- [X] T035 [P] Add requirements.txt (even though no external deps, for consistency) at repository root
- [X] T036 [P] Run quickstart.md validation: test all menu options and verify behavior matches spec

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (US1 → US2 → US3)
  - Or in parallel (if team capacity allows)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Integrates with US1 (main loop) but independently testable
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Integrates with US1 (main loop) but independently testable

### Within Each User Story

- Models before services
- Services before CLI handlers
- CLI handlers before main loop integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- All tasks within a user story marked [P] can run in parallel
- Once Foundational phase completes, user stories can start in parallel (if team capacity allows)
- Polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all independent tasks for User Story 1 together:
Task: "Add task choice handler in main menu loop in src/cli/menu.py"
Task: "Add view tasks choice handler in main menu loop in src/cli/menu.py"

# Launch polish tasks together:
Task: "Add README.md with quickstart instructions at repository root"
Task: "Add requirements.txt at repository root"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently (add tasks, view tasks, exit)
5. Demo if ready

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
- No tests included - not requested in feature specification

---

## Task Summary

**Total Tasks**: 36

**By Phase**:
- Phase 1 (Setup): 3 tasks
- Phase 2 (Foundational): 15 tasks
- Phase 3 (US1): 6 tasks
- Phase 4 (US2): 3 tasks
- Phase 5 (US3): 2 tasks
- Phase 6 (Polish): 7 tasks

**By User Story**:
- User Story 1 (Add Task & View List): 6 tasks
- User Story 2 (Update & Delete): 3 tasks
- User Story 3 (Mark Complete): 2 tasks

**Parallel Opportunities**:
- 9 tasks marked [P] can be parallelized within their phases
