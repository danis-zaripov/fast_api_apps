import sqlite3
import os
from typing import Optional
from contextlib import contextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task Manager API",
    description="API for managing tasks"
)

DATABASE = "/app/data/tasks.db"


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool


def initialize_database():
    os.makedirs("/app/data", exist_ok=True)

    with sqlite3.connect(DATABASE) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                completed INTEGER DEFAULT 0
            )
        """)
        db.commit()


@contextmanager
def database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
    finally:
        connection.close()


@app.on_event("startup")
def on_startup():
    initialize_database()


@app.post("/tasks", response_model=Task, status_code=201)
def add_task(task: TaskCreate):
    with database_connection() as db:
        cursor = db.execute(
            "INSERT INTO tasks (title, description, completed) VALUES (?, ?, ?)",
            (task.title, task.description, int(task.completed))
        )
        db.commit()

        return Task(
            id=cursor.lastrowid,
            title=task.title,
            description=task.description,
            completed=task.completed
        )


@app.get("/tasks", response_model=list[Task])
def list_tasks():
    with database_connection() as db:
        records = db.execute(
            "SELECT * FROM tasks"
        ).fetchall()

        return [
            Task(
                id=record["id"],
                title=record["title"],
                description=record["description"],
                completed=bool(record["completed"])
            )
            for record in records
        ]


@app.get("/tasks/{task_id}", response_model=Task)
def find_task(task_id: int):
    with database_connection() as db:
        record = db.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if record is None:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )

        return Task(
            id=record["id"],
            title=record["title"],
            description=record["description"],
            completed=bool(record["completed"])
        )


@app.put("/tasks/{task_id}", response_model=Task)
def edit_task(task_id: int, task: TaskUpdate):
    with database_connection() as db:
        record = db.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if record is None:
            raise HTTPException(status_code=404, detail="Task not found")

        title = task.title if task.title is not None else record["title"]
        description = (
            task.description
            if task.description is not None
            else record["description"]
        )
        completed = (
            task.completed
            if task.completed is not None
            else bool(record["completed"])
        )

        db.execute(
            """
            UPDATE tasks
            SET title = ?, description = ?, completed = ?
            WHERE id = ?
            """,
            (title, description, int(completed), task_id)
        )
        db.commit()

        return Task(
            id=task_id,
            title=title,
            description=description,
            completed=completed
        )


@app.delete("/tasks/{task_id}", status_code=204)
def remove_task(task_id: int):
    with database_connection() as db:
        result = db.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        db.commit()

        if result.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )

        return None