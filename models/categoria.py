from database.conexion import Conexion

class CategoriaModel:
    def listar(self):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("SELECT id_categoria, nombre, fecha_creacion FROM categorias ORDER BY id_categoria")
        datos = cursor.fetchall()
        conn.close()
        return datos

    def insertar(self, nombre):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("INSERT INTO categorias (nombre) VALUES (%s)", (nombre,))
        conn.commit()
        conn.close()

    def actualizar(self, id_cat, nombre):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("UPDATE categorias SET nombre = %s WHERE id_categoria = %s", (nombre, id_cat))
        conn.commit()
        conn.close()

    def eliminar(self, id_cat):
        conn = Conexion().conexion
        cursor = conn.cursor()
        cursor.execute("DELETE FROM categorias WHERE id_categoria = %s", (id_cat,))
        conn.commit()
        conn.close()