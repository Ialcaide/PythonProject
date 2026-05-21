import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    my_text   : str   = "Hola Mundo"
    my_number : float = 45.5
    my_bool   : bool  = True
    my_none           = None

    my_list  = [my_text, my_number, my_bool]
    my_dict  = {"texto": my_text, "numero": my_number}
    my_tuple = (my_text, my_number)
    my_set   = {my_text, my_number}

    Display.header("Extra Block 02 - Tipos de Datos")
    Display.row("Tipos simples:", FUCSIA)
    Display.row(f"  str   : {my_text}", MORADO)
    Display.row(f"  float : {my_number}", MORADO)
    Display.row(f"  bool  : {my_bool}", MORADO)
    Display.row(f"  None  : {my_none}", MORADO)
    Display.empty()
    Display.row("Tipos complejos:", FUCSIA)
    Display.row(f"  list  : {my_list}", MORADO)
    Display.row(f"  dict  : {my_dict}", MORADO)
    Display.row(f"  tuple : {my_tuple}", MORADO)
    Display.row(f"  set   : {my_set}", MORADO)
    Display.footer()