from database.conexion import ConexionDB

class DashboardController:
    @staticmethod
    def obtener_indicadores():
        db = ConexionDB()
        
        # 1. Total Facturado y Cantidad de Facturas
        query_pagado = """
            SELECT SUM(total), COUNT(id_factura)
            FROM Factura 
            WHERE estado_pago = 'PAGADO' AND eliminado = 0
        """
        res_pagado = db.ejecutar_consulta(query_pagado)
        total_facturado = res_pagado[0][0] if res_pagado and res_pagado[0][0] else 0
        cantidad = res_pagado[0][1] if res_pagado and res_pagado[0][1] else 0

        # 2. Total de Dinero Pendiente (Citas no cobradas)
        query_pendiente = """
            SELECT SUM(precio)
            FROM Reservacion 
            WHERE id_estado = 1 AND eliminado = 0
        """
        res_pendiente = db.ejecutar_consulta(query_pendiente)
        total_pendiente = res_pendiente[0][0] if res_pendiente and res_pendiente[0][0] else 0

        return total_facturado, cantidad, total_pendiente