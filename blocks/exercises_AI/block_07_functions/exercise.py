import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    def calculate(x, y):
        return x + y, x * y

    def factorial(n):
        if n == 0:
            return 1
        return n * factorial(n - 1)

    sum_result, mult_result = calculate(8, 5)
    fact_result             = factorial(5)

    Display.header("Extra Block 07 - Funciones")
    Display.row("Funcion con retorno multiple:", FUCSIA)
    Display.row(f"  calculate(8, 5) -> suma={sum_result}, mult={mult_result}", MORADO)
    Display.empty()
    Display.row("Funcion recursiva:", FUCSIA)
    Display.row(f"  factorial(5) = {fact_result}", MORADO)
    Display.footer()