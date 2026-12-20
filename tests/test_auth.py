
def test_register_success(client):
    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "newuser@gmail.com",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test User"
    assert response.json()["email"] == "newuser@gmail.com"


def test_register_duplicate_email(client):
    user = {
        "name": "Test User",
        "email": "duplicate@gmail.com",
        "password": "Test@12345"
    }

    client.post("/auth/register", json=user)

    response = client.post("/auth/register", json=user)

    assert response.status_code == 409


def test_login_success(client):
    client.post(
        "/auth/register",
        json={
            "name": "Login User",
            "email": "login@gmail.com",
            "password": "Test@12345"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "login@gmail.com",
            "password": "Test@12345"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    client.post(
        "/auth/register",
        json={
            "name": "Wrong Password User",
            "email": "wrong@gmail.com",
            "password": "Test@12345"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "wrong@gmail.com",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_auth_me_success(client):
    client.post(
        "/auth/register",
        json={
            "name": "Auth User",
            "email": "auth@gmail.com",
            "password": "Test@12345"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "auth@gmail.com",
            "password": "Test@12345"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "auth@gmail.com"


def test_auth_me_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401
