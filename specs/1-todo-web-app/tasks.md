# Tasks: Todo Web Application

**Input**: Design documents from `/specs/1-todo-web-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend project structure per implementation plan in /backend
- [X] T002 Create frontend project structure per implementation plan in /frontend
- [X] T003 [P] Initialize backend with FastAPI dependencies in backend/requirements.txt
- [X] T004 [P] Initialize frontend with Next.js dependencies in frontend/package.json
- [X] T005 Configure linting and formatting tools for both projects

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T006 Setup database schema and migrations framework in backend
- [X] T007 [P] Implement authentication/authorization framework with Better Auth in frontend
- [X] T008 [P] Setup JWT verification middleware in backend
- [X] T009 Create Task model in backend using SQLModel per data-model.md
- [X] T010 Configure database connection to Neon PostgreSQL in backend
- [X] T011 Setup API routing and middleware structure in backend
- [X] T012 Configure environment configuration management in both projects

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Registration and Authentication (Priority: P1) 🎯 MVP

**Goal**: Users can create accounts and authenticate to access their personal tasks securely

**Independent Test**: The application can perform user registration, authentication, and provide access to authenticated users while denying access to unauthenticated users

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T013 [P] [US1] Contract test for authentication endpoints in backend/tests/contract/test_auth.py
- [ ] T014 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_auth.py

### Implementation for User Story 1

- [X] T015 [P] [US1] Create User model in backend/src/models/user.py (managed by Better Auth)
- [X] T016 [US1] Implement signup endpoint in backend/src/api/auth.py
- [X] T017 [US1] Implement signin endpoint in backend/src/api/auth.py
- [X] T018 [US1] Implement JWT token issuance in backend/src/api/auth.py
- [X] T019 [US1] Create signup page in frontend/src/app/signup/page.tsx
- [X] T020 [US1] Create signin page in frontend/src/app/signin/page.tsx
- [X] T021 [US1] Implement JWT storage and retrieval in frontend/src/lib/auth.ts
- [X] T022 [US1] Implement redirect after successful authentication in frontend/src/lib/auth.ts
- [X] T023 [US1] Add validation and error handling for auth forms in frontend/src/components/AuthForm.tsx

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Management (Priority: P1)

**Goal**: Authenticated users can create, view, update, delete, and mark tasks as completed

**Independent Test**: A user can perform all CRUD operations on their tasks and mark them as completed

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T024 [P] [US2] Contract test for task endpoints in backend/tests/contract/test_tasks.py
- [ ] T025 [P] [US2] Integration test for task management flow in backend/tests/integration/test_tasks.py

### Implementation for User Story 2

- [X] T026 [P] [US2] Create Task model in backend/src/models/task.py using SQLModel
- [X] T027 [US2] Implement GET /api/{user_id}/tasks endpoint in backend/src/api/tasks.py
- [X] T028 [US2] Implement POST /api/{user_id}/tasks endpoint in backend/src/api/tasks.py
- [X] T029 [US2] Implement GET /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T030 [US2] Implement PUT /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T031 [US2] Implement DELETE /api/{user_id}/tasks/{id} endpoint in backend/src/api/tasks.py
- [X] T032 [US2] Implement PATCH /api/{user_id}/tasks/{id}/complete endpoint in backend/src/api/tasks.py
- [X] T033 [US2] Create API client for tasks in frontend/src/lib/api.ts
- [X] T034 [US2] Create tasks page UI in frontend/src/app/tasks/page.tsx
- [X] T035 [US2] Create task list component in frontend/src/components/TaskList.tsx
- [X] T036 [US2] Create task form component in frontend/src/components/TaskForm.tsx
- [X] T037 [US2] Implement task creation UI functionality in frontend/src/components/TaskForm.tsx
- [X] T038 [US2] Implement task editing UI functionality in frontend/src/components/TaskForm.tsx
- [X] T039 [US2] Implement task deletion UI functionality in frontend/src/components/TaskList.tsx
- [X] T040 [US2] Implement task completion toggle UI functionality in frontend/src/components/TaskList.tsx

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Data Isolation (Priority: P1)

**Goal**: Users can only access their own tasks and not be able to see or modify other users' tasks

**Independent Test**: A user can only access their own tasks and receives appropriate errors when attempting to access others' data

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T041 [P] [US3] Contract test for data isolation in backend/tests/contract/test_isolation.py
- [ ] T042 [P] [US3] Integration test for user data isolation in backend/tests/integration/test_isolation.py

### Implementation for User Story 3

- [X] T043 [P] [US3] Update Task model to enforce user_id foreign key constraint in backend/src/models/task.py
- [X] T044 [US3] Add database index on user_id in backend/src/models/task.py
- [X] T045 [US3] Modify all task endpoints to filter by authenticated user_id in backend/src/api/tasks.py
- [X] T046 [US3] Implement 403 Forbidden response when user_id in URL doesn't match JWT user_id in backend/src/api/tasks.py
- [X] T047 [US3] Update JWT verification to extract user_id from token in backend/src/middleware/auth.py
- [X] T048 [US3] Add user_id validation in task endpoints to ensure URL matches JWT in backend/src/api/tasks.py
- [X] T049 [US3] Add database index on completed status in backend/src/models/task.py
- [X] T050 [US3] Implement error handling for unauthorized access attempts in frontend/src/lib/api.ts

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T051 [P] Documentation updates in README.md
- [X] T052 Update API error responses to follow simple JSON format per clarifications in backend/src/api/handlers.py
- [X] T053 Add basic validation (type checks, null checks) on task fields per clarifications in backend/src/models/task.py
- [X] T054 Implement JWT refresh mechanism with 15-minute access tokens and 7-day refresh tokens in backend/src/api/auth.py
- [ ] T055 [P] Additional unit tests (if requested) in backend/tests/unit/ and frontend/tests/
- [X] T056 Security hardening for all endpoints
- [X] T057 Run quickstart.md validation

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

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

### Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for authentication endpoints in backend/tests/contract/test_auth.py"
Task: "Integration test for user registration flow in backend/tests/integration/test_auth.py"

# Launch all models for User Story 1 together:
Task: "Create User model in backend/src/models/user.py (managed by Better Auth)"
Task: "Create signup page in frontend/src/app/signup/page.tsx"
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
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence