import pyodbc
import logging

class ConexionDB:
    def __init__(self):
        # Configuración de conexión a SQL Server
        self.server = 'localhost' # Modificar si su servidor tiene otra instancia (ej. .\SQLEXPRESS)
        self.database = 'HospitalCitas'
        
        # Cadena de conexión usando Windows Authentication (Trusted_Connection)
        self.connection_string = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={self.server};"
            f"DATABASE={self.database};"
            f"Trusted_Connection=yes;"
        )
        self.conexion = None
        self.cursor = None

    def conectar(self):
        try:
            self.conexion = pyodbc.connect(self.connection_string)
            self.cursor = self.conexion.cursor()
            return True
        except pyodbc.Error as e:
            logging.error(f"Error de conexión a la base de datos: {e}")
            return False

    def desconectar(self):
        if self.cursor:
            self.cursor.close()
        if self.conexion:
            self.conexion.close()

    def ejecutar_consulta(self, query, parametros=None):
        try:
            self.conectar()
            if parametros:
                self.cursor.execute(query, parametros)
            else:
                self.cursor.execute(query)
            
            # Si es una consulta de lectura (SELECT), retornamos los registros
            if query.strip().upper().startswith("SELECT"):
                resultados = self.cursor.fetchall()
                self.desconectar()
                return resultados
            
            # Si es DML (INSERT, UPDATE, DELETE), confirmamos los cambios
            self.conexion.commit()
            self.desconectar()
            return True
            
        except pyodbc.Error as e:
            logging.error(f"Error ejecutando consulta: {e}")
            if self.conexion:
                self.conexion.rollback() # Revertir en caso de fallo táctico
            self.desconectar()
            return False