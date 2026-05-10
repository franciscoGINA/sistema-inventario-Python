from tkinter import *
import sys
import os
from tkinter import ttk
from tkinter import messagebox


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Backend.navegacion_menu import mostrar_frame

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from  SGBD.conexion import inicializar_bd, conectar_db, cerrar_db   



# *****VENTANA PRINCIPAL*****
root = Tk()
root.title("Sistema Inventario")
root.geometry("700x500")
# **************************************************************************


# *****CONTENEDOR PRINCIPAL*****
container = Frame(root)
container.pack(fill="both", expand=True)

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)
# **************************************************************************


# *****FRAMES*****
# *****LOGIN (2 SECCIONES)*****
login_nuevo = Frame(container)
login_registrado = Frame(container)
conexion_bd = Frame(container)
#********************************************************************************


# *****ARTÍCULOS (3 SECCIONES)*****
ingreso_articulos = Frame(container)
modificar_articulos = Frame(container)
eliminar_articulos = Frame(container)
#********************************************************************************



# *****STOCK (3 SECCIONES)*****
stock_nuevo = Frame(container)
stock_entregado = Frame(container)
stock_total = Frame(container)
#**************************************************************************


# *****REPORTES PDF*****
reporte_stock = Frame(container)
reporte_pdf = Frame(container)
#**************************************************************************


# *****POSICIONAMIENTO DE FRAMES*****
frames = (
    login_nuevo,
    login_registrado,
    conexion_bd,
    ingreso_articulos,
    modificar_articulos,
    eliminar_articulos,
    stock_nuevo,
    stock_entregado,
    stock_total,
    reporte_stock,
    reporte_pdf
)

for f in frames:
    f.grid(row=0, column=0, sticky="nsew")


# *****LOGIN NUEVO*****
Label(login_nuevo, text="USUARIO NUEVO", font=("Arial", 14)).pack(pady=10)

Label(login_nuevo, text="Nombre de usuario:").pack()
Entry(login_nuevo).pack()
Label(login_nuevo, text="Correo electrónico:").pack(pady=10)
Entry(login_nuevo).pack()
Label(login_nuevo, text="Contraseña:").pack(pady=10)
Entry(login_nuevo, show="*").pack()
Button(login_nuevo, text="Registrar").pack(pady=20)
# **************************************************************************


# *****LOGIN REGISTRADO*****
Label(login_registrado, text="USUARIO REGISTRADO", font=("Arial", 14)).pack(pady=10)

Label(login_registrado, text="Nombre de usuario:").pack()
Entry(login_registrado).pack()
Label(login_registrado, text="Contraseña:").pack(pady=10)   
Entry(login_registrado, show="*").pack()
Button(login_registrado, text="Iniciar sesión").pack(pady=20)
# **************************************************************************


# *****CONEXIÓN BD*****
Label(conexion_bd, text="CONEXIÓN BASE DE DATOS", font=("Arial", 14)).pack(pady=10)
Button(conexion_bd, text="Conectar", command=lambda:conectar_db()).pack()
# *****************************************************************************************


# *****INGRESO ARTÍCULOS*****
Label(ingreso_articulos, text="INGRESO ARTÍCULOS", font=("Arial", 14)).pack(pady=10)
Label(ingreso_articulos, text="ID del artículo:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Nombre del artículo:").pack()
Entry(ingreso_articulos).pack() 
Label(ingreso_articulos, text="Cantidad:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Fecha de ingreso:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Proveedor:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Categoría:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Precio unitario:").pack()
Entry(ingreso_articulos).pack()
Label(ingreso_articulos, text="Descripción:").pack()
Text(ingreso_articulos, height=5).pack()
Button(ingreso_articulos, text="Ingresar").pack(pady=20)
# **************************************************************************

# *****MODIFICAR ARTÍCULOS*****
Label(modificar_articulos, text="MODIFICAR ARTICULO", font=("Arial", 14)).pack(pady=10)
Label(modificar_articulos, text="ID del artículo:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Nombre del artículo:").pack()
Entry(modificar_articulos).pack() 
Label(modificar_articulos, text="Cantidad:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Fecha de ingreso:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Proveedor:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Categoría:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Precio unitario:").pack()
Entry(modificar_articulos).pack()
Label(modificar_articulos, text="Descripción:").pack()
Text(modificar_articulos, height=5).pack()
Button(modificar_articulos, text="Modificar").pack(pady=20)
#**************************************************************************


# *****ELIMINAR ARTÍCULOS*****
Label(eliminar_articulos, text="ELIMINAR ARTICULO", font=("Arial", 14)).pack(pady=10)
Label(eliminar_articulos, text="ID del artículo:").pack()
Entry(eliminar_articulos).pack()
Button(eliminar_articulos, text="seleccionar").pack(pady=20)
Label(eliminar_articulos, text="Mostrar artículo seleccionado:").pack()
Text(eliminar_articulos, height=2).pack()
Button(eliminar_articulos, text="Eliminar").pack(pady=20)
#**************************************************************************



# *****STOCK NUEVO*****
Label(stock_nuevo, text="STOCK NUEVO INGRESADO", font=("Arial", 14)).pack(pady=10)
Text(stock_nuevo, height=10).pack(fill="both", expand=True)
# *********************************************************************************



# *****STOCK ENTREGADO*****
Label(stock_entregado, text="STOCK ENTREGADO", font=("Arial", 14)).pack(pady=10)
Text(stock_entregado, height=10).pack(fill="both", expand=True)
#*********************************************************************************



# *****STOCK TOTAL*****
Label(stock_total, text="STOCK TOTAL (INGRESADO - ENTREGADO)", font=("Arial", 14)).pack(pady=10)   
Text(stock_total, height=10).pack(fill="both", expand=True)
# *********************************************************************************



# *****REPORTE STOCK (PRE PDF)*****
Label(reporte_stock, text="REPORTE DE STOCK", font=("Arial", 14)).pack(pady=10)

# Tabla simulada (base para luego PDF)
Text(reporte_stock, height=10).pack(fill="both", expand=True)

Button(reporte_stock, text="Generar PDF").pack(pady=10)
# *****************************************************************************



# REPORTE PDF FINAL
Label(reporte_pdf, text="EXPORTACIÓN PDF", font=("Arial", 14)).pack(pady=10)
Button(reporte_pdf, text="Exportar reporte a PDF").pack()
# *****************************************************************************



# MENÚ
barra = Menu(root)
root.config(menu=barra)


# -------- LOGIN --------
menu_login = Menu(barra, tearoff=0)
menu_login.add_command(label="Nuevo", command=lambda: mostrar_frame(login_nuevo))
menu_login.add_command(label="Registrado", command=lambda: mostrar_frame(login_registrado))
barra.add_cascade(label="Login", menu=menu_login)


# -------- BASE DE DATOS --------
menu_bd = Menu(barra, tearoff=0)
menu_bd.add_command(label="Conectar", command=lambda: mostrar_frame(conexion_bd))
barra.add_cascade(label="Base de Datos", menu=menu_bd)


# -------- INVENTARIO --------
menu_inv = Menu(barra, tearoff=0)
menu_inv.add_command(label="Ingresar", command=lambda: mostrar_frame(ingreso_articulos))
menu_inv.add_command(label="Modificar", command=lambda: mostrar_frame(modificar_articulos))
menu_inv.add_command(label="Eliminar", command=lambda: mostrar_frame(eliminar_articulos))
barra.add_cascade(label="Productos", menu=menu_inv)


# -------- STOCK (3 SECCIONES) --------
menu_stock = Menu(barra, tearoff=0)
menu_stock.add_command(label="Stock nuevo", command=lambda: mostrar_frame(stock_nuevo))
#*****SECCIÓN STOCK NUEVO*****
stock_nuevo = Frame(container)
Label(stock_nuevo, text="STOCK INGRESADO", font=("Arial", 14)).pack(pady=10)
tabla_nuevo = ttk.Treeview(stock_nuevo, columns=("ID", "Nombre", "Cantidad"), show="headings")
tabla_nuevo.heading("ID", text="ID")
tabla_nuevo.heading("Nombre", text="Nombre")
tabla_nuevo.heading("Cantidad", text="Cantidad Ingresada")
tabla_nuevo.pack(fill="both", expand=True)
menu_stock.add_command(label="Stock entregado", command=lambda: mostrar_frame(stock_entregado))
stock_entregado = Frame(container)
#************************************************************************************************

#*****SECCIÓN STOCK ENTREGADO*****
Label(stock_entregado, text="STOCK ENTREGADO", font=("Arial", 14)).pack(pady=10)
tabla_entregado = ttk.Treeview(stock_entregado, columns=("ID", "Nombre", "Cantidad"), show="headings")
tabla_entregado.heading("ID", text="ID")
tabla_entregado.heading("Nombre", text="Nombre")
tabla_entregado.heading("Cantidad", text="Cantidad Entregada")
tabla_entregado.pack(fill="both", expand=True)
menu_stock.add_command(label="Stock total", command=lambda: mostrar_frame(stock_total))
#*****************************************************************************

#*****SECCIÓN STOCK TOTAL*****
stock_total = Frame(container)
Label(stock_total, text="STOCK TOTAL", font=("Arial", 14)).pack(pady=10)
tabla_total = ttk.Treeview(stock_total, columns=("ID", "Nombre", "Ingresado", "Entregado", "Stock"), show="headings")
tabla_total.heading("ID", text="ID")
tabla_total.heading("Nombre", text="Nombre")
tabla_total.heading("Ingresado", text="Ingresado")
tabla_total.heading("Entregado", text="Entregado")
tabla_total.heading("Stock", text="Stock Actual")
tabla_total.pack(fill="both", expand=True)
barra.add_cascade(label="Stock", menu=menu_stock)
#*****************************************************************************

# -------- REPORTES --------
menu_rep = Menu(barra, tearoff=0)
menu_rep.add_command(label="Ver reporte", command=lambda: mostrar_frame(reporte_stock))
menu_rep.add_command(label="Exportar PDF", command=lambda: mostrar_frame(reporte_pdf))
barra.add_cascade(label="Reportes", menu=menu_rep)
# *****************************************************************************


# INICIO
login_nuevo.tkraise()

root.mainloop()