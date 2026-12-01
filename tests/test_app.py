from http import HTTPStatus


def test_read_root_return(client):
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: Act     - Executa o app (o SUT - System Under Test)
    - A: Assert  - Garanta que A é A
    """
    # client = TestClient(app)  # Arrange
    response = client.get("/")  # Act

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"message": "Olá mundo!"}  # Assert


def test_hello_world_return(client):
    response = client.get("/hello")

    assert response.status_code == HTTPStatus.OK
    assert """<h1>Hello World!</h1>""" in response.text


def test_create_user(client):
    response = client.post(
        "/users/",
        json={
            "username": "Bob",
            "email": "bob@example.com",
            "password": "secret",
        },
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        "id": 1,
        "username": "Bob",
        "email": "bob@example.com",
    }


def test_read_users(client):
    response = client.get("/users/")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "users": [
            {
                "id": 1,
                "username": "Bob",
                "email": "bob@example.com",
            }
        ]
    }


def test_read_user(client):
    response = client.get("/users/1")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "id": 1,
        "username": "Bob",
        "email": "bob@example.com",
    }


def test_user_not_found(client):
    response = client.get("/users/2")

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "User not found!"}


def test_update_user(client):
    response = client.put(
        "/users/1",
        json={
            "username": "Allison",
            "email": "allison@example.com",
            "password": "secret",
        },
    )
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "id": 1,
        "username": "Allison",
        "email": "allison@example.com",
    }


def test_not_found_user_to_update(client):
    response = client.put(
        "/users/2",
        json={
            "username": "Allison",
            "email": "allison@example.com",
            "password": "secret",
        },
    )
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "User not found!"}


def teste_delete_user(client):
    response = client.delete("/users/1")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "id": 1,
        "username": "Allison",
        "email": "allison@example.com",
    }


def teste_user_not_found_to_delete(client):
    response = client.delete("/users/2")
    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {"detail": "User not found!"}
