from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.models.todo import create_db_and_tables
from .routers import todos, auth

@asynccontextmanager
async def lifespan(_: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(todos.router)
app.include_router(auth.router)

@app.get("/")
async def root():
    return { "message": "OK" }
