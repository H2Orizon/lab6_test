
import pytest
import app as app_module


@pytest.fixture
def client():
    app_module.app.config["TESTING"] = True
    app_module.tasks.clear()
    app_module.next_id = 1

    with app_module.app.test_client() as client:
        yield client


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Learn Python"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Learn Python"
    assert response.json["status"] == "pending"


def test_create_task_without_title(client):
    response = client.post("/tasks", json={})

    assert response.status_code == 400


def test_get_all_tasks(client):
    client.post("/tasks", json={"title": "Task 1"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert len(response.json) == 1


def test_get_task_by_id(client):
    client.post("/tasks", json={"title": "Task 1"})

    response = client.get("/tasks/1")

    assert response.status_code == 200
    assert response.json["id"] == 1


def test_get_nonexistent_task(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404


def test_update_task_status(client):
    client.post("/tasks", json={"title": "Task 1"})

    response = client.put(
        "/tasks/1",
        json={"status": "completed"}
    )

    assert response.status_code == 200
    assert response.json["status"] == "completed"


def test_update_with_invalid_status(client):
    client.post("/tasks", json={"title": "Task 1"})

    response = client.put(
        "/tasks/1",
        json={"status": "unknown"}
    )

    assert response.status_code == 400


def test_delete_task(client):
    client.post("/tasks", json={"title": "Task 1"})

    response = client.delete("/tasks/1")

    assert response.status_code == 200
    assert client.get("/tasks/1").status_code == 404

def test_create_task_with_empty_json(client):
    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert response.json["error"] == "Title is required"

def test_create_task_with_invalid_title(client):
    response = client.post(
        "/tasks",
        json={"title": 123}
    )

    assert response.status_code == 400