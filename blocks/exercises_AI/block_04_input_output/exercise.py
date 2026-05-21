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
    name = ""
    age = 0
    city = ""

    # 1. PEDIR NOMBRE (Solo letras y espacios, NO números, NO caracteres especiales)
    while True:
        clear()
        Display.header("Extra Block 04 - Perfil de Usuario")
        Display.row("Ingresa tus datos para crear tu perfil:", FUCSIA)
        Display.footer()
        
        entrada = get_input("Tu nombre:").strip()
        
        # Quitamos los espacios temporalmente para validar que TODO lo demás sean letras
        if entrada != "" and entrada.replace(" ", "").isalpha():
            name = entrada
            break
        else:
            clear()
            Display.header("Error")
            Display.row("El nombre solo puede tener letras (sin numeros ni simbolos).", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")

    # 2. PEDIR EDAD (Solo números enteros, NO letras, NO caracteres especiales)
    while True:
        clear()
        Display.header("Extra Block 04 - Perfil de Usuario")
        Display.row(f"Nombre registrado: {name}", MORADO)
        Display.footer()

        entrada = get_input("Tu edad  :").strip()
        
        # .isdigit() es perfecto porque solo da True si TODA la cadena son números del 0 al 9
        if entrada != "" and entrada.isdigit():
            age = int(entrada)
            if age <= 120: # Validación lógica extra de rango
                break
            else:
                clear()
                Display.header("Error")
                Display.row("La edad no es real (maximo 120 anos).", MORADO)
                Display.footer()
                get_input("Presiona Enter para intentar de nuevo...")
        else:
            clear()
            Display.header("Error")
            Display.row("La edad solo puede tener numeros (sin letras ni caracteres).", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")

    # 3. PEDIR CIUDAD (Solo letras y espacios, NO números, NO caracteres especiales)
    while True:
        clear()
        Display.header("Extra Block 04 - Perfil de Usuario")
        Display.row(f"Nombre: {name} | Edad: {age}", MORADO)
        Display.footer()
        
        entrada = get_input("Tu ciudad:").strip()
        
        if entrada != "" and entrada.replace(" ", "").isalpha():
            city = entrada
            break
        else:
            clear()
            Display.header("Error")
            Display.row("La ciudad solo puede tener letras (sin numeros ni simbolos).", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")

    # 4. MOSTRAR EL RESULTADO FINAL
    clear()
    Display.header("Tu Perfil")
    Display.row(f"Hola {name}!", FUCSIA)
    Display.row(f"Tienes {age} anos y vives en {city}.", MORADO)
    Display.row(f"En 5 años tendras {age + 5} anos.", MORADO)
    Display.footer()