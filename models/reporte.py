from database.conexion import ConexionDB
import logging

class Reporte:
    @staticmethod
    def ingresos_por_medico():
        """Calcula el total de ingresos generados por cada médico en base a las facturas pagadas."""
        db = ConexionDB()
        query = """
            SELECT m.nombres + ' ' + m.apellidos AS Medico, 
                   COUNT(f.id_factura) AS Cantidad_Consultas, 
                   SUM(f.total) AS Total_Generado
            FROM Factura f
            INNER JOIN Reservacion r ON f.id_reserva = r.id_reserva
            INNER JOIN Medico m ON r.id_medico = m.id_medico
            WHERE f.estado_pago = 'PAGADO' AND f.eliminado = 0
            GROUP BY m.nombres, m.apellidos
            ORDER BY Total_Generado DESC
        """
        return db.ejecutar_consulta(query)

    @staticmethod
    def resumen_diario():
        """Agrupa los ingresos totales por día operativo."""
        db = ConexionDB()
        query = """
            SELECT CAST(fecha_factura AS DATE) AS Fecha, 
                   COUNT(id_factura) AS Facturas_Emitidas, 
                   SUM(total) AS Ingreso_Total
            FROM Factura
            WHERE estado_pago = 'PAGADO' AND eliminado = 0
            GROUP BY CAST(fecha_factura AS DATE)
            ORDER BY Fecha DESC
        """
        return db.ejecutar_consulta(query)