import tkinter as tk
from tkinter import messagebox
from models.usuario import Usuario
from views.dashboard import DashboardView

class LoginView:
    def __init__(self, root):
        self.root = root
        self.root.configure(bg="#2C3E50") # Un tono oscuro, profesional y limpio
        
        # Título
        tk.Label(
            self.root, 
            text="SISTEMA HOSPITALARIO ERP", 
            font=("Arial", 16, "bold"), 
            fg="white", 
            bg="#2C3E50"
        ).pack(pady=20)
        
        # Campo: Usuario
        tk.Label(
            self.root, 
            text="Usuario:", 
            font=("Arial", 12), 
            fg="white", 
            bg="#2C3E50"
        ).pack()
        
        self.entry_user = tk.Entry(self.root, font=("Arial", 12), justify="center")
        self.entry_user.pack(pady=5, padx=50, fill="x")
        
        # Campo: Contraseña
        tk.Label(
            self.root, 
            text="Contraseña:", 
            font=("Arial", 12), 
            fg="white", 
            bg="#2C3E50"
        ).pack()
        
        self.entry_pass = tk.Entry(self.root, font=("Arial", 12), show="*", justify="center")
        self.entry_pass.pack(pady=5, padx=50, fill="x")
        
        # Botón de Ingreso
        self.btn_login = tk.Button(
            self.root, 
            text="INGRESAR", 
            font=("Arial", 12, "bold"), 
            bg="#E74C3C", 
            fg="white", 
            cursor="hand2", 
            command=self.verificar_acceso
        )
        self.btn_login.pack(pady=30, fill="x", padx=50)

    def verificar_acceso(self):
        """Captura los datos y utiliza el modelo Usuario para validar el acceso."""
        username = self.entry_user.get().strip()
        password = self.entry_pass.get().strip()
        
        if not username or not password:
            messagebox.showwarning("Advertencia", "Debe ingresar usuario y contraseña.")
            return
        
        # Llamada directa al modelo de datos
        usuario_valido = Usuario.autenticar(username, password)
        
        if usuario_valido:
            nombre_completo = f"{usuario_valido[2]} {usuario_valido[3]}"
            messagebox.showinfo("Acceso Concedido", f"Bienvenido al sistema, {nombre_completo}.")
            
            # Destruir la ventana de login actual
            self.root.destroy() 
            
            # Crear una nueva ventana principal (Toplevel o nueva instancia de Tk)
            nueva_ventana = tk.Tk()
            app_dashboard = DashboardView(nueva_ventana, usuario_valido)
            nueva_ventana.mainloop()
            
            # Aquí destruiremos esta ventana y llamaremos al Dashboard
            # self.root.destroy()
            # iniciar_dashboard(usuario_valido)
            
        else:
            messagebox.showerror("Acceso Denegado", "Credenciales incorrectas o usuario inactivo.")
            self.entry_pass.delete(0, tk.END) # Limpiar solo la contraseña por seguridad