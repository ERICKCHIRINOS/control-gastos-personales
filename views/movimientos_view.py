import ttkbootstrap as tb
from tkinter import messagebox
from styles import AppStyles
from controllers.movimiento_controller import MovimientoController

class MovimientosView(tb.Frame):
    def __init__(self, parent, navegar=None, cuenta_inicial="Todas"):
        super().__init__(parent)
        self.navegar = navegar
        self.ctrl = MovimientoController()
        self.mapa_cuentas = {}
        self.mapa_cats = {}
        self.crear_widgets()
        self.cargar_filtros(cuenta_inicial)
        self.cargar_datos()

    def crear_widgets(self):
        top = tb.Frame(self)
        top.pack(fill="x", pady=(0, 10))

        tb.Label(top, text="Movimientos (Ingresos y Egresos)", font=AppStyles.FUENTE_TITULO).pack(side="left")

        tb.Button(top, text="+ Nuevo Movimiento", bootstyle="success",
                  command=lambda: self.navegar("movimiento_form")).pack(side="right", padx=4)
        tb.Button(top, text="Editar", bootstyle="warning-outline",
                  command=self.editar).pack(side="right", padx=4)
        tb.Button(top, text="Eliminar", bootstyle="danger-outline",
                  command=self.eliminar).pack(side="right", padx=4)

        #barra de filtros
        filtros = tb.Labelframe(self, text="Filtros de búsqueda", bootstyle="success", padding=10)
        filtros.pack(fill="x", pady=(0, 10))

        tb.Label(filtros, text="Cuenta:").pack(side="left", padx=(0, 4))
        self.cb_cuenta = tb.Combobox(filtros, state="readonly", width=18)
        self.cb_cuenta.pack(side="left", padx=(0, 10))
        self.cb_cuenta.bind("<<ComboboxSelected>>", lambda e: self.cargar_datos())

        tb.Label(filtros, text="Categoría:").pack(side="left", padx=(0, 4))
        self.cb_cat = tb.Combobox(filtros, state="readonly", width=16)
        self.cb_cat.pack(side="left", padx=(0, 10))
        self.cb_cat.bind("<<ComboboxSelected>>", lambda e: self.cargar_datos())

        tb.Label(filtros, text="Tipo:").pack(side="left", padx=(0, 4))
        self.cb_tipo = tb.Combobox(filtros, values=["Todos", "ingreso", "egreso"], state="readonly", width=10)
        self.cb_tipo.set("Todos")
        self.cb_tipo.pack(side="left", padx=(0, 10))
        self.cb_tipo.bind("<<ComboboxSelected>>", lambda e: self.cargar_datos())

        tb.Label(filtros, text="Buscar:").pack(side="left", padx=(0, 4))
        self.txt_buscar = tb.Entry(filtros, width=18)
        self.txt_buscar.pack(side="left", padx=(0, 6))
        self.txt_buscar.bind("<KeyRelease>", lambda e: self.cargar_datos())

        tb.Button(filtros, text="Limpiar", bootstyle="secondary-outline",
                  command=self.limpiar_filtros).pack(side="left", padx=4)

        #tabla completa
        cols = ("id", "fecha", "tipo", "desc", "monto", "cuenta", "cat")
        self.tabla = tb.Treeview(self, columns=cols, show="headings", bootstyle="success")
        titulos = ["ID", "Fecha", "Tipo", "Descripción", "Monto", "Cuenta", "Categoría"]
        anchos = [50, 100, 85, 250, 110, 150, 140]
        for c, t, w in zip(cols, titulos, anchos):
            self.tabla.heading(c, text=t)
            self.tabla.column(c, width=w)
        self.tabla.pack(fill="both", expand=True)

    def cargar_filtros(self, cuenta_inicial):
        cuentas = self.ctrl.listar_cuentas()
        self.mapa_cuentas = {c[1]: c[0] for c in cuentas}
        self.cb_cuenta["values"] = ["Todas"] + list(self.mapa_cuentas.keys())
        self.cb_cuenta.set(cuenta_inicial if cuenta_inicial in self.mapa_cuentas else "Todas")

        cats = self.ctrl.listar_categorias()
        self.mapa_cats = {c[1]: c[0] for c in cats}
        self.cb_cat["values"] = ["Todas"] + list(self.mapa_cats.keys())
        self.cb_cat.set("Todas")

    def cargar_datos(self):
        id_c = self.mapa_cuentas.get(self.cb_cuenta.get())
        id_cat = self.mapa_cats.get(self.cb_cat.get())
        tipo = self.cb_tipo.get()
        texto = self.txt_buscar.get()

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for f in self.ctrl.listar_filtrado(id_c, id_cat, tipo, texto):
            self.tabla.insert("", "end", values=f)

    def limpiar_filtros(self):
        self.cb_cuenta.set("Todas")
        self.cb_cat.set("Todas")
        self.cb_tipo.set("Todos")
        self.txt_buscar.delete(0, "end")
        self.cargar_datos()

    def editar(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona un movimiento para editar.")
            return
        v = self.tabla.item(sel[0], "values")
        self.navegar("movimiento_form", movimiento=v)

    def eliminar(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecciona un movimiento para eliminar.")
            return
        v = self.tabla.item(sel[0], "values")
        if messagebox.askyesno("Confirmar", "¿Seguro que quieres eliminar este movimiento? El saldo de tu cuenta se ajustará automáticamente."):
            ok, msg = self.ctrl.eliminar(v[0])
            if ok:
                self.cargar_datos()
            else:
                messagebox.showerror("Error", msg)