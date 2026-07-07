import tkinter as tk
from tkinter import ttk
from models.auditoria import AuditoriaModel

class AuditoriaView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_interfaz()
        self.listar_auditoria()

    def construir_interfaz(self):
        frame_main = tk.LabelFrame(self.parent, text="Registro de Auditoría y Trazabilidad de Datos", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_main.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("ID", "Tabla", "Acción", "Usuario BD", "Fecha Operación", "Datos Anteriores", "Datos Nuevos")
        self.tabla = ttk.Treeview(frame_main, columns=columnas, show="headings", height=15)

        # Configuración de anchos específicos para lectura de logs
        anchos = [40, 80, 80, 100, 130, 300, 300]
        for col, ancho in zip(columnas, anchos):
            self.tabla.heading(col, text=col)
            # Alinear a la izquierda los campos de texto largo
            alineacion = "w" if col in ("Datos Anteriores", "Datos Nuevos") else "center"
            self.tabla.column(col, width=ancho, anchor=alineacion)

        # Implementación de barras de desplazamiento en ambos ejes
        scroll_y = ttk.Scrollbar(frame_main, orient="vertical", command=self.tabla.yview)
        scroll_x = ttk.Scrollbar(frame_main, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")
        self.tabla.pack(side="left", fill="both", expand=True)

    def listar_auditoria(self):
        """Pobla la grilla con los registros históricos de la base de datos."""
        for registro in self.tabla.get_children():
            self.tabla.delete(registro)
            
        registros = AuditoriaModel.obtener_registros()
        if registros:
            for fila in registros:
                # Recorte del timestamp para mejor visualización
                fecha_str = str(fila[4])[:19] 
                self.tabla.insert("", tk.END, values=(fila[0], fila[1], fila[2], fila[3], fecha_str, fila[5], fila[6]))