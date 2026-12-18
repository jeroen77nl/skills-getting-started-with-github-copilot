import copy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture(autouse=True)
def activities(monkeypatch):
    """Give each test its own copy of the in-memory activities data."""
    fresh_activities = copy.deepcopy(app_module.activities)
    monkeypatch.setattr(app_module, "activities", fresh_activities)
    return fresh_activities


@pytest.fixture
def client():
    return TestClient(app_module.app)
