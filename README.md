# Control de Gastos Personales

Aplicación de escritorio en Python con Tkinter conectada a una base de datos MySQL remota para gestionar gastos personales, categorías y métodos de pago.

## Integrantes
- Carla Valeria Rodriguez Montoya - 0101 2006 03597
- Stacey Michelle Barrera Valladares 0101 2007 02073
- Darwin Josue Caceres Gomez 0101 2005 00069
- Erick Francisco Chirinos Hernandez 0101 2006 03154

## Requisitos e instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/ERICKCHIRINOS/control-gastos-personales.git
   cd control-gastos-personales
   ```

2. Crear y activar entorno virtual:
   * **Windows (Git Bash):**
     ```bash
     python -m venv .venv
     source .venv/Scripts/activate
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
     *(En Linux, si `tkinter` no está instalado: `sudo apt install python3-tk`)*

3. Instalar dependencias desde `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

4. Configurar la conexión a MySQL:
   * Copia `config.example.ini` como `config.ini` y completa los datos del servidor remoto.

5. Ejecutar la aplicación:
   ```bash
   python main.py
   ```