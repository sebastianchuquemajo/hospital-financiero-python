import tkinter as tk
from tkinter import ttk
from models.pago import Pago

class PagosView:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_interfaz()
        self.cargar_caja_diaria()

    def construir_interfaz(self):
        frame_caja = tk.LabelFrame(self.parent, text="Cierre de Caja Diaria (Hoy)", font=("Arial", 12, "bold"), bg="#ECF0F1")
        frame_caja.pack(fill="both", expand=True, padx=20, pady=20)

        columnas = ("Método de Pago", "Total Recaudado (S/)")
        self.tabla = ttk.Treeview(frame_caja, columns=columnas, show="headings", height=10)

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="center")

        self.tabla.pack(side="top", fill="both", expand=True, padx=10, pady=10)

        self.lbl_total = tk.Label(frame_caja, text="TOTAL DEL DÍA: S/ 0.00", font=("Arial", 16, "bold"), bg="#27AE60", fg="white")
        self.lbl_total.pack(side="bottom", fill="x", pady=10)

    def cargar_caja_diaria(self):
        for registro in self.tabla.get_children():
            self.tabla.delete(registro)

        registros = Pago.obtener_caja_diaria()
        suma_total = 0

        if registros:
            for fila in registros:
                self.tabla.insert("", tk.END, values=(fila[0], f"S/ {fila[1]:.2f}"))
                suma_total += float(fila[1])

        self.lbl_total.config(text=f"TOTAL DEL DÍA: S/ {suma_total:.2f}")