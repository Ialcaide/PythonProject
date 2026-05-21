import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    shopping_list = ["Leche", "Pan", "Manzana", "Arroz"]

    shopping_list.append("Huevos")
    shopping_list.append("Queso")
    shopping_list.append("Agua")
    shopping_list.sort()

    Display.header("Extra Block 08 - Lista de Compras")
    Display.row("Lista ordenada con append() y sort():", FUCSIA)
    Display.empty()

    for i, item in enumerate(shopping_list, 1):
        Display.row(f"  {i}. {item}", MORADO)

    Display.empty()
    Display.row(f"Total productos: {len(shopping_list)}", FUCSIA)
    Display.footer()