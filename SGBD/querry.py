from SGBD.conexion import conectar_db, cerrar_db
import sqlite3

#**** FUNCIONES DE CONSULTA A LA BASE DE DATOS ****

def agregar_articulo(datos):
    conexion = conectar_db()
    if not conexion:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO articulos (id, nombre, cantidad, proveedor, precio) 
            VALUES (?, ?, ?, ?, ?)
        """, (
            datos.get("ID"), 
            datos.get("Nombre"), 
            datos.get("Cantidad"),
            datos.get("Proveedor"), 
            datos.get("Precio")
        ))
        conexion.commit()
        return True
    except Exception as e:
        print(f"Error al agregar: {e}")
        return False
    finally:
        cerrar_db(conexion)

def listar_articulos():
    conexion = conectar_db()
    if not conexion:
        return []
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM articulos")
        articulos = cursor.fetchall()
        return articulos
    except:
        return []
    finally:
        cerrar_db(conexion)

def eliminar_articulo(id):
    try:
        conexion = conectar_db()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM articulos WHERE id=?", (id,))
        conexion.commit()
        filas_afectadas = cursor.rowcount
        return filas_afectadas > 0
    except Exception as e:
        print(f"Error al eliminar: {e}")
        return False
    finally:
        cerrar_db(conexion)

def modificar_articulo(id, datos):
    try:
        conexion = conectar_db()
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE articulos
            SET nombre=?, cantidad=?, proveedor=?, precio=? WHERE id=?
        """, (
            datos.get("Nombre"), 
            datos.get("Cantidad"),
            datos.get("Proveedor"), 
            datos.get("Precio"), 
            id
        ))
        conexion.commit()
        filas_actualizadas = cursor.rowcount
        return filas_actualizadas > 0
    except Exception as e:
        print(f"Error al actualizar: {e}")
        return False
    finally:
        cerrar_db(conexion)

def verificar_usuario(username, password):
    conexion = conectar_db()
    if not conexion:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id FROM usuarios WHERE username = ? AND password = ?", 
                       (username, password))
        resultado = cursor.fetchone()
        return resultado is not None
    except sqlite3.Error as e:
        print(f"Error en login: {e}")
        return False
    finally:
        conexion.close()

def registrar_usuario(username, email, password):
    conexion = conectar_db()
    if not conexion:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id FROM usuarios WHERE username = ?", (username,))
        if cursor.fetchone():
            return False
        
        cursor.execute("INSERT INTO usuarios (username, correo, password) VALUES (?, ?, ?)", 
                       (username, email, password))
        conexion.commit()
        return True
    except sqlite3.Error as e:
        print(f"Error en registro: {e}")
        return False
    finally:
        conexion.close()