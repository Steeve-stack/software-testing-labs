import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert set(data.keys()) == {"userId", "id", "title", "body"}


def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    assert response.status_code == 200
    assert len(response.json()) == 100


def test_get_missing_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/99999", timeout=10)
    assert response.status_code == 404


def test_create_post():
    payload = {"title": "My title", "body": "My body", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "My title"
    assert "id" in data


def test_update_post():
    payload = {"id": 1, "title": "Updated", "body": "New body", "userId": 1}
    response = requests.put(f"{BASE_URL}/posts/1", json=payload, timeout=10)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"


def test_delete_post():
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200