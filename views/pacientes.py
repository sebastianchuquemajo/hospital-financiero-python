import tkinter as tk
from tkinter import ttk, messagebox
from models.paciente import Paciente
from datetime import datetime

class PacientesView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.id_edicion = None
        self.construir_interfaz()
        self.listar_pacientes()

    def construir_interfaz(self):
        frame_registro = tk.LabelFrame(self.parent, text="Registro de Paciente", font=("Arial", 11, "bold"), bg="#ECF0F1")
        frame_registro.pack(fill="x", padx=20, pady=10)

        tk.Label(frame_registro, text="Nombres:", bg="#ECF0F1").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.ent_nombres = tk.Entry(frame_registro, width=30)
        self.ent_nombres.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_registro, text="Apellidos:", bg="#ECF0F1").grid(row=0, column=2, padx=10, pady=5, sticky="w")
        self.ent_apellidos = tk.Entry(frame_registro, width=30)
        self.ent_apellidos.grid(row=0, column=3, padx=10, pady=5)

        tk.Label(frame_registro, text="Género:", bg="#ECF0F1").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.cb_genero = ttk.Combobox(frame_registro, values=["Masculino", "Femenino"], state="readonly", width=27)
        self.cb_genero.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame_registro, text="F. Nacimiento (DD-MM-YYYY):", bg="#ECF0F1").grid(row=1, column=2, padx=10, pady=5, sticky="w")
        self.ent_fecha = tk.Entry(frame_registro, width=30)
        self.ent_fecha.grid(row=1, column=3, padx=10, pady=5)

        tk.Label(frame_registro, text="Teléfono:", bg="#ECF0F1").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.ent_telefono = tk.Entry(frame_registro, width=30)
        self.ent_telefono.grid(row=2, column=1, padx=10, pady=5)

        frame_botones = tk.Frame(frame_registro, bg="#ECF0F1")
        frame_botones.grid(row=3, column=0, columnspan=4, pady=10)
        
        self.btn_guardar = tk.Button(frame_botones, text="Guardar", bg="#27AE60", fg="white", font=("Arial", 10, "bold"), width=15, command=self.guardar_paciente)
        self.btn_guardar.pack(side="left", padx=10)
        tk.Button(frame_botones, text="Limpiar", bg="#7F8C8D", fg="white", font=("Arial", 10, "bold"), width=15, command=self.limpiar_campos).pack(side="left", padx=10)

        columnas = ("ID", "Nombres", "Apellidos", "Género", "F. Nacimiento", "Teléfono")
        self.tabla = ttk.Treeview(self.parent, columns=columnas, show="headings", height=12)
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center")
        self.tabla.column("ID", width=50)

        scroll_y = ttk.Scrollbar(self.parent, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll_y.set)
        self.tabla.pack(fill="both", expand=True, padx=20, pady=5)
        scroll_y.place(in_=self.tabla, relx=1.0, rely=0, relheight=1.0, anchor="ne")

        frame_acciones = tk.Frame(self.parent, bg="#ECF0F1")
        frame_acciones.pack(fill="x", padx=20, pady=10)

        tk.Button(frame_acciones, text="Editar Paciente", bg="#F39C12", fg="white", font=("Arial", 10, "bold"), width=20, command=self.cargar_edicion).pack(side="left", padx=10)
        tk.Button(frame_acciones, text="Eliminar Paciente", bg="#C0392B", fg="white", font=("Arial", 10, "bold"), width=20, command=self.eliminar_paciente).pack(side="left", padx=10)

    def limpiar_campos(self):
        self.ent_nombres.delete(0, tk.END)
        self.ent_apellidos.delete(0, tk.END)
        self.cb_genero.set("")
        self.ent_fecha.delete(0, tk.END)
        self.ent_telefono.delete(0, tk.END)
        self.id_edicion = None
        self.btn_guardar.config(text="Guardar")

    def listar_pacientes(self):
        for registro in self.tabla.get_children():
            self.tabla.delete(registro)
        registros = Paciente.obtener_todos()
        if registros:
            for f in registros:
                fecha_bd = str(f[4])
                try:
                    fecha_obj = datetime.strptime(fecha_bd, "%Y-%m-%d")
                    fecha_mostrar = fecha_obj.strftime("%d-%m-%Y")
                except:
                    fecha_mostrar = fecha_bd
                self.tabla.insert("", tk.END, values=(f[0], f[1], f[2], f[3], fecha_mostrar, f[5]))

    def cargar_edicion(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Selección", "Seleccione un paciente para editar.")
            return
        
        valores = self.tabla.item(seleccion)['values']
        self.limpiar_campos()
        
        self.id_edicion = valores[0]
        self.ent_nombres.insert(0, valores[1])
        self.ent_apellidos.insert(0, valores[2])
        
        genero = "Masculino" if valores[3] == "M" else "Femenino"
        self.cb_genero.set(genero)
        
        self.ent_fecha.insert(0, valores[4])
        self.ent_telefono.insert(0, str(valores[5]))
        
        self.btn_guardar.config(text="Actualizar")

    def guardar_paciente(self):
        nombres = self.ent_nombres.get()
        apellidos = self.ent_apellidos.get()
        genero_texto = self.cb_genero.get()
        fecha_texto = self.ent_fecha.get()
        telefono = self.ent_telefono.get()

        if not all([nombres, apellidos, genero_texto, fecha_texto]):
            messagebox.showwarning("Campos", "Complete los campos obligatorios.")
            return

        genero_sql = "M" if genero_texto == "Masculino" else "F"

        try:
            fecha_obj = datetime.strptime(fecha_texto, "%d-%m-%Y")
            fecha_sql = fecha_obj.strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "El formato de la fecha debe ser DD-MM-YYYY (ejemplo: 20-02-1998).")
            return

        if self.id_edicion:
            resultado = Paciente.actualizar(self.id_edicion, nombres, apellidos, genero_sql, fecha_sql, telefono)
            mensaje = "Paciente actualizado correctamente."
        else:
            # INSTANCIACIÓN DE CLASE HIJA Y POLIMORFISMO
            nuevo_paciente = Paciente(nombres, apellidos, genero_sql, fecha_sql, telefono)
            resultado = nuevo_paciente.registrar()
            mensaje = "Paciente registrado correctamente."

        if resultado:
            messagebox.showinfo("Éxito", mensaje)
            self.limpiar_campos()
            self.listar_pacientes()
        else:
            messagebox.showerror("Error", "Ocurrió un problema en la base de datos.")

    def eliminar_paciente(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un paciente.")
            return
        id_pac = self.tabla.item(seleccion)['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar paciente?"):
            if Paciente.eliminar(id_pac):
                self.listar_pacientes()