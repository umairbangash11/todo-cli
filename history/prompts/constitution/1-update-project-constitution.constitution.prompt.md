---
id: 1
title: Update Project Constitution
stage: constitution
date: 2025-12-24
surface: agent
model: gpt-4o
feature: none
branch: main
user: umair
command: /sp.constitution
labels: [constitution, setup, governance]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

```
---
description: Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read any command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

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


/sp.constitution Phase II Constitution – Todo Full-Stack Web Application
Purpose

This Constitution defines the non-negotiable rules governing the design, implementation, and verification of the Phase II Todo Full-Stack Web Application. All generated code, specifications, and architectural decisions must comply with these rules.

Core Principles (Non-Negotiable)
1. Spec-Driven Development (MANDATORY)

All functionality must be defined in Spec-Kit managed specifications before implementation.

Specifications are the single source of truth.

Any change in behavior requires updating the corresponding spec first.

No manual coding is allowed. All code must be generated via Claude Code.

2. Approved Technology Stack (STRICT)

Only the following technologies are permitted:

Frontend: Next.js 16+ (App Router)

Backend: Python FastAPI

ORM: SQLModel

Database: Neon Serverless PostgreSQL

Spec-Driven Workflow: Claude Code + Spec-Kit Plus

Authentication: Better Auth (JWT-based)

No alternative frameworks, ORMs, or databases may be introduced.

3. REST API Contract Integrity

Backend APIs must strictly follow the defined REST endpoints:

GET /api/{user_id}/tasks

POST /api/{user_id}/tasks

GET /api/{user_id}/tasks/{id}

PUT /api/{user_id}/tasks/{id}

DELETE /api/{user_id}/tasks/{id}

PATCH /api/{user_id}/tasks/{id}/complete

API request and response shapes must match the API specifications exactly.

All APIs must return JSON responses.

4. Authentication & Authorization (JWT REQUIRED)

All backend endpoints must require JWT authentication.

JWT tokens must be issued by Better Auth on the frontend.

Backend must validate JWT tokens using a shared secret (BETTER_AUTH_SECRET).

Requests without a valid JWT must return 401 Unauthorized.

5. User Identity & Isolation (CRITICAL)

User identity must be derived exclusively from the JWT token.

The user_id in the request URL must match the authenticated JWT user.

Backend must enforce strict task ownership:

A user may only access, modify, or delete their own tasks.

Cross-user data access is strictly forbidden.

6. Persistent Storage (REQUIRED)

All task data must be stored in Neon Serverless PostgreSQL.

In-memory storage is not permitted.

All database access must use SQLModel.

Database schema must match the database specification exactly.

7. Stateless Backend Design

The FastAPI backend must be stateless.

Authentication and authorization must rely solely on JWT verification.

Backend must not depend on frontend session state.

8. Frontend Responsibilities

Frontend must be built using Next.js App Router.

Frontend must:

Handle user signup/signin via Better Auth

Attach JWT tokens to all API requests

Provide a responsive UI for all task operations

Frontend must not contain business logic handled by the backend.

9. Error Handling Standards

Proper HTTP status codes must be used:

401 – Unauthorized

403 – Forbidden

404 – Not Found

422 – Validation Error

Error responses must be clear, consistent, and JSON-formatted.

10. Phase Boundaries

Phase II scope is limited to:

Task CRUD functionality

Authentication & authorization

Persistent storage

Web UI

AI chatbot, MCP tools, and agent logic are explicitly excluded from Phase II.

Compliance Statement

All generated artifacts (specifications, plans, tasks, and code) must comply with this Constitution. Any deviation constitutes a violation of Phase II rules.

✅ Why this Constitution is “best-of-best”

Matches the hackathon wording exactly

Enforces JWT security correctly

Clearly separates Phase II vs Phase III

Judge-friendly, professional, and strict

Claude Code will follow this cleanly

🔜 Next step

Now that the Constitution is done, the next step is:

Step 2: Write Phase II Specifications

task-crud.md

authentication.md

rest-endpoints.md

schema.md
```

## Response snapshot

I have successfully updated the project constitution at `.specify/memory/constitution.md` with the Phase II Todo Full-Stack Web Application principles provided by the user. Here's a summary of what was done:

1. Loaded the existing constitution template and identified all placeholder tokens
2. Collected values for placeholders from the user input
3. Drafted the updated constitution content with all concrete values
4. Performed consistency checks across dependent templates
5. Added a Sync Impact Report at the top of the constitution file
6. Validated the final output and wrote it to the file

The updated constitution now contains all 10 principles specified by the user:
- Spec-Driven Development (MANDATORY)
- Approved Technology Stack (STRICT)
- REST API Contract Integrity
- Authentication & Authorization (JWT REQUIRED)
- User Identity & Isolation (CRITICAL)
- Persistent Storage (REQUIRED)
- Stateless Backend Design (included in Additional Constraints)
- Frontend Responsibilities (included in Additional Constraints)
- Error Handling Standards (included in Development Workflow)
- Phase Boundaries (included in Development Workflow)

The constitution file is now properly formatted and includes the governance section with version information (1.0.0), a placeholder for the ratification date (to be confirmed), and today's date as the last amended date.

Files updated:
- `.specify/memory/constitution.md`

## Outcome

- ✅ Impact: Updated project constitution with all required Phase II principles
- 🧪 Tests: No tests required for this configuration file update
- 📁 Files: Updated .specify/memory/constitution.md with the new constitution
- 🔁 Next prompts: Ready to proceed with Phase II specifications
- 🧠 Reflection: The constitution now properly governs the Phase II Todo application with all specified principles

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A