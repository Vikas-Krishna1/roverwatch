import shutil

import pytest
from fastapi.testclient import TestClient
from sqlmodel import create_engine

import app.main as main_module


@pytest.fixture(autouse=True)
def isolate_database(tmp_path, monkeypatch):
    source_db = "roverwatch.db"
    test_db = tmp_path / "test_roverwatch.db"

    shutil.copyfile(source_db, test_db)

    test_engine = create_engine(
        f"sqlite:///{test_db}",
    )

    monkeypatch.setattr(main_module, "engine", test_engine)

    yield

    test_engine.dispose()


@pytest.fixture
def client():
    return TestClient(main_module.app)