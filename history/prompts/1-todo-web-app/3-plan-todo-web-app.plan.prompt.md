---
id: 3
title: Plan Todo Web App
stage: plan
date: 2025-12-24
surface: agent
model: gpt-4o
feature: 1-todo-web-app
branch: 1-todo-web-app
user: umair
command: /sp.plan
labels: [planning, todo-app, architecture]
links:
  spec: /specs/1-todo-web-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-todo-web-app/plan.md
 - specs/1-todo-web-app/research.md
 - specs/1-todo-web-app/data-model.md
 - specs/1-todo-web-app/quickstart.md
 - specs/1-todo-web-app/contracts/api-contract.md
 - QWEN.md
tests:
 - null
---

## Prompt

```
---
description: Execute the implementation planning workflow using the plan template to generate design artifacts.
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/bash/setup-plan.sh --json` from repo root and parse JSON for FEATURE_SPEC, IMPL_PLAN, SPECS_DIR, BRANCH. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load context**: Read FEATURE_SPEC and `.specify/memory/constitution.md`. Load IMPL_PLAN template (already copied).

3. **Execute plan workflow**: Follow the structure in IMPL_PLAN template to:
   - Fill Technical Context (mark unknowns as "NEEDS CLARIFICATION")
   - Fill Constitution Check section from constitution
   - Evaluate gates (ERROR if violations unjustified)
   - Phase 0: Generate research.md (resolve all NEEDS CLARIFICATION)
   - Phase 1: Generate data-model.md, contracts/, quickstart.md
   - Phase 1: Update agent context by running the agent script
   - Re-evaluate Constitution Check post-design

4. **Stop and report**: Command ends after Phase 2 planning. Report branch, IMPL_PLAN path, and generated artifacts.

## Phases

### Phase 0: Outline & Research

1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

### Phase 1: Design & Contracts

**Prerequisites:** `research.md` complete

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Agent context update**:
   - Run `.specify/scripts/bash/update-agent-context.sh qwen`
   - These scripts detect which AI agent is in use
   - Update the appropriate agent-specific context file
   - Add only new technology from current plan
   - Preserve manual additions between markers

**Output**: data-model.md, /contracts/*, quickstart.md, agent-specific file

## Key rules

- Use absolute paths
- ERROR on gate failures or unresolved clarifications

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


/sp.plan Plan — Phase II Todo Full-Stack Web Application
1. Goal

Implement the Phase II Todo web app so that:

Authenticated users can perform all Task CRUD operations

All APIs are secured with JWT

Data is persisted in Neon PostgreSQL

UI is responsive and easy to use

Implementation is generated via Claude Code + Spec-Kit Plus

2. High-Level Strategy

Backend first (DB + API + JWT security)

Frontend second (Auth + UI + API client)

Integration (end-to-end flow & tests)

Deployment (optional but ideal for submission)

At every stage: update spec → let Claude Code implement → test → refine spec if needed.

3. Milestones

M1 – Backend CRUD Ready

Neon DB connected

tasks table created via SQLModel

All REST endpoints implemented (no auth yet)

M2 – Backend Secured

JWT verification middleware in FastAPI

User isolation enforced (URL user_id vs JWT user_id)

Proper error codes (401/403/404/422)

M3 – Frontend Auth & UI

Better Auth signup/signin working

Tasks page with full CRUD + complete toggle

JWT automatically attached to API calls

M4 – End-to-End Stability

Happy path flows working for at least 2 different users

All specs & clarify rules satisfied

4. Workstream A — Backend (FastAPI + SQLModel + Neon)
A1. Environment & Project Skeleton

Create backend/ Python project using FastAPI + SQLModel

Add main.py, models.py, db.py, routes/ folder

Configure DATABASE_URL via .env

Verify basic health endpoint /health

A2. Database Setup

Define Task SQLModel matching specs/database/schema.md

Create database engine for Neon

Run migration/init logic to ensure tasks table exists

A3. Core Task CRUD Endpoints (No Auth Yet)

Implement under /api/{user_id}:

GET /tasks – list tasks for given user_id

POST /tasks – create task

GET /tasks/{id} – get task

PUT /tasks/{id} – update task

DELETE /tasks/{id} – delete task

PATCH /tasks/{id}/complete – toggle completion

Return JSON responses with proper status codes.

A4. JWT Security Integration

Add dependency/middleware that:

Reads Authorization: Bearer <token>

Verifies JWT with BETTER_AUTH_SECRET

Extracts user id from token

Enforce rule: url_user_id == jwt_user_id

If mismatch: return 403 Forbidden

If missing/invalid token: return 401 Unauthorized

Ensure queries filter by jwt_user_id only

A5. Backend Testing & Validation

Manual tests via curl or Postman:

Requests without JWT → 401

JWT of user A cannot access user B tasks → 403/404

Valid JWT can perform full CRUD

Fix any spec violations by updating specs and regenerating.

5. Workstream B — Frontend (Next.js + Better Auth)
B1. Frontend App Skeleton

Create Next.js App Router project in frontend/

Configure Tailwind CSS for styling

Add basic layout shell (header, main content area)

B2. Authentication (Better Auth)

Configure Better Auth providers (email/password or whichever you choose)

Implement:

Signup page

Signin page

On successful signin:

Store session + JWT

Redirect to /tasks

B3. API Client

Create /lib/api.ts that:

Reads JWT from auth/session

Adds Authorization: Bearer <token> header automatically

Knows BASE_API_URL (env variable)

Exposes functions:

getTasks(userId)

createTask(userId, data)

updateTask(userId, id, data)

deleteTask(userId, id)

toggleTaskComplete(userId, id)

B4. Tasks UI (Responsive)

Create /app/tasks/page.tsx (or equivalent route)

UI must allow:

Viewing tasks list

Creating new task (form)

Editing existing task

Marking task complete/incomplete

Deleting task

Use simple, clean Tailwind styling; ensure mobile-friendly layout.

B5. Frontend Testing

Happy path:

New user → signup → login → add tasks → complete → update → delete

Multi-user:

User A and User B have separate task lists

Error handling:

Show friendly messages when API fails

6. Workstream C — Integration & Polish
C1. Configuration & Environment

Ensure both apps use consistent env variables:

DATABASE_URL (backend)

BETTER_AUTH_SECRET (frontend + backend)

NEXT_PUBLIC_API_URL (frontend)

C2. End-to-End Scenarios

For each scenario, verify behavior matches spec + clarify:

New user flow
Signup → login → create 3 tasks → refresh → tasks persist.

User isolation
User A tasks must not appear for User B.

Security
Remove JWT from browser → API calls fail with 401.

C3. Documentation

Update README.md with:

How to run backend

How to run frontend

Env vars needed

Basic usage walkthrough

7. Plan → Tasks Mapping (for Spec-Kit)

You can turn this plan into Spec-Kit tasks like:

Backend Setup

DB Schema & Models

Unauthenticated CRUD Endpoints

JWT Middleware & User Isolation

Next.js Scaffolding

Better Auth Integration

Tasks Page UI

API Client Wiring

End-to-End Testing

Docs & Cleanup

Each of these can be a /sp.tasks group that Claude Code implements.
```

## Response snapshot

I've successfully executed the implementation planning workflow for the Phase II Todo Full-Stack Web Application. Here's what was accomplished:

1. Created the implementation plan file (plan.md) with:
   - Summary of the goal
   - Technical context
   - Constitution check (verifying all requirements are met)
   - Project structure definition
   - Complexity tracking section

2. Created the research document (research.md) with:
   - Technology decisions (backend and frontend stacks)
   - Architecture decisions
   - API contract design
   - Database schema
   - Security considerations
   - Error handling approach

3. Created the data model document (data-model.md) with:
   - Entity models (User and Task)
   - Relationships
   - Validation rules
   - State transitions
   - Indexes

4. Created the quickstart guide (quickstart.md) with:
   - Getting started instructions
   - Environment setup for both backend and frontend
   - Running the application
   - API endpoint documentation
   - Authentication information
   - Database migration instructions

5. Created the API contract specification (contracts/api-contract.md) with:
   - Base path definition
   - Authentication requirements
   - Common error responses
   - Detailed endpoint specifications
   - Task object structure

6. Updated the Qwen agent context file (QWEN.md) with the new technology stack information:
   - Python 3.11, TypeScript/JavaScript, Next.js 14+
   - FastAPI, SQLModel, Neon PostgreSQL, Better Auth, Next.js
   - Neon Serverless PostgreSQL

The implementation plan is now complete with all required design artifacts created. The plan aligns with the constitution requirements and is ready for the next phase of task breakdown and implementation.

## Outcome

- ✅ Impact: Comprehensive implementation plan created for Todo Web Application
- 🧪 Tests: No tests required for this planning phase
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, contracts/api-contract.md, and updated QWEN.md
- 🔁 Next prompts: Ready for task breakdown with /sp.tasks
- 🧠 Reflection: The plan provides a complete roadmap for implementing the Todo application with proper security, data isolation, and user experience

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A