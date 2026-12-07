from models.tipo_cuenta import TipoCuentaModel

class TipoCuentaController:
    def __init__(self):
        self.modelo = TipoCuentaModel()

    def listar(self):
        return self.modelo.listar()

    def guardar(self, nombre):
        nombre = nombre.strip()
        if not nombre:
            return False, "Escribe el nombre del tipo de cuenta."
        try:
            self.modelo.insertar(nombre)
            return True, "Tipo de cuenta guardado."
        except Exception as e:
            return False, f"No se pudo guardar: {e}"

    def actualizar(self, id_tipo, nombre):
        if not id_tipo:
            return False, "Selecciona un registro primero."
        nombre = nombre.strip()
        if not nombre:
            return False, "El nombre no puede quedar vacío."
        try:
            self.modelo.actualizar(id_tipo, nombre)
            return True, "Tipo de cuenta actualizado."
        except Exception as e:
            return False, f"No se pudo actualizar: {e}"

    def eliminar(self, id_tipo):
        if not id_tipo:
            return False, "Selecciona un registro para eliminar."
        try:
            self.modelo.eliminar(id_tipo)
            return True, "Tipo de cuenta eliminado."
        except Exception:
            return False, "No se puede eliminar porque está en uso en una cuenta."