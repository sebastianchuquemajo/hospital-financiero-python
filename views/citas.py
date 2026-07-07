import tkinter as tk
from tkinter import ttk, messagebox
from models.reservacion import Reservacion
from models.paciente import Paciente
from models.medico import Medico

class CitasView:
    def __init__(self, parent_frame, id_usuario_actual):
        self.parent = parent_frame
        self.id_usuario_actual = id_usuario_actual
        
        self.sv_titulo = tk.StringVar()
        self.sv_fecha = tk.StringVar()
        self.sv_hora = tk.StringVar()
        self.sv_precio = tk.StringVar()
        
        # Diccionarios para mapear Nombres con sus respectivos IDs
        self.dict_pacientes = {}
        self.dict_medicos = {}
        
        self.construir_interfaz()
        self.cargar_datos_combos()
        self.listar_citas()

    def construir_interfaz(self):
        # --- MARCO DEL FORMULARIO ---
        frame_form = tk.LabelFrame(self.parent, text="Agendar Nueva Cita", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_form.pack(fill="x", padx=20, pady=10)

        # Combobox Pacientes
        tk.Label(frame_form, text="Paciente:", bg="#ECF0F1").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.cb_paciente = ttk.Combobox(frame_form, width=37, state="readonly")
        self.cb_paciente.grid(row=0, column=1, padx=10, pady=5)

        # Combobox Médicos
        tk.Label(frame_form, text="Médico:", bg="#ECF0F1").grid(row=0, column=2, padx=10, pady=5, sticky="w")
        self.cb_medico = ttk.Combobox(frame_form, width=37, state="readonly")
        self.cb_medico.grid(row=0, column=3, padx=10, pady=5)

        # Detalles Técnicos
        tk.Label(frame_form, text="Especialidad/Título:", bg="#ECF0F1").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(frame_form, textvariable=self.sv_titulo, width=40).grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Precio (S/):", bg="#ECF0F1").grid(row=1, column=2, padx=10, pady=5, sticky="w")
        tk.Entry(frame_form, textvariable=self.sv_precio, width=40).grid(row=1, column=3, padx=10, pady=5)

        tk.Label(frame_form, text="Fecha (YYYY-MM-DD):", bg="#ECF0F1").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        tk.Entry(frame_form, textvariable=self.sv_fecha, width=40).grid(row=2, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Hora (HH:MM):", bg="#ECF0F1").grid(row=2, column=2, padx=10, pady=5, sticky="w")
        tk.Entry(frame_form, textvariable=self.sv_hora, width=40).grid(row=2, column=3, padx=10, pady=5)

        # Botones Formulario
        frame_botones = tk.Frame(frame_form, bg="#ECF0F1")
        frame_botones.grid(row=3, column=0, columnspan=4, pady=15)
        
        tk.Button(frame_botones, text="Agendar Cita", bg="#27AE60", fg="white", font=("Arial", 10, "bold"), width=20, command=self.guardar_cita).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Limpiar", bg="#7F8C8D", fg="white", font=("Arial", 10, "bold"), width=15, command=self.limpiar_campos).pack(side="left", padx=10)

        # --- MARCO DE LA TABLA (GRILLA) ---
        frame_tabla = tk.Frame(self.parent, bg="#ECF0F1")
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)
        
        columnas = ("ID", "Fecha", "Hora", "Paciente", "Médico", "Precio", "Estado")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings")
        
        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center")
        self.tabla.column("ID", width=40)
        
        scroll = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        self.tabla.pack(side="top", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # --- BOTONES DE ACCIÓN SOBRE LA GRILLA ---
        frame_acciones = tk.Frame(self.parent, bg="#ECF0F1")
        frame_acciones.pack(fill="x", padx=20, pady=10)
        
        tk.Button(frame_acciones, text="Anular Cita", bg="#C0392B", fg="white", font=("Arial", 10, "bold"), width=20, command=self.anular_cita).pack(side="left", padx=10)

    def cargar_datos_combos(self):
        """Carga los pacientes y médicos activos desde la base de datos a las listas desplegables."""
        pacientes = Paciente.obtener_todos()
        if pacientes:
            for p in pacientes:
                nombre_completo = f"{p[1]} {p[2]}"
                self.dict_pacientes[nombre_completo] = p[0]
            self.cb_paciente['values'] = list(self.dict_pacientes.keys())

        medicos = Medico.obtener_todos()
        if medicos:
            for m in medicos:
                nombre_completo = f"{m[1]} {m[2]}"
                self.dict_medicos[nombre_completo] = m[0]
            self.cb_medico['values'] = list(self.dict_medicos.keys())

    def limpiar_campos(self):
        self.cb_paciente.set("")
        self.cb_medico.set("")
        self.sv_titulo.set("")
        self.sv_fecha.set("")
        self.sv_hora.set("")
        self.sv_precio.set("")

    def guardar_cita(self):
        paciente_sel = self.cb_paciente.get()
        medico_sel = self.cb_medico.get()
        titulo = self.sv_titulo.get().strip()
        fecha = self.sv_fecha.get().strip()
        hora = self.sv_hora.get().strip()
        precio_str = self.sv_precio.get().strip()

        if not paciente_sel or not medico_sel or not titulo or not fecha or not hora or not precio_str:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        try:
            precio = float(precio_str)
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un valor numérico válido.")
            return

        id_paciente = self.dict_pacientes[paciente_sel]
        id_medico = self.dict_medicos[medico_sel]

        nueva_cita = Reservacion(titulo, fecha, hora, precio, id_paciente, self.id_usuario_actual, id_medico)
        if nueva_cita.guardar():
            messagebox.showinfo("Éxito", "Cita agendada correctamente.")
            self.limpiar_campos()
            self.listar_citas()
        else:
            messagebox.showerror("Error", "Fallo al registrar la cita. Verifique la coherencia de fechas y horas.")

    def listar_citas(self):
        for registro in self.tabla.get_children():
            self.tabla.delete(registro)
        registros = Reservacion.obtener_todas()
        if registros:
            for fila in registros:
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5], fila[6]))

    def anular_cita(self):
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione una cita de la tabla.")
            return
            
        item = self.tabla.item(seleccion)
        id_reserva = item['values'][0]
        estado = item['values'][6]

        if estado == 'CANCELADA':
            messagebox.showinfo("Información", "Esta cita ya se encuentra anulada.")
            return

        if messagebox.askyesno("Confirmar Anulación", "¿Desea anular permanentemente la cita seleccionada?"):
            if Reservacion.anular(id_reserva):
                messagebox.showinfo("Éxito", "La cita ha sido anulada con éxito.")
                self.listar_citas()
            else:
                messagebox.showerror("Error", "No se pudo anular la cita en la base de datos.")