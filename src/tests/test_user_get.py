import pytest
import json
from fastapi.testclient import TestClient

from api.main import app


@pytest.fixture()
def client():
    with TestClient(app) as client:
        yield client

def create_user_and_get_id(
        client: TestClient,
        username: str,
        password: str,
        is_admin: bool
):
    payload = {"username": username, "password": password,
               "is_admin": is_admin}
    resp = client.post("/users", json=payload)
    new_task_id = resp.json()["details"]["id_number"]
    return new_task_id



def test_get_users_response_code(client: TestClient):
    resp = client.get("/users")
    assert resp.status_code == 200, "Invalid response status code for GET /tasks"


def test_get_user_response_format(client: TestClient):
    resp = client.get("/users")
    resp_json = resp.json()
    assert isinstance(resp_json, dict)
    assert "result" in resp_json
    assert isinstance(resp_json["result"], list)


def test_query_param_is_admin(client: TestClient):
    resp = client.get("/users", params={"is_admin": True})
    resp_json = resp.json()
    assert all([user["is_admin"] for user in resp_json["result"]])

    resp = client.get("/users", params={"is_admin": False})
    resp_json = resp.json()
    assert all([task["is_admin"] is False for task in resp_json["result"]])


def test_query_param_min_password_length(client: TestClient):
    min_password_length = 4
    new_user_id_5ch = create_user_and_get_id(client, "user_a", "12345", True)
    new_user_id_3ch = create_user_and_get_id(client, "user_a", "123", True)

    resp = client.get(f"/users", params={"min_password_length": min_password_length})
    resp_json = resp.json()
    assert new_user_id_5ch in (user["user_id"] for user in resp_json["result"]), "Oh no, there is no such user in filtered result"
    assert new_user_id_3ch not in (user["user_id"] for user in
                               resp_json["result"]), "Oh no, there is such user in filtered result"


def test_query_param_sort_by_username(client: TestClient):
    new_user_name_A = create_user_and_get_id(client, "name_A", "12345", True)
    new_user_name_B = create_user_and_get_id(client, "name_B", "123", True)

    resp = client.get(f"/users", params={"sortByUsername": "asc"})
    resp_json = resp.json()
    name_A_idx = [i for i, d in enumerate(resp_json["result"]) if d.get("username") == "name_A"]
    name_B_idx = [i for i, d in enumerate(resp_json["result"]) if d.get("username") == "name_B"]
    assert min(name_B_idx) > max(name_A_idx)
    resp = client.get(f"/users", params={"sortByUsername": "desc"})
    resp_json = resp.json()
    name_A_idx = [i for i, d in enumerate(resp_json["result"]) if d.get("username") == "name_A"]
    name_B_idx = [i for i, d in enumerate(resp_json["result"]) if d.get("username") == "name_B"]
    assert min(name_B_idx) < max(name_A_idx)
