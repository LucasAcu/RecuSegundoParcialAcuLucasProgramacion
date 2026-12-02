from validaciones import (
    pedir_texto,
    pedir_decimal,
    pedir_entero,
    estado_stock
)

from archivos import (
    cargar_producto,
    guardar_producto
)


def registrar_producto():

    """
    Inicializa una lista productos vacia
    se le piden los datos al usuario y los guarda en un diccionario 
    y con un append se añade el diccionario al final lista 
    con el while el usuario decide si seguir agregando productos
    despues abrimos productos.json en modo escritura para guardar los datos
    """

    productos = []

    opcion = "s"

    while opcion == "s":

        codigo = pedir_texto("Ingrese el codigo: ")
        nombre = pedir_texto("Ingrese el nombre: ")
        categoria = pedir_texto("Ingrese la categoria: ")
        precio = pedir_decimal("Ingrese el precio: ")
        stock = pedir_entero("Ingrese la cantidad en stock: ")
        stock_minimo = pedir_entero("El stock minimo es de: ")
        proveedor = pedir_texto("Ingrese el nombre del proveedor: ")
        estado = estado_stock(stock,stock_minimo)

        producto = {
            "codigo":codigo,
            "nombre":nombre,
            "categoria":categoria,
            "precio":precio,
            "stock":stock,
            "stock_minimo":stock_minimo,
            "proveedor":proveedor,
            "estado":estado
        }

        productos.append(producto)

        opcion = pedir_texto("Desea seguir ingresando? s/n")


    productos = guardar_producto(productos)



def modificar_producto():

    codigo_buscado = input("Ingrese el codigo del producto: ")

    productos = cargar_producto()
    encontrado = False

    print("Opciones a cambiar")
    print("Nombre-Categoria-Precio-Stock-Stock minimo-Proveedor")
    opcion = pedir_texto("Ingrese la opcion a cambiar: ")
    for i in range(len(productos)):
        match opcion:
            case "nombre":
                if productos[i]["codigo"] == codigo_buscado:
                    nuevo_nombre = pedir_texto("Cambie el nombre: ")
                    productos[i]["nombre"] = nuevo_nombre
                    encontrado = True
            case "categoria":
                if productos[i]["codigo"] == codigo_buscado:
                    nueva_categoria = pedir_texto("Cambiar categoria: ")
                    productos[i]["categoria"] = nueva_categoria
                    encontrado = True
            case "precio":
                if productos[i]["codigo"] == codigo_buscado:
                    nuevo_precio = pedir_decimal("Cambie el precio: ")
                    productos[i]["precio"] = nuevo_precio
                    encontrado = True
            case "stock":
                if productos[i]["codigo"] == codigo_buscado:
                    nuevo_stock = pedir_entero("Cambie la cant del stock: ")
                    productos[i]["stock"] = nuevo_stock
                    encontrado = True
            case "stock minimo":
                if productos[i]["codigo"] == codigo_buscado:
                    nuevo_nombre = pedir_texto("Cambie el nombre: ")
                    productos[i]["nombre"] = nuevo_nombre
                    encontrado = True
            case "proveedor":
                if productos[i]["codigo"] == codigo_buscado:
                    nuevo_nombre = pedir_texto("Cambie el nombre: ")
                    productos[i]["nombre"] = nuevo_nombre
                    encontrado = True
    if encontrado == True:
        productos = guardar_producto(productos)
    else:
        print("Producto no encontrado")


def listar_producto():

    productos = cargar_producto()

    for i in range(len(productos)):
        print("===================================")
        print("Codigo: ",productos[i]["codigo"])
        print("Nombre: ",productos[i]["nombre"])
        print("Categoria: ",productos[i]["categoria"])
        print("Stock: ",productos[i]["stock"])
        print("Stock minimo: ",productos[i]["stock_minimo"])
        print("Proveedor: ",productos[i]["proveedor"])
        print("Estado: ",productos[i]["estado"])


def buscar_producto():

    """
    Cargamos los datos desde productos.json y los almacenamos en producto
    Le pedimos al usuario que escriba un codigo
    recorremos con un for producto y luego con un if comparamos si la clave codigo de la posicion coincide con el codigo que pidio el usuario
    si coincide guarda la posicion y lo imprime 

    """

    producto = cargar_producto()

    codigo_buscado = pedir_texto("Ingrese el codigo a buscar: ")

    posicion = 0
    for i in range(len(producto)):
        if producto[i]["codigo"] == codigo_buscado:
            posicion = i
            print(producto[posicion])
        else:
            print("Producto no encontrado.")
    

def eliminar_producto():

    """
    Abrimos el archivo producto.json en modo lectura y cargamos sus datos
    Le pedimos al usuario que ingrese el codigo buscado
    con un for recorremos la lista y con un condicional if comprobamos si coincide con el codigo ingresado por el usuario
    si coincide se guardara la posicion, la bandera encontrado se volvera true y se eliminara el producto de esa posicion y con un break dejara de recorrer la lista
    con otro if si la bandera encontra es igual a true guardara los cambios con el producto eliminado e imprimira que el producto se elimino correctamente
    y sino imprimira que no se encontro el producto
    """


    producto = cargar_producto()

    codigo_buscado = pedir_texto("Ingrese el codigo: ")
    
    encontrado = False
    posicion = 0

    for i in range(len(producto)):
        if producto[i]["codigo"] == codigo_buscado:
            posicion = i
            producto.pop(posicion)
            encontrado = True
            break
    if encontrado == True:
        guardar_producto(producto)
        print("Producto eliminado correctamente.")
    else:
        print("Producto no encontrado.")