# Creamos la función para pedir un cafe.
def pedir_cafe():
    print("\nElige el café que prefieras: ")
    print("1 - Espresso")
    print("2 - Cappuccino")
    print("3 - Latte")
    print("4 - Americano")

    # Ponemos una entrada de texto para que ingrese la opción del café.
    opcion = input("Opción: ")

    # Creamos un diccionario con los diferentes tipos de cafés.
    cafes = {
        "1": "Espresso",
        "2": "Cappuccino",
        "3": "Latte",
        "4": "Americano"
    }