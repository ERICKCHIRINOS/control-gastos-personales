from models.categoria import CategoriaModel

class CategoriaController:
    def __init__(self):
        self.modelo = CategoriaModel()

    def listar(self):
        return self.modelo.listar()

    def guardar(self, nombre):
        nombre = nombre.strip()
        if not nombre:
            return False, "Escribe el nombre de la categoría."
        try:
            self.modelo.insertar(nombre)
            return True, "Categoría guardada."
        except Exception as e:
            return False, f"No se pudo guardar: {e}"

    def actualizar(self, id_cat, nombre):
        if not id_cat:
            return False, "Selecciona una categoría."
        nombre = nombre.strip()
        if not nombre:
            return False, "El nombre es obligatorio."
        try:
            self.modelo.actualizar(id_cat, nombre)
            return True, "Categoría actualizada."
        except Exception as e:
            return False, f"No se pudo actualizar: {e}"

    def eliminar(self, id_cat):
        if not id_cat:
            return False, "Selecciona una categoría para eliminar."
        try:
            self.modelo.eliminar(id_cat)
            return True, "Categoría eliminada."
        except Exception:
            return False, "No se puede eliminar porque tiene movimientos asociados."