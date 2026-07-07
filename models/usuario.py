from database.conexion import ConexionDB
import hashlib
import logging

class Usuario:
    def __init__(self, username, nombres, apellidos, email, password_hash, id_usuario=None):
        self.id_usuario = id_usuario
        self.username = username
        self.nombres = nombres
        self.apellidos = apellidos
        self.email = email
        self.password_hash = password_hash

    @staticmethod
    def generar_hash(password):
        """Genera un hash SHA-256 para la contraseña."""
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    @staticmethod
    def autenticar(username, password_plano):
        """
        Verifica las credenciales del usuario. 
        Retorna los datos del usuario si el hash coincide y está activo.
        """
        db = ConexionDB()
        password_hasheada = Usuario.generar_hash(password_plano)
        
        query = """
            SELECT id_usuario, username, nombres, apellidos, email, estado_activo 
            FROM Usuario 
            WHERE username = ? AND password_hash = ? AND eliminado = 0
        """
        parametros = (username, password_hasheada)
        resultado = db.ejecutar_consulta(query, parametros)
        
        if resultado and len(resultado) > 0:
            usuario_data = resultado[0]
            if usuario_data[5] == 1: # Verifica estado_activo
                logging.info(f"Autenticación exitosa para el usuario: {username}")
                return usuario_data
            else:
                logging.warning(f"Intento de acceso de usuario inactivo: {username}")
                return None
        logging.warning(f"Fallo de autenticación para el usuario: {username}")
        return None