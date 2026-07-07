from database.conexion import ConexionDB
import logging

class Reservacion:
    def __init__(self, titulo, fecha_cita, hora_cita, precio, id_paciente, id_usuario, id_medico, id_pago=1, id_estado=1, id_reserva=None):
        self.id_reserva = id_reserva
        self.titulo = titulo
        self.fecha_cita = fecha_cita
        self.hora_cita = hora_cita
        self.precio = precio
        self.id_paciente = id_paciente
        self.id_usuario = id_usuario
        self.id_medico = id_medico
        self.id_pago = id_pago      # 1: Efectivo por defecto
        self.id_estado = id_estado  # 1: PENDIENTE por defecto

    def guardar(self):
        """Ejecuta la inserción de una nueva cita médica."""
        db = ConexionDB()
        query = """
            INSERT INTO Reservacion (titulo, fecha_cita, hora_cita, precio, id_paciente, id_usuario, id_medico, id_pago, id_estado)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        parametros = (self.titulo, self.fecha_cita, self.hora_cita, self.precio, 
                      self.id_paciente, self.id_usuario, self.id_medico, self.id_pago, self.id_estado)
        
        resultado = db.ejecutar_consulta(query, parametros)
        if resultado:
            logging.info(f"Cita '{self.titulo}' registrada con éxito.")
        return resultado

    @staticmethod
    def obtener_todas():
        """Recupera la lista de citas uniendo las tablas Paciente, Médico y Estado."""
        db = ConexionDB()
        query = """
            SELECT r.id_reserva, r.fecha_cita, r.hora_cita, 
                   p.nombres + ' ' + p.apellidos AS Paciente,
                   m.nombres + ' ' + m.apellidos AS Medico,
                   r.precio, e.nombre AS Estado
            FROM Reservacion r
            INNER JOIN Paciente p ON r.id_paciente = p.id_paciente
            INNER JOIN Medico m ON r.id_medico = m.id_medico
            INNER JOIN Estado e ON r.id_estado = e.id_estado
            WHERE r.eliminado = 0
            ORDER BY r.fecha_cita DESC, r.hora_cita DESC
        """
        return db.ejecutar_consulta(query)
        
    @staticmethod
    def anular(id_reserva):
        """Actualiza el estado de la reserva a CANCELADA (id_estado = 3)."""
        db = ConexionDB()
        query = "UPDATE Reservacion SET id_estado = 3 WHERE id_reserva = ?"
        return db.ejecutar_consulta(query, (id_reserva,))