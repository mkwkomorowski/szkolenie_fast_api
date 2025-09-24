import pytest
import httpx
import sqlalchemy
import psycopg
from fastapi.testclient import TestClient

from api.main import app


@pytest.fixture()
def client():
    with TestClient(app) as client:
        yield client



def test_get_tasks(client: TestClient):
    resp = client.get('/tasks')
    assert resp.status_code == 200, "Invalid response status code for GET /tasks"

def test_get_tasks_response_format(client: TestClient):
    resp = client.get('/tasks')
    resp_json = resp.json()
    assert isinstance(resp_json, dict), "Invalid response response format for GET /tasks"
    assert "result" in resp_json, "Invalid response status code for GET /tasks"
    assert isinstance(resp_json["result"], list), "Invalid response response format for GET /tasks"


def test_query_param_is_completed(client: TestClient):
    resp = client.get('/tasks', params={"is_completed": True})
    resp_json = resp.json()
    assert isinstance(resp_json, dict), "Invalid response response format for GET /tasks"
    assert all([task['is_completed'] is True for task in resp_json["result"]])


def test_query_param_priority(client: TestClient):
    resp = client.get('/tasks', params={"min_priority": 2, 'max_priority': 4})
    resp_json = resp.json()
    assert all([2 <= task['priority'] <= 4 for task in resp_json["result"]])




