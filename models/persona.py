# Archivo: models/persona.py
from abc import ABC, abstractmethod

# CLASE PADRE (Demuestra Herencia)
class Persona(ABC):
    def __init__(self, nombres, apellidos, genero, fecha_nacimiento, telefono):
        self.nombres = nombres
        self.apellidos = apellidos
        self.genero = genero
        self.fecha_nacimiento = fecha_nacimiento
        self.telefono = telefono

    @abstractmethod
    def registrar(self):
        """
        Método abstracto. Obliga a las clases hijas a usar POLIMORFISMO.
        Cada hijo implementará este método de forma distinta.
        """
        pass