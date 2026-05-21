import os
from functools import reduce
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    numbers = [1, 2, 3, 4, 5, 6]
    squares = list(map(lambda x: x ** 2, numbers))
    evens   = list(filter(lambda x: x % 2 == 0, numbers))
    total   = reduce(lambda x, y: x + y, numbers)

    Display.header("Extra Block 15 - map, filter y reduce")
    Display.row(f"Lista original : {numbers}", FUCSIA)
    Display.empty()
    Display.row(f"map (x²)       : {squares}", MORADO)
    Display.row(f"filter (pares) : {evens}", MORADO)
    Display.row(f"reduce (suma)  : {total}", MORADO)
    Display.footer()