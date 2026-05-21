from blocks.exercises_AI.block_00_intro.exercise      import run as run_00
from blocks.exercises_AI.block_01_constructor.exercise import run as run_01
from blocks.exercises_AI.block_02_variables.exercise   import run as run_02
from blocks.exercises_AI.block_03_operators.exercise   import run as run_03
from blocks.exercises_AI.block_04_input_output.exercise import run as run_04
from blocks.exercises_AI.block_05_conditionals.exercise import run as run_05
from blocks.exercises_AI.block_06_loops.exercise       import run as run_06
from blocks.exercises_AI.block_07_functions.exercise   import run as run_07
from blocks.exercises_AI.block_08_lists.exercise       import run as run_08
from blocks.exercises_AI.block_09_tuples.exercise      import run as run_09
from blocks.exercises_AI.block_10_dictionaries.exercise import run as run_10
from blocks.exercises_AI.block_11_sets.exercise        import run as run_11
from blocks.exercises_AI.block_12_exceptions.exercise  import run as run_12
from blocks.exercises_AI.block_13_decorators.exercise  import run as run_13
from blocks.exercises_AI.block_14_unpacking.exercise   import run as run_14
from blocks.exercises_AI.block_15_higher_order.exercise import run as run_15
from blocks.exercises_AI.block_16_files_json.exercise  import run as run_16
from blocks.exercises_AI.block_17_mixins.exercise      import run as run_17
from core.navigator import Navigator
from menu.menu import Menu


def run_menu():
    block_menu = Menu("Ejercicios Extra", [
        "Block 00 - Sistema de Tienda",
        "Block 01 - Clase Vehiculo",
        "Block 02 - Tipos de datos",
        "Block 03 - Operadores",
        "Block 04 - Perfil de usuario",
        "Block 05 - Clasificador temperatura",
        "Block 06 - Tabla de multiplicar",
        "Block 07 - Funciones",
        "Block 08 - Lista de compras",
        "Block 09 - Coordenadas GPS",
        "Block 10 - Agenda de contactos",
        "Block 11 - Materias en comun",
        "Block 12 - Calculadora segura",
        "Block 13 - Decorador",
        "Block 14 - Unpacking",
        "Block 15 - map, filter y reduce",
        "Block 16 - Inventario JSON",
        "Block 17 - Sistema de Reportes",
    ])

    exercises = {
        1 : (run_00, False),
        2 : (run_01, False),
        3 : (run_02, False),
        4 : (run_03, False),
        5 : (run_04, True),
        6 : (run_05, True),
        7 : (run_06, False),
        8 : (run_07, False),
        9 : (run_08, False),
        10: (run_09, False),
        11: (run_10, False),
        12: (run_11, False),
        13: (run_12, True),
        14: (run_13, False),
        15: (run_14, False),
        16: (run_15, False),
        17: (run_16, False),
        18: (run_17, False),
    }

    current_exercise = None

    while True:
        if current_exercise is None:
            block_menu.display()
            choice = block_menu.get_choice()
            if choice == 0:
                break
            else:
                current_exercise = choice

        if current_exercise in exercises:
            func, has_input = exercises[current_exercise]
            func()
            current_exercise = Navigator.navigate(
                current_exercise, 18, has_input=has_input
            )

        if current_exercise == 0:
            current_exercise = None