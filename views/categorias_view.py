import ttkbootstrap as tb
from tkinter import messagebox
from styles import AppStyles
from controllers.categoria_controller import CategoriaController

class CategoriasView(tb.Frame):
    def __init__(self, parent, navegar=None):
        super().__init__(parent)
        self.navegar = navegar
        self.ctrl = CategoriaController()
        self.id_seleccionado = None
        self.crear_widgets()
        self.cargar_datos()

    def crear_widgets(self):
        tb.Label(self, text="Categorías", font=AppStyles.FUENTE_TITULO).pack(anchor="w", pady=(0, 12))

        form = tb.Labelframe(self, text="Gestionar categoría", bootstyle="success", padding=12)
        form.pack(fill="x", pady=(0, 12))

        tb.Label(form, text="Nombre:").pack(side="left", padx=5)
        self.txt_nombre = tb.Entry(form, width=30)
        self.txt_nombre.pack(side="left", padx=5)

        tb.Button(form, text="Guardar", bootstyle="success", command=self.guardar).pack(side="left", padx=4)
        tb.Button(form, text="Actualizar", bootstyle="warning-outline", command=self.actualizar).pack(side="left", padx=4)
        tb.Button(form, text="Eliminar", bootstyle="danger-outline", command=self.eliminar).pack(side="left", padx=4)
        tb.Button(form, text="Limpiar", bootstyle="secondary-outline", command=self.limpiar).pack(side="left", padx=4)

        self.tabla = tb.Treeview(self, columns=("id", "nombre", "fecha"), show="headings", bootstyle="success")
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Categoría")
        self.tabla.heading("fecha", text="Fecha Creación")
        self.tabla.column("id", width=70, anchor="center")
        self.tabla.pack(fill="both", expand=True)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    def cargar_datos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        for fila in self.ctrl.listar():
            self.tabla.insert("", "end", values=fila)

    def seleccionar(self, event):
        sel = self.tabla.selection()
        if sel:
            v = self.tabla.item(sel[0], "values")
            self.id_seleccionado = v[0]
            self.txt_nombre.delete(0, "end")
            self.txt_nombre.insert(0, v[1])

    def guardar(self):
        ok, msg = self.ctrl.guardar(self.txt_nombre.get())
        if ok:
            self.cargar_datos()
            self.limpiar()
        else:
            messagebox.showerror("Error", msg)

    def actualizar(self):
        ok, msg = self.ctrl.actualizar(self.id_seleccionado, self.txt_nombre.get())
        if ok:
            self.cargar_datos()
            self.limpiar()
        else:
            messagebox.showerror("Error", msg)

    def eliminar(self):
        if not self.id_seleccionado:
            messagebox.showwarning("Aviso", "Selecciona una categoría para eliminar.")
            return
        if messagebox.askyesno("Confirmar", "¿Seguro que quieres eliminar esta categoría?"):
            ok, msg = self.ctrl.eliminar(self.id_seleccionado)
            if ok:
                self.cargar_datos()
                self.limpiar()
            else:
                messagebox.showerror("Error", msg)

    def limpiar(self):
        self.id_seleccionado = None
        self.txt_nombre.delete(0, "end")