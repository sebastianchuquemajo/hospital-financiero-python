from models.factura import Factura

class FacturaController:
    @staticmethod
    def procesar_emision(id_reserva, id_paciente, precio, descripcion):
        """Intermediario para la ejecución transaccional de facturación."""
        return Factura.emitir_factura(id_reserva, id_paciente, precio, descripcion)