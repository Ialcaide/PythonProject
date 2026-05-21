import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    data = ["Daniel", 20, "Ecuador", "POO", "Fisica"]
    name, age, country, *subjects = data

    dict_1   = {"name": name, "age": age}
    dict_2   = {"country": country, "subjects": subjects}
    combined = {**dict_1, **dict_2}

    Display.header("Extra Block 14 - Unpacking")
    Display.row("Desempaquetado con *:", FUCSIA)
    
    Display.row(f"  name     = {name}".ljust(30), MORADO)
    Display.row(f"  age      = {age}".ljust(30), MORADO)
    Display.row(f"  country  = {country}".ljust(30), MORADO)
    Display.row(f"  subjects = {subjects}".ljust(30), MORADO)
    Display.empty()
    
    Display.row("Diccionarios combinados con **:", FUCSIA)
    
    # Dividimos el diccionario combinado en dos partes limpias para que no desborde
    parte_1 = f"  {{'name': '{name}', 'age': {age},"
    parte_2 = f"   'country': '{country}', 'subjects': {subjects}}}"
    
    Display.row(parte_1, MORADO)
    Display.row(parte_2, MORADO)
    Display.footer()