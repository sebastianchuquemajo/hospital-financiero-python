import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from tkinter import messagebox, filedialog
from models.detalle_factura import DetalleFactura
import logging

class GeneradorPDF:
    @staticmethod
    def generar_factura(datos_factura):
        """
        Dibuja y exporta un documento PDF con los datos de facturación.
        datos_factura = (id_factura, numero_factura, paciente, fecha, total, estado)
        """
        id_factura = datos_factura[0]
        numero_factura = datos_factura[1]
        paciente = datos_factura[2]
        fecha = str(datos_factura[3])[:10]
        total = float(datos_factura[4])

        # Abrir cuadro de diálogo para que el usuario elija dónde guardar
        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            initialfile=f"{numero_factura}.pdf",
            title="Guardar Comprobante PDF",
            filetypes=[("Documentos PDF", "*.pdf"), ("Todos los archivos", "*.*")]
        )

        if not ruta_archivo:
            return False # El usuario canceló la operación

        try:
            # Inicialización del lienzo PDF
            c = canvas.Canvas(ruta_archivo, pagesize=A4)
            width, height = A4

            # --- Encabezado del Documento ---
            c.setFont("Helvetica-Bold", 16)
            c.drawString(50, height - 50, "SISTEMA HOSPITALARIO ERP")
            c.drawString(50, height - 70, "COMPROBANTE DE PAGO ELECTRÓNICO")
            
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 100, f"Número de Factura: {numero_factura}")
            c.drawString(50, height - 120, f"Fecha de Emisión: {fecha}")
            c.drawString(50, height - 140, f"Paciente: {paciente}")
            
            # Línea separadora
            c.line(50, height - 155, width - 50, height - 155)

            # --- Cabecera de Detalles Técnicos ---
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, height - 180, "Descripción de Servicios")
            c.drawString(350, height - 180, "Cant.")
            c.drawString(420, height - 180, "P. Unit (S/)")
            c.drawString(500, height - 180, "Subtotal")
            
            c.line(50, height - 190, width - 50, height - 190)

            # --- Extracción y Renderizado de Datos ---
            detalles = DetalleFactura.obtener_por_factura(id_factura)
            y_pos = height - 210
            
            c.setFont("Helvetica", 11)
            if detalles:
                for d in detalles:
                    descripcion = str(d[0])[:40] # Truncar si el texto excede los márgenes
                    cantidad = str(d[1])
                    precio_unitario = float(d[2])
                    subtotal_item = float(d[3])

                    c.drawString(50, y_pos, descripcion)
                    c.drawString(355, y_pos, cantidad)
                    c.drawString(425, y_pos, f"{precio_unitario:.2f}")
                    c.drawString(505, y_pos, f"{subtotal_item:.2f}")
                    y_pos -= 20

            # --- Cálculos Financieros Finales ---
            c.line(50, y_pos - 10, width - 50, y_pos - 10)
            
            subtotal_neto = total / 1.18
            igv = total - subtotal_neto
            
            c.setFont("Helvetica-Bold", 12)
            c.drawString(380, y_pos - 35, "SUBTOTAL:")
            c.drawString(480, y_pos - 35, f"S/ {subtotal_neto:.2f}")
            
            c.drawString(380, y_pos - 55, "IGV (18%):")
            c.drawString(480, y_pos - 55, f"S/ {igv:.2f}")
            
            c.drawString(380, y_pos - 75, "TOTAL:")
            c.drawString(480, y_pos - 75, f"S/ {total:.2f}")

            # --- Pie de Página ---
            c.setFont("Helvetica-Oblique", 10)
            c.drawString(50, 50, "Documento generado por el ERP Financiero Hospitalario.")

            # Guardado del archivo
            c.save()
            logging.info(f"Comprobante PDF exportado con éxito en la ruta: {ruta_archivo}")
            return ruta_archivo

        except Exception as e:
            logging.error(f"Fallo en la generación del documento PDF: {e}")
            messagebox.showerror("Error de Exportación", "Se produjo un error al intentar generar el archivo PDF.")
            return False