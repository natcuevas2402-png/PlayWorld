
from flask import Flask, render_template, jsonify, request
from models import (
    iniciar_base_datos,
    obtener_juegos,
    conectar
)

app = Flask(__name__)

iniciar_base_datos()


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/api/juegos")
def api_juegos():
    return jsonify(obtener_juegos())


@app.route("/api/usuarios", methods=["POST"])
def crear_usuario():
    datos = request.get_json(silent=True) or {}
    nombre = datos.get("nombre", "").strip()

    if not nombre or len(nombre) > 30:
        return jsonify({"error": "Nombre inválido"}), 400

    conexion = conectar()

    try:
        conexion.execute(
            "INSERT INTO usuarios (nombre) VALUES (?)",
            (nombre,)
        )
        conexion.commit()

        usuario = conexion.execute(
            "SELECT * FROM usuarios WHERE nombre = ?",
            (nombre,)
        ).fetchone()

        return jsonify(dict(usuario)), 201

    except Exception:
        return jsonify({"error": "Ese usuario ya existe"}), 409

    finally:
        conexion.close()


@app.route("/api/puntuaciones", methods=["POST"])
def api_puntuaciones():
    datos = request.get_json(silent=True) or {}

    try:
        usuario_id = int(datos["usuario_id"])
        juego_id = int(datos["juego_id"])
        puntos = int(datos["puntos"])

        if puntos < 0:
            raise ValueError()

    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Datos inválidos"}), 400

    conexion = conectar()

    try:
        usuario = conexion.execute(
            "SELECT id FROM usuarios WHERE id = ?",
            (usuario_id,)
        ).fetchone()

        juego = conexion.execute(
            "SELECT id FROM juegos WHERE id = ?",
            (juego_id,)
        ).fetchone()

        if not usuario or not juego:
            return jsonify({"error": "Usuario o juego inexistente"}), 404

        conexion.execute("""
            INSERT INTO puntuaciones
            (usuario_id, juego_id, puntos)
            VALUES (?, ?, ?)
        """, (usuario_id, juego_id, puntos))

        conexion.commit()

        return jsonify({"mensaje": "Puntuación guardada"}), 201

    finally:
        conexion.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
