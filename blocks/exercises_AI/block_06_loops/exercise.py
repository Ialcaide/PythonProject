import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    num = 7

    Display.header("Extra Block 06 - Tabla de Multiplicar")
    Display.row(f"Tabla del {num}:", FUCSIA)
    Display.empty()

    for i in range(1, 11):
        Display.row(f"  {num} x {i:2} = {num * i}", MORADO)

    Display.footer()