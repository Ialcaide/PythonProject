import os
import json
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Configuramos la ruta absoluta para que la carpeta data quede afuera de blocks
RUTA_SCRIPT = os.path.dirname(os.path.abspath(__file__))
BASE_DIR    = os.path.abspath(os.path.join(RUTA_SCRIPT, "..", ".."))
DATA_PATH   = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_PATH, exist_ok=True)

def run():
    clear()
    
    # Apuntamos a la carpeta data externa de forma segura
    file_path = os.path.join(DATA_PATH, "extra_inventory_16IA.json")

    inventory = [
        {"product": "Teclado", "price": 45.0},
        {"product": "Mouse",   "price": 20.0},
    ]

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=2)

    with open(file_path, "r", encoding="utf-8") as f:
        loaded = json.load(f)

    Display.header("Extra Block 16 - Archivos JSON")
    Display.row(f"Guardado en: data/extra_inventory_16IA.json".ljust(55), FUCSIA)
    Display.empty()
    Display.row("Datos cargados:".ljust(55), FUCSIA)

    for item in loaded:
        Display.row(f"  {item['product']:<10} : ${item['price']}".ljust(55), MORADO)

    Display.empty()
    Display.row("-> Archivo creado afuera en la carpeta data.".ljust(55), FUCSIA)
    Display.footer()