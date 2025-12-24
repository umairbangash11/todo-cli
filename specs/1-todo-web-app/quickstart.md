# Quickstart Guide: Todo Web Application

**Feature**: Todo Web Application
**Date**: 2025-12-24

## Getting Started

This guide will help you set up and run the Todo Web Application for development.

## Prerequisites

- Node.js (v18 or higher)
- Python (v3.11 or higher)
- pnpm or npm
- PostgreSQL (or access to Neon Serverless PostgreSQL)

## Environment Setup

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file with the following variables:
   ```env
   DATABASE_URL=your_neon_postgresql_connection_string
   BETTER_AUTH_SECRET=your_jwt_secret_key
   ```

5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   pnpm install
   # or
   npm install
   ```

3. Create a `.env.local` file with the following variables:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
   ```

4. Run the development server:
   ```bash
   pnpm dev
   # or
   npm run dev
   ```

## Running the Application

1. Start the backend server (FastAPI):
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. In a separate terminal, start the frontend (Next.js):
   ```bash
   cd frontend
   npm run dev
   ```

3. Open your browser to `http://localhost:3000` to access the application.

## API Endpoints

The backend API is available at `http://localhost:8000/api/{user_id}` with the following endpoints:

- `GET /tasks` - List all tasks for a user
- `POST /tasks` - Create a new task
- `GET /tasks/{id}` - Get task details
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task
- `PATCH /tasks/{id}/complete` - Toggle task completion status

## Authentication

The application uses JWT-based authentication via Better Auth. Users must be registered and logged in to access task management features.

## Database Migrations

When you make changes to the data model, you'll need to run database migrations:

```bash
cd backend
# Run migrations
python -m alembic upgrade head
# Create new migration
python -m alembic revision --autogenerate -m "description of changes"
```