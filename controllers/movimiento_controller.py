from models.movimiento import MovimientoModel
from models.cuenta import CuentaModel
from models.categoria import CategoriaModel

class MovimientoController:
    def __init__(self):
        self.modelo = MovimientoModel()
        self.modelo_cuentas = CuentaModel()
        self.modelo_cats = CategoriaModel()

    def listar_filtrado(self, id_cuenta=None, id_categoria=None, tipo=None, busqueda=""):
        return self.modelo.listar_filtrado(id_cuenta, id_categoria, tipo, busqueda.strip())

    def listar_cuentas(self):
        return self.modelo_cuentas.listar()

    def listar_categorias(self):
        return self.modelo_cats.listar()

    def validar(self, desc, monto_txt, tipo, fecha, id_cuenta, id_categoria):
        desc = desc.strip()
        fecha = fecha.strip()
        if not all([desc, tipo, fecha, id_cuenta, id_categoria]):
            return None, "Todos los campos son obligatorios."
        try:
            monto = float(monto_txt.strip())
            if monto <= 0:
                return None, "El monto debe ser mayor que 0."
        except ValueError:
            return None, "El monto debe ser un número válido."
        return (desc, monto, tipo, fecha, id_cuenta, id_categoria), ""

    def guardar(self, desc, monto_txt, tipo, fecha, id_cuenta, id_categoria):
        datos, error = self.validar(desc, monto_txt, tipo, fecha, id_cuenta, id_categoria)
        if error:
            return False, error
        try:
            self.modelo.insertar(*datos)
            return True, "Movimiento registrado."
        except Exception as e:
            return False, f"No se pudo guardar: {e}"

    def actualizar(self, id_mov, desc, monto_txt, tipo, fecha, id_cuenta, id_categoria):
        if not id_mov:
            return False, "Selecciona un movimiento."
        datos, error = self.validar(desc, monto_txt, tipo, fecha, id_cuenta, id_categoria)
        if error:
            return False, error
        try:
            self.modelo.actualizar(id_mov, *datos)
            return True, "Movimiento actualizado."
        except Exception as e:
            return False, f"No se pudo actualizar: {e}"

    def eliminar(self, id_mov):
        if not id_mov:
            return False, "Selecciona un movimiento para eliminar."
        try:
            self.modelo.eliminar(id_mov)
            return True, "Movimiento eliminado y saldo ajustado."
        except Exception as e:
            return False, f"No se pudo eliminar: {e}"