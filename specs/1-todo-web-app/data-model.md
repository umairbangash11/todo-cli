# Data Model: Todo Web Application

**Feature**: Todo Web Application
**Date**: 2025-12-24
**Status**: Completed

## Entity Models

### User
Represents a registered user of the system, identified by unique email.

- **id**: String (Primary Key, provided by Better Auth)
- **email**: String (Unique, provided by Better Auth)
- **name**: String (provided by Better Auth)
- **created_at**: Timestamp (provided by Better Auth)

*Note: User entity is managed by Better Auth system, not implemented directly in our application.*

### Task
Represents a todo item with title (required, 1-200 chars), description (optional), completion status (boolean), owner (user), and timestamps.

- **id**: Integer (Primary Key, Auto-increment)
- **user_id**: String (Foreign Key to User, required)
- **title**: String (1-200 characters, required)
- **description**: Text (optional, nullable)
- **completed**: Boolean (default: false)
- **created_at**: Timestamp (default: now)
- **updated_at**: Timestamp (default: now, updates on change)

## Relationships

- **User → Task**: One-to-Many (One user can have many tasks)
- **Constraint**: A task belongs to exactly one user

## Validation Rules

### Task Validation
- **Title**: Required, 1-200 characters
- **Description**: Optional, nullable, any length
- **Completed**: Required, boolean value
- **User ID**: Required, must match an existing user

## State Transitions

### Task State Transitions
- **Creation**: New task starts with `completed = false`
- **Completion**: `completed` changes from `false` to `true`
- **Reversion**: `completed` changes from `true` to `false`
- **Deletion**: Task is removed from the system

## Indexes

- **tasks.user_id**: Index on user_id for efficient user-specific queries
- **tasks.completed**: Index on completed status for filtering completed tasks