import ttkbootstrap as tb
from tkinter import messagebox
from styles import AppStyles
from controllers.cuenta_controller import CuentaController

class CuentasView(tb.Frame):
    def __init__(self, parent, navegar=None):
        super().__init__(parent)
        self.navegar = navegar
        self.ctrl = CuentaController()
        self.crear_widgets()
        self.cargar_datos()

    def crear_widgets(self):
        #encabezado y botones de accion
        top = tb.Frame(self)
        top.pack(fill="x", pady=(0, 12))

        tb.Label(top, text="Mis Cuentas", font=AppStyles.FUENTE_TITULO).pack(side="left")

        tb.Button(top, text="+ Nueva Cuenta", bootstyle="success",
                  command=lambda: self.navegar("cuenta_form")).pack(side="right", padx=4)
        tb.Button(top, text="Ver Movimientos", bootstyle="info-outline",
                  command=self.ver_movimientos).pack(side="right", padx=4)
        tb.Button(top, text="Editar", bootstyle="warning-outline",
                  command=self.editar).pack(side="right", padx=4)
        tb.Button(top, text="Eliminar", bootstyle="danger-outline",
                  command=self.eliminar).pack(side="right", padx=4)

        #tarjetas de resumen general
        cards = tb.Frame(self)
        cards.pack(fill="x", pady=(0, 15))

        self.lbl_saldo = self.crear_tarjeta(cards, "Saldo Total", "L. 0.00", "success")
        self.lbl_ingresos = self.crear_tarjeta(cards, "Total Ingresos", "L. 0.00", "info")
        self.lbl_egresos = self.crear_tarjeta(cards, "Total Egresos", "L. 0.00", "danger")

        #tabla principal sin saldo inicial
        cols = ("id", "nombre", "tipo", "actual")
        self.tabla = tb.Treeview(self, columns=cols, show="headings", bootstyle="success")
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Cuenta")
        self.tabla.heading("tipo", text="Tipo")
        self.tabla.heading("actual", text="Saldo Actual")

        self.tabla.column("id", width=60, anchor="center")
        self.tabla.column("nombre", width=260)
        self.tabla.column("tipo", width=200)
        self.tabla.column("actual", width=160, anchor="e")
        self.tabla.pack(fill="both", expand=True)

    def crear_tarjeta(self, parent, titulo, valor, estilo):
        card = tb.Labelframe(parent, text=titulo, bootstyle=estilo, padding=12)
        card.pack(side="left", fill="x", expand=True, padx=5)
        lbl = tb.Label(card, text=valor, font=AppStyles.FUENTE_TARJETA, bootstyle=estilo)
        lbl.pack(anchor="w")
        return lbl

    def cargar_datos(self):
        #actualizar tarjetas
        ingresos, egresos, saldo = self.ctrl.obtener_balance()
        self.lbl_ingresos.config(text=f"L. {float(ingresos):,.2f}")
        self.lbl_egresos.config(text=f"L. {float(egresos):,.2f}")
        self.lbl_saldo.config(text=f"L. {float(saldo):,.2f}")

        #llenar tabla solo con id, nombre, tipo y saldo actual
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for f in self.ctrl.listar():
            self.tabla.insert("", "end", values=(f[0], f[1], f[2], f"L. {float(f[4]):,.2f}"))

    def obtener_seleccion(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona una cuenta primero.")
            return None
        return self.tabla.item(sel[0], "values")

    def editar(self):
        v = self.obtener_seleccion()
        if v:
            self.navegar("cuenta_form", cuenta=v)

    def ver_movimientos(self):
        v = self.obtener_seleccion()
        if v:
            #ir a movimientos filtrado por el nombre de esta cuenta
            self.navegar("movimientos", cuenta_inicial=v[1])

    def eliminar(self):
        v = self.obtener_seleccion()
        if not v:
            return
        if messagebox.askyesno("Confirmar", f"¿Seguro que quieres eliminar la cuenta '{v[1]}'?"):
            ok, msg = self.ctrl.eliminar(v[0])
            if ok:
                self.cargar_datos()
            else:
                messagebox.showerror("Error", msg)