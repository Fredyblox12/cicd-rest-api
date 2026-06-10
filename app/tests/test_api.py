import pytest
from app.main import app, users


@pytest.fixture
def client():
    """Crée un client de test Flask."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        # Remet les users dans l'état initial avant chaque test
        users.clear()
        users.extend([
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
        ])
        yield client


def test_health_check(client):
    """Le endpoint /health doit retourner 200 et status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_get_all_users(client):
    """GET /users doit retourner la liste complète."""
    response = client.get("/users")
    assert response.status_code == 200
    data = response.get_json()
    assert "users" in data
    assert len(data["users"]) == 2


def test_get_user_by_id(client):
    """GET /users/1 doit retourner Alice."""
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"


def test_get_user_not_found(client):
    """GET /users/999 doit retourner 404."""
    response = client.get("/users/999")
    assert response.status_code == 404
    assert "error" in response.get_json()


def test_create_user(client):
    """POST /users doit créer un nouvel utilisateur."""
    payload = {"name": "Charlie", "email": "charlie@example.com"}
    response = client.post("/users", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "Charlie"
    assert data["id"] == 3


def test_create_user_missing_fields(client):
    """POST /users sans email doit retourner 400."""
    response = client.post("/users", json={"name": "Incomplete"})
    assert response.status_code == 400
    assert "error" in response.get_json()
