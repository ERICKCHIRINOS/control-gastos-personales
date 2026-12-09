from database.conexion import Conexion

class ReporteModel:
    def obtener_vista(self, nombre_vista):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {nombre_vista}")
        datos = cursor.fetchall()
        conn.close()
        return datos

    def obtener_bitacora(self):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = """SELECT id_actividad, accion, detalle, monto_afectado, saldo_cuenta_resultante, fecha_actividad FROM bitacora_actividades ORDER BY id_actividad DESC"""
        cursor.execute(sql)
        datos = cursor.fetchall()
        conn.close()
        return datos