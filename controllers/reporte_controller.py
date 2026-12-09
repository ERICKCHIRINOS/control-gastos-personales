from models.reporte import ReporteModel
from utils.pdf_generator import ReportePDF

class ReporteController:
    def __init__(self):
        self.modelo = ReporteModel()

    def obtener_datos(self, origen):
        if origen == "bitacora":
            return self.modelo.obtener_bitacora()
        return self.modelo.obtener_vista(origen)

    def exportar_pdf(self, titulo, cols, datos, ruta):
        if not ruta:
            return False, "Cancelado."
        try:
            ReportePDF.generar(titulo, cols, datos, ruta)
            return True, "PDF generado correctamente."
        except Exception as e:
            return False, f"No se pudo generar el PDF: {e}"