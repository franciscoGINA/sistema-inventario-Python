import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import tkinter as tk
import sys
import os

from reportlab.pdfgen import canvas
from openpyxl import Workbook

# ======================================================
# CONFIGURACIÓN CUSTOMTKINTER
# ======================================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# ======================================================
# AGREGAR RUTA DEL PROYECTO
# ======================================================

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

from Backend.navegacion_menu import mostrar_frame

from SGBD.querry import (
    registrar_usuario,
    verificar_usuario,
    agregar_articulo,
    listar_articulos,
    modificar_articulo,
    eliminar_articulo
)

# ======================================================
# CLASE PRINCIPAL
# ======================================================

class SistemaInventario:

    def __init__(self, root):

        self.root = root

        self.root.title("Sistema Inventario")
        self.root.geometry("1200x750")
        self.root.resizable(False, False)
        # COLOR FONDO
        self.root.configure(fg_color="#af8d8d")

        # ======================================================
        # ESTILO TABLA
        # ======================================================

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            background="#2b2b2b",
            foreground="white",
            rowheight=30,
            fieldbackground="#2b2b2b",
            borderwidth=0,
            font=("Arial", 11)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 11, "bold")
        )

        # ======================================================
        # CONTENEDOR PRINCIPAL
        # ======================================================

        self.container = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # ======================================================
        # CREAR TODO
        # ======================================================

        self.crear_frames()
        self.crear_menu()

        self.crear_widgets_bd()
        self.crear_widgets_login()
        self.crear_widgets_articulos()
        self.crear_widgets_stock()
        self.crear_widgets_reportes()

        # ======================================================
        # FRAME INICIAL
        # ======================================================

        mostrar_frame(self.conexion_bd)

    # ======================================================
    # CREAR FRAMES
    # ======================================================

    def crear_frames(self):

        self.login_nuevo = ctk.CTkFrame(self.container)
        self.login_registrado = ctk.CTkFrame(self.container)

        self.conexion_bd = ctk.CTkFrame(self.container)

        self.ingreso_articulos = ctk.CTkFrame(self.container)

        self.stock_nuevo = ctk.CTkFrame(self.container)

        self.reporte_stock = ctk.CTkFrame(self.container)

        frames = [

            self.login_nuevo,
            self.login_registrado,
            self.conexion_bd,
            self.ingreso_articulos,
            self.stock_nuevo,
            self.reporte_stock
        ]

        for frame in frames:

            frame.grid(
                row=0,
                column=0,
                sticky="nsew"
            )

    # ======================================================
    # MENÚ
    # ======================================================

    def crear_menu(self):

        barra = tk.Menu(self.root)

        self.root.config(menu=barra)

        # ======================================================
        # BASE DATOS
        # ======================================================

        menu_bd = tk.Menu(barra, tearoff=0)

        menu_bd.add_command(
            label="Conectar / Crear BD",
            command=lambda: mostrar_frame(self.conexion_bd)
        )

        barra.add_cascade(
            label="Base de Datos",
            menu=menu_bd
        )

        # ======================================================
        # LOGIN
        # ======================================================

        menu_login = tk.Menu(barra, tearoff=0)

        menu_login.add_command(
            label="Nuevo Usuario",
            command=lambda: mostrar_frame(self.login_nuevo)
        )

        menu_login.add_command(
            label="Iniciar Sesión",
            command=lambda: mostrar_frame(self.login_registrado)
        )

        barra.add_cascade(
            label="Login",
            menu=menu_login
        )

        # ======================================================
        # PRODUCTOS
        # ======================================================

        menu_productos = tk.Menu(barra, tearoff=0)

        menu_productos.add_command(
            label="Ingresar Artículo",
            command=lambda: mostrar_frame(self.ingreso_articulos)
        )

        barra.add_cascade(
            label="Productos",
            menu=menu_productos
        )

        # ======================================================
        # STOCK
        # ======================================================

        menu_stock = tk.Menu(barra, tearoff=0)

        menu_stock.add_command(
            label="Ver Stock",
            command=self.abrir_stock
        )

        barra.add_cascade(
            label="Stock",
            menu=menu_stock
        )

        # ======================================================
        # REPORTES
        # ======================================================

        menu_reportes = tk.Menu(barra, tearoff=0)

        menu_reportes.add_command(
            label="Ver Reportes",
            command=self.abrir_reportes
        )

        barra.add_cascade(
            label="Reportes",
            menu=menu_reportes
        )

    # ======================================================
    # BASE DATOS
    # ======================================================

    def crear_widgets_bd(self):

        card = ctk.CTkFrame(
            self.conexion_bd,
            width=450,
            height=300,
            corner_radius=20
        )

        card.pack(pady=120)

        ctk.CTkLabel(
            card,
            text="BASE DE DATOS SQLITE",
            font=("Arial", 28, "bold")
        ).pack(pady=40)

        ctk.CTkButton(
            card,
            text="Conectar Base de Datos",
            width=250,
            height=45,
            corner_radius=10,
            command=self.cmd_conectar_bd
        ).pack(pady=20)

    # ======================================================
    # CONECTAR BD
    # ======================================================

    def cmd_conectar_bd(self):

        try:

            from SGBD.conexion import inicializar_bd

            inicializar_bd()

            messagebox.showinfo(
                "BD",
                "Base de datos conectada correctamente"
            )

            mostrar_frame(self.login_registrado)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # LOGIN
    # ======================================================

    def crear_widgets_login(self):

        # ======================================================
        # REGISTRO
        # ======================================================

        card_registro = ctk.CTkFrame(
            self.login_nuevo,
            width=450,
            height=550,
            corner_radius=20
        )

        card_registro.pack(pady=60)

        ctk.CTkLabel(
            card_registro,
            text="REGISTRAR USUARIO",
            font=("Arial", 24, "bold")
        ).pack(pady=25)

        self.entry_user_nuevo = ctk.CTkEntry(
            card_registro,
            width=300,
            height=40,
            placeholder_text="Usuario"
        )

        self.entry_user_nuevo.pack(pady=10)

        self.entry_correo_nuevo = ctk.CTkEntry(
            card_registro,
            width=300,
            height=40,
            placeholder_text="Correo"
        )

        self.entry_correo_nuevo.pack(pady=10)

        self.entry_pass_nuevo = ctk.CTkEntry(
            card_registro,
            width=300,
            height=40,
            placeholder_text="Contraseña",
            show="*"
        )

        self.entry_pass_nuevo.pack(pady=10)

        ctk.CTkButton(
            card_registro,
            text="Registrar",
            width=250,
            height=45,
            corner_radius=10,
            command=self.cmd_registrar_usuario
        ).pack(pady=30)

        # ======================================================
        # LOGIN
        # ======================================================

        card_login = ctk.CTkFrame(
            self.login_registrado,
            width=450,
            height=500,
            corner_radius=20
        )

        card_login.pack(pady=80)

        ctk.CTkLabel(
            card_login,
            text="INICIAR SESIÓN",
            font=("Arial", 24, "bold")
        ).pack(pady=25)

        self.entry_user_login = ctk.CTkEntry(
            card_login,
            width=300,
            height=40,
            placeholder_text="Usuario"
        )

        self.entry_user_login.pack(pady=10)

        self.entry_pass_login = ctk.CTkEntry(
            card_login,
            width=300,
            height=40,
            placeholder_text="Contraseña",
            show="*"
        )

        self.entry_pass_login.pack(pady=10)

        ctk.CTkButton(
            card_login,
            text="Ingresar",
            width=250,
            height=45,
            corner_radius=10,
            command=self.cmd_login
        ).pack(pady=30)

    # ======================================================
    # REGISTRAR USUARIO
    # ======================================================

    def cmd_registrar_usuario(self):

        usuario = self.entry_user_nuevo.get().strip()
        correo = self.entry_correo_nuevo.get().strip()
        password = self.entry_pass_nuevo.get().strip()

        if usuario == "" or correo == "" or password == "":

            messagebox.showerror(
                "Error",
                "Todos los campos son obligatorios"
            )

            return

        if len(usuario) < 3:

            messagebox.showerror(
                "Error",
                "Usuario muy corto"
            )

            return

        if len(password) < 4:

            messagebox.showerror(
                "Error",
                "Contraseña muy corta"
            )

            return

        if "@" not in correo or "." not in correo:

            messagebox.showerror(
                "Error",
                "Correo inválido"
            )

            return

        registrado = registrar_usuario(
            usuario,
            correo,
            password
        )

        if registrado:

            messagebox.showinfo(
                "Éxito",
                "Usuario registrado correctamente"
            )

            self.entry_user_nuevo.delete(0, tk.END)
            self.entry_correo_nuevo.delete(0, tk.END)
            self.entry_pass_nuevo.delete(0, tk.END)

            mostrar_frame(self.login_registrado)

        else:

            messagebox.showerror(
                "Error",
                "No se pudo registrar"
            )

    # ======================================================
    # LOGIN
    # ======================================================

    def cmd_login(self):

        usuario = self.entry_user_login.get().strip()
        password = self.entry_pass_login.get().strip()

        if usuario == "" or password == "":

            messagebox.showerror(
                "Error",
                "Complete todos los campos"
            )

            return

        valido = verificar_usuario(
            usuario,
            password
        )

        if valido:

            messagebox.showinfo(
                "Login",
                "Bienvenido"
            )

            mostrar_frame(self.ingreso_articulos)

        else:

            messagebox.showerror(
                "Error",
                "Datos incorrectos"
            )

    # ======================================================
    # ARTÍCULOS
    # ======================================================

    def crear_widgets_articulos(self):

        ctk.CTkLabel(
            self.ingreso_articulos,
            text="GESTIÓN INVENTARIO",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        card = ctk.CTkFrame(
            self.ingreso_articulos,
            corner_radius=20
        )

        card.pack(pady=20)

        self.entries_articulos = {}

        campos = [
            "ID",
            "Nombre",
            "Cantidad",
            "Proveedor",
            "Precio"
        ]

        for campo in campos:

            ctk.CTkLabel(
                card,
                text=campo,
                font=("Arial", 14)
            ).pack(pady=5)

            entry = ctk.CTkEntry(
                card,
                width=300,
                height=40,
                placeholder_text=f"Ingrese {campo}"
            )

            entry.pack(pady=5)

            self.entries_articulos[campo] = entry

        ctk.CTkButton(
            card,
            text="Agregar",
            width=250,
            height=40,
            command=self.cmd_agregar_articulo
        ).pack(pady=8)

        ctk.CTkButton(
            card,
            text="Modificar",
            width=250,
            height=40,
            command=self.cmd_modificar_articulo
        ).pack(pady=8)

        ctk.CTkButton(
            card,
            text="Eliminar",
            width=250,
            height=40,
            command=self.cmd_eliminar_articulo
        ).pack(pady=8)

        ctk.CTkButton(
            card,
            text="Mostrar Stock",
            width=250,
            height=40,
            command=self.cmd_listar_articulos
        ).pack(pady=15)

    # ======================================================
    # VALIDAR ARTÍCULO
    # ======================================================

    def validar_articulo(self):

        for campo, entry in self.entries_articulos.items():

            if entry.get().strip() == "":

                messagebox.showerror(
                    "Error",
                    f"El campo {campo} está vacío"
                )

                return False

        return True

    # ======================================================
    # AGREGAR
    # ======================================================

    def cmd_agregar_articulo(self):

        try:

            if not self.validar_articulo():
                return

            datos = {

                "ID": int(
                    self.entries_articulos["ID"].get()
                ),

                "Nombre":
                    self.entries_articulos["Nombre"].get(),

                "Cantidad": int(
                    self.entries_articulos["Cantidad"].get()
                ),

                "Proveedor":
                    self.entries_articulos["Proveedor"].get(),

                "Precio": float(
                    self.entries_articulos["Precio"].get()
                )
            }

            agregado = agregar_articulo(datos)

            if agregado:

                messagebox.showinfo(
                    "Éxito",
                    "Artículo agregado"
                )

                self.cmd_cargar_stock()

            else:

                messagebox.showerror(
                    "Error",
                    "No se pudo agregar"
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # MODIFICAR
    # ======================================================

    def cmd_modificar_articulo(self):

        try:

            if not self.validar_articulo():
                return

            datos = {

                "Nombre":
                    self.entries_articulos["Nombre"].get(),

                "Cantidad": int(
                    self.entries_articulos["Cantidad"].get()
                ),

                "Proveedor":
                    self.entries_articulos["Proveedor"].get(),

                "Precio": float(
                    self.entries_articulos["Precio"].get()
                )
            }

            id_articulo = int(
                self.entries_articulos["ID"].get()
            )

            actualizado = modificar_articulo(
                id_articulo,
                datos
            )

            if actualizado:

                messagebox.showinfo(
                    "Éxito",
                    "Artículo modificado"
                )

                self.cmd_cargar_stock()

            else:

                messagebox.showerror(
                    "Error",
                    "No se pudo modificar"
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # ELIMINAR
    # ======================================================

    def cmd_eliminar_articulo(self):

        try:

            if self.entries_articulos["ID"].get().strip() == "":

                messagebox.showerror(
                    "Error",
                    "Ingrese un ID"
                )

                return

            id_articulo = int(
                self.entries_articulos["ID"].get()
            )

            eliminado = eliminar_articulo(id_articulo)

            if eliminado:

                messagebox.showinfo(
                    "Éxito",
                    "Artículo eliminado"
                )

                self.cmd_cargar_stock()

            else:

                messagebox.showerror(
                    "Error",
                    "No existe"
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ======================================================
    # LISTAR
    # ======================================================

    def cmd_listar_articulos(self):

        self.cmd_cargar_stock()

        mostrar_frame(self.stock_nuevo)

    # ======================================================
    # STOCK
    # ======================================================

    def crear_widgets_stock(self):

        ctk.CTkLabel(
            self.stock_nuevo,
            text="STOCK INVENTARIO",
            font=("Arial", 26, "bold")
        ).pack(pady=20)

        self.tabla_stock_nuevo = ttk.Treeview(
            self.stock_nuevo,
            columns=(
                "ID",
                "Nombre",
                "Cantidad",
                "Proveedor",
                "Precio"
            ),
            show="headings"
        )

        columnas = [
            "ID",
            "Nombre",
            "Cantidad",
            "Proveedor",
            "Precio"
        ]

        for col in columnas:

            self.tabla_stock_nuevo.heading(
                col,
                text=col
            )

            self.tabla_stock_nuevo.column(
                col,
                width=200
            )

        self.tabla_stock_nuevo.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ctk.CTkButton(
            self.stock_nuevo,
            text="Actualizar",
            width=200,
            height=40,
            command=self.cmd_cargar_stock
        ).pack(pady=10)

    # ======================================================
    # CARGAR STOCK
    # ======================================================

    def cmd_cargar_stock(self):

        articulos = listar_articulos()

        for fila in self.tabla_stock_nuevo.get_children():

            self.tabla_stock_nuevo.delete(fila)

        for articulo in articulos:

            self.tabla_stock_nuevo.insert(
                "",
                tk.END,
                values=(
                    articulo[0],
                    articulo[1],
                    articulo[2],
                    articulo[3],
                    articulo[4]
                )
            )

    # ======================================================
    # ABRIR STOCK
    # ======================================================

    def abrir_stock(self):

        self.cmd_cargar_stock()

        mostrar_frame(self.stock_nuevo)

    # ======================================================
    # REPORTES
    # ======================================================

    def crear_widgets_reportes(self):

        ctk.CTkLabel(
            self.reporte_stock,
            text="REPORTES INVENTARIO",
            font=("Arial", 26, "bold")
        ).pack(pady=20)

        frame_filtro = ctk.CTkFrame(self.reporte_stock)

        frame_filtro.pack(pady=10)

        self.entry_filtro_id = ctk.CTkEntry(
            frame_filtro,
            width=200,
            placeholder_text="Filtrar por ID"
        )

        self.entry_filtro_id.pack(
            side="left",
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            frame_filtro,
            text="Buscar",
            command=self.generar_reporte
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            frame_filtro,
            text="Mostrar Todo",
            command=self.generar_reporte_completo
        ).pack(side="left", padx=5)

        self.texto_reporte = tk.Text(
            self.reporte_stock,
            width=120,
            height=25,
            bg="#2b2b2b",
            fg="white",
            insertbackground="white",
            font=("Consolas", 11)
        )

        self.texto_reporte.pack(
            padx=20,
            pady=20
        )

        frame_exportar = ctk.CTkFrame(self.reporte_stock)

        frame_exportar.pack(pady=10)

        ctk.CTkButton(
            frame_exportar,
            text="Exportar PDF",
            width=200,
            command=self.exportar_pdf
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            frame_exportar,
            text="Exportar Excel",
            width=200,
            command=self.exportar_excel
        ).pack(side="left", padx=10)

    # ======================================================
    # ABRIR REPORTES
    # ======================================================

    def abrir_reportes(self):

        self.generar_reporte()

        mostrar_frame(self.reporte_stock)

    # ======================================================
    # REPORTE COMPLETO
    # ======================================================

    def generar_reporte_completo(self):

        self.entry_filtro_id.delete(0, tk.END)

        self.generar_reporte()

    # ======================================================
    # GENERAR REPORTE
    # ======================================================

    def generar_reporte(self):

        articulos = listar_articulos()

        self.texto_reporte.delete(
            "1.0",
            tk.END
        )

        filtro_id = self.entry_filtro_id.get()

        total_stock = 0

        self.texto_reporte.insert(
            tk.END,
            "========== REPORTE ==========\n\n"
        )

        for articulo in articulos:

            if filtro_id:

                if str(articulo[0]) != filtro_id:
                    continue

            texto = (
                f"ID: {articulo[0]}\n"
                f"Nombre: {articulo[1]}\n"
                f"Cantidad: {articulo[2]}\n"
                f"Proveedor: {articulo[3]}\n"
                f"Precio: ${articulo[4]}\n"
                f"--------------------------\n"
            )

            self.texto_reporte.insert(
                tk.END,
                texto
            )

            total_stock += articulo[2]

        self.texto_reporte.insert(
            tk.END,
            f"\nTOTAL STOCK: {total_stock}"
        )

    # ======================================================
    # EXPORTAR PDF
    # ======================================================

    def exportar_pdf(self):

        try:

            archivo = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF", "*.pdf")]
            )

            if not archivo:
                return

            pdf = canvas.Canvas(archivo)

            texto = self.texto_reporte.get(
                "1.0",
                tk.END
            )

            lineas = texto.split("\n")

            y = 800

            for linea in lineas:

                pdf.drawString(
                    40,
                    y,
                    linea
                )

                y -= 20

            pdf.save()

            messagebox.showinfo(
                "PDF",
                "PDF exportado"
            )

        except Exception as e:

            messagebox.showerror(
                "Error PDF",
                str(e)
            )

    # ======================================================
    # EXPORTAR EXCEL
    # ======================================================

    def exportar_excel(self):

        try:

            archivo = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel", "*.xlsx")]
            )

            if not archivo:
                return

            wb = Workbook()

            ws = wb.active

            ws.title = "Inventario"

            ws.append([
                "ID",
                "Nombre",
                "Cantidad",
                "Proveedor",
                "Precio"
            ])

            articulos = listar_articulos()

            filtro_id = self.entry_filtro_id.get()

            for articulo in articulos:

                if filtro_id:

                    if str(articulo[0]) != filtro_id:
                        continue

                ws.append([
                    articulo[0],
                    articulo[1],
                    articulo[2],
                    articulo[3],
                    articulo[4]
                ])

            wb.save(archivo)

            messagebox.showinfo(
                "Excel",
                "Excel exportado"
            )

        except Exception as e:

            messagebox.showerror(
                "Error Excel",
                str(e)
            )

# ======================================================
# INICIAR INTERFAZ
# ======================================================

def iniciar_interfaz():

    root = ctk.CTk()

    app = SistemaInventario(root)

    root.mainloop()

# ======================================================
# EJECUCIÓN
# ======================================================

if __name__ == "__main__":

    iniciar_interfaz()