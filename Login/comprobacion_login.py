

import tkinter as tk
from tkinter import messagebox
from SGBD.querry import verificar_usuario  
from GUI.registro import abrir_ventana_registro  

def abrir_login():
    ventana = tk.Tk()
    ventana.title("Login Sistema")
    ventana.geometry("300x250")
    ventana.resizable(False, False)

    tk.Label(ventana, text="Usuario:").pack(pady=5)
    entry_user = tk.Entry(ventana, width=30)
    entry_user.pack()

    tk.Label(ventana, text="Contraseña:").pack(pady=5)
    entry_pass = tk.Entry(ventana, width=30, show="*")
    entry_pass.pack()

    def hacer_login():
        user = entry_user.get().strip()
        passw = entry_pass.get().strip()
        
        if not user or not passw:
            messagebox.showerror("Error", "Completa todos los campos")
            return
        
        if verificar_usuario(user, passw):
            messagebox.showinfo("Bienvenido", f"Hola {user}")
            ventana.destroy()  # Cierra login
            
            # LANZA TU INTERFAZ YA LISTA
            from GUI.interfaz import AppInventario
            root = tk.Tk()
            app = AppInventario(root)
            root.mainloop()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")

    tk.Button(ventana, text="Iniciar Sesión", command=hacer_login, 
              bg="#007bff", fg="white", width=20).pack(pady=10)
    tk.Button(ventana, text="¿No tienes cuenta? Regístrate", 
              command=abrir_ventana_registro, fg="blue", borderwidth=0).pack()

    ventana.mainloop()

