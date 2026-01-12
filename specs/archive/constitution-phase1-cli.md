# Todo CLI – Project Constitution

## Core Principles

### 1. Spec-Driven Development (MANDATORY)
- All functionality MUST originate from written specifications.
- No direct code changes without spec updates.
- Specs are the single source of truth.

### 2. No Manual Coding
- Human developer MUST NOT write application code.
- All code is generated via the AI assistant (Qwen Code).
- Manual edits are limited to specifications and documentation only.

### 3. CLI-First Design
- The application MUST be a command-line interface.
- All interactions occur via terminal input/output.
- No GUI or web interface is allowed in Phase I.

### 4. In-Memory Storage Only
- Tasks MUST be stored in memory.
- No database, files, or persistence is allowed.
- Data resets on program exit.

### 5. Clean Architecture
- Code MUST follow clean separation of concerns.
- Business logic must be independent of CLI handling.
- Functions must be small, readable, and testable.

### 6. Python Standards
- Python version: 3.12+
- Use standard library only unless specified.
- Follow PEP8 formatting conventions.

### 7. Deterministic Behavior
- The application MUST behave deterministically.
- No randomness, no AI logic inside the app.
- Same input must always produce same output.

### 8. Phase Scope Control
- Phase I scope is limited to:
  - Add task
  - View tasks
  - Update task
  - Delete task
  - Mark task as complete
- No extra features are allowed.


clear

