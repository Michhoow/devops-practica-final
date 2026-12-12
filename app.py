import os

from flask import Flask, jsonify

app = Flask(__name__)

MENSAJE = "¡Hola Mundo!"


def saludar(nombre=None):
    """Devuelve el saludo de la app. Si se pasa un nombre, saluda a esa persona."""
    if nombre:
        return f"¡Hola, {nombre.strip().title()}!"
    return MENSAJE


@app.route("/")
def inicio():
    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="utf-8">
        <title>Hola Mundo - DevOps</title>
        <style>
            body {{ font-family: Segoe UI, sans-serif; background: #0f172a; color: #e2e8f0;
                   display: flex; flex-direction: column; align-items: center;
                   justify-content: center; height: 100vh; margin: 0; text-align: center; }}
            h1 {{ font-size: 3rem; margin: 0; color: #38bdf8; }}
            p  {{ color: #94a3b8; }}
        </style>
    </head>
    <body>
        <h1>{saludar()} 🚀</h1>
        <p>Práctica final DevOps · Python (Flask) en Docker</p>
        <p>Pruebas → Docker Hub → Render, automatizado con GitHub Actions</p>
    </body>
    </html>
    """


@app.route("/api/saludo")
@app.route("/api/saludo/<nombre>")
def api_saludo(nombre=None):
    return jsonify(mensaje=saludar(nombre))


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
