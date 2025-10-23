from fastapi.testclient import TestClient
from sqlmodel import Session
from app.models.todo import Todo

def test_get_all_todos(session: Session, client: TestClient):
    todo1 = Todo(title="test1", content="content of test1")
    todo2 = Todo(title="test2", content="content of test2")
    session.add(todo1)
    session.add(todo2)
    session.commit()

    res = client.get("/todos/")
    assert res.status_code == 200

    data = res.json()
    assert data[0]["title"] == "test1"
    assert data[0]["content"] == "content of test1"
    assert data[1]["title"] == "test2"
    assert data[1]["content"] == "content of test2"

def test_get_single_todo(session: Session, client: TestClient):
    todo = Todo(title="test", content="content of test")
    session.add(todo)
    session.commit()
    res = client.get("/todos/1")
    assert res.status_code == 200

    data = res.json()
    assert data["title"] == "test"
    assert data["content"] == "content of test"

def test_create_todo(session: Session, client: TestClient):
    res = client.post("/todos")
