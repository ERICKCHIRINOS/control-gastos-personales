class AppStyles:
    TEMA = "minty"
    FUENTE_TITULO = ("Segoe UI", 16, "bold")
    FUENTE_SUBTITULO = ("Segoe UI", 11, "bold")
    FUENTE_NORMAL = ("Segoe UI", 10)
    FUENTE_TARJETA = ("Segoe UI", 15, "bold")


    #NO PONGO BOTONES, PORQUE LOS VAN A CREAR EN LOS POO QUE HAGAN EN LOS CONTROLADORES
    
    @staticmethod
    def configurar_tabla(style):
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=38)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))