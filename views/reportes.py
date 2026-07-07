import tkinter as tk
from tkinter import ttk
from models.reporte import Reporte
from reports.excel.generador_excel import GeneradorExcel  # <-- NUEVA IMPORTACIÓN

class ReportesView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_interfaz()
        self.cargar_datos()

    def construir_interfaz(self):
        # --- MARCO SUPERIOR: INGRESOS POR MÉDICO ---
        frame_medicos = tk.LabelFrame(self.parent, text="Rendimiento Financiero por Personal Médico", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_medicos.pack(fill="both", expand=True, padx=20, pady=10)

        columnas_med = ("Médico", "Cantidad de Consultas", "Ingresos Generados (S/)")
        self.tabla_med = ttk.Treeview(frame_medicos, columns=columnas_med, show="headings", height=5)
        
        for col in columnas_med:
            self.tabla_med.heading(col, text=col)
            self.tabla_med.column(col, anchor="center")
            
        scroll_med = ttk.Scrollbar(frame_medicos, orient="vertical", command=self.tabla_med.yview)
        self.tabla_med.configure(yscrollcommand=scroll_med.set)
        self.tabla_med.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_med.pack(side="right", fill="y", pady=5)

        # --- MARCO INFERIOR: RESUMEN DIARIO ---
        frame_diario = tk.LabelFrame(self.parent, text="Flujo de Caja: Resumen Diario", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_diario.pack(fill="both", expand=True, padx=20, pady=10)

        columnas_dia = ("Fecha Operativa", "Facturas Emitidas", "Total Recaudado (S/)")
        self.tabla_dia = ttk.Treeview(frame_diario, columns=columnas_dia, show="headings", height=5)

        for col in columnas_dia:
            self.tabla_dia.heading(col, text=col)
            self.tabla_dia.column(col, anchor="center")
            
        scroll_dia = ttk.Scrollbar(frame_diario, orient="vertical", command=self.tabla_dia.yview)
        self.tabla_dia.configure(yscrollcommand=scroll_dia.set)
        self.tabla_dia.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll_dia.pack(side="right", fill="y", pady=5)

        # --- MARCO DE ACCIONES: EXPORTACIÓN ---
        frame_acciones = tk.Frame(self.parent, bg="#ECF0F1")
        frame_acciones.pack(fill="x", padx=20, pady=10)

        tk.Button(frame_acciones, text="Exportar a Excel (Médicos)", bg="#27AE60", fg="white", font=("Arial", 10, "bold"), width=25, command=self.exportar_medicos_excel).pack(side="left", padx=10)
        tk.Button(frame_acciones, text="Exportar a Excel (Diario)", bg="#2980B9", fg="white", font=("Arial", 10, "bold"), width=25, command=self.exportar_diario_excel).pack(side="left", padx=10)

    def cargar_datos(self):
        """Ejecuta las consultas del modelo y pobla las grillas de datos."""
        for registro in self.tabla_med.get_children():
            self.tabla_med.delete(registro)
        datos_medicos = Reporte.ingresos_por_medico()
        if datos_medicos:
            for fila in datos_medicos:
                self.tabla_med.insert("", tk.END, values=(fila[0], fila[1], fila[2]))

        for registro in self.tabla_dia.get_children():
            self.tabla_dia.delete(registro)
        datos_diarios = Reporte.resumen_diario()
        if datos_diarios:
            for fila in datos_diarios:
                self.tabla_dia.insert("", tk.END, values=(fila[0], fila[1], fila[2]))

    def exportar_medicos_excel(self):
        """Delega la creación del Excel al módulo especializado."""
        datos = [self.tabla_med.item(child)["values"] for child in self.tabla_med.get_children()]
        columnas = ["Médico", "Cantidad de Consultas", "Ingresos Generados (S/)"]
        GeneradorExcel.exportar_dataframe(datos, columnas, "Reporte_Medicos")

    def exportar_diario_excel(self):
        """Delega la creación del Excel al módulo especializado."""
        datos = [self.tabla_dia.item(child)["values"] for child in self.tabla_dia.get_children()]
        columnas = ["Fecha Operativa", "Facturas Emitidas", "Total Recaudado (S/)"]
        GeneradorExcel.exportar_dataframe(datos, columnas, "Reporte_Caja_Diaria")