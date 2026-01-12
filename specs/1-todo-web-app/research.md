# Research Findings: Task ID Duplicate Issue Fix

## Decision: Create separate TaskCreate schema that excludes id, created_at, updated_at
**Rationale:** The current implementation accepts a Task object directly in the POST /api/{user_id}/tasks endpoint, allowing clients to submit id values that can cause unique constraint violations. We need a separate schema for creation that omits auto-generated fields.

**Technical Details:**
- Location: backend/src/api/tasks.py
- Create TaskCreate class inheriting from Task but excluding id, created_at, updated_at
- Modify create_task endpoint to use TaskCreate instead of Task
- This ensures database auto-generates the ID

## Decision: Update create_task endpoint to properly instantiate Task
**Rationale:** Instead of accepting a full Task object, create a new Task instance from the validated TaskCreate object plus user_id, ensuring the database generates the ID.

**Technical Details:**
- Location: backend/src/api/tasks.py in create_task function
- Instantiate Task from TaskCreate data + user_id
- This prevents client-provided id values from reaching the database

## Decision: Keep existing Task model unchanged
**Rationale:** The Task model is correctly defined with Optional[int] for id field and primary_key=True. Changing it would affect other endpoints.

**Technical Details:**
- Location: backend/src/models/task.py
- Keep id: Optional[int] = Field(default=None, primary_key=True)
- This allows the database to auto-generate IDs when None is provided

## Alternatives considered:
1. Modify Task model to remove id from request - Rejected because it would affect all endpoints
2. Add validation to reject id in create_task - Rejected because Pydantic validation happens before custom logic
3. Create separate TaskCreate schema (recommended approach) - Accepted because it properly separates concerns
4. Use Pydantic's Extra.forbid - Could work but separate schema is cleaner