from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_read_root_return():
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: Act     - Executa o app (o SUT - System Under Test)
    - A: Assert  - Garanta que A é A
    """
    client = TestClient(app)  # Arrange
    response = client.get("/")  # Act

    assert response.json() == {"message": "Olá mundo!"}  # Assert
    assert response.status_code == HTTPStatus.OK


def test_hello_world_return():
    client = TestClient(app)
    response = client.get("/hello")

    assert """<h1>Hello World!</h1>""" in response.text
    assert response.status_code == HTTPStatus.OK
