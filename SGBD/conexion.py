
import sqlite3
import os
from tkinter import messagebox

RUTA_BD = 'inventario.db'

# **FUNCIÓN ÚNICA: CREA BD Y TABLAS SI NO EXISTEN**
def inicializar_bd():
    primera_vez = not os.path.exists(RUTA_BD)
    conn = sqlite3.connect(RUTA_BD)
    cursor = conn.cursor()
    
    # Crea TODAS las tablas de una
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id_articulo INTEGER PRIMARY KEY AUTOINCREMENT,
            Nombre_articulo TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            Fecha_ingreso DATE NOT NULL,
            Proveedor TEXT NOT NULL,
            Categoria TEXT NOT NULL,
            Precio_unitario REAL NOT NULL,
            Descripcion TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            password TEXT NOT NULL
        )
    ''')
    
    if primera_vez:
        # Usuario admin por defecto solo la primera vez
        cursor.execute("INSERT INTO usuarios (username, email, password) VALUES (?, ?, ?)", 
                       ('admin', 'admin@inventario.cl', '1234'))
        conn.commit()
        messagebox.showinfo("BD Creada", "Base de datos y tablas creadas correctamente")
    
    return conn

# **Función para conectar a la base de datos**
def conectar_db():
    try:
        conexion = inicializar_bd()  # Crea todo si no existe, o solo conecta
        return conexion
    except Exception as e:
        messagebox.showerror("Error de Conexión", f"Error: {e}")
        return None

# **Función para cerrar la conexión**
def cerrar_db(conexion):
    if conexion:
        conexion.close()
        # BORRA EL MESSAGEBOX WN, no queremos popup cada vez que cierra
