import tkinter as tk
from tkinter import messagebox

# Importaciones de todos los módulos del sistema
from views.dashboard_indicadores import DashboardIndicadores
from views.pacientes import PacientesView
from views.medicos import MedicosView
from views.citas import CitasView
from views.facturas import FacturasView
from views.pagos import PagosView
from views.reportes import ReportesView
from views.auditoria import AuditoriaView

class DashboardView:
    def __init__(self, root, usuario_data):
        self.root = root
        self.usuario_data = usuario_data
        self.root.title("Hospital ERP - Panel Principal")
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height-70}+0+0")
        self.root.configure(bg="#ECF0F1")
        
        self.construir_interfaz()

    def construir_interfaz(self):
        # PANEL LATERAL
        self.frame_lateral = tk.Frame(self.root, bg="#2C3E50", width=250)
        self.frame_lateral.pack(side="left", fill="y")
        self.frame_lateral.pack_propagate(False)
        
        nombre_completo = f"{self.usuario_data[2]} {self.usuario_data[3]}"
        tk.Label(self.frame_lateral, text="HOSPITAL ERP", font=("Arial", 16, "bold"), bg="#E74C3C", fg="white", pady=15).pack(fill="x")
        tk.Label(self.frame_lateral, text=f"Usuario:\n{nombre_completo}", font=("Arial", 10), bg="#2C3E50", fg="#BDC3C7", pady=10).pack(fill="x")
        
        # Opciones de Navegación Completas
        botones = [
            ("Panel Principal", self.abrir_indicadores),
            ("Módulo Pacientes", self.abrir_pacientes),
            ("Personal Médico", self.abrir_medicos),
            ("Gestión de Citas", self.abrir_citas),
            ("Facturación y Caja", self.abrir_facturacion),
            ("Cierre de Caja Diaria", self.abrir_pagos),
            ("Reportes Gerenciales", self.abrir_reportes),
            ("Auditoría del Sistema", self.abrir_auditoria) # <-- NUEVO ENLACE
        ]
        
        for texto, comando in botones:
            btn = tk.Button(self.frame_lateral, text=texto, font=("Arial", 12, "bold"), bg="#34495E", fg="white", relief="flat", cursor="hand2", command=comando)
            btn.pack(fill="x", pady=2, padx=10, ipady=8)
            
        tk.Button(self.frame_lateral, text="Cerrar Sesión", font=("Arial", 12, "bold"), bg="#C0392B", fg="white", relief="flat", cursor="hand2", command=self.cerrar_sesion).pack(side="bottom", fill="x", pady=20, padx=10, ipady=8)

        # ÁREA DE TRABAJO PRINCIPAL
        self.frame_principal = tk.Frame(self.root, bg="#ECF0F1")
        self.frame_principal.pack(side="right", fill="both", expand=True)
        
        # Carga el panel de gráficos por defecto al arrancar
        DashboardIndicadores(self.frame_principal)

    # --- MÉTODOS DE NAVEGACIÓN ---
    def limpiar_panel(self):
        for widget in self.frame_principal.winfo_children():
            widget.destroy()

    def abrir_indicadores(self):
        self.limpiar_panel()
        DashboardIndicadores(self.frame_principal)

    def abrir_pacientes(self):
        self.limpiar_panel()
        PacientesView(self.frame_principal)

    def abrir_medicos(self):
        self.limpiar_panel()
        MedicosView(self.frame_principal)

    def abrir_citas(self):
        self.limpiar_panel()
        CitasView(self.frame_principal, self.usuario_data[0])

    def abrir_facturacion(self):
        self.limpiar_panel()
        FacturasView(self.frame_principal)

    def abrir_pagos(self):
        self.limpiar_panel()
        PagosView(self.frame_principal)

    def abrir_reportes(self):
        self.limpiar_panel()
        ReportesView(self.frame_principal)

    def abrir_auditoria(self):
        self.limpiar_panel()
        AuditoriaView(self.frame_principal)    

    def cerrar_sesion(self):
        if messagebox.askyesno("Cerrar Sesión", "¿Está seguro que desea salir del sistema?"):
            self.root.destroy()