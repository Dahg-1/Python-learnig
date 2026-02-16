def hola(
    nombre, apellido="feliz"
):  # el valor por defecto se asigna a la variable apellido, si no se le asigna un valor al llamar a la función, se usará el valor por defecto "feliz"
    print("Hola, mundo!")
    print(f"Bienvenido {nombre} {apellido}")


hola("Diego", "Higueras")
hola("chanchito")


# el orden de los argumentos es importante, si se cambia el orden, se asignarán los valores a las variables de manera incorrecta, en este caso, "Higueras" se asignará a la variable nombre y "Diego" se asignará a la variable apellido, lo cual no es correcto.
hola(apellido="Higueras", nombre="Diego")
