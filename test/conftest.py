import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app.main import app
from fastapi.testclient import TestClient
from app.routers.auth import oauth2_scheme
from sqlmodel import SQLModel, StaticPool, create_engine, Session
from app.models.todo import get_session

def fake_oauth2_scheme():
    return "test-token"


@pytest.fixture(name="client", scope="function")
def client_fixture(session: Session):
    def fake_get_session():
        return session
    client = TestClient(app)
    app.dependency_overrides[oauth2_scheme] = fake_oauth2_scheme
    app.dependency_overrides[get_session] = fake_get_session
    return client

@pytest.fixture(name="session", scope="function")
def session_fixture():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
