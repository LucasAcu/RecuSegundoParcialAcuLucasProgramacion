

def validar_texto(texto: str):
    """
    Recibe un texto por parametros, elimina los espacios vacios y comprueba si es un mensaje vacio
    si no es vacio devuelve un true
    """

    return texto.strip() != ""


def validar_entero_no_negativo(texto:str):

    """
    Recibe un texto por parametros
    inicializa una bandera valido en true
    si el texto es vacio cambia la bandera a false
    con un for recorre el largo del texto y con un if comprueba si el texto no esta en el rango de 0 y 9, si no lo esta la bandera tambien cambia a false
    retorna la bandera
    """

    valido = True

    if texto == "":
        valido = False

    for i in range(len(texto)):
        if texto[i] < "0" or texto[i] > "9":
            valido = False
    return valido


def validar_decimal_no_negativo(texto):

    """
    Comprueba un texto de que o sea vacio con una bandera
    recorre el largo del texto y con un contador comprueba si es un decimal(flotante), si lo es la bandera cambia a false
    la bandera tambien sera false si el texto no esta entre 0(str) y 9(str) asci
    """

    valido = True
    puntos = 0

    if texto == "":
        valido = False
    for i in range(len(texto)):
        if texto[i] == ".":
            puntos += 1
        elif texto[i] < "0" or texto[i] > "9":
            valido = False

    if puntos > 1:
        valido = False
    return valido


def pedir_texto(mensaje):

    """
    Recibe un texto y lo valida
    si esta vacion te avisa por un mensaje y te vuelve a pedir el texto
    retorna el texto
    """
    texto = input(mensaje)

    while not validar_texto(texto):
        print("El campo no puede estar vacio.")
        texto = input(mensaje)

    return texto


def pedir_entero(mensaje):

    """
    Recibe un mensaje string por parametro
    valida que sea un numero entero y no negativo
    si no lo es le pide de nuevo al usuario
    y retorna el mensaje parseado a entero
    """

    texto = input(mensaje)

    while not validar_entero_no_negativo(texto):
        print("Ingrese un numero entero valido y no negativo: ")
        texto = input(mensaje)

    return int(texto)


def pedir_decimal(mensaje):

    """
    Recibe un mensaje
    valida que no sea decimal y no un negativo
    si no lo es le vuelve a pedir al usuario que ingrese otra vez
    y cuando ingrese un valor valido lo retorna parseado a flotante
    """

    texto = input(mensaje)

    while not validar_decimal_no_negativo(texto):
        print("Ingrese un numero decimal valido y no negativo.")
        texto = input(mensaje)

    return float(texto)


def estado_stock(stock,stock_minimo):
    """
    Recibe por parametros el stock y el stock minimo
    y con condicionales if comprueba si el stock es normal,bajo o no hay stock
    """

    if stock == 0:
        return "Sin stock"
    elif stock <= stock_minimo:
        return "stock bajo"
    elif stock > stock_minimo:
        return "stock normal"