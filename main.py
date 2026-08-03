from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean, TIMESTAMP
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic import BaseModel
from alembic import command
from alembic.config import Config
import time

app = FastAPI()

app.add_middleware(CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

requests_counter = {}

@app.middleware("http")
async def rate_limiter(request: Request, call_next):
    client_ip = request.client.host
    current_time = time.time()
    if client_ip not in requests_counter:
        requests_counter[client_ip] = [current_time]
    else:
        requests_counter[client_ip] = [t for t in requests_counter[client_ip] if current_time - t < 60]
    requests_counter[client_ip].append(current_time)
    if len(requests_counter[client_ip]) > 100:
        return JSONResponse(content={"detail": "Too many requests"}, status_code=429)
    response = await call_next(request)
    return response

# Other routes and CRUD operations below...