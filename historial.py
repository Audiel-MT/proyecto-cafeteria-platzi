# Agregamos nuestra constante del archivo pedidos.
ARCHIVO_PEDIDOS = "pedidos.txt"

# Creamos nuestra función para ver el historia.}
def ver_historial():
    # Utilizaremos un try-except por que leeremos un archivo.
    try:
        print("\n Historial de pedidos")
        # Utilizaremos nuestra función open para poder abrir
        # nuestro archivo.
        # Después agregamos el archivo (constante).
        # modo: "r" = lectura.
        # encoding="utf-8": para poder ver los acentos.
        with open(ARCHIVO_PEDIDOS, "r", encoding="utf-8") as archivo:
            
            # Guardamos en una variable nuestra lectura del archivo
            # con el método 'readlines()' este método lee linea por linea.
            pedidos = archivo.readlines()

            # Validamos que si tenga texto.
            if pedidos:
                # Utilizaremos el bucle for con el método enumerate
                # para añadir un indice a nuestro datos.
                # El parámetro start=1 indica en que numero iniciara el indice. 
                for i, pedido in enumerate(pedidos, start=1):
                    # Convertimos el indice a un tipo de datos texto.
                    # Y con el método 'strip()' le quitamos los 
                    # espacios a nuestro texto.
                    print(str(i) + ". " + pedido.strip())
            # Utilizamos el 'else' si el archivo existe pero no tiene datos.
            else:
                print("Aún no hay ningún pedido")
    except FileNotFoundError:
        print("\n Todavía no existe un historial de pedidos")