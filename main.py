from fastapi import FastAPI, HTTPException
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

@app.get("/todos", response_model=list[TodoResponse])
def get_todos(skip: int = 0, limit: int = 20):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM todos LIMIT ? OFFSET ?", (limit, skip))
    todos = cursor.fetchall()
    db.close()
    return [TodoResponse(id=row[0], title=row[1], description=row[2], completed=row[3], created_at=row[4]) for row in todos]

@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoCreate):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    cursor.execute("INSERT INTO todos (title, description, completed) VALUES (?, ?, ?) RETURNING id", (todo.title, todo.description, False))
    todo_id = cursor.fetchone()[0]
    db.commit()
    db.close()
    return TodoResponse(id=todo_id, title=todo.title, description=todo.description, completed=False, created_at='')

@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo: TodoUpdate):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    query = "UPDATE todos SET "
    params = []
    if todo.title is not None:
        query += "title = ?, "
        params.append(todo.title)
    if todo.description is not None:
        query += "description = ?, "
        params.append(todo.description)
    if todo.completed is not None:
        query += "completed = ?, "
        params.append(todo.completed)
    query = query.rstrip(", ") + " WHERE id = ?"
    params.append(todo_id)
    cursor.execute(query, params)
    db.commit()
    db.close()
    return get_todo(todo_id)

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    cursor.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    db.commit()
    db.close()
    return {"message": "Todo deleted"}

@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    db = sqlite3.connect("todos.db")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM todos WHERE id = ?", (todo_id,))
    row = cursor.fetchone()
    db.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return TodoResponse(id=row[0], title=row[1], description=row[2], completed=row[3], created_at=row[4])