# Tasks: Task Management

**Input**: Design documents from `specs/001-task-management/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Test tasks are included as requested by the constitutional requirement for "Utility Tests" and standard quality practices.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Monolith**: `backend/src/`, `frontend/src/`
- All backend tasks MUST use the `backend/` prefix.
- All frontend tasks MUST use the `frontend/` prefix.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure using `uv` and `pnpm`.

- [x] T001 Create project structure (`backend/`, `frontend/`) per implementation plan
- [x] T002 Initialize backend with `uv init` and dependencies (FastAPI, SQLModel) in `backend/`
- [x] T003 Initialize frontend with Vite and `pnpm install` dependencies (React, MUI) in `frontend/`
- [x] T004 [P] Configure linting and formatting tools (ruff for backend, eslint/prettier for frontend)
- [x] T005 Review and update Ubiquitous Language for Task Management in `specs/001-task-management/spec.md`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure for DDD/Hexagonal architecture and SQLite connectivity.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [x] T006 [P] Implement utility tests for date formatting and ID generation in `backend/tests/unit/test_utils.py`
- [x] T007 Configure SQLite with WAL mode and SQLModel engine in `backend/src/infrastructure/database.py`
- [x] T008 Setup FastAPI application and base routing structure in `backend/src/api/main.py`
- [x] T009 [P] Create Hexagonal folder structure for Domain, Application, and Infrastructure in `backend/src/`
- [x] T010 Configure environment variables management in `backend/src/infrastructure/config.py`

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Create Task (Priority: P1) 🎯 MVP

**Goal**: Implement task creation with automatic creation date.

**Independent Test**: Use Swagger UI (`/docs`) to POST a task and verify it is stored in SQLite with a `creation_date`.

### Tests for User Story 1

- [x] T011 [P] [US1] Unit test for Task entity validation in `backend/tests/unit/domain/test_task.py`
- [x] T012 [P] [US1] Contract test for `POST /tasks` in `backend/tests/api/test_tasks_contract.py`

### Implementation for User Story 1

- [x] T013 [P] [US1] Create Task entity with automatic creation logic in `backend/src/domain/task.py`
- [x] T014 [P] [US1] Define Task repository port (interface) in `backend/src/application/ports/task_repository.py`
- [x] T015 [US1] Implement CreateTaskUseCase in `backend/src/application/use_cases/create_task.py`
- [x] T016 [US1] Implement SQLite Task adapter in `backend/src/infrastructure/repositories/sqlite_task_repository.py`
- [x] T017 [US1] Implement `POST /tasks` endpoint in `backend/src/api/routes/tasks.py`
- [x] T018 [US1] Create Task creation form component in `frontend/src/components/TaskForm.tsx`
- [x] T019 [US1] Add API service method for task creation in `frontend/src/services/api.ts`

**Checkpoint**: User Story 1 (Creation) functional and verifiable.

---

## Phase 4: User Story 2 - List Tasks (Priority: P1)

**Goal**: Display all created tasks in a list.

**Independent Test**: Create multiple tasks via UI/API and verify they all appear on the dashboard.

### Tests for User Story 2

- [x] T020 [P] [US2] Contract test for `GET /tasks` in `backend/tests/api/test_tasks_contract.py`
- [x] T021 [US2] Integration test for task list retrieval in `backend/tests/integration/test_list_tasks.py`

### Implementation for User Story 2

- [x] T022 [US2] Implement ListTasksUseCase in `backend/src/application/use_cases/list_tasks.py`
- [x] T023 [US2] Add retrieval method to SQLite adapter in `backend/src/infrastructure/repositories/sqlite_task_repository.py`
- [x] T024 [US2] Implement `GET /tasks` endpoint in `backend/src/api/routes/tasks.py`
- [x] T025 [US2] Create Task List display component in `frontend/src/components/TaskList.tsx`
- [x] T026 [US2] Create Dashboard page to host Form and List in `frontend/src/pages/Dashboard.tsx`
- [x] T027 [US2] Integrate API service method for listing tasks in `frontend/src/services/api.ts`

**Checkpoint**: All user stories functional.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Final touches and validation.

- [x] T028 [P] Add global error handling in backend `backend/src/api/middleware/error_handler.py`
- [x] T029 [P] Add global MUI theme configuration in `frontend/src/theme.ts`
- [x] T030 Final code cleanup and type checking (mypy/tsc)
- [x] T031 Run `specs/001-task-management/quickstart.md` validation scenarios

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Blocks everything.
- **Foundational (Phase 2)**: Depends on Setup. Blocks all User Stories.
- **User Stories (Phase 3+)**: Depend on Foundational. Can run US1 and US2 in parallel if needed, though sequential is safer.
- **Polish (Final Phase)**: Depends on all stories.

### User Story Dependencies

- **US1 (P1)**: Independent.
- **US2 (P1)**: Depends on US1 (for data to list).

---

## Parallel Opportunities

- T006, T009, T010 (Phase 2 infrastructure)
- T011, T012, T013, T014 (Phase 3 domain/port/test setup)
- T018, T019 (Phase 3 frontend components)
- T020, T025 (Phase 4 test and frontend UI)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup + Foundational.
2. Complete US1 (Creation logic).
3. Validate via Swagger and manual DB check.

### Incremental Delivery

1. Foundation ready.
2. Creation ready (US1).
3. Listing ready (US2).
4. Final Polish.

---

## Notes

- Every entity follows DDD rules (validation in domain).
- Hexagonal ports define the application boundaries.
- SQLite is used for persistent storage as mandated.
- `uv` and `pnpm` are used for package management.
