import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from controllers.dashboard_controller import DashboardController

class DashboardIndicadores:
    def __init__(self, parent_frame):
        self.parent = parent_frame
        self.construir_panel_indicadores()

    def construir_panel_indicadores(self):
        # Ahora recibe 3 valores reales de la Base de Datos
        total, cantidad, pendiente = DashboardController.obtener_indicadores()
        
        frame_cards = tk.Frame(self.parent, bg="#ECF0F1")
        frame_cards.pack(fill="x", pady=20)
        
        tk.Label(frame_cards, text=f"Total Facturado:\nS/ {total or 0}", font=("Arial", 14, "bold"), 
                 bg="#2ECC71", fg="white", width=20, height=3).pack(side="left", padx=20)
        
        tk.Label(frame_cards, text=f"Facturas Emitidas:\n{cantidad or 0}", font=("Arial", 14, "bold"), 
                 bg="#3498DB", fg="white", width=20, height=3).pack(side="left", padx=20)

        # Gráfico actualizado con valores dinámicos
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.bar(['Facturado', 'Pendiente'], [total or 0, pendiente or 0], color=['#2ECC71', '#E74C3C'])
        ax.set_title("Resumen de Ingresos (Tiempo Real)")
        
        canvas = FigureCanvasTkAgg(fig, master=self.parent)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)