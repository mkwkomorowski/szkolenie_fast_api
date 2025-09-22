from fastapi.testclient import TestClient

from api.main import app

with TestClient(app) as client:
    # Get /tasks
    resp = client.get("/tasks")
    assert resp.status_code == 200, "Invalid response status code for GET /tasks"
    resp_json = resp.json()
    assert "result" in resp_json.keys(), "GET /tasks should return a JSON with 'result' key"

    # POST /tasks
    payload = {"description": "opis", "is_completed": True, "priority": 2}
    resp = client.post("/tasks", json=payload)
    assert resp.status_code in (200, 201), "Invalid response status code for POST /tasks"
    resp_json = resp.json()
    assert "message" in resp_json.keys() and "details" in resp_json.keys(), "Invalid response  - no required keys"
    assert isinstance(resp_json["details"], dict), "Invalid response"

    # GET /tasks/{task_id}
    resp = client.get("/tasks/1")
    assert resp.status_code == 200, "Invalid status code on /tasks/1"
    resp_json = resp.json()
    assert "id" in resp_json['result'].keys() and "description" in resp_json['result'].keys()
    resp = client.get("/tasks/5")
    assert resp.status_code == 404, "Invalid status code on /tasks/50"
    resp_json = resp.json()
    assert "error" in resp_json['detail'].keys()

    # DELETE /tasks/1
    resp = client.delete("/tasks/1")
    assert resp.status_code == 204, "Invalid status code on /tasks/1"

    # UPDATE /tasks/2
    payload = {"description": "opis updated", "is_completed": True, "priority": 2}
    resp = client.put("/tasks/2", json=payload)
    assert resp.status_code == 200, "Invalid status code on /tasks/2"
    resp_json = resp.json()
    assert resp_json['new_value']['description'] == payload['description'], "opis updated"







