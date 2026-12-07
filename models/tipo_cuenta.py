from database.conexion import Conexion

class TipoCuentaModel:
    def listar(self):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("SELECT id_tipo_cuenta, nombre FROM tipos_cuenta ORDER BY id_tipo_cuenta")
        datos = cursor.fetchall()
        conn.close()
        return datos

    def insertar(self, nombre):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tipos_cuenta (nombre) VALUES (%s)", (nombre,))
        conn.commit()
        conn.close()

    def actualizar(self, id_tipo, nombre):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("UPDATE tipos_cuenta SET nombre = %s WHERE id_tipo_cuenta = %s", (nombre, id_tipo))
        conn.commit()
        conn.close()

    def eliminar(self, id_tipo):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tipos_cuenta WHERE id_tipo_cuenta = %s", (id_tipo,))
        conn.commit()
        conn.close()