import ttkbootstrap as tb
from tkinter import messagebox
from styles import AppStyles
from controllers.cuenta_controller import CuentaController

class CuentaFormView(tb.Frame):
    def __init__(self, parent, navegar=None, cuenta=None):
        super().__init__(parent)
        self.navegar = navegar
        self.cuenta = cuenta
        self.ctrl = CuentaController()
        self.mapa_tipos = {}
        self.crear_widgets()
        self.cargar_tipos()

        #si viene cuenta, llenar campos para editar
        if self.cuenta:
            self.txt_nombre.insert(0, self.cuenta[1])
            self.cb_tipo.set(self.cuenta[2])

    def crear_widgets(self):
        titulo = "Editar Cuenta" if self.cuenta else "Nueva Cuenta"
        tb.Label(self, text=titulo, font=AppStyles.FUENTE_TITULO).pack(anchor="w", pady=(0, 15))

        card = tb.Labelframe(self, text="Datos de la cuenta", bootstyle="success", padding=20)
        card.pack(fill="x", anchor="n")

        tb.Label(card, text="Nombre de la cuenta:").grid(row=0, column=0, sticky="w", pady=8, padx=5)
        self.txt_nombre = tb.Entry(card, width=35)
        self.txt_nombre.grid(row=0, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Tipo de cuenta:").grid(row=1, column=0, sticky="w", pady=8, padx=5)
        self.cb_tipo = tb.Combobox(card, state="readonly", width=33)
        self.cb_tipo.grid(row=1, column=1, sticky="w", pady=8, padx=5)

        #solo pedir saldo inicial al crear cuenta nueva
        if not self.cuenta:
            tb.Label(card, text="Saldo inicial (L.):").grid(row=2, column=0, sticky="w", pady=8, padx=5)
            self.txt_saldo = tb.Entry(card, width=35)
            self.txt_saldo.insert(0, "0.00")
            self.txt_saldo.grid(row=2, column=1, sticky="w", pady=8, padx=5)

        btns = tb.Frame(self)
        btns.pack(fill="x", pady=15)

        tb.Button(btns, text="Guardar", bootstyle="success", command=self.guardar).pack(side="left", padx=5)
        tb.Button(btns, text="Volver", bootstyle="secondary-outline",
                  command=lambda: self.navegar("cuentas")).pack(side="left", padx=5)

    def cargar_tipos(self):
        tipos = self.ctrl.listar_tipos()
        self.mapa_tipos = {nombre: id_t for id_t, nombre in tipos}
        self.cb_tipo["values"] = list(self.mapa_tipos.keys())

    def guardar(self):
        id_tipo = self.mapa_tipos.get(self.cb_tipo.get())
        if self.cuenta:
            ok, msg = self.ctrl.actualizar(self.cuenta[0], self.txt_nombre.get(), id_tipo)
        else:
            ok, msg = self.ctrl.guardar(self.txt_nombre.get(), id_tipo, self.txt_saldo.get())

        if ok:
            messagebox.showinfo("Éxito", msg)
            self.navegar("cuentas")
        else:
            messagebox.showerror("Error", msg)