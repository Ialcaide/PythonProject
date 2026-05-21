import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    student_1 = {"Matematicas", "Fisica", "POO", "Ingles"}
    student_2 = {"POO", "Ingles", "Quimica", "Historia"}

    Display.header("Extra Block 11 - Materias en Comun")
    Display.row(f"Estudiante 1: {student_1}", FUCSIA)
    Display.row(f"Estudiante 2: {student_2}", FUCSIA)
    Display.empty()
    Display.row(f"Comunes (&)   : {student_1 & student_2}", MORADO)
    Display.row(f"Todas   (|)   : {student_1 | student_2}", MORADO)
    Display.row(f"Solo est1 (-) : {student_1 - student_2}", MORADO)
    Display.row(f"Solo est2 (-) : {student_2 - student_1}", MORADO)
    Display.footer()