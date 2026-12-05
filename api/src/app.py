import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS = [
    {
        "id": 1,
        "codigo": "DOC-001",
        "titulo": "Manual de Procedimientos Administrativos",
        "categoria": "Normativa",
        "version": "v2.1",
        "vigente": True
    },
    {
        "id": 2,
        "codigo": "DOC-002",
        "titulo": "Guia de Compras y Adquisiciones Internas",
        "categoria": "Finanzas",
        "version": "v1.4",
        "vigente": True
    },
    {
        "id": 3,
        "codigo": "DOC-003",
        "titulo": "Politica de Seguridad y Respaldo TI",
        "categoria": "Tecnologia",
        "version": "v3.0",
        "vigente": True
    },
    {
        "id": 4,
        "codigo": "DOC-004",
        "titulo": "Reglamento Interno de Orden, Higiene y Seguridad",
        "categoria": "Recursos Humanos",
        "version": "v1.2",
        "vigente": True
    }
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "servicio": "api-catalogo-documentos",
        "entorno": os.getenv("APP_ENV", "local")
    }), 200


@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    categoria = request.args.get("categoria")
    if categoria:
        filtrados = [
            doc for doc in DOCUMENTOS
            if doc["categoria"].lower() == categoria.strip().lower()
        ]
        return jsonify(filtrados), 200
    return jsonify(DOCUMENTOS), 200


if __name__ == "__main__":
    puerto = int(os.getenv("API_PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
