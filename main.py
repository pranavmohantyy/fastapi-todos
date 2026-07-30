from fastapi import FastAPI
import sqlite3
from pydantic import BaseModel

app = FastAPI()

db = sqlite3.connect("todos.db")
cursor = db.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, description TEXT, completed BOOLEAN, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
db.commit()
db.close()

class TodoCreate(BaseModel):
    title: str
    description: str

class TodoUpdate(BaseModel):
    title: str = None
    description: str = None
    completed: bool = None

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    created_at: str

@app.patch("/todos/{id}")
def update_todo(id: int, todo: TodoUpdate):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    fields = []
    values = []

    if todo.title is not None:
        fields.append("title = ?")
        values.append(todo.title)
    if todo.description is not None:
        fields.append("description = ?")
        values.append(todo.description)
    if todo.completed is not None:
        fields.append("completed = ?")
        values.append(todo.completed)

    if not fields:
        return {"error": "No fields provided for update"}

    query = f'UPDATE todos SET {", ".join(fields)} WHERE id = ?'
    values.append(id)
    cursor.execute(query, values)
    db.commit()
    db.close()

    return {"message": "Todo updated successfully"}