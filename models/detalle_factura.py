from database.conexion import ConexionDB

class DetalleFactura:
    @staticmethod
    def obtener_por_factura(id_factura):
        """Recupera los conceptos cobrados asociados a un comprobante específico."""
        db = ConexionDB()
        query = """
            SELECT descripcion, cantidad, precio_unitario, subtotal 
            FROM DetalleFactura 
            WHERE id_factura = ?
        """
        return db.ejecutar_consulta(query, (id_factura,))