# Todo API

## Overview
A simple API to manage todos with full CRUD functionality.

## Endpoints

### Create Todo
- `POST /todos/`
- Request body: `{ "title": "string" }`
- Response: Todo object

### Read Todo
- `GET /todos/{todo_id}`
- Response: Todo object

### Update Todo
- `PUT /todos/{todo_id}`
- Request body: `{ "title": "string", "completed": boolean }`
- Response: Updated Todo object

### Delete Todo
- `DELETE /todos/{todo_id}`
- Response: `{ "message": "Todo deleted" }`

### Bulk Delete Todos
- `DELETE /todos/bulk`
- Request body: `{ "ids": [1, 2, 3] }`
- Response: `{ "message": "Todos deleted" }`
