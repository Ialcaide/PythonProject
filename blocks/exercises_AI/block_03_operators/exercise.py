import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    a = 10
    b = 3

    Display.header("Extra Block 03 - Operadores")
    Display.row(f"a = {a}, b = {b}", FUCSIA)
    Display.empty()
    Display.row(f"a + b  = {a + b}    (suma)", MORADO)
    Display.row(f"a - b  = {a - b}    (resta)", MORADO)
    Display.row(f"a * b  = {a * b}   (multiplicacion)", MORADO)
    Display.row(f"a / b  = {a / b:.2f}  (division decimal)", MORADO)
    Display.row(f"a // b = {a // b}    (division entera)", MORADO)
    Display.row(f"a % b  = {a % b}    (modulo)", MORADO)
    Display.row(f"a ** b = {a ** b}  (potencia)", MORADO)
    Display.empty()
    Display.row(f"a == b : {a == b}  (igual)", FUCSIA)
    Display.row(f"a > b  : {a > b}   (mayor)", FUCSIA)
    Display.footer()