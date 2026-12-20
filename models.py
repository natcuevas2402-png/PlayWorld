
import sqlite3
import os

DATABASE = os.path.join(
    os.path.dirname(__file__),
    "database",
    "playworld.db"
)

def conectar():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    return conexion


def iniciar_base_datos():
    conexion = conectar()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS juegos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            emoji TEXT NOT NULL,
            tipo TEXT NOT NULL,
            descripcion TEXT
        )
    """)

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS favoritos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            juego_id INTEGER NOT NULL,
            FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
            FOREIGN KEY(juego_id) REFERENCES juegos(id),
            UNIQUE(usuario_id, juego_id)
        )
    """)

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS puntuaciones (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            juego_id INTEGER NOT NULL,
            puntos INTEGER NOT NULL,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(usuario_id) REFERENCES usuarios(id),
            FOREIGN KEY(juego_id) REFERENCES juegos(id)
        )
    """)

    cantidad = conexion.execute(
        "SELECT COUNT(*) FROM juegos"
    ).fetchone()[0]

    if cantidad == 0:
        juegos = [
            ("Carrera Turbo", "Carreras", "🏎️", "carrera", "Carreras arcade"),
            ("Aventura Ninja", "Acción", "🥷", "ninja", "Aventura"),
            ("Fútbol Pro", "Deportes", "⚽", "futbol", "Deportes"),
            ("Memoria Flash", "Puzzle", "🧠", "memoria", "Memoria"),
            ("Space Shooter", "Arcade", "🚀", "espacio", "Espacio"),
            ("Rompe Bloques", "Arcade", "🧱", "bloques", "Bloques"),
            ("Mundo Mágico", "Acción", "🧙", "ninja", "Aventura"),
            ("Moto Extrema", "Carreras", "🏍️", "carrera", "Motocicletas"),
            ("Basket Pro", "Deportes", "🏀", "futbol", "Baloncesto"),
            ("Puzzle Color", "Puzzle", "🧩", "memoria", "Rompecabezas"),
            ("Galaxy War", "Arcade", "👾", "espacio", "Galaxia"),
            ("Pixel Adventure", "Acción", "🎮", "bloques", "Pixel")
        ]

        conexion.executemany("""
            INSERT INTO juegos
            (nombre, categoria, emoji, tipo, descripcion)
            VALUES (?, ?, ?, ?, ?)
        """, juegos)

    conexion.commit()
    conexion.close()


def obtener_juegos():
    conexion = conectar()

    juegos = conexion.execute(
        "SELECT * FROM juegos ORDER BY id"
    ).fetchall()

    conexion.close()

    return [dict(juego) for juego in juegos]


def guardar_puntuacion(usuario_id, juego_id, puntos):
    conexion = conectar()

    conexion.execute("""
        INSERT INTO puntuaciones
        (usuario_id, juego_id, puntos)
        VALUES (?, ?, ?)
    """, (usuario_id, juego_id, puntos))

    conexion.commit()
    conexion.close()
