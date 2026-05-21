import os
import json
import csv
from core.display import Display

try:
    from core.mixins import ExportarMixin
except ImportError:
    class ExportarMixin:
        def export_json(self, data):
            return json.dumps(data, indent=4)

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

class Reporte(ExportarMixin):
    def __init__(self, data: dict):
        self.data = data

def exercise_3():
    clear()
    Display.header("Ejercicio 3 - Mixin de Utilidad (ExportarMixin)")

    product_data = {
        "product" : "Laptop ASUS",
        "price"   : 850.00,
        "quantity": 3
    }

    reporte = Reporte(product_data)

    # Definimos los filepaths apuntando a la carpeta de afuera
    file_json = os.path.join(DATA_PATH, "report_products_17.json")
    file_csv  = os.path.join(DATA_PATH, "report_products_17.csv")

    with open(file_json, "w", encoding="utf-8") as f_json:
        json.dump(product_data, f_json, indent=4, ensure_ascii=False)

    with open(file_csv, "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow(list(product_data.keys()))
        writer.writerow(list(product_data.values()))

    Display.row("Datos del producto serializados a JSON:", FUCSIA)
    Display.empty()
    
    json_completo = reporte.export_json(product_data)
    
    for linea in json_completo.split("\n"):
        if linea.strip():  
            Display.row(f"  {linea}".ljust(45), MORADO)
    
    Display.empty()
    Display.row("-" * (Display.WIDTH - 4), FUCSIA)
    Display.empty()
    
    Display.row("Datos del producto formateados a linea CSV:", FUCSIA)
    Display.empty()
    
    linea_csv = ", ".join(str(valor) for valor in product_data.values())
    Display.row(f"  -> {linea_csv}".ljust(45), MORADO)
    
    Display.empty()
    Display.row("-> Archivos exportados con exito en la carpeta 'data' de afuera.", FUCSIA)
    Display.footer()