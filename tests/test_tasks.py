import pytest


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _create_task(client, title="Buy milk", description=None, status="pending"):
    payload = {"title": title}
    if description is not None:
        payload["description"] = description
    if status is not None:
        payload["status"] = status
    return client.post("/tasks/", json=payload)


# ---------------------------------------------------------------------------
# POST /tasks/ — create task
# ---------------------------------------------------------------------------

class TestCreateTask:
    def test_create_task_returns_201(self, client):
        resp = _create_task(client, title="Buy milk")
        assert resp.status_code == 201

    def test_create_task_response_shape(self, client):
        resp = _create_task(client, title="Buy milk", description="From the store")
        data = resp.json()
        assert data["title"] == "Buy milk"
        assert data["description"] == "From the store"
        assert data["status"] == "pending"
        assert "id" in data
        assert "created_at" in data

    def test_create_task_default_status_is_pending(self, client):
        resp = client.post("/tasks/", json={"title": "No status given"})
        assert resp.json()["status"] == "pending"

    def test_create_task_with_completed_status(self, client):
        resp = _create_task(client, title="Done thing", status="completed")
        assert resp.json()["status"] == "completed"

    def test_create_task_missing_title_returns_422(self, client):
        resp = client.post("/tasks/", json={"description": "No title"})
        assert resp.status_code == 422

    def test_create_task_invalid_status_returns_422(self, client):
        resp = client.post("/tasks/", json={"title": "Bad", "status": "unknown"})
        assert resp.status_code == 422

    def test_create_task_empty_body_returns_422(self, client):
        resp = client.post("/tasks/", json={})
        assert resp.status_code == 422

    def test_create_task_description_optional(self, client):
        resp = client.post("/tasks/", json={"title": "No desc"})
        assert resp.status_code == 201
        assert resp.json()["description"] is None


# ---------------------------------------------------------------------------
# GET /tasks/ — list tasks
# ---------------------------------------------------------------------------

class TestListTasks:
    def test_list_tasks_empty(self, client):
        resp = client.get("/tasks/")
        assert resp.status_code == 200
        assert resp.json() == []

    def test_list_tasks_returns_all(self, client):
        _create_task(client, title="Task 1")
        _create_task(client, title="Task 2")
        resp = client.get("/tasks/")
        assert resp.status_code == 200
        assert len(resp.json()) == 2

    def test_list_tasks_filter_by_pending(self, client):
        _create_task(client, title="Pending task", status="pending")
        _create_task(client, title="Completed task", status="completed")
        resp = client.get("/tasks/?status=pending")
        assert resp.status_code == 200
        results = resp.json()
        assert len(results) == 1
        assert results[0]["status"] == "pending"

    def test_list_tasks_filter_by_completed(self, client):
        _create_task(client, title="Pending task", status="pending")
        _create_task(client, title="Completed task", status="completed")
        resp = client.get("/tasks/?status=completed")
        assert resp.status_code == 200
        results = resp.json()
        assert len(results) == 1
        assert results[0]["status"] == "completed"

    def test_list_tasks_filter_invalid_status_returns_422(self, client):
        resp = client.get("/tasks/?status=invalid")
        assert resp.status_code == 422

    def test_list_tasks_filter_returns_empty_when_no_match(self, client):
        _create_task(client, title="Pending task", status="pending")
        resp = client.get("/tasks/?status=completed")
        assert resp.json() == []


# ---------------------------------------------------------------------------
# GET /tasks/{id} — get task by id
# ---------------------------------------------------------------------------

class TestGetTask:
    def test_get_task_returns_200(self, client):
        task_id = _create_task(client, title="Find me").json()["id"]
        resp = client.get(f"/tasks/{task_id}")
        assert resp.status_code == 200
        assert resp.json()["id"] == task_id

    def test_get_task_returns_correct_fields(self, client):
        created = _create_task(client, title="Check fields", description="Desc").json()
        resp = client.get(f"/tasks/{created['id']}")
        data = resp.json()
        assert data["title"] == "Check fields"
        assert data["description"] == "Desc"
        assert data["status"] == "pending"

    def test_get_task_not_found_returns_404(self, client):
        resp = client.get("/tasks/99999")
        assert resp.status_code == 404

    def test_get_task_not_found_error_message(self, client):
        resp = client.get("/tasks/99999")
        assert "99999" in resp.json()["detail"]

    def test_get_task_invalid_id_type_returns_422(self, client):
        resp = client.get("/tasks/not-an-int")
        assert resp.status_code == 422


# ---------------------------------------------------------------------------
# PATCH /tasks/{id} — update task
# ---------------------------------------------------------------------------

class TestUpdateTask:
    def test_update_title(self, client):
        task_id = _create_task(client, title="Old title").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={"title": "New title"})
        assert resp.status_code == 200
        assert resp.json()["title"] == "New title"

    def test_update_status(self, client):
        task_id = _create_task(client, title="Task").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={"status": "completed"})
        assert resp.status_code == 200
        assert resp.json()["status"] == "completed"

    def test_update_description(self, client):
        task_id = _create_task(client, title="Task").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={"description": "New desc"})
        assert resp.status_code == 200
        assert resp.json()["description"] == "New desc"

    def test_update_partial_does_not_overwrite_other_fields(self, client):
        task_id = _create_task(client, title="Keep me", description="Stay").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={"status": "completed"})
        data = resp.json()
        assert data["title"] == "Keep me"
        assert data["description"] == "Stay"

    def test_update_all_fields(self, client):
        task_id = _create_task(client, title="Old").json()["id"]
        resp = client.patch(
            f"/tasks/{task_id}",
            json={"title": "New", "description": "Updated", "status": "completed"},
        )
        data = resp.json()
        assert data["title"] == "New"
        assert data["description"] == "Updated"
        assert data["status"] == "completed"

    def test_update_not_found_returns_404(self, client):
        resp = client.patch("/tasks/99999", json={"title": "Ghost"})
        assert resp.status_code == 404

    def test_update_invalid_status_returns_422(self, client):
        task_id = _create_task(client, title="Task").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={"status": "bad_value"})
        assert resp.status_code == 422

    def test_update_empty_body_leaves_task_unchanged(self, client):
        task_id = _create_task(client, title="Unchanged").json()["id"]
        resp = client.patch(f"/tasks/{task_id}", json={})
        assert resp.status_code == 200
        assert resp.json()["title"] == "Unchanged"


# ---------------------------------------------------------------------------
# DELETE /tasks/{id} — delete task
# ---------------------------------------------------------------------------

class TestDeleteTask:
    def test_delete_task_returns_204(self, client):
        task_id = _create_task(client, title="Delete me").json()["id"]
        resp = client.delete(f"/tasks/{task_id}")
        assert resp.status_code == 204

    def test_delete_task_no_body(self, client):
        task_id = _create_task(client, title="Delete me").json()["id"]
        resp = client.delete(f"/tasks/{task_id}")
        assert resp.content == b""

    def test_delete_task_then_get_returns_404(self, client):
        task_id = _create_task(client, title="Gone").json()["id"]
        client.delete(f"/tasks/{task_id}")
        resp = client.get(f"/tasks/{task_id}")
        assert resp.status_code == 404

    def test_delete_task_not_found_returns_404(self, client):
        resp = client.delete("/tasks/99999")
        assert resp.status_code == 404

    def test_delete_removes_only_target_task(self, client):
        id_1 = _create_task(client, title="Keep").json()["id"]
        id_2 = _create_task(client, title="Remove").json()["id"]
        client.delete(f"/tasks/{id_2}")
        resp = client.get("/tasks/")
        ids = [t["id"] for t in resp.json()]
        assert id_1 in ids
        assert id_2 not in ids
