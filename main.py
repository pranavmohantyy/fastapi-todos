from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean, TIMESTAMP
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic import BaseModel
from alembic import command
from alembic.config import Config
import time

app = FastAPI(
    title="Todo API",
    description="A simple API to manage todos",
    version="1.0"
)

app.add_middleware(CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)

class TodoCreate(BaseModel):
    title: str

class TodoUpdate(BaseModel):
    title: str = None
    completed: bool = None

@app.post("/todos/")
async def create_todo(todo: TodoCreate):
    new_todo = Todo(title=todo.title)
    # save to db
    return new_todo

@app.get("/todos/{todo_id}")
async def read_todo(todo_id: int):
    # get from db
    return todo

@app.put("/todos/{todo_id}")
async def update_todo(todo_id: int, todo: TodoUpdate):
    # update in db
    return updated_todo

@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    # delete from db
    return {"message": "Todo deleted"}

@app.delete("/todos/bulk")
async def delete_todos(todo_ids: list[int]):
    # delete multiple todos from db
    return {"message": "Todos deleted"}
