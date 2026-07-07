import tkinter as tk
from tkinter import ttk, messagebox
from models.factura import Factura
from reports.pdf.generador_pdf import GeneradorPDF

class FacturasView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_interfaz()
        self.listar_citas_pendientes()
        self.listar_facturas()

    def construir_interfaz(self):
        frame_pendientes = tk.LabelFrame(self.parent, text="Citas Médicas Pendientes de Facturación", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_pendientes.pack(fill="both", expand=True, padx=20, pady=10)

        columnas_pend = ("ID Reserva", "Fecha", "Paciente", "Médico", "Precio", "ID_Paciente", "Especialidad")
        self.tabla_pend = ttk.Treeview(frame_pendientes, columns=columnas_pend, show="headings", height=5)
        
        for col in columnas_pend:
            self.tabla_pend.heading(col, text=col)
            self.tabla_pend.column(col, anchor="center")
        
        self.tabla_pend.column("ID Reserva", width=80)
        self.tabla_pend.column("ID_Paciente", width=0, stretch=tk.NO) 
        self.tabla_pend.column("Especialidad", width=0, stretch=tk.NO) 

        scroll_pend = ttk.Scrollbar(frame_pendientes, orient="vertical", command=self.tabla_pend.yview)
        self.tabla_pend.configure(yscrollcommand=scroll_pend.set)
        self.tabla_pend.pack(side="top", fill="both", expand=True, padx=5, pady=5)
        scroll_pend.pack(side="right", fill="y", pady=5)

        frame_acc_pend = tk.Frame(frame_pendientes, bg="#ECF0F1")
        frame_acc_pend.pack(side="bottom", fill="x", pady=5)
        
        # Botón modificado para abrir la ventana de pagos
        tk.Button(frame_acc_pend, text="Procesar Pago y Emitir Factura", bg="#27AE60", fg="white", font=("Arial", 10, "bold"), width=30, command=self.abrir_ventana_pago).pack(pady=5)

        frame_facturas = tk.LabelFrame(self.parent, text="Historial de Facturación y Documentos", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_facturas.pack(fill="both", expand=True, padx=20, pady=10)

        columnas_fac = ("ID Factura", "Nro Factura", "Paciente", "Fecha Emisión", "Total S/", "Estado")
        self.tabla_fac = ttk.Treeview(frame_facturas, columns=columnas_fac, show="headings", height=7)

        for col in columnas_fac:
            self.tabla_fac.heading(col, text=col)
            self.tabla_fac.column(col, anchor="center")
        
        scroll_fac = ttk.Scrollbar(frame_facturas, orient="vertical", command=self.tabla_fac.yview)
        self.tabla_fac.configure(yscrollcommand=scroll_fac.set)
        self.tabla_fac.pack(side="top", fill="both", expand=True, padx=5, pady=5)
        scroll_fac.pack(side="right", fill="y", pady=5)

        frame_acc_fac = tk.Frame(frame_facturas, bg="#ECF0F1")
        frame_acc_fac.pack(side="bottom", fill="x", pady=5)
        tk.Button(frame_acc_fac, text="Descargar Factura (PDF)", bg="#D35400", fg="white", font=("Arial", 10, "bold"), width=25, command=self.descargar_pdf).pack(pady=5)

    def listar_citas_pendientes(self):
        for registro in self.tabla_pend.get_children():
            self.tabla_pend.delete(registro)
        registros = Factura.obtener_citas_pendientes()
        if registros:
            for f in registros:
                self.tabla_pend.insert("", tk.END, values=(f[0], f[1], f[2], f[3], f[4], f[5], f[6]))

    def listar_facturas(self):
        for registro in self.tabla_fac.get_children():
            self.tabla_fac.delete(registro)
        registros = Factura.obtener_todas()
        if registros:
            for f in registros:
                fecha_formateada = str(f[3])[:16] 
                self.tabla_fac.insert("", tk.END, values=(f[0], f[1], f[2], fecha_formateada, f[4], f[5]))

    def abrir_ventana_pago(self):
        """Abre una ventana modal para seleccionar el método de pago."""
        seleccion = self.tabla_pend.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Debe seleccionar una cita pendiente para cobrar.")
            return
        
        item = self.tabla_pend.item(seleccion)
        id_reserva = item['values'][0]
        precio = item['values'][4]
        id_paciente = item['values'][5]
        descripcion_cita = item['values'][6]

        # Configuración de la Ventana Modal
        ventana_pago = tk.Toplevel(self.parent)
        ventana_pago.title("Caja - Procesar Cobro")
        ventana_pago.geometry("350x250")
        ventana_pago.config(bg="#ECF0F1")
        ventana_pago.transient(self.parent.winfo_toplevel())
        ventana_pago.grab_set() # Bloquea la ventana de atrás

        tk.Label(ventana_pago, text=f"Total a Cobrar: S/ {precio}", font=("Arial", 14, "bold"), bg="#ECF0F1", fg="#C0392B").pack(pady=(20, 10))

        tk.Label(ventana_pago, text="Seleccione el Método de Pago del Paciente:", font=("Arial", 10), bg="#ECF0F1").pack(pady=5)
        
        opciones_pago = ["EFECTIVO", "TARJETA", "TRANSFERENCIA", "YAPE", "PLIN"]
        cb_metodo = ttk.Combobox(ventana_pago, values=opciones_pago, state="readonly", font=("Arial", 12), width=20)
        cb_metodo.current(0)
        cb_metodo.pack(pady=10)

        def confirmar():
            # Mapeo de IDs según la base de datos de SQL Server
            diccionario_pagos = {"EFECTIVO": 1, "TARJETA": 2, "TRANSFERENCIA": 3, "YAPE": 4, "PLIN": 5}
            id_pago_seleccionado = diccionario_pagos[cb_metodo.get()]

            if Factura.emitir_factura(id_reserva, id_paciente, precio, descripcion_cita, id_pago_seleccionado):
                messagebox.showinfo("Proceso Exitoso", f"Pago por {cb_metodo.get()} registrado. Factura generada correctamente.")
                ventana_pago.destroy()
                self.listar_citas_pendientes()
                self.listar_facturas()
            else:
                messagebox.showerror("Error Operativo", "Se produjo un error al registrar el pago.")

        tk.Button(ventana_pago, text="Confirmar Cobro", bg="#2980B9", fg="white", font=("Arial", 10, "bold"), width=20, command=confirmar).pack(pady=15)

    def descargar_pdf(self):
        seleccion = self.tabla_fac.selection()
        if not seleccion:
            messagebox.showwarning("Selección Requerida", "Seleccione una factura.")
            return
        item = self.tabla_fac.item(seleccion)
        datos_factura = item['values'] 
        ruta_generada = GeneradorPDF.generar_factura(datos_factura)
        if ruta_generada:
            messagebox.showinfo("Documento Creado", f"El archivo PDF se ha guardado exitosamente.")