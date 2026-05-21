import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    

    def log_decorator(func):
        def wrapper(*args, **kwargs):
            Display.row("  [Iniciando funcion...]", FUCSIA)
            result = func(*args, **kwargs)
            Display.row("  [Funcion finalizada.]", FUCSIA)
            return result
        return wrapper

    @log_decorator
    def greet(name):
        Display.row(f"  Hola, {name}!", MORADO)

    Display.header("Extra Block 13 - Decorador")
    Display.empty()
    
    greet("Daniel")
    
    Display.empty()
    Display.footer()