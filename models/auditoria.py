from database.conexion import ConexionDB

class AuditoriaModel:
    @staticmethod
    def obtener_registros():
        """Recupera el historial de acciones capturadas por los triggers en SQL Server."""
        db = ConexionDB()
        query = """
            SELECT id_auditoria, tabla, accion, usuario_bd, fecha, datos_anteriores, datos_nuevos
            FROM Auditoria
            ORDER BY fecha DESC
        """
        return db.ejecutar_consulta(query)