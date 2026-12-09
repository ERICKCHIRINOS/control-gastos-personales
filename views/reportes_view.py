import ttkbootstrap as tb
from tkinter import messagebox, filedialog
from styles import AppStyles
from controllers.reporte_controller import ReporteController

class ReportesView(tb.Frame):
    def __init__(self, parent, navegar=None):
        super().__init__(parent)
        self.navegar = navegar
        self.ctrl = ReporteController()
        self.datos_actuales = []
        self.crear_widgets()
        self.cargar_reporte()

    def crear_widgets(self):
        tb.Label(self, text="Reportes y Bitácora", font=AppStyles.FUENTE_TITULO).pack(anchor="w", pady=(0, 12))

        barra = tb.Labelframe(self, text="Seleccionar reporte", bootstyle="success", padding=12)
        barra.pack(fill="x", pady=(0, 12))

        self.opciones = {
            "Por Categoría": ("vw_reporte_categorias", ["ID", "Categoría", "Ingresos", "Egresos", "Balance Neto"]),
            "Por Cuenta": ("vw_reporte_cuentas", ["ID", "Cuenta", "Tipo", "Inicial", "Ingresos", "Egresos", "Saldo Actual"]),
            "Balance General": ("vw_balance_general", ["Total Ingresos", "Total Egresos", "Saldo Total"]),
            "Bitácora de Actividades": ("bitacora", ["ID", "Acción", "Detalle", "Monto", "Saldo Resultante", "Fecha"]),
        }

        self.cb_reporte = tb.Combobox(barra, values=list(self.opciones.keys()), state="readonly", width=26)
        self.cb_reporte.set("Por Categoría")
        self.cb_reporte.pack(side="left", padx=5)
        self.cb_reporte.bind("<<ComboboxSelected>>", lambda e: self.cargar_reporte())

        tb.Button(barra, text="Descargar PDF", bootstyle="success",
                command=self.exportar_pdf).pack(side="left", padx=10)

        self.tabla = tb.Treeview(self, show="headings", bootstyle="success")
        self.tabla.pack(fill="both", expand=True)

    def cargar_reporte(self):
        seleccion = self.cb_reporte.get()
        origen, cols = self.opciones[seleccion]

        self.tabla.delete(*self.tabla.get_children())
        self.tabla["columns"] = cols
        for c in cols:
            self.tabla.heading(c, text=c)
            self.tabla.column(c, width=120)

        self.datos_actuales = self.ctrl.obtener_datos(origen)
        for fila in self.datos_actuales:
            self.tabla.insert("", "end", values=fila)

    def exportar_pdf(self):
        seleccion = self.cb_reporte.get()
        _, cols = self.opciones[seleccion]
        ruta = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF", "*.pdf")])
        if not ruta:
            return
        ok, msg = self.ctrl.exportar_pdf(f"Reporte: {seleccion}", cols, self.datos_actuales, ruta)
        if ok:
            messagebox.showinfo("Éxito", msg)
        else:
            messagebox.showerror("Error", msg)