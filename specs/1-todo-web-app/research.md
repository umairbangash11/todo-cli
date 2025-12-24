# Research: Todo Web Application

**Feature**: Todo Web Application
**Date**: 2025-12-24
**Status**: Completed

## Research Summary

This document captures the research and decisions made during the planning phase for the Todo Web Application.

## Technology Decisions

### Backend Stack
- **Framework**: FastAPI - Modern, fast (high-performance) web framework for building APIs with Python 3.7+ based on standard Python type hints.
- **Database ORM**: SQLModel - SQL databases in Python, with a focus on simplicity, compatibility, and powering APIs.
- **Database**: Neon Serverless PostgreSQL - Serverless PostgreSQL with auto-pause, instant spin-up, and branch/clone functionality.
- **Authentication**: Better Auth - Authentication solution with JWT support for Next.js applications.

### Frontend Stack
- **Framework**: Next.js 14+ with App Router - React-based framework with file-based routing and server-side rendering capabilities.
- **Styling**: Tailwind CSS - Utility-first CSS framework for responsive design.

## Architecture Decisions

### Backend Architecture
- **API Design**: RESTful API with JWT-based authentication
- **Security**: JWT validation middleware to ensure user isolation
- **Database Access**: SQLModel for type-safe database operations
- **Statelessness**: Backend remains stateless, relying on JWT for authentication

### Frontend Architecture
- **Authentication Flow**: Better Auth integration for user signup/signin
- **API Communication**: Typed API client with automatic JWT attachment
- **UI Framework**: Component-based architecture with responsive design

## API Contract Design

Based on the feature specification, the following endpoints will be implemented:

### Task Management Endpoints
- `GET /api/{user_id}/tasks` - List all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get task details
- `PUT /api/{user_id}/tasks/{id}` - Update a task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion status

### Authentication Requirements
- All endpoints require a valid JWT token in the Authorization header
- The user_id in the URL must match the user_id in the JWT token
- Mismatched user_id results in 403 Forbidden response

## Database Schema

### Tasks Table
- `id`: Integer (Primary Key, Auto-increment)
- `user_id`: String (Foreign Key to users table, managed by Better Auth)
- `title`: String (1-200 characters, required)
- `description`: Text (nullable)
- `completed`: Boolean (default: false)
- `created_at`: Timestamp (default: now)
- `updated_at`: Timestamp (default: now, updates on change)

### Indexes
- Index on `user_id` for efficient user-specific queries
- Index on `completed` for filtering completed tasks

## Security Considerations

### JWT Implementation
- Short-lived access tokens (15 minutes) with refresh tokens (7 days)
- Token verification on every request
- User identity derived exclusively from JWT token contents
- Strict validation that URL user_id matches JWT user_id

### Data Isolation
- All database queries filtered by authenticated user ID
- No direct access to other users' tasks
- 403 Forbidden responses for unauthorized access attempts

## Error Handling

### HTTP Status Codes
- 401 Unauthorized - Missing or invalid JWT token
- 403 Forbidden - JWT valid but user_id mismatch
- 404 Not Found - Requested resource does not exist
- 422 Unprocessable Entity - Invalid input data

### Error Response Format
- Simple JSON format with status and message
- Consistent and descriptive error messages
- No sensitive information exposed in error responses