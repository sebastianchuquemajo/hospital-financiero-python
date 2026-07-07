class ConsultasSQL:
    """Repositorio centralizado de consultas utilitarias para el ERP."""
    
    @staticmethod
    def query_verificar_existencia(tabla, campo):
        return f"SELECT COUNT(*) FROM {tabla} WHERE {campo} = ? AND eliminado = 0"

    @staticmethod
    def query_baja_logica(tabla, campo_id):
        return f"UPDATE {tabla} SET eliminado = 1, estado = 0 WHERE {campo_id} = ?"