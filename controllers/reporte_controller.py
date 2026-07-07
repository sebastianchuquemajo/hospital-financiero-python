from models.reporte import Reporte

class ReporteController:
    @staticmethod
    def obtener_data_medicos():
        return Reporte.ingresos_por_medico()
        
    @staticmethod
    def obtener_data_diaria():
        return Reporte.resumen_diario()