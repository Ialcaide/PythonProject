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

def exercise_2():
    clear()
    Display.header("Ejercicio 2 - Guardar y cargar JSON")
    
    file_path = os.path.join(DATA_PATH, "exercise_2_bl16.json")

    datos = {"x": 10, "y": 20}

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2)

    Display.row("Diccionario {'x': 10, 'y': 20} guardado con json.dump().".ljust(55), FUCSIA)
    Display.empty()

    with open(file_path, "r", encoding="utf-8") as f:
        cargado = json.load(f)

    Display.row("Datos cargados con json.load():".ljust(55), MORADO)
    Display.row(f"  Valor de x: {cargado['x']}".ljust(55), MORADO)
    Display.row(f"  Valor de y: {cargado['y']}".ljust(55), MORADO)
    Display.empty()
    Display.row("-> Archivo JSON creado afuera en la carpeta data.".ljust(55), FUCSIA)
    Display.footer()