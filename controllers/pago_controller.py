from models.pago import Pago

class PagoController:
    @staticmethod
    def obtener_resumen_caja():
        """Obtiene y formatea los datos de ingresos diarios."""
        return Pago.obtener_caja_diaria()