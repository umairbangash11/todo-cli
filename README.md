# Todo Web Application

This is a full-stack Todo web application with authentication and task management capabilities. The application consists of a backend API built with FastAPI and a frontend built with Next.js.

## Features

- User authentication (signup/login)
- Task management (create, read, update, delete, mark as complete)
- JWT-based authentication
- Data isolation (users can only access their own tasks)
- Responsive UI

## Tech Stack

- **Backend**: FastAPI, SQLModel, PostgreSQL
- **Frontend**: Next.js 14+, React, TypeScript
- **Authentication**: JWT tokens
- **Database**: Neon Serverless PostgreSQL
- **Styling**: Tailwind CSS

## Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL (or access to Neon Serverless PostgreSQL)

## Backend Setup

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

4. Create a `.env` file in the backend directory with the following variables:
   ```env
   DATABASE_URL=your_neon_postgresql_connection_string
   BETTER_AUTH_SECRET=your_jwt_secret_key
   ```

5. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

The backend will be available at `http://localhost:8000`.

## Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file in the frontend directory with the following variables:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:3000`.

## API Endpoints

The backend API is available at `http://localhost:8000/api` with the following endpoints:

### Authentication
- `POST /api/auth/signup` - Create a new user account
- `POST /api/auth/login` - Login and get JWT tokens

### Task Management
- `GET /api/{user_id}/tasks` - List all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `GET /api/{user_id}/tasks/{id}` - Get details of a specific task
- `PUT /api/{user_id}/tasks/{id}` - Update a specific task
- `DELETE /api/{user_id}/tasks/{id}` - Delete a specific task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion status

## Security

- All task endpoints require a valid JWT token in the Authorization header
- The user_id in the URL must match the user_id in the JWT token
- Users can only access their own tasks

## Development

The application follows a spec-driven development approach. All functionality is defined in specifications before implementation.