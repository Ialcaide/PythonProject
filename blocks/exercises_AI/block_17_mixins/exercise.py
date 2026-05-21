import os
import json
import csv
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

try:
    from core.mixins import ExportarMixin
except ImportError:
    pass

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# Configuramos la ruta absoluta para que la carpeta data quede afuera de blocks
RUTA_SCRIPT = os.path.dirname(os.path.abspath(__file__))
BASE_DIR    = os.path.abspath(os.path.join(RUTA_SCRIPT, "..", ".."))
DATA_PATH   = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_PATH, exist_ok=True)

def run():
    clear()
    class Report(ExportarMixin):
        def __init__(self, data: dict):
            self.data = data

    report_data = {"subject": "POO", "grade": 9.5, "status": "Aprobado"}
    report      = Report(report_data)
    json_output = report.export_json(report_data)
    csv_valores = ", ".join(str(v) for v in report_data.values())

    # Definimos los filepaths apuntando a la carpeta de afuera
    file_json = os.path.join(DATA_PATH, "report_17_IA.json")
    file_csv  = os.path.join(DATA_PATH, "report_17_IA.csv")

    with open(file_json, "w", encoding="utf-8") as f_json:
        json.dump(report_data, f_json, indent=4, ensure_ascii=False)

    with open(file_csv, "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow(list(report_data.keys()))
        writer.writerow(list(report_data.values()))

    Display.header("Extra Block 17 - Mixins (ExportarMixin)")
    Display.row("Datos del reporte:", FUCSIA)
    Display.empty()

    for line in json_output.split("\n"):
        if line.strip():
            Display.row(f"  {line}".ljust(40), MORADO)

    Display.empty()
    Display.row("Exportado en CSV:", FUCSIA)
    Display.row(f"  -> {csv_valores}".ljust(40), MORADO)
    Display.empty()
    Display.row("-> Archivos creados afuera en la carpeta data.", FUCSIA)
    Display.footer()