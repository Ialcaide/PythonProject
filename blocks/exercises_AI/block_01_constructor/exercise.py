import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    class Vehicle:
        def __init__(self, brand: str, model: str, year: int):
            self.brand = brand
            self.model = model
            self.year  = year

        @classmethod
        def from_dictionary(cls, data: dict):
            return cls(data["brand"], data["model"], data["year"])

    v1   = Vehicle("Toyota", "Corolla", 2022)
    data = {"brand": "Honda", "model": "Civic", "year": 2023}
    v2   = Vehicle.from_dictionary(data)

    Display.header("Extra Block 01 - Clase Vehiculo")
    Display.row("Instancia normal:", FUCSIA)
    Display.row(f"  {v1.brand} {v1.model} ({v1.year})", MORADO)
    Display.empty()
    Display.row("Instancia desde diccionario:", FUCSIA)
    Display.row(f"  {v2.brand} {v2.model} ({v2.year})", MORADO)
    Display.footer()