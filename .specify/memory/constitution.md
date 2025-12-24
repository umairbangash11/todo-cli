<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Added sections: All principles and sections from user input
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: Ratification date needs to be confirmed
-->

# Phase II Todo Full-Stack Web Application Constitution

## Core Principles

### Spec-Driven Development (MANDATORY)

All functionality must be defined in Spec-Kit managed specifications before implementation. Specifications are the single source of truth. Any change in behavior requires updating the corresponding spec first. No manual coding is allowed. All code must be generated via Claude Code.

### Approved Technology Stack (STRICT)

Only the following technologies are permitted: Frontend: Next.js 16+ (App Router), Backend: Python FastAPI, ORM: SQLModel, Database: Neon Serverless PostgreSQL, Spec-Driven Workflow: Claude Code + Spec-Kit Plus, Authentication: Better Auth (JWT-based). No alternative frameworks, ORMs, or databases may be introduced.

### REST API Contract Integrity

Backend APIs must strictly follow the defined REST endpoints: GET /api/{user_id}/tasks, POST /api/{user_id}/tasks, GET /api/{user_id}/tasks/{id}, PUT /api/{user_id}/tasks/{id}, DELETE /api/{user_id}/tasks/{id}, PATCH /api/{user_id}/tasks/{id}/complete. API request and response shapes must match the API specifications exactly. All APIs must return JSON responses.

### Authentication & Authorization (JWT REQUIRED)

All backend endpoints must require JWT authentication. JWT tokens must be issued by Better Auth on the frontend. Backend must validate JWT tokens using a shared secret (BETTER_AUTH_SECRET). Requests without a valid JWT must return 401 Unauthorized.

### User Identity & Isolation (CRITICAL)

User identity must be derived exclusively from the JWT token. The user_id in the request URL must match the authenticated JWT user. Backend must enforce strict task ownership: A user may only access, modify, or delete their own tasks. Cross-user data access is strictly forbidden.

### Persistent Storage (REQUIRED)

All task data must be stored in Neon Serverless PostgreSQL. In-memory storage is not permitted. All database access must use SQLModel. Database schema must match the database specification exactly.

## Additional Constraints

Stateless Backend Design: The FastAPI backend must be stateless. Authentication and authorization must rely solely on JWT verification. Backend must not depend on frontend session state. Frontend Responsibilities: Frontend must be built using Next.js App Router. Frontend must: Handle user signup/signin via Better Auth, Attach JWT tokens to all API requests, Provide a responsive UI for all task operations. Frontend must not contain business logic handled by the backend.

## Development Workflow

Error Handling Standards: Proper HTTP status codes must be used: 401 – Unauthorized, 403 – Forbidden, 404 – Not Found, 422 – Validation Error. Error responses must be clear, consistent, and JSON-formatted. Phase Boundaries: Phase II scope is limited to: Task CRUD functionality, Authentication & authorization, Persistent storage, Web UI. AI chatbot, MCP tools, and agent logic are explicitly excluded from Phase II.

## Governance

All generated artifacts (specifications, plans, tasks, and code) must comply with this Constitution. Any deviation constitutes a violation of Phase II rules. Version: 1.0.0 | Ratified: TODO(RATIFICATION_DATE): needs to be confirmed | Last Amended: 2025-12-24
