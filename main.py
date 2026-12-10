import os
import tkinter as tk
import ttkbootstrap as tb
from styles import AppStyles
from views.cuentas_view import CuentasView
from views.cuenta_form_view import CuentaFormView
from views.movimientos_view import MovimientosView
from views.movimiento_form_view import MovimientoFormView
from views.categorias_view import CategoriasView
from views.tipos_cuenta_view import TiposCuentaView
from views.reportes_view import ReportesView

class BetterMoneyApp(tb.Window):
    def __init__(self):
        super().__init__(themename=AppStyles.TEMA)
        self.title("BetterMoney - Control de Gastos Personales")
        self.geometry("1600x1200")
        self.resizable(False, True)
        AppStyles.configurar_tabla(self.style)
        
        self.rutas = {
            "cuentas": CuentasView,
            "cuenta_form": CuentaFormView,
            "movimientos": MovimientosView,
            "movimiento_form": MovimientoFormView,
            "categorias": CategoriasView,
            "tipos_cuenta": TiposCuentaView,
            "reportes": ReportesView,
        }

        self.crear_navbar()

        self.contenedor = tb.Frame(self, padding=15)
        self.contenedor.pack(fill="both", expand=True)

        self.navegar("cuentas")

    def crear_navbar(self):
        navbar = tb.Frame(self, bootstyle="success", padding=(15, 10))
        navbar.pack(fill="x")

        tb.Label(
            navbar, text="BetterMoney", font=("Segoe UI", 15, "bold"),
            bootstyle="inverse-success"
        ).pack(side="left", padx=(0, 25))

        botones = [
            ("Cuentas", "cuentas"),
            ("Movimientos", "movimientos"),
            ("Categorías", "categorias"),
            ("Tipos de Cuenta", "tipos_cuenta"),
            ("Reportes y PDF", "reportes"),
        ]

        for texto, ruta in botones:
            tb.Button(
                navbar, text=texto, bootstyle="success",
                command=lambda r=ruta: self.navegar(r)
            ).pack(side="left", padx=4)

    def navegar(self, nombre_ruta, **kwargs):
        #limpiar pantalla actual y cargar la nueva vista
        for widget in self.contenedor.winfo_children():
            widget.destroy()
        clase_vista = self.rutas[nombre_ruta]
        vista = clase_vista(self.contenedor, navegar=self.navegar, **kwargs)
        vista.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = BetterMoneyApp()
    app.mainloop()