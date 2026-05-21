import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ejercicio 1-------------------------------------------------
def exercise_1():
    clear()

    my_tuple = (10, 20, 30, 40)

    Display.header("Ejercicio 1 - Tupla inmutable")
    Display.row(f"Tupla: {my_tuple}", FUCSIA)
    Display.empty()
    Display.row("Intentando modificar my_tuple[0] = 99 ...", MORADO)
    Display.empty()

    try:
        my_tuple[0] = 99
    except TypeError as e:
        Display.row(f"Error: {e}", FUCSIA)
        Display.empty()
        Display.row("Las tuplas son INMUTABLES.", MORADO)
        Display.row("No se pueden modificar despues de crearse.", MORADO)

    Display.footer()
