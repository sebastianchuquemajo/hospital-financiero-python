import tkinter as tk
from tkinter import ttk, messagebox
from models.medico import Medico
from datetime import datetime

class MedicosView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_interfaz()
        self.listar_medicos()

    def construir_interfaz(self):
        frame_registro = tk.LabelFrame(self.parent, text="Registro de Personal Médico", font=("Arial", 11, "bold"), bg="#ECF0F1")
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

        tk.Label(frame_registro, text="Email:", bg="#ECF0F1").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.ent_email = tk.Entry(frame_registro, width=30)
        self.ent_email.grid(row=2, column=1, padx=10, pady=5)

        tk.Label(frame_registro, text="Teléfono:", bg="#ECF0F1").grid(row=2, column=2, padx=10, pady=5, sticky="w")
        self.ent_telefono = tk.Entry(frame_registro, width=30)
        self.ent_telefono.grid(row=2, column=3, padx=10, pady=5)

        tk.Label(frame_registro, text="N° Colegiatura (CMP):", bg="#ECF0F1").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.ent_cmp = tk.Entry(frame_registro, width=30)
        self.ent_cmp.grid(row=3, column=1, padx=10, pady=5)

        frame_botones = tk.Frame(frame_registro, bg="#ECF0F1")
        frame_botones.grid(row=4, column=0, columnspan=4, pady=10)
        
        tk.Button(frame_botones, text="Guardar", bg="#27AE60", fg="white", font=("Arial", 10, "bold"), width=15, command=self.guardar_medico).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Limpiar", bg="#7F8C8D", fg="white", font=("Arial", 10, "bold"), width=15, command=self.limpiar_campos).pack(side="left", padx=10)

        columnas = ("ID", "Nombres", "Apellidos", "Género", "F. Nacimiento", "Email", "Colegiatura")
        self.tabla = ttk.Treeview(self.parent, columns=columnas, show="headings", height=10)
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center")
        self.tabla.column("ID", width=40)

        scroll_y = ttk.Scrollbar(self.parent, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll_y.set)
        self.tabla.pack(fill="both", expand=True, padx=20, pady=5)
        scroll_y.place(in_=self.tabla, relx=1.0, rely=0, relheight=1.0, anchor="ne")

        frame_acciones = tk.Frame(self.parent, bg="#ECF0F1")
        frame_acciones.pack(fill="x", padx=20, pady=10)
        tk.Button(frame_acciones, text="Eliminar Médico", bg="#C0392B", fg="white", font=("Arial", 10, "bold"), width=20, command=self.eliminar_medico).pack(side="left", padx=10)

    def limpiar_campos(self):
        self.ent_nombres.delete(0, tk.END)
        self.ent_apellidos.delete(0, tk.END)
        self.cb_genero.set("")
        self.ent_fecha.delete(0, tk.END)
        self.ent_email.delete(0, tk.END)
        self.ent_telefono.delete(0, tk.END)
        self.ent_cmp.delete(0, tk.END)

    def listar_medicos(self):
        for registro in self.tabla.get_children():
            self.tabla.delete(registro)
        registros = Medico.obtener_todos()
        if registros:
            for f in registros:
                fecha_bd = str(f[4])
                try:
                    fecha_obj = datetime.strptime(fecha_bd, "%Y-%m-%d")
                    fecha_mostrar = fecha_obj.strftime("%d-%m-%Y")
                except:
                    fecha_mostrar = fecha_bd
                self.tabla.insert("", tk.END, values=(f[0], f[1], f[2], f[3], fecha_mostrar, f[5], f[6]))

    def guardar_medico(self):
        nombres = self.ent_nombres.get()
        apellidos = self.ent_apellidos.get()
        genero_texto = self.cb_genero.get()
        fecha_texto = self.ent_fecha.get()
        email = self.ent_email.get()
        telefono = self.ent_telefono.get()
        cmp = self.ent_cmp.get()

        if not all([nombres, apellidos, genero_texto, fecha_texto, email]):
            messagebox.showwarning("Campos", "Complete los campos obligatorios.")
            return

        genero_sql = "M" if genero_texto == "Masculino" else "F"

        try:
            fecha_obj = datetime.strptime(fecha_texto, "%d-%m-%Y")
            fecha_sql = fecha_obj.strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "El formato de la fecha debe ser DD-MM-YYYY.")
            return

        # INSTANCIACIÓN DE CLASE HIJA Y POLIMORFISMO
        nuevo_medico = Medico(nombres, apellidos, genero_sql, fecha_sql, telefono, email, cmp)
        if nuevo_medico.registrar():
            messagebox.showinfo("Éxito", "Médico registrado correctamente.")
            self.limpiar_campos()
            self.listar_medicos()
        else:
            messagebox.showerror("Error", "Verifique que el Email o Colegiatura no estén duplicados.")

    def eliminar_medico(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione un médico.")
            return
        id_med = self.tabla.item(seleccion)['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar médico?"):
            if Medico.eliminar(id_med):
                self.listar_medicos()