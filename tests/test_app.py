import pytest

from app import app, saludar


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_saludar_sin_nombre():
    assert saludar() == "¡Hola Mundo!"


def test_saludar_con_nombre():
    assert saludar("  michael ") == "¡Hola, Michael!"


def test_pagina_principal(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "¡Hola Mundo!" in respuesta.get_data(as_text=True)


def test_api_saludo(client):
    respuesta = client.get("/api/saludo/itla")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"mensaje": "¡Hola, Itla!"}


def test_health(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"status": "ok"}
