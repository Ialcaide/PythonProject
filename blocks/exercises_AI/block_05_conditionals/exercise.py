import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def get_input(prompt: str) -> str:
    cols    = Display.get_cols()
    padding = (cols - Display.WIDTH) // 2
    print(" " * (padding + 2), end="")
    return input(FUCSIA + f"  {prompt} " + RESET)

def run():
    clear()
    Display.header("Extra Block 05 - Clasificador de Temperatura")
    Display.footer()

    while True:
        try:
            temp = float(get_input("Temperatura en grados C:"))
            break
        except ValueError:
            Display.header("Error")
            Display.row("Ingresa un numero valido.", MORADO)
            Display.footer()

    if temp < 0:
        message = "Bajo cero, hace mucho frio!"
    elif temp < 15:
        message = "Frio, abrigate bien."
    elif temp < 25:
        message = "Temperatura agradable."
    elif temp < 35:
        message = "Calor moderado."
    else:
        message = "Mucho calor!"

    Display.header("Resultado")
    Display.row(f"Temperatura   : {temp}°C", FUCSIA)
    Display.row(f"Clasificacion : {message}", MORADO)
    Display.footer()