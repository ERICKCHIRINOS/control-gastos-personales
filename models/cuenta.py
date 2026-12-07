from database.conexion import Conexion

class CuentaModel:
    def listar(self):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = """
            SELECT c.id_cuenta, c.nombre, tc.nombre, c.saldo_inicial, c.saldo_actual, c.fecha_creacion
            FROM cuentas c
            INNER JOIN tipos_cuenta tc ON c.id_tipo_cuenta = tc.id_tipo_cuenta
            ORDER BY c.id_cuenta
        """
        cursor.execute(sql)
        datos = cursor.fetchall()
        conn.close()
        return datos

    def obtener_balance(self):
        #traer totales generales para las tarjetas de arriba
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("SELECT total_ingresos, total_egresos, saldo_total_actual FROM vw_balance_general")
        fila = cursor.fetchone()
        conn.close()
        return fila if fila else (0.0, 0.0, 0.0)

    def insertar(self, nombre, id_tipo, saldo_inicial):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = "INSERT INTO cuentas (nombre, id_tipo_cuenta, saldo_inicial, saldo_actual) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nombre, id_tipo, saldo_inicial, saldo_inicial))
        conn.commit()
        conn.close()

    def actualizar(self, id_cuenta, nombre, id_tipo):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = "UPDATE cuentas SET nombre = %s, id_tipo_cuenta = %s WHERE id_cuenta = %s"
        cursor.execute(sql, (nombre, id_tipo, id_cuenta))
        conn.commit()
        conn.close()

    def eliminar(self, id_cuenta):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("DELETE FROM cuentas WHERE id_cuenta = %s", (id_cuenta,))
        conn.commit()
        conn.close()