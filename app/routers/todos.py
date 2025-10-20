from fastapi import APIRouter, Depends, HTTPException, Query, Path
from typing import Union
from .auth import oauth2_scheme
from ..models.todo import SessionDep, Todo
from sqlmodel import select

router = APIRouter()

@router.get(
    "/todos/",
    tags=["todos"],
    summary="Get all todos",
    description="Return an array of all todos",
    response_description="An array of all todos",
)
async def get_todos(
    session: SessionDep,
    _: str = Depends(oauth2_scheme),
):
    todos = session.exec(select(Todo).offset(0).limit(100)).all()
    return todos

@router.get(
    "/todos/{todo_id}",
    tags=["todos"],
    summary="Get a specific todo",
    description="Return a specific todo",
    response_description="A todo",
)
async def get_todo(
    session: SessionDep,
    todo_id: int = Path(title="The ID of the todo to get"),
    _: str = Depends(oauth2_scheme),
):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.get(
    "/todos/search/",
    tags=["todos"],
    summary="Search todos with keyword search",
    description="Return matched todos",
    response_description="An array of matched todos",
)
async def search_todos(
    session: SessionDep,
    query: str = Query(min_length=2, max_length=50),
    _: str = Depends(oauth2_scheme),
):
    todos = session.exec(select(Todo).where(Todo.title == query)).all()
    print(todos)
    return todos

@router.post(
    "/todos/",
    tags=["todos"],
    summary="Create a new todo",
    description="Create a new todo",
    response_description="Created todo",
)
async def create_todo(
    todo: Todo, session: SessionDep,
    _: str = Depends(oauth2_scheme),
) -> Todo:
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@router.put(
    "/todo/{todo_id}",
    tags=["todos"],
    summary="Update a todo",
    description="Update a todo",
    response_description="Updated todo",
)
async def update_todo(
    session: SessionDep,
    todo_id: int = Path(title="The ID of the todo to update"),
    todo: Union[Todo, None] = None,
    _: str = Depends(oauth2_scheme),
):
    t = session.get(Todo, todo_id)
    if not t:
        raise HTTPException(status_code=404, detail="Todo not found")
    if not todo:
        raise HTTPException(400, detail="Invalid request")
    todo_data = todo.model_dump(exclude_unset=True)
    for key, value in todo_data.items():
        setattr(t, key, value)
    session.add(t)
    session.commit()
    session.refresh(t)
    return todo

@router.delete(
    "/todo/{todo_id}",
    tags=["todos"],
    summary="Delete a todo",
    description="Delete a todo",
    response_description="Deleted todo",
)
def delete_todo(
    session: SessionDep,
    todo_id: int = Path(title="The ID of the todo to delete"),
    _: str = Depends(oauth2_scheme),
):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(todo)
    session.commit()
    return { "ok": True }
