# BetterMoney — Control de Gastos Personales

Aplicación de escritorio multiplataforma en Python con Tkinter (`ttkbootstrap`) conectada a una base de datos MySQL remota para gestionar cuentas, tipos de cuenta, categorías, movimientos y reportes en PDF.

## Integrantes
- Carla Valeria Rodriguez Montoya - 0101 2006 03597
- Stacey Michelle Barrera Valladares - 0101 2007 02073
- Darwin Josue Caceres Gomez - 0101 2005 00069
- Erick Francisco Chirinos Hernandez - 0101 2006 03154

## Librerías utilizadas
- **ttkbootstrap**: interfaz gráfica moderna sobre Tkinter (tema `minty`).
- **mysql-connector-python**: conexión a la base de datos MySQL remota.
- **fpdf2**: generación y exportación de reportes en PDF.
- **pillow**: manejo de imágenes y carga del logotipo (`assets/logo.png`).
- **pyinstaller**: empaquetado de la aplicación en ejecutables para Windows y Linux.

## Requisitos e instalación

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/ERICKCHIRINOS/control-gastos-personales.git](https://github.com/ERICKCHIRINOS/control-gastos-personales.git)
   cd control-gastos-personales
   ```

2. **Crear y activar el entorno virtual (`.venv`):**
   - **Windows (Git Bash):**
     ```bash
     python -m venv .venv
     source .venv/Scripts/activate
     ```
   - **Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
     *(Si `tkinter` no está instalado en Linux, ejecutar: `sudo apt install python3-tk`)*

3. **Instalar dependencias:**
   - **Opción A — Desde `requirements.txt` (recomendado):**
     ```bash
     pip install -r requirements.txt
     ```
   - **Opción B — Instalación manual de librerías:**
     ```bash
     pip install ttkbootstrap mysql-connector-python fpdf2 pillow pyinstaller
     ```
   *(Nota para desarrolladores: si agregas o actualizas librerías, actualiza el archivo ejecutando `pip freeze > requirements.txt`)*

4. **Configurar la conexión a MySQL:**
   - Copia el archivo `config.example.ini` en la raíz del proyecto, renómbralo a `config.ini` y completa las credenciales del servidor remoto (`host`, `port`, `database`, `user`, `password`).
   - Asegúrate de haber ejecutado los scripts de la carpeta `sql/` en la base de datos.

5. **Ejecutar la aplicación en modo desarrollo:**
   - **Windows (Git Bash):**
     ```bash
     python main.py
     ```
   - **Linux:**
     ```bash
     python3 main.py
     ```

---

## Generar ejecutables

> **Notas importantes:**
> - El ejecutable de Windows debe compilarse desde Windows y el de Linux desde Linux.
> - En `database/conexion.py` debe mantenerse `use_pure=True` dentro de `mysql.connector.connect(...)` para evitar errores de autenticación (`mysql_native_password`) en el ejecutable.
> - El archivo `config.ini` va **fuera** del ejecutable (dentro de la carpeta `dist/`), lo que permite cambiar de base de datos sin volver a compilar.

### Windows (`BetterMoney.exe` — desde Git Bash)

1. Confirmar dependencias dentro del entorno virtual:
   ```bash
   .venv/Scripts/python.exe -m pip install ttkbootstrap mysql-connector-python fpdf2 pillow pyinstaller
   ```

2. *(Opcional, si aún no existe `assets/logo.ico`)* Convertir el logo PNG a ICO:
   ```bash
   .venv/Scripts/python.exe -c "from PIL import Image; Image.open('assets/logo.png').save('assets/logo.ico', sizes=[(256,256)])"
   ```

3. Cerrar cualquier instancia previa del ejecutable antes de recompilar:
   ```bash
   taskkill //F //IM BetterMoney.exe 2>/dev/null || true
   ```

4. Compilar el ejecutable limpio:
   ```bash
   .venv/Scripts/python.exe -m PyInstaller --clean --noconsole --onefile --name "BetterMoney" --icon="assets/logo.ico" --add-data "assets;assets" --collect-all ttkbootstrap --collect-submodules mysql.connector --hidden-import=mysql.connector.plugins.mysql_native_password main.py
   ```

5. Copiar `config.ini` dentro de `dist/` y ejecutar:
   ```bash
   cp config.ini dist/
   cd dist
   ./BetterMoney.exe
   ```
   *(También puedes abrir `dist/BetterMoney.exe` con doble clic siempre que `config.ini` esté en la misma carpeta).*

---

### Linux (`BetterMoney`)

1. Confirmar dependencias dentro del entorno virtual:
   ```bash
   .venv/bin/python -m pip install ttkbootstrap mysql-connector-python fpdf2 pillow pyinstaller
   ```

2. Compilar el ejecutable limpio:
   ```bash
   .venv/bin/python -m PyInstaller --clean --noconsole --onefile --name "BetterMoney" --add-data "assets:assets" --collect-all ttkbootstrap --collect-submodules mysql.connector --hidden-import=mysql.connector.plugins.mysql_native_password --hidden-import=PIL._tkinter_finder main.py
   ```

3. Copiar `config.ini` dentro de `dist/`, dar permisos de ejecución y abrir la aplicación:
   ```bash
   cp config.ini dist/
   cd dist
   chmod +x BetterMoney
   ./BetterMoney
   ```
