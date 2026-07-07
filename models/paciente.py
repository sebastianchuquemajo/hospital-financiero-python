# Archivo: models/paciente.py
from database.conexion import ConexionDB
from models.persona import Persona

# HERENCIA: Paciente hereda de Persona
class Paciente(Persona):
    def __init__(self, nombres, apellidos, genero, fecha_nacimiento, telefono):
        # Llama al constructor de la clase Padre
        super().__init__(nombres, apellidos, genero, fecha_nacimiento, telefono)

    # POLIMORFISMO: Implementación específica para guardar un Paciente
    def registrar(self):
        db = ConexionDB()
        query = """
            INSERT INTO Paciente (nombres, apellidos, genero, fecha_nacimiento, telefono, estado, eliminado, fecha_creacion)
            VALUES (?, ?, ?, ?, ?, 1, 0, GETDATE())
        """
        parametros = (self.nombres, self.apellidos, self.genero, self.fecha_nacimiento, self.telefono)
        return db.ejecutar_consulta(query, parametros)

    @staticmethod
    def obtener_todos():
        db = ConexionDB()
        query = "SELECT id_paciente, nombres, apellidos, genero, fecha_nacimiento, telefono FROM Paciente WHERE eliminado = 0 ORDER BY id_paciente DESC"
        return db.ejecutar_consulta(query)

    @staticmethod
    def actualizar(id_paciente, nombres, apellidos, genero, fecha_nacimiento, telefono):
        db = ConexionDB()
        query = """
            UPDATE Paciente 
            SET nombres = ?, apellidos = ?, genero = ?, fecha_nacimiento = ?, telefono = ?, fecha_actualizacion = GETDATE()
            WHERE id_paciente = ?
        """
        return db.ejecutar_consulta(query, (nombres, apellidos, genero, fecha_nacimiento, telefono, id_paciente))

    @staticmethod
    def eliminar(id_paciente):
        db = ConexionDB()
        return db.ejecutar_consulta("UPDATE Paciente SET eliminado = 1 WHERE id_paciente = ?", (id_paciente,))