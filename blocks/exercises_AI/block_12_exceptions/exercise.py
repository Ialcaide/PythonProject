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
    dividend = 0.0
    divisor = 0.0

    # 1. CAPTURA Y VALIDACIÓN DEL DIVIDENDO
    while True:
        clear()
        Display.header("Extra Block 12 - Calculadora Segura")
        Display.row("Ingresa los datos para realizar la division:", FUCSIA)
        Display.footer()
        
        try:
            entrada = get_input("Ingresa el dividendo:").strip()
            dividend = float(entrada)
            break  # Si es un número válido, pasa al divisor
        except ValueError:
            clear()
            Display.header("Error")
            Display.row("Ingresa solo numeros validos para el dividendo.", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")

    # 2. CAPTURA Y VALIDACIÓN DEL DIVISOR (El dividendo se queda fijo arriba)
    while True:
        clear()
        Display.header("Extra Block 12 - Calculadora Segura")
        Display.row(f"Dividendo registrado: {dividend}", MORADO)
        Display.footer()
        
        try:
            entrada = get_input("Ingresa el divisor  :").strip()
            divisor = float(entrada)
            
            # Validación manual escolar para evitar la división por cero
            if divisor == 0.0:
                raise ZeroDivisionError
                
            break  # Si todo es correcto, rompe el bucle para calcular
        except ValueError:
            clear()
            Display.header("Error")
            Display.row("Ingresa solo numeros validos para el divisor.", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")
        except ZeroDivisionError:
            clear()
            Display.header("Error")
            Display.row("No se puede dividir entre cero.", MORADO)
            Display.footer()
            get_input("Presiona Enter para intentar de nuevo...")

    # 3. PROCESAMIENTO Y PRESENTACIÓN DEL RESULTADO FINAL
    result = dividend / divisor
    
    clear()
    Display.header("Resultado")
    Display.empty()
    Display.row(f"  -> Operacion: {dividend} / {divisor}", MORADO)
    Display.row(f"  -> Resultado: {result}", FUCSIA)
    Display.empty()
    Display.footer()