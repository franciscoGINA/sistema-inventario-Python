import sqlite3
import os
from tkinter import messagebox

RUTA_BD = "inventario.db"

# ======================================================
# CREAR BASE DE DATOS Y TABLAS
# ======================================================

def inicializar_bd():

    conn = sqlite3.connect(RUTA_BD)

    cursor = conn.cursor()

    # ======================================================
    # TABLA USUARIOS
    # ======================================================

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS usuarios(

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            correo TEXT UNIQUE,
            password TEXT NOT NULL

        )

    """)

    # ======================================================
    # TABLA ARTÍCULOS
    # ======================================================

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS articulos(

            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            proveedor TEXT NOT NULL,
            precio REAL NOT NULL

        )

    """)

    # ======================================================
    # USUARIO ADMIN
    # ======================================================

    cursor.execute("""

        INSERT OR IGNORE INTO usuarios(
            id,
            username,
            correo,
            password
        )

        VALUES (1, 'admin', 'admin@inventario.cl', '1234')

    """)

    conn.commit()

    return conn

# ======================================================
# CONECTAR
# ======================================================

def conectar_db():

    try:

        conexion = inicializar_bd()

        return conexion

    except Exception as e:

        messagebox.showerror(
            "Error Conexión",
            str(e)
        )

        return None

# ======================================================
# CERRAR
# ======================================================

def cerrar_db(conexion):

    if conexion:

        conexion.close()