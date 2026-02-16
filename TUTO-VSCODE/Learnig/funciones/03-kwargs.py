# **datos: recibe un número variable de argumentos con nombre, y los almacena en un diccionario llamado datos.
def get_product(**datos):
    print(datos["id"], datos["name"], datos["desc"]) #imprime el valor de las claves "id", "name" y "desc" del diccionario datos


get_product(id="23",
            name="iphone",
            desc="esto es un iphone")
