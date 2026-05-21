import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    coordinates = [
        (40.71, -74.00, "New York"),
        (-0.18, -78.46, "Quito"),
        (51.50, -0.12,  "London"),
    ]

    Display.header("Extra Block 09 - Coordenadas GPS")
    Display.row("Recorriendo coordenadas con unpacking:", FUCSIA)
    Display.empty()

    for lat, lon, city in coordinates:
        Display.row(f"  {city:<10} | lat: {lat} | lon: {lon}", MORADO)

    Display.footer()