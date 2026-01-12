---
id: 4
title: Generate Todo App Tasks
stage: tasks
date: 2025-12-24
surface: agent
model: gpt-4o
feature: 1-todo-web-app
branch: 1-todo-web-app
user: umair
command: /sp.tasks
labels: [tasks, todo-app, implementation]
links:
  spec: /specs/1-todo-web-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-todo-web-app/tasks.md
tests:
 - null
---

## Prompt

```
---
description: Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts.
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/bash/check-prerequisites.sh --json` from repo root and parse FEATURE_DIR and AVAILABLE_DOCS list. All paths must be absolute. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load design documents**: Read from FEATURE_DIR:
   - **Required**: plan.md (tech stack, libraries, structure), spec.md (user stories with priorities)
   - **Optional**: data-model.md (entities), contracts/ (API endpoints), research.md (decisions), quickstart.md (test scenarios)
   - Note: Not all projects have all documents. Generate tasks based on what's available.

3. **Execute task generation workflow**:
   - Load plan.md and extract tech stack, libraries, project structure
   - Load spec.md and extract user stories with their priorities (P1, P2, P3, etc.)
   - If data-model.md exists: Extract entities and map to user stories
   - If contracts/ exists: Map endpoints to user stories
   - If research.md exists: Extract decisions for setup tasks
   - Generate tasks organized by user story (see Task Generation Rules below)
   - Generate dependency graph showing user story completion order
   - Create parallel execution examples per user story
   - Validate task completeness (each user story has all needed tasks, independently testable)

4. **Generate tasks.md**: Use `.specify.specify/templates/tasks-template.md` as structure, fill with:
   - Correct feature name from plan.md
   - Phase 1: Setup tasks (project initialization)
   - Phase 2: Foundational tasks (blocking prerequisites for all user stories)
   - Phase 3+: One phase per user story (in priority order from spec.md)
   - Each phase includes: story goal, independent test criteria, tests (if requested), implementation tasks
   - Final Phase: Polish & cross-cutting concerns
   - All tasks must follow the strict checklist format (see Task Generation Rules below)
   - Clear file paths for each task
   - Dependencies section showing story completion order
   - Parallel execution examples per story
   - Implementation strategy section (MVP first, incremental delivery)

5. **Report**: Output path to generated tasks.md and summary:
   - Total task count
   - Task count per user story
   - Parallel opportunities identified
   - Independent test criteria for each story
   - Suggested MVP scope (typically just User Story 1)
   - Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

Context for task generation: Tasks — Phase II Todo Full-Stack Web Application Objective: Implement a secure, multi-user Todo web app with REST API, JWT auth, and Neon Postgres, following the Phase II Specification and Constitution. Epic A — Backend: FastAPI + SQLModel + Neon A.1 — Backend Project Skeleton Goal Create the FastAPI backend structure in /backend that will host the REST API. Tasks Create FastAPI app with main.py Add models.py, db.py, and routes/ directory Add basic health endpoint GET /health returning JSON { "status": "ok" } Load configuration (e.g., DATABASE_URL, BETTER_AUTH_SECRET) from environment variables Done When Running uvicorn main:app --reload starts the app GET /health returns 200 OK with JSON A.2 — Database & Models (SQLModel + Neon) Goal Define the database schema and connect the backend to Neon PostgreSQL using SQLModel. Tasks Define Task SQLModel that matches the tasks table spec (id, user_id, title, description, completed, created_at, updated_at) Configure SQLModel engine using DATABASE_URL pointing to Neon Implement database session dependency for FastAPI routes Ensure tables are created (migration or automatic creation) when the service starts Done When Backend connects successfully to Neon tasks table exists in the Neon database You can create and query Task rows using SQLModel within the app A.3 — Task CRUD Endpoints (Unauthenticated First) Goal Implement the REST endpoints for task operations according to the specification, initially without auth enforcement. Tasks Implement GET /api/{user_id}/tasks to list tasks for that user Implement POST /api/{user_id}/tasks to create a new task Implement GET /api/{user_id}/tasks/{id} to fetch one task Implement PUT /api/{user_id}/tasks/{id} to update an existing task Implement DELETE /api/{user_id}/tasks/{id} to delete a task Implement PATCH /api/{user_id}/tasks/{id}/complete to toggle task completion Use Pydantic models for request/response payloads Done When All endpoints work against Neon DB All responses are JSON and follow the schema defined in the spec Basic CRUD flow works in a tool like Postman or curl (no auth yet) A.4 — JWT Authentication & User Isolation Goal Enforce JWT-based auth and user isolation on all task endpoints. Tasks Implement JWT verification using BETTER_AUTH_SECRET Add dependency/middleware to: Extract Authorization: Bearer <token> header Decode JWT and get authenticated user_id Check that user_id in URL matches user_id from JWT; if not, return 403 Forbidden Ensure all DB queries for tasks filter by authenticated user_id Return 401 Unauthorized when JWT is missing or invalid Return 404 Not Found or 403 Forbidden when accessing tasks not owned by the user Done When Requests without JWT → 401 Requests with mismatched user_id → 403 User A cannot see or modify User B’s tasks All previously implemented CRUD endpoints still function for a valid, authenticated user A.5 — Backend Polish & Error Handling Goal Ensure backend error handling is clean, consistent, and matches the specification. Tasks Standardize error responses as JSON (e.g., { "detail": "message" }) Use HTTPException with proper status codes (401, 403, 404, 422) Add basic logging for important errors (auth failures, DB issues) Verify that invalid payloads return 422 Unprocessable Entity Done When Common failure cases behave predictably and return correct HTTP status codes Responses are helpful and consistent for frontend integration Epic B — Frontend: Next.js + Better Auth + UI B.1 — Frontend App Skeleton Goal Set up the Next.js app in /frontend with App Router and Tailwind CSS. Tasks Initialize Next.js app (App Router, TypeScript, Tailwind) Create basic layout (header, main container, simple styling) Configure environment variables for API base URL (e.g., NEXT_PUBLIC_API_URL) Done When npm run dev starts the app Root page renders a basic layout without errors B.2 — Authentication (Better Auth Integration) Goal Enable user signup and signin using Better Auth, and expose a JWT for authenticated API calls. Tasks Configure Better Auth according to the hackathon's requirements Implement signup page (email/password or chosen method) Implement signin page After successful signin, store session and access the JWT token Redirect users to the tasks page after login Done When A new user can sign up and sign in successfully After login, the app knows the authenticated user_id You can see the authenticated state reflected in the UI B.3 — API Client Wrapper Goal Create a reusable API client that automatically attaches JWT and calls the backend task endpoints. Tasks Create /frontend/lib/api.ts (or similar) to centralize API calls Read JWT token from auth/session Attach Authorization: Bearer <token> header to every request Implement helper functions: getTasks(userId) createTask(userId, data) updateTask(userId, taskId, data) deleteTask(userId, taskId) toggleTaskComplete(userId, taskId) Handle common error responses and bubble them up to UI in a usable way Done When API functions can be called from components and successfully talk to the secured backend JWT is always included in outgoing requests after login B.4 — Tasks UI (List, Create, Update, Delete, Toggle) Goal Build a responsive tasks page that fully supports CRUD and completion toggle. Tasks Create /tasks page that: Fetches current user's tasks from backend via API client Displays tasks in a list with title, status, and actions Implement "Add Task" form (title, optional description) Implement "Edit Task" interaction (e.g., inline form or modal) Implement "Delete Task" action with confirmation Implement "Mark Complete / Incomplete" using toggle endpoint Ensure layout works well on mobile and desktop (responsive) Done When Authenticated user can: Add, edit, delete, and complete tasks entirely from UI Changes are reflected immediately after actions UI remains usable on different screen sizes B.5 — Frontend Error Handling & UX Polish Goal Improve user experience and handle errors gracefully. Tasks Show loading states while data is being fetched Show error messages when API calls fail (auth issues, network errors) Redirect unauthenticated users to signin page Provide basic feedback (e.g., banners/toasts) on success/failure Done When Users receive clear feedback on actions and errors Unauthenticated users cannot access the tasks page Epic C — Integration, Testing & Readme C.1 — Environment & Configuration Alignment Goal Ensure frontend and backend share consistent configuration and run together smoothly. Tasks Confirm DATABASE_URL and BETTER_AUTH_SECRET are set correctly for backend Confirm NEXT_PUBLIC_API_URL and any auth config variables are set for frontend Document all required env variables in README Done When Both services can be started locally with the documented commands Frontend successfully talks to backend using configured URLs C.2 — End-to-End Scenario Testing Goal Validate behavior end-to-end for typical user journeys and security expectations. Tasks Scenario 1: New user signs up, logs in, creates tasks, refreshes page, tasks persist Scenario 2: User logs out, logs back in, tasks still present Scenario 3: Second user signs up; sees only their tasks Scenario 4: Requests made without JWT fail with 401 Scenario 5: Attempts to tamper with user_id in URL fail with 403 Done When All scenarios above behave exactly as defined in the specification and clarify documents C.3 — Documentation & Submission Readiness Goal Prepare the project for hackathon submission. Tasks Update README.md with: Project overview How to run backend How to run frontend Env variable setup Basic usage steps Ensure specs (Constitution, Spec, Clarify, Plan, Tasks) are committed Optionally, note any limitations or known issues Done When A reviewer can clone the repo, follow README, and run the full system Specs clearly show your Spec-Driven workflow Usage With Spec-Kit / Claude When using Spec-Kit Plus and Claude/Qwen, you can drive implementation like: /sp.tasks → generate this tasks file Then, for each epic or section, prompt Claude Code: "Implement Epic A.1 and A.2 in /backend using @specs/plan.md, @specs/clarify.md, and @specs/features/task-crud.md"

The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.

## Task Generation Rules

**CRITICAL**: Tasks MUST be organized by user story to enable independent implementation and testing.

**Tests are OPTIONAL**: Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach.

### Checklist Format (REQUIRED)

Every task MUST strictly follow this format:

```text
- [ ] [TaskID] [P?] [Story?] Description with file path
```

**Format Components**:

1. **Checkbox**: ALWAYS start with `- [ ]` (markdown checkbox)
2. **Task ID**: Sequential number (T001, T002, T003...) in execution order
3. **[P] marker**: Include ONLY if task is parallelizable (different files, no dependencies on incomplete tasks)
4. **[Story] label**: REQUIRED for user story phase tasks only
   - Format: [US1], [US2], [US3], etc. (maps to user stories from spec.md)
   - Setup phase: NO story label
   - Foundational phase: NO story label  
   - User Story phases: MUST have story label
   - Polish phase: NO story label
5. **Description**: Clear action with exact file path

**Examples**:

- ✅ CORRECT: `- [ ] T001 Create project structure per implementation plan`
- ✅ CORRECT: `- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py`
- ✅ CORRECT: `- [ ] T012 [P] [US1] Create User model in src/models/user.py`
- ✅ CORRECT: `- [ ] T014 [US1] Implement UserService in src/services/user_service.py`
- ❌ WRONG: `- [ ] Create User model` (missing ID and Story label)
- ❌ WRONG: `T001 [US1] Create model` (missing checkbox)
- ❌ WRONG: `- [ ] [US1] Create model` (missing Task ID)
- ❌ WRONG: `- [ ] T001 [US1] Create model` (missing file path)

### Task Organization

1. **From User Stories (spec.md)** - PRIMARY ORGANIZATION:
   - Each user story (P1, P2, P3...) gets its own phase
   - Map all related components to their story:
     - Models needed for that story
     - Services needed for that story
     - Endpoints/UI needed for that story
     - If tests requested: Tests specific to that story
   - Mark story dependencies (most stories should be independent)

2. **From Contracts**:
   - Map each contract/endpoint → to the user story it serves
   - If tests requested: Each contract → contract test task [P] before implementation in that story's phase

3. **From Data Model**:
   - Map each entity to the user story(ies) that need it
   - If entity serves multiple stories: Put in earliest story or Setup phase
   - Relationships → service layer tasks in appropriate story phase

4. **From Setup/Infrastructure**:
   - Shared infrastructure → Setup phase (Phase 1)
   - Foundational/blocking tasks → Foundational phase (Phase 2)
   - Story-specific setup → within that story's phase

### Phase Structure

- **Phase 1**: Setup (project initialization)
- **Phase 2**: Foundational (blocking prerequisites - MUST complete before user stories)
- **Phase 3+**: User Stories in priority order (P1, P2, P3...)
  - Within each story: Tests (if requested) → Models → Services → Endpoints → Integration
  - Each phase should be a complete, independently testable increment
- **Final Phase**: Polish & Cross-Cutting Concerns

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.
```

## Response snapshot

I have successfully generated the tasks.md file for the Todo Web Application based on the available design artifacts. The tasks file includes:

1. Phase 1: Setup tasks for initializing both backend and frontend projects
2. Phase 2: Foundational tasks including database setup, authentication framework, and JWT middleware
3. Phase 3: User Story 1 tasks for user registration and authentication
4. Phase 4: User Story 2 tasks for task management functionality
5. Phase 5: User Story 3 tasks for data isolation
6. Final Phase: Polish and cross-cutting concerns

The tasks follow the required format with checkboxes, task IDs, parallelization markers where appropriate, and user story labels. Each task includes specific file paths and clear descriptions to ensure they can be executed by an LLM without additional context.

## Outcome

- ✅ Impact: Generated comprehensive task breakdown for Todo Web Application
- 🧪 Tests: N/A
- 📁 Files: Created specs/1-todo-web-app/tasks.md
- 🔁 Next prompts: Ready for implementation with Claude Code
- 🧠 Reflection: The task breakdown enables independent implementation and testing of each user story

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A