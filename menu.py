from productos import (
    registrar_producto,
    listar_producto,
    buscar_producto,
    modificar_producto,
    eliminar_producto
)

from estadisticas import (
    mostrar_estadisticas
)

def mostrar_menu():

    """
    Imprime las opciones del menu
    """

    print("==== GESTIÓN DE PRODUCTOS ====")
    print("1. Registrar producto.")
    print("2. Listar productos.")
    print("3. Buscar producto.")
    print("4. Modificar producto.")
    print("5. Eliminar producto.")
    print("6. Ver estadisticas.")
    print("0. Salir")


def menu():

    """
    Llama a la funcion mostrar menu para imprimer las opciones
    y con un while y match case selecciona las opciones ingresadas por el usuario
    """
    opcion = 7

    while opcion != 0:

        mostrar_menu()
        opcion = int(input("Seleccione una opción: "))

        match opcion:

            case 1:
                print("Registar productos.")
                registrar_producto()
            case 2:
                print("Listar productos")
                listar_producto()
            case 3:
                print("Buscar producto")
                buscar_producto()
            case 4:
                print("Modificar producto")
                modificar_producto()
            case 5:
                print("Eliminar producto")
                eliminar_producto()
            case 6:
                print("Ver estadísticas")
                mostrar_estadisticas()
            case 0:
                print("Saliendo.")
            case _:
                print("Ingrese un número válido.")

