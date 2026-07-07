# Archivo: models/medico.py
from database.conexion import ConexionDB
from models.persona import Persona

# HERENCIA: Medico hereda de Persona
class Medico(Persona):
    def __init__(self, nombres, apellidos, genero, fecha_nacimiento, telefono, email, numero_colegiatura):
        # Llama al constructor de la clase Padre
        super().__init__(nombres, apellidos, genero, fecha_nacimiento, telefono)
        # Atributos exclusivos del Médico
        self.email = email
        self.numero_colegiatura = numero_colegiatura

    # POLIMORFISMO: Implementación específica para guardar un Médico
    def registrar(self):
        db = ConexionDB()
        query = """
            INSERT INTO Medico (nombres, apellidos, genero, fecha_nacimiento, email, telefono, numero_colegiatura, estado, eliminado, fecha_creacion)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0, GETDATE())
        """
        parametros = (self.nombres, self.apellidos, self.genero, self.fecha_nacimiento, self.email, self.telefono, self.numero_colegiatura)
        return db.ejecutar_consulta(query, parametros)

    @staticmethod
    def obtener_todos():
        db = ConexionDB()
        query = "SELECT id_medico, nombres, apellidos, genero, fecha_nacimiento, email, numero_colegiatura FROM Medico WHERE eliminado = 0 ORDER BY id_medico DESC"
        return db.ejecutar_consulta(query)
        
    @staticmethod
    def eliminar(id_medico):
        db = ConexionDB()
        return db.ejecutar_consulta("UPDATE Medico SET eliminado = 1 WHERE id_medico = ?", (id_medico,))