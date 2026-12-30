
import json

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import crud

from database import engine, get_db
from schemas import TaskCreate, TaskUpdate, TaskResponse

from redis_client import (
    get_cache,
    set_cache,
    delete_cache,
    test_connection
)


# Create SQLite tables
models.Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Task Manager API",
    description="Task Manager using FastAPI, SQLite and Redis Cloud",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Task Manager API",
        "database": "SQLite",
        "cache": "Redis Cloud"
    }


# Redis connection status
@app.get("/redis-status")
def redis_status():
    connected = test_connection()

    return {
        "redis_connected": connected,
        "message": (
            "Redis Cloud connected successfully"
            if connected
            else "Redis Cloud connection failed"
        )
    }


# Get all tasks
@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)):

    cache_key = "all_tasks"

    # Check Redis cache
    cached_tasks = get_cache(cache_key)

    if cached_tasks is not None:
        return json.loads(cached_tasks)

    # Fetch from SQLite if cache misses
    tasks = crud.get_all_tasks(db)

    result = [
        TaskResponse.model_validate(task).model_dump(mode="json")
        for task in tasks
    ]

    # Store in Redis for 60 seconds
    set_cache(
        cache_key,
        json.dumps(result),
        expire=60
    )

    return result


# Get task by ID
@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    cache_key = f"task:{task_id}"

    # Check Redis
    cached_task = get_cache(cache_key)

    if cached_task is not None:
        return json.loads(cached_task)

    # Fetch from SQLite
    task = crud.get_task_by_id(db, task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    result = TaskResponse.model_validate(task).model_dump(mode="json")

    # Store in Redis
    set_cache(
        cache_key,
        json.dumps(result),
        expire=60
    )

    return result


# Create task
@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=201
)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = crud.create_task(db, task)

    # Invalidate task list cache
    delete_cache("all_tasks")

    return new_task


# Update task
@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db)
):

    updated_task = crud.update_task(
        db,
        task_id,
        task_data
    )

    if not updated_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    # Invalidate old cached data
    delete_cache(
        "all_tasks",
        f"task:{task_id}"
    )

    return updated_task


# Delete task
@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    deleted_task = crud.delete_task(db, task_id)

    if not deleted_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    # Invalidate cached data
    delete_cache(
        "all_tasks",
        f"task:{task_id}"
    )

    return {
        "message": "Task deleted successfully",
        "task_id": task_id
    }
