
from archivos import (
    cargar_producto,
)


def cantidad_productos():

    """
    Cuenta la cantidad de productos del archivo json
    """

    producto = cargar_producto()

    cont_producto = 0

    for i in range(len(producto)):
        cont_producto += 1
    return print("Cantidad productos: ",cont_producto)


def precio_promedio():

    """
    Calcula el promedio del precio de los productos
    """
    producto = cargar_producto()

    cont = 0
    precio = 0
    
    for i in range(len(producto)):
        precio += producto[i]["precio"]
        cont +=1
    
    promedio_precio = precio / cont
    
    return print("El promedio es de: ",promedio_precio)


def producto_mas_caro():

    """
    Busca el producto mas caro y lo imprime
    """

    producto = cargar_producto()

    mayor = producto[0]["precio"]
    posicion = 0

    for i in range(len(producto)):
        if producto[i]["precio"] > mayor:
            mayor = producto[i]["precio"]
            posicion = i

    return print(f"El producto mas caro es {producto[posicion]['nombre']}")


def producto_mas_stock():

    """
    Busca el producto con mas stock y lo imprime
    tambien cuenta la cantidad de productos sin stock y lo imprime
    """

    producto = cargar_producto()

    mayor_stock = producto[0]["stock"]
    posicion = 0
    cont_sin_stock = 0

    for i in range(len(producto)):
        if producto[i]["stock"] > mayor_stock:
            mayor_stock = producto[i]["stock"]
            posicion = i
        elif producto[i]["stock"] == 0:
            cont_sin_stock += 1

    print(f"El producto con mas stock es: {producto[posicion]['stock']}")
    print(f"La cantidad de productos sin stock es: {cont_sin_stock}")


def mostrar_estadisticas():

    """
    Llama a las demas funciones para imprimir todas las estadisticas de una sola funcion
    """

    cantidad_productos()
    precio_promedio()
    producto_mas_caro()
    producto_mas_stock()