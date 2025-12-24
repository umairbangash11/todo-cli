# API Contract: Todo Web Application

**Feature**: Todo Web Application
**Date**: 2025-12-24
**Version**: 1.0.0

## Base Path
`/api/{user_id}`

## Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

The user_id in the URL must match the user_id in the JWT token.

## Common Error Responses

### 401 Unauthorized
- **Scenario**: Missing or invalid JWT token
- **Response**:
```json
{
  "status": 401,
  "message": "Unauthorized: Missing or invalid token"
}
```

### 403 Forbidden
- **Scenario**: JWT token valid but user_id in URL doesn't match JWT user_id
- **Response**:
```json
{
  "status": 403,
  "message": "Forbidden: User ID mismatch"
}
```

### 404 Not Found
- **Scenario**: Requested resource doesn't exist
- **Response**:
```json
{
  "status": 404,
  "message": "Not found"
}
```

## Endpoints

### GET /tasks
- **Description**: List all tasks for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user whose tasks to retrieve
- **Response**:
  - 200: Array of Task objects
  - 401, 403, 404: As defined above

### POST /tasks
- **Description**: Create a new task for the specified user
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user creating the task
- **Request Body**:
```json
{
  "title": "Task title (1-200 characters)",
  "description": "Optional task description",
  "completed": false
}
```
- **Response**:
  - 201: Created Task object
  - 401, 403, 404: As defined above
  - 422: Validation error

### GET /tasks/{id}
- **Description**: Get details of a specific task
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user
  - `id` (integer, required): The ID of the task
- **Response**:
  - 200: Task object
  - 401, 403, 404: As defined above

### PUT /tasks/{id}
- **Description**: Update a specific task
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user
  - `id` (integer, required): The ID of the task
- **Request Body**:
```json
{
  "title": "Updated task title (1-200 characters)",
  "description": "Updated task description",
  "completed": true
}
```
- **Response**:
  - 200: Updated Task object
  - 401, 403, 404: As defined above
  - 422: Validation error

### DELETE /tasks/{id}
- **Description**: Delete a specific task
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user
  - `id` (integer, required): The ID of the task
- **Response**:
  - 204: No content (task deleted)
  - 401, 403, 404: As defined above

### PATCH /tasks/{id}/complete
- **Description**: Toggle the completion status of a specific task
- **Authentication**: Required
- **Path Parameters**:
  - `user_id` (string, required): The ID of the user
  - `id` (integer, required): The ID of the task
- **Response**:
  - 200: Updated Task object with toggled completion status
  - 401, 403, 404: As defined above

## Task Object

```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Task title",
  "description": "Optional task description",
  "completed": false,
  "created_at": "2023-01-01T10:00:00Z",
  "updated_at": "2023-01-01T10:00:00Z"
}
```