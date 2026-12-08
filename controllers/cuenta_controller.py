from models.cuenta import CuentaModel
from models.tipo_cuenta import TipoCuentaModel

class CuentaController:
    def __init__(self):
        self.modelo = CuentaModel()
        self.modelo_tipos = TipoCuentaModel()

    def listar(self):
        return self.modelo.listar()

    def listar_tipos(self):
        return self.modelo_tipos.listar()

    def obtener_balance(self):
        return self.modelo.obtener_balance()

    def guardar(self, nombre, id_tipo, saldo_txt):
        nombre = nombre.strip()
        if not nombre or not id_tipo:
            return False, "Completa el nombre y el tipo de cuenta."
        try:
            saldo = float(saldo_txt.strip() or "0")
        except ValueError:
            return False, "El saldo inicial debe ser un número."
        try:
            self.modelo.insertar(nombre, id_tipo, saldo)
            return True, "Cuenta guardada correctamente."
        except Exception as e:
            return False, f"No se pudo guardar: {e}"

    def actualizar(self, id_cuenta, nombre, id_tipo):
        if not id_cuenta:
            return False, "Selecciona una cuenta primero."
        nombre = nombre.strip()
        if not nombre or not id_tipo:
            return False, "Completa el nombre y el tipo."
        try:
            self.modelo.actualizar(id_cuenta, nombre, id_tipo)
            return True, "Cuenta actualizada correctamente."
        except Exception as e:
            return False, f"No se pudo actualizar: {e}"

    def eliminar(self, id_cuenta):
        if not id_cuenta:
            return False, "Selecciona una cuenta."
        try:
            self.modelo.eliminar(id_cuenta)
            return True, "Cuenta eliminada."
        except Exception:
            return False, "No se puede eliminar una cuenta que ya tiene movimientos."