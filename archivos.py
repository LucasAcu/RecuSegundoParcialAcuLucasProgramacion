import json

def cargar_producto():
    """
    Abre productos.json en modo lectura como archivo
    y lo carga en la variable productos
    """
    with open("productos.json", "r", encoding="utf-8") as archivo:
        productos = json.load(archivo)
        return productos
    
def guardar_producto(producto:dict|str|float|int):

    """
    Abre el archivo productos.json en modo escritura
    y guarda el producto recibido por parametros en archivo
    
    """
    with open("productos.json","w",encoding="utf-8") as archivo:
        productos = json.dump(producto,archivo,indent=4)
        return productos

