# Este es nuestro archivo principal (main.py).

# Importamos nuestros archivos.
from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import ver_historial

# Creamos una función con el mismo nombre de nuestro archivo.
def main():
    while True:
        # Llamamos a nuestra función mostrar_menu.
        mostrar_menu()
        # Y creamos una entrada de texto para el usuario.
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            # Pedir un cafe.
            pedir_cafe()
        elif opcion == "2":
            # Ver historial.
            ver_historial()
        elif opcion == "3":
            # Muestra el un mensaje y rompe nuestro bucle 'while'.
            print("\nMuchas gracias por haber tomado nuestros riquísimos cafés.")
            break
        else:
            print("Opción inválida indique una de las opciones sugeridas")

# Para asegurarnos de que se ejecute la función principal
# de nuestro programa, debemos establecer la siguiente sintaxis
# ya que estaremos trabajando con múltiples archivo.
if __name__ == "__main__":
    main()
# De esta forma nos aseguramos que el archivo principal
# sea main.py, y que se ejecute la función 'main' de nuestro archivo
# principal y que no se ejecuten otras funciones por error de los 
# modulo que importemos.