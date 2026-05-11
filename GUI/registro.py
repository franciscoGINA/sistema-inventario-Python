
import tkinter as tk
from tkinter import messagebox
from SGBD.querry import registrar_usuario

#*****Función para abrir la ventana de registro de usuario*****
def abrir_ventana_registro():
    ventana = tk.Toplevel()
    ventana.title("Registro de Usuario")
    ventana.geometry("300x250")

    tk.Label(ventana, text="Usuario:").pack(pady=5)
    entry_user = tk.Entry(ventana)
    entry_user.pack()

    tk.Label(ventana, text="Email:").pack(pady=5)
    entry_email = tk.Entry(ventana)
    entry_email.pack()

    tk.Label(ventana, text="Contraseña:").pack(pady=5)
    entry_pass = tk.Entry(ventana, show="*")
    entry_pass.pack()
    #*****Función para manejar el registro, valida campos y llama a la función de registrar_usuario en querry.py*****
    def hacer_registro():
        user = entry_user.get().strip()
        email = entry_email.get().strip()
        passw = entry_pass.get().strip()
        
        if not user or not email or not passw:
            messagebox.showerror("Error", "Completa todos los campos")
            return
            
        exito, mensaje = registrar_usuario(user, email, passw)
        if exito:
            messagebox.showinfo("Éxito", mensaje)
            ventana.destroy() # Cierra registro
        else:
            messagebox.showerror("Error", mensaje)

    tk.Button(ventana, text="Registrar", command=hacer_registro).pack(pady=20)
#***********************************************************************************************************************    