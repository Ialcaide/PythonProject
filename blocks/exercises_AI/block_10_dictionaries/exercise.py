import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():
    clear()
    contacts = {
        "Daniel": "099123456",
        "Ana"   : "099888777",
        "Luis"  : "099555333"
    }

    Display.header("Extra Block 10 - Agenda de Contactos")
    Display.row("Acceso con [] y con get():", FUCSIA)
    Display.empty()
    Display.row(f"contacts['Daniel']              = {contacts['Daniel']}", MORADO)
    Display.row(f"contacts.get('Ana')             = {contacts.get('Ana')}", MORADO)
    Display.row(f"contacts.get('Pedro','No existe')= {contacts.get('Pedro', 'No existe')}", MORADO)
    Display.empty()
    Display.row("Todos los contactos:", FUCSIA)

    for name, phone in contacts.items():
        Display.row(f"  {name:<10} : {phone}", MORADO)

    Display.footer()