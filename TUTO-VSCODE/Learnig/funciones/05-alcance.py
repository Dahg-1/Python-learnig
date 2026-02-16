saludo = "hola global"  # Esta variable es global y es una mala practica usarla, ya que puede causar confusión y errores en el código.


def saludar():
    saludo = "Hola"
    print(saludo)  # Esto imprimirá "Hola"

def saludaChanchito():
    saludo = "Hola Chanchito"
    print(saludo)  # Esto imprimirá "Hola Chanchito"

saludar()  # Esto imprimirá "Hola"
print(saludo)  # Esto imprimirá "hola glbal"