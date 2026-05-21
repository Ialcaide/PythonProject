import os
import json
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def get_input_padding():
    cols = Display.get_cols()
    return " " * ((cols - Display.WIDTH) // 2 + 2)

RUTA_SCRIPT = os.path.dirname(os.path.abspath(__file__))
BASE_DIR    = os.path.abspath(os.path.join(RUTA_SCRIPT, "..", ".."))
DATA_PATH   = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_PATH, exist_ok=True)

def exercise_1():
    clear()
    Display.header("Ejercicio 1 - Escribir 'Python' en un archivo")
    
    file_path = os.path.join(DATA_PATH, "exercise_1_bl16.txt")

    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("Python\n")
        
    json_data = {"lenguaje": "Python", "ejercicio": 1, "bloque": 16}
    
    Display.row("Texto 'Python' guardado con f.write().".ljust(50), FUCSIA)
    Display.empty()

    with open(file_path, "r", encoding="utf-8") as f:
        contenido = f.read().strip()
        
    Display.row(f"Texto leido desde el archivo: {contenido}".ljust(50), MORADO)
    Display.empty()
    Display.row("-> Archivos creados afuera en la carpeta data.".ljust(50), FUCSIA)
    Display.footer()