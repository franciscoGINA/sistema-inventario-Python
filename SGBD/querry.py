
from SGBD.conexion import conectar_db, cerrar_db

#********** FUNCIONES DE CONSULTA A LA BASE DE DATOS **********

#*****Función para agregar un nuevo producto a la base de datos*****
def agregar_producto(id, nombre, cantidad, fecha_ingreso, provedor, categoria, precio_unitario, descripcion):
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO productos (id_articulo, Nombre_articulo, cantidad,Fecha_ingreso, Provedor, Categoria, Precio_unitario, Descripcion) VALUES (null,?,?,?,?,?,?,?)", ( nombre, cantidad, fecha_ingreso, provedor, categoria, precio_unitario, descripcion))
        conexion.commit()
        cerrar_db(conexion)
#************************************************************************************************************************

#*****Función para obtener todos los productos de la base de datos*****
def obtener_productos():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()
        cerrar_db(conexion)
        return productos
#************************************************************************************************************************

#*****Funcion para eliminar un producto de la base de datos por su ID*****
def eliminar_producto(id):
    try:
        conexion = conectar_db()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id_articulo=?", (id,))
        conexion.commit()
        filas_afectadas = cursor.rowcount  # Te dice si borró algo o no
        return filas_afectadas > 0
    except Exception as e:
        print(f"Error al eliminar: {e}")
        return False
    finally:
        cerrar_db(conexion)
#************************************************************************************************************************

#*****Función para actualizar los datos de un producto en la base de datos por su ID*****
def actualizar_producto(id, nombre, cantidad, fecha_ingreso, proveedor, categoria, precio_unitario, descripcion):
    try:
        conexion = conectar_db()
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE productos
            SET Nombre_articulo=?, cantidad=?, Fecha_ingreso=?, Proveedor=?, Categoria=?, Precio_unitario=?, Descripcion=?
            WHERE id_articulo=?
        """, (nombre, cantidad, fecha_ingreso, proveedor, categoria, precio_unitario, descripcion, id))
        conexion.commit()
        filas_actualizadas = cursor.rowcount  # Te dice si actualizó algo o no
        return filas_actualizadas > 0  # True si actualizó, False si no existe el ID
    except Exception as e:
        print(f"Error al actualizar: {e}")
        return False
    finally:
        cerrar_db(conexion)       
#************************************************************************************************************************        