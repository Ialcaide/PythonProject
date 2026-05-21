import os
from core.display import Display

FUCSIA = "\033[38;2;255;0;127m"
MORADO = "\033[38;2;148;0;211m"
RESET  = "\033[0m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def run():      # ← nombre cambiado a run()
    clear()
    class Product:
        def __init__(self, name: str, price: float):
            self.name  = name
            self.price = price

    class Customer:
        def __init__(self, name: str):
            self.name = name

    class Order:
        def __init__(self, product: Product, customer: Customer):
            self.product  = product
            self.customer = customer

    class Category:
        def __init__(self, name: str):
            self.name = name

    class Supplier:
        def __init__(self, name: str, country: str):
            self.name    = name
            self.country = country

    product  = Product("Ps5", 500.0)
    customer = Customer("Ileana")
    order    = Order(product, customer)
    category = Category("Electronica")
    supplier = Supplier("Sony", "USA")

    Display.header("Extra Block 00 - Sistema de Tienda")
    Display.row("5 clases para modelar un sistema de tienda:", FUCSIA)
    Display.empty()
    Display.row(f"Product  : {product.name} | ${product.price}", MORADO)
    Display.row(f"Customer : {customer.name}", MORADO)
    Display.row(f"Order    : {order.product.name} -> {order.customer.name}", MORADO)
    Display.row(f"Category : {category.name}", MORADO)
    Display.row(f"Supplier : {supplier.name} ({supplier.country})", MORADO)
    Display.footer()