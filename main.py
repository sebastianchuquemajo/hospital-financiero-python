import tkinter as tk
from views.login import LoginView
import logging

# Configuración básica del registro de eventos (Log)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    # Inicialización de la raíz de Tkinter
    root = tk.Tk()
    root.title("Hospital ERP - Control de Acceso")
    
    # Dimensiones y centrado de ventana
    window_width = 400
    window_height = 350
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    
    center_x = int(screen_width/2 - window_width / 2)
    center_y = int(screen_height/2 - window_height / 2)
    
    root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
    root.resizable(False, False) # Bloqueamos redimensión para mantener el diseño limpio
    
    # Montamos la vista de Login en la raíz
    app = LoginView(root)
    
    # Arrancamos el bucle principal de la interfaz
    root.mainloop()

if __name__ == "__main__":
    main()