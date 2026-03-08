# Utilizamos una constante para nuestro archivo.
ARCHIVO_PEDIDOS = "pedidos.txt"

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

    # Creamos una condición la cual sera 
    # si la opción que ingreso el usuario es igual
    # alguna llave (key) de diccionario 'cafes'
    if opcion in cafes:
        # Guardamos el café que el usuario 
        # selecciono en nuestra variable cafe_elegido.
        cafe_elegido = cafes[opcion]
        # Y mostramos un mensaje por consola,
        print("Has pedido un " + cafe_elegido + ". ¡Preparando tu café!")

        # Vamos a guardar el café seleccionado en un archivo .txt
        # y utilizaremos nuestra función open() para guardarlo en un archivo.
        # Utilizaremos una constate que ya declaramos ARCHIVO_PEDIDOS.
        # modo que utilizaremos: "a"
        #                        - si el archivo no existe lo crea.
        #                        - siempre agrega el texto al final de la ultima palabra.
        # encoding = "utf-8": Nos ayuda con los acentos de las palabras.
        with open(ARCHIVO_PEDIDOS, "a", encoding="utf-8") as archivo:
            # Tomamos el archivo y utilizamos el método write() para escribir.
            archivo.write(cafe_elegido + "\n")
    else:
        print("Opción no es valida por favor intenta de nuevo")