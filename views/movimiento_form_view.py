import ttkbootstrap as tb
from tkinter import messagebox
from styles import AppStyles
from controllers.movimiento_controller import MovimientoController

class MovimientoFormView(tb.Frame):
    def __init__(self, parent, navegar=None, movimiento=None):
        super().__init__(parent)
        self.navegar = navegar
        self.movimiento = movimiento
        self.ctrl = MovimientoController()
        self.mapa_cuentas = {}
        self.mapa_cats = {}
        self.crear_widgets()
        self.cargar_combos()

        #si viene un movimiento, llenar los campos
        if self.movimiento:
            self.txt_fecha.entry.delete(0, "end")
            self.txt_fecha.entry.insert(0, str(self.movimiento[1]))
            self.cb_tipo.set(self.movimiento[2])
            self.txt_desc.insert(0, self.movimiento[3])
            self.txt_monto.insert(0, str(self.movimiento[4]))
            self.cb_cuenta.set(self.movimiento[5])
            self.cb_cat.set(self.movimiento[6])

    def crear_widgets(self):
        titulo = "Editar Movimiento" if self.movimiento else "Nuevo Movimiento"
        tb.Label(self, text=titulo, font=AppStyles.FUENTE_TITULO).pack(anchor="w", pady=(0, 15))

        card = tb.Labelframe(self, text="Detalle del movimiento", bootstyle="success", padding=20)
        card.pack(fill="x", anchor="n")

        tb.Label(card, text="Descripción:").grid(row=0, column=0, sticky="w", pady=8, padx=5)
        self.txt_desc = tb.Entry(card, width=38)
        self.txt_desc.grid(row=0, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Monto (L.):").grid(row=1, column=0, sticky="w", pady=8, padx=5)
        self.txt_monto = tb.Entry(card, width=20)
        self.txt_monto.grid(row=1, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Tipo:").grid(row=2, column=0, sticky="w", pady=8, padx=5)
        self.cb_tipo = tb.Combobox(card, values=["ingreso", "egreso"], state="readonly", width=18)
        self.cb_tipo.set("egreso")
        self.cb_tipo.grid(row=2, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Cuenta:").grid(row=3, column=0, sticky="w", pady=8, padx=5)
        self.cb_cuenta = tb.Combobox(card, state="readonly", width=35)
        self.cb_cuenta.grid(row=3, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Categoría:").grid(row=4, column=0, sticky="w", pady=8, padx=5)
        self.cb_cat = tb.Combobox(card, state="readonly", width=35)
        self.cb_cat.grid(row=4, column=1, sticky="w", pady=8, padx=5)

        tb.Label(card, text="Fecha:").grid(row=5, column=0, sticky="w", pady=8, padx=5)
        #calendario de ttkbootstrap
        self.txt_fecha = tb.DateEntry(card, dateformat="%Y-%m-%d", bootstyle="success")
        self.txt_fecha.grid(row=5, column=1, sticky="w", pady=8, padx=5)

        btns = tb.Frame(self)
        btns.pack(fill="x", pady=15)

        tb.Button(btns, text="Guardar", bootstyle="success", command=self.guardar).pack(side="left", padx=5)
        tb.Button(btns, text="Volver", bootstyle="secondary-outline",
                command=lambda: self.navegar("movimientos")).pack(side="left", padx=5)

    def cargar_combos(self):
        cuentas = self.ctrl.listar_cuentas()
        self.mapa_cuentas = {c[1]: c[0] for c in cuentas}
        self.cb_cuenta["values"] = list(self.mapa_cuentas.keys())

        cats = self.ctrl.listar_categorias()
        self.mapa_cats = {c[1]: c[0] for c in cats}
        self.cb_cat["values"] = list(self.mapa_cats.keys())

    def guardar(self):
        id_c = self.mapa_cuentas.get(self.cb_cuenta.get())
        id_cat = self.mapa_cats.get(self.cb_cat.get())
        fecha = self.txt_fecha.entry.get()

        if self.movimiento:
            ok, msg = self.ctrl.actualizar(
                self.movimiento[0], self.txt_desc.get(), self.txt_monto.get(),
                self.cb_tipo.get(), fecha, id_c, id_cat
            )
        else:
            ok, msg = self.ctrl.guardar(
                self.txt_desc.get(), self.txt_monto.get(),
                self.cb_tipo.get(), fecha, id_c, id_cat
            )

        if ok:
            messagebox.showinfo("Éxito", msg)
            self.navegar("movimientos")
        else:
            messagebox.showerror("Error", msg)