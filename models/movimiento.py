from database.conexion import Conexion

class MovimientoModel:
    def listar_filtrado(self, id_cuenta=None, id_categoria=None, tipo=None, busqueda=""):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = """
            SELECT m.id_movimiento, m.fecha_movimiento, m.tipo, m.descripcion,
                m.monto, c.nombre, cat.nombre
            FROM movimientos m
            INNER JOIN cuentas c ON m.id_cuenta = c.id_cuenta
            INNER JOIN categorias cat ON m.id_categoria = cat.id_categoria
            WHERE 1=1
        """
        params = []

        #agregar filtros solo si el usuario eligio alguno
        if id_cuenta:
            sql += " AND m.id_cuenta = %s"
            params.append(id_cuenta)
        if id_categoria:
            sql += " AND m.id_categoria = %s"
            params.append(id_categoria)
        if tipo and tipo != "Todos":
            sql += " AND m.tipo = %s"
            params.append(tipo)
        if busqueda:
            sql += " AND m.descripcion LIKE %s"
            params.append(f"%{busqueda}%")

        sql += " ORDER BY m.fecha_movimiento DESC, m.id_movimiento DESC"
        cursor.execute(sql, tuple(params))
        datos = cursor.fetchall()
        conn.close()
        return datos

    def insertar(self, desc, monto, tipo, fecha, id_cuenta, id_categoria):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = """
            INSERT INTO movimientos (descripcion, monto, tipo, fecha_movimiento, id_cuenta, id_categoria)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (desc, monto, tipo, fecha, id_cuenta, id_categoria))
        conn.commit()
        conn.close()

    def actualizar(self, id_mov, desc, monto, tipo, fecha, id_cuenta, id_categoria):
        conn = Conexion().conexion
        cursor = conn.cursor()
        sql = """
            UPDATE movimientos
            SET descripcion=%s, monto=%s, tipo=%s, fecha_movimiento=%s, id_cuenta=%s, id_categoria=%s
            WHERE id_movimiento=%s
        """
        cursor.execute(sql, (desc, monto, tipo, fecha, id_cuenta, id_categoria, id_mov))
        conn.commit()
        conn.close()

    def eliminar(self, id_mov):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("DELETE FROM movimientos WHERE id_movimiento = %s", (id_mov,))
        conn.commit()
        conn.close()