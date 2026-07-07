from database.conexion import ConexionDB
import logging
from datetime import datetime

class Factura:
    @staticmethod
    def obtener_citas_pendientes():
        db = ConexionDB()
        query = """
            SELECT r.id_reserva, r.fecha_cita, p.nombres + ' ' + p.apellidos AS Paciente,
                   m.nombres + ' ' + m.apellidos AS Medico, r.precio, r.id_paciente, r.titulo
            FROM Reservacion r
            INNER JOIN Paciente p ON r.id_paciente = p.id_paciente
            INNER JOIN Medico m ON r.id_medico = m.id_medico
            WHERE r.eliminado = 0 AND r.id_estado = 1
            AND r.id_reserva NOT IN (SELECT id_reserva FROM Factura WHERE id_reserva IS NOT NULL AND eliminado = 0)
            ORDER BY r.fecha_cita ASC
        """
        return db.ejecutar_consulta(query)

    @staticmethod
    def generar_numero_factura():
        db = ConexionDB()
        query = "SELECT COUNT(*) FROM Factura"
        resultado = db.ejecutar_consulta(query)
        cantidad = resultado[0][0] + 1 if resultado else 1
        anio_actual = datetime.now().year
        return f"FAC-{anio_actual}-{cantidad:06d}"

    @staticmethod
    def emitir_factura(id_reserva, id_paciente, precio, descripcion_cita, id_pago):
        db = ConexionDB()
        if not db.conectar():
            return False

        try:
            subtotal = round(float(precio) / 1.18, 2)
            igv = round(float(precio) - subtotal, 2)
            total = float(precio)
            numero_factura = Factura.generar_numero_factura()

            query_factura = """
                INSERT INTO Factura (numero_factura, id_paciente, id_reserva, subtotal, igv, total, estado_pago)
                OUTPUT INSERTED.id_factura
                VALUES (?, ?, ?, ?, ?, ?, 'PAGADO')
            """
            params_factura = (numero_factura, id_paciente, id_reserva, subtotal, igv, total)
            db.cursor.execute(query_factura, params_factura)
            id_factura_generada = db.cursor.fetchone()[0]

            query_detalle = """
                INSERT INTO DetalleFactura (id_factura, descripcion, cantidad, precio_unitario, subtotal)
                VALUES (?, ?, 1, ?, ?)
            """
            params_detalle = (id_factura_generada, f"Consulta: {descripcion_cita}", total, total)
            db.cursor.execute(query_detalle, params_detalle)

            # AQUI: Actualizamos el estado a ATENDIDA (4) y guardamos el TIPO DE PAGO seleccionado
            query_reserva = "UPDATE Reservacion SET id_estado = 4, id_pago = ? WHERE id_reserva = ?"
            db.cursor.execute(query_reserva, (id_pago, id_reserva))

            db.conexion.commit()
            return True

        except Exception as e:
            db.conexion.rollback()
            logging.error(f"Error en transacción: {e}")
            return False
        finally:
            db.desconectar()

    @staticmethod
    def obtener_todas():
        db = ConexionDB()
        query = """
            SELECT f.id_factura, f.numero_factura, p.nombres + ' ' + p.apellidos AS Paciente,
                   f.fecha_factura, f.total, f.estado_pago
            FROM Factura f
            INNER JOIN Paciente p ON f.id_paciente = p.id_paciente
            WHERE f.eliminado = 0
            ORDER BY f.id_factura DESC
        """
        return db.ejecutar_consulta(query)