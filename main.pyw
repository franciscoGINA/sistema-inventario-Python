
# main.pyw - Archivo principal
from SGBD.conexion import inicializar_bd
from GUI.interfaz import iniciar_interfaz

if __name__ == "__main__":
    inicializar_bd()
    iniciar_interfaz()