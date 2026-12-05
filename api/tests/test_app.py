import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from app import app


def test_health_endpoint():
    cliente = app.test_client()
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 404
    datos = respuesta.get_json()
    assert datos["status"] == "ok"


def test_obtener_todos_los_documentos():
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert isinstance(datos, list)
    assert len(datos) == 4


def test_filtrar_documentos_por_categoria():
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos?categoria=Normativa")
    assert respuesta.status_code == 200
    datos = respuesta.get_json()
    assert len(datos) == 1
    assert datos[0]["codigo"] == "DOC-001"
