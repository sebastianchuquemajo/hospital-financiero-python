from database.conexion import ConexionDB

class Pago:
    @staticmethod
    def obtener_caja_diaria():
        """Calcula los ingresos estandarizados del día agrupados por método de pago."""
        db = ConexionDB()
        query = """
            SELECT tp.nombre AS Metodo_Pago, SUM(f.total) AS Total
            FROM Factura f
            INNER JOIN Reservacion r ON f.id_reserva = r.id_reserva
            INNER JOIN TipoPago tp ON r.id_pago = tp.id_pago
            WHERE f.estado_pago = 'PAGADO' AND f.eliminado = 0
            AND CAST(f.fecha_factura AS DATE) = CAST(GETDATE() AS DATE)
            GROUP BY tp.nombre
        """
        return db.ejecutar_consulta(query)