import pandas as pd
from tkinter import messagebox, filedialog
import logging

class GeneradorExcel:
    @staticmethod
    def exportar_dataframe(datos, columnas, nombre_sugerido):
        """
        Convierte una matriz de datos en un archivo de Excel y gestiona su almacenamiento.
        """
        if not datos:
            messagebox.showwarning("Advertencia", "No hay datos disponibles para exportar.")
            return False
            
        # Creación de la estructura de datos
        df = pd.DataFrame(datos, columns=columnas)
        
        # Diálogo del sistema operativo para guardar el archivo
        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            initialfile=nombre_sugerido,
            title="Guardar Reporte Excel",
            filetypes=[("Archivos Excel", "*.xlsx"), ("Todos los archivos", "*.*")]
        )
        
        if ruta_archivo:
            try:
                # Motor openpyxl requerido para escribir el .xlsx
                df.to_excel(ruta_archivo, index=False, engine='openpyxl')
                messagebox.showinfo("Exportación Exitosa", f"El archivo ha sido guardado correctamente en:\n{ruta_archivo}")
                logging.info(f"Reporte Excel exportado con éxito: {ruta_archivo}")
                return True
            except Exception as e:
                messagebox.showerror("Error de Exportación", f"No se pudo guardar el archivo.\nDetalle: {str(e)}")
                logging.error(f"Fallo al exportar Excel: {e}")
                return False
        return False