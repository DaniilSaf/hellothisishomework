import pytest
def test_root_endpoint(client):
    response=client.get("/")
    assert response.status_code==200
    assert response.json()=={"message": "This is the root of the API"}
def test_create_task(client,mock_db):
    payload={
        "title": "Купить молоко",
        "description": "Срок до завтра",
        "status": "pending"
    }
    response = client.post("/tasks/",json=payload)
    assert response.status_code==200
    data=response.json()
    assert data["title"] =="Купить молоко"
    assert "id" in data
def test_read_tasks(client,mock_db):
    response=client.get("/tasks/")
    assert response.status_code==200
def test_read_single_task(client,mock_db):
    response=client.get("/tasks/1")
    assert response.status_code in (200,404)
def test_update_task(client,mock_db):
    payload={
        "title": "Купить молоко (обновлено)",
        "description": "Срочно!",
        "status": "finished",
        "priority": 1
    }
    response=client.put("/tasks/1",json=payload)
    assert response.status_code in (200,404)
def test_delete_task(client,mock_db):
    response=client.delete("/tasks/1")
    assert response.status_code in (200,404)
def test_get_top_tasks(client,mock_db):
    response=client.get("/tasks/top/5")
    assert response.status_code==200
def test_search_tasks(client,mock_db):
    response=client.get("/tasks/search/?query=test")
    assert response.status_code==200
def test_create_task_with_empty_title(client, mock_db):
    payload={
        "title": "",
        "description": "test",
        "status": "pending"
    }
    response=client.post("/tasks/",json=payload)
    assert response.status_code==200