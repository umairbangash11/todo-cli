from fastapi import APIRouter, Depends, HTTPException, status, Path
from typing import List, Optional
from sqlmodel import Session, select
from models.task import Task
from database.database import get_session
from api.auth import get_current_user
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from datetime import datetime
import os
from dotenv import load_dotenv


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    # Do not include id, user_id, created_at, or updated_at for creation

# Load environment variables
load_dotenv()

# Initialize router
router = APIRouter()

# Security scheme
security = HTTPBearer()


class TaskUpdate(BaseModel):
    title: str = None
    description: str = None
    completed: bool = None
    # Do not include id, user_id, created_at, or updated_at for updates


@router.get("/{user_id}/tasks", response_model=List[Task])
async def get_tasks(
    user_id: str,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Query tasks for the authenticated user
    statement = select(Task).where(Task.user_id == user_id)
    tasks = session.exec(statement).all()
    return tasks


@router.post("/{user_id}/tasks", response_model=Task)
async def create_task(
    user_id: str,
    task_create: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Create a new Task instance from the validated TaskCreate data
    task = Task(
        title=task_create.title,
        description=task_create.description,
        completed=task_create.completed,
        user_id=user_id  # Set user_id from the URL parameter
    )

    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.get("/{user_id}/tasks/{id}", response_model=Task)
async def get_task(
    user_id: str,
    id: int = Path(..., ge=1),
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Get the specific task
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the authenticated user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    return task


@router.put("/{user_id}/tasks/{id}", response_model=Task)
async def update_task(
    user_id: str,
    id: int = Path(..., ge=1),
    *,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Get the existing task
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the authenticated user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Update the task with only allowed fields (title, description, completed)
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.completed is not None:
        task.completed = task_update.completed

    # Update the updated_at timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.delete("/{user_id}/tasks/{id}")
async def delete_task(
    user_id: str,
    id: int = Path(..., ge=1),
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Get the task to delete
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the authenticated user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Delete the task
    session.delete(task)
    session.commit()
    return {"message": "Task deleted successfully"}


@router.patch("/{user_id}/tasks/{id}/complete")
async def toggle_task_completion(
    user_id: str,
    id: int = Path(..., ge=1),
    current_user: dict = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    # Verify that the user_id in the URL matches the user_id from the JWT
    if current_user.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Get the task to toggle
    task = session.get(Task, id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Verify that the task belongs to the authenticated user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID mismatch"
        )

    # Toggle the completion status
    task.completed = not task.completed
    task.updated_at = datetime.utcnow()
    session.add(task)
    session.commit()
    session.refresh(task)
    return task