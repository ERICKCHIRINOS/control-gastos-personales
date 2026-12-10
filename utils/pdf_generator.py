import os
from fpdf import FPDF

class ReportePDF(FPDF):
    def header(self):
        #poner el logo si existe en assets/logo.png
        ruta_logo = os.path.join("assets", "logo.png")
        if os.path.exists(ruta_logo):
            self.image(ruta_logo, 10, 8, 22)
        self.set_font("Helvetica", "B", 15)
        self.cell(0, 10, "BetterMoney - Reporte Financiero", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(8)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Página {self.page_no()}", align="C")

    @staticmethod
    def generar(titulo, encabezados, filas, ruta_salida):
        pdf = ReportePDF()
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, titulo, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)

        #armar tabla con fpdf2
        pdf.set_font("Helvetica", size=9)
        with pdf.table() as table:
            row = table.row()
            for col in encabezados:
                row.cell(str(col))
            for fila in filas:
                row = table.row()
                for valor in fila:
                    row.cell(str(valor) if valor is not None else "-")

        pdf.output(ruta_salida)